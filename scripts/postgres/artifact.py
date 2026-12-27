"""Construcción y verificación del OCI PostgreSQL fijado por Task/032."""

import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import uuid
import zipfile
from pathlib import Path

RECIPE = Path(__file__).resolve().parents[2] / "docker/postgres"
MANIFEST = json.loads((RECIPE / "build-manifest.json").read_bytes())
REF_ANNOTATION = "org.opencontainers.image.ref.name"


def sha256(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def verify_file(path, expected, size=None):
    if (path.is_symlink() or not path.is_file()
            or (size is not None and path.stat().st_size != size)
            or sha256(path) != expected):
        raise ValueError(f"Archivo ausente o con integridad incorrecta: {path}")


def verify_recipe():
    verify_file(RECIPE / "Dockerfile", MANIFEST["dockerfile_sha256"])
    apks = RECIPE / "apks"
    packages = MANIFEST["packages"]
    if apks.is_symlink() or {p.name for p in apks.iterdir()} != packages.keys() | {"SHA256SUMS"}:
        raise ValueError("Inventario inesperado de APK")
    checksums = []
    for name, entry in sorted(packages.items()):
        verify_file(apks / name, entry["sha256"], entry["bytes"])
        checksums.append(f"{entry['sha256']}  {name}")
    sums = apks / "SHA256SUMS"
    if sums.is_symlink() or sums.read_bytes() != ("\n".join(checksums) + "\n").encode("ascii"):
        raise ValueError("SHA256SUMS difiere de los APK fijados")


def verified_blob(layout, descriptor):
    digest = descriptor["digest"]
    if not re.fullmatch(r"sha256:[a-f0-9]{64}", digest):
        raise ValueError(f"Digest de blob no válido: {digest}")
    path = layout / "blobs/sha256" / digest.removeprefix("sha256:")
    verify_file(path, digest.removeprefix("sha256:"), descriptor["size"])
    return path


def verify_layout(layout, identity):
    for name in (".", "index.json", "oci-layout", "blobs", "blobs/sha256"):
        if (layout / name).is_symlink():
            raise ValueError(f"Enlace inesperado en el layout OCI: {name}")
    version = json.loads((layout / "oci-layout").read_bytes())["imageLayoutVersion"]
    if version != "1.0.0":
        raise ValueError("Versión de layout OCI no compatible")
    index = json.loads((layout / "index.json").read_bytes())
    (entry,) = index["manifests"]
    if entry["digest"] != identity["manifest"]:
        raise ValueError("El manifiesto OCI difiere del digest fijado")
    manifest_path = verified_blob(layout, entry)
    manifest = json.loads(manifest_path.read_bytes())
    if manifest["config"]["digest"] != identity["config"]:
        raise ValueError("La configuración OCI difiere del digest fijado")
    config_path = verified_blob(layout, manifest["config"])
    config = json.loads(config_path.read_bytes())
    runtime = config["config"]
    if (f"{config['os']}/{config['architecture']}" != MANIFEST["platform"]
            or runtime["User"] != "postgres"
            or f"PG_VERSION={MANIFEST['postgres']}" not in runtime["Env"]):
        raise ValueError("La plataforma, el usuario o la versión de PostgreSQL no coinciden")
    blobs = [manifest_path, config_path]
    blobs.extend(verified_blob(layout, layer) for layer in manifest["layers"])
    return index, config, blobs


def extract_oci(archive, layout, identity):
    verify_file(archive, identity["sha256"])
    layout.mkdir()
    with tarfile.open(archive, "r:") as source:
        if any(not (member.isfile() or member.isdir()) for member in source.getmembers()):
            raise ValueError("El OCI contiene entradas distintas de directorios y archivos regulares")
        source.extractall(layout, filter="data")
    return verify_layout(layout, identity)


def name_base(layout, index):
    index["manifests"][0].setdefault("annotations", {})[REF_ANNOTATION] = "frozen"
    (layout / "index.json").write_text(json.dumps(index), encoding="utf-8", newline="\n")


def install_oras(scratch):
    if platform.machine().lower() not in {"amd64", "x86_64"}:
        raise ValueError("El flujo PostgreSQL requiere un host x86_64")
    tool = MANIFEST["oras"]
    entry = tool["platforms"][platform.system().lower() + "_amd64"]
    archive = scratch / entry["archive"]
    url = f"https://github.com/oras-project/oras/releases/download/v{tool['version']}/{archive.name}"
    with urllib.request.urlopen(url, timeout=60) as response, archive.open("xb") as target:
        shutil.copyfileobj(response, target)
    verify_file(archive, entry["archive_sha256"])
    binary = scratch / entry["binary"]
    if archive.suffix == ".zip":
        with zipfile.ZipFile(archive) as package, binary.open("xb") as target:
            target.write(package.read(binary.name))
    else:
        with tarfile.open(archive, "r:gz") as package, binary.open("xb") as target:
            member = package.getmember(binary.name)
            if not member.isfile():
                raise ValueError("El binario ORAS no es un archivo regular")
            with package.extractfile(member) as source:
                shutil.copyfileobj(source, target)
    verify_file(binary, entry["binary_sha256"])
    binary.chmod(0o755)
    return binary


def prepare_base(scratch, source_layout):
    identity = MANIFEST["base_oci"]
    layout = scratch / "base"
    if source_layout is None:
        docker_config = Path(os.environ.get("DOCKER_CONFIG", Path.home() / ".docker")) / "config.json"
        if not docker_config.is_file():
            raise ValueError("Falta autenticación Docker para la base privada de PostgreSQL en GHCR")
        oras = install_oras(scratch)
        reference = f"{identity['repository']}@{identity['manifest']}"
        subprocess.run([str(oras), "cp", "--to-oci-layout",
                        "--from-registry-config", str(docker_config.resolve()),
                        reference, "./base:frozen"], cwd=scratch, check=True)
        index, _, _ = verify_layout(layout, identity)
    else:
        index, _, blobs = verify_layout(source_layout, identity)
        (layout / "blobs/sha256").mkdir(parents=True)
        shutil.copyfile(source_layout / "oci-layout", layout / "oci-layout")
        for blob in blobs:
            shutil.copyfile(blob, layout / "blobs/sha256" / blob.name)
    name_base(layout, index)


def build_archive(scratch):
    name = f"task032-postgres-{uuid.uuid4().hex[:12]}"
    image = MANIFEST["buildkit_image"]
    subprocess.run(["docker", "buildx", "create", "--name", name, "--driver", "docker-container",
                    "--driver-opt", f"image={image}", "--driver-opt", "network=none"], check=True)
    try:
        subprocess.run(["docker", "buildx", "inspect", name, "--bootstrap"], check=True)
        node = f"buildx_buildkit_{name}0"
        (container,) = json.loads(subprocess.check_output(["docker", "container", "inspect", node]))
        local_id = subprocess.check_output(["docker", "image", "inspect", image, "--format", "{{.Id}}"]).decode().strip()
        if (not container["State"]["Running"] or container["HostConfig"]["NetworkMode"] != "none"
                or container["Config"]["Image"] != image or container["Image"] != local_id):
            raise ValueError("El builder no coincide con el BuildKit fijado y aislado")
        base = MANIFEST["base_oci"]["manifest"]
        subprocess.run([
            "docker", "buildx", "build", "--builder", name, f"--platform={MANIFEST['platform']}",
            "--provenance=false", "--sbom=false", "--no-cache", "--network=none",
            "--build-arg", f"SOURCE_DATE_EPOCH={MANIFEST['source_date_epoch']}",
            "--build-context", f"pg_i9=oci-layout://./base:frozen@{base}",
            "--tag", MANIFEST["build_tag"],
            "--output", "type=oci,dest=./candidate.oci.tar,rewrite-timestamp=true", "./recipe",
        ], cwd=scratch, check=True)
    finally:
        cleanup = subprocess.run(["docker", "buildx", "rm", name], check=False)
        if cleanup.returncode and sys.exc_info()[0] is None:
            cleanup.check_returncode()


def build(output, source_layout, load):
    if output.exists() or output.is_symlink() or not output.parent.is_dir():
        raise ValueError("--output debe ser un directorio nuevo con padre existente")
    verify_recipe()
    identity = MANIFEST["candidate_oci"]
    if load:
        status = json.loads(subprocess.check_output([
            "docker", "info", "--format", "{{json .DriverStatus}}",
        ]))
        if ["driver-type", "io.containerd.snapshotter.v1"] not in (status or []):
            raise ValueError("--load requiere el almacén containerd para resolver el digest en Compose")
    with tempfile.TemporaryDirectory(prefix="pg-oci-") as temporary:
        scratch = Path(temporary)
        prepare_base(scratch, source_layout)
        recipe = scratch / "recipe"
        shutil.copytree(RECIPE / "apks", recipe / "apks")
        shutil.copyfile(RECIPE / "Dockerfile", recipe / "Dockerfile")
        build_archive(scratch)
        archive = scratch / "candidate.oci.tar"
        verify_file(archive, identity["sha256"])
        output.mkdir()
        extract_oci(archive, output / "oci", identity)
        shutil.copyfile(archive, output / "candidate.oci.tar")
        if load:
            subprocess.run(["docker", "image", "load", "--input", str(archive)], check=True)
            local_id = subprocess.check_output(["docker", "image", "inspect", identity["manifest"],
                                                "--format", "{{.Id}}"]).decode().strip()
            if local_id != identity["manifest"]:
                raise ValueError("El almacén local no resolvió la identidad esperada de Compose")
    print(f"OCI verificado: {identity['manifest']} ({identity['sha256']})")


def verify_report(report, config, config_digest):
    metadata = report["Metadata"]
    if (report["ArtifactType"] != "container_image" or metadata["ImageID"] != config_digest
            or metadata["DiffIDs"] != config["rootfs"]["diff_ids"]
            or metadata["OS"] != {"Family": "alpine", "Name": MANIFEST["alpine"]}):
        raise ValueError("La identidad del informe Trivy no coincide con el OCI")
    (alpine,) = [r for r in report["Results"] if r["Class"] == "os-pkgs" and r["Type"] == "alpine"]
    inventory = {package["Name"]: package["Version"] for package in alpine["Packages"]}
    if inventory != MANIFEST["installed_packages"] or len(inventory) != len(alpine["Packages"]):
        raise ValueError("El inventario de Alpine no coincide con los paquetes fijados")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    build_cmd = commands.add_parser("build")
    build_cmd.add_argument("--output", type=Path, required=True)
    build_cmd.add_argument("--base-layout", type=Path)
    build_cmd.add_argument("--load", action="store_true")
    extract = commands.add_parser("extract-base")
    extract.add_argument("--oci", type=Path, required=True)
    extract.add_argument("--output", type=Path, required=True)
    verify = commands.add_parser("verify-base")
    verify.add_argument("--layout", type=Path, required=True)
    attest = commands.add_parser("attest")
    attest.add_argument("--layout", type=Path, required=True)
    attest.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.action == "build":
            build(args.output, args.base_layout, args.load)
        elif args.action == "extract-base":
            index, _, _ = extract_oci(args.oci, args.output, MANIFEST["base_oci"])
            name_base(args.output, index)
            print(f"Base OCI verificada: {MANIFEST['base_oci']['manifest']}")
        elif args.action == "verify-base":
            verify_layout(args.layout, MANIFEST["base_oci"])
            print(f"Base OCI verificada: {MANIFEST['base_oci']['manifest']}")
        else:
            identity = MANIFEST["candidate_oci"]
            _, config, _ = verify_layout(args.layout, identity)
            verify_report(json.loads(args.report.read_bytes()), config, identity["config"])
            print(f"Informe Trivy asociado a {identity['manifest']} con el inventario completo de Alpine")
    except (OSError, ValueError, KeyError, TypeError, tarfile.TarError, zipfile.BadZipFile,
            subprocess.CalledProcessError) as error:
        parser.exit(1, f"FALLO PostgreSQL: {error}\n")


if __name__ == "__main__":
    main()
