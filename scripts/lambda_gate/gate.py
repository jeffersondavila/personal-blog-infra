"""Preflight independiente de Lambda. Lee paquetes y planes locales sin contactar AWS."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from zipfile import BadZipFile, ZipFile

from scripts.laboratorio import herramientas
from scripts.security.vulnerability_gate import extraer_accionables

from .actualizacion import VERSIONES_DE_ESTADO as VERSIONES_DE_APLICACION, comprobar_actualizacion
from .api import comprobar_alta_de_api
from .aviso import comprobar_aviso
from .excepcion import ZIP_DE_TASK033, admitir_en_binario
from .plan import GateError, comprobar_plan, require
from .red import VERSIONES_DE_ESTADO, comprobar_estado_persistido, comprobar_plan_de_red

ZIP = "personal-blog-backend-lambda.zip"
CA_RDS = "app/certificates/rds-us-east-2-bundle.pem"
CA_SHA256 = "d46e1bdfda05c8e7644e50930806a19b139a222542bf0348082fb59ece2b5fa5"
TF = herramientas.VERSION_DE_TERRAFORM
AWS = herramientas.VERSION_DEL_PROVIDER
CHECK_BACKEND = {
    "pyproject.toml", "requirements.lock", "requirements-dev.lock", "scripts/empaquetar_lambda.py",
    "scripts/auditar_dependencias.py",
}
MODULOS = (
    "computo", "identidad", "parametros", "registro", "red", "base_de_datos", "ejecutor_privado",
    "credenciales_sql", "exportacion", "alarmas_rds", "lectura_grafana", "api_http",
)
ROOTS = ("terraform", "terraform-datos", "terraform-api")
ROOT_DE_FASE = {
    "red": "terraform-datos", "aplicacion": "terraform", "reparacion-iam": "terraform",
    "actualizacion-lambda": "terraform", "api": "terraform-api",
    "aviso-api": "terraform-api",
}
SCANS = {"zip", "terraform", "provider"}
PLATAFORMA = "linux_amd64"
TF_ZIP = f"terraform_{TF}_{PLATAFORMA}.zip"
AWS_ZIP = f"terraform-provider-aws_{AWS}_{PLATAFORMA}.zip"
PAQUETE = {ZIP, ZIP + ".sha256", "manifiesto.json", "reproducido.zip", "pip-audit.json", TF_ZIP, AWS_ZIP}
PAQUETE |= {f"trivy-{k}.json" for k in SCANS}


def sha(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def leer(path: Path) -> dict:
    def unique(pares):
        result = {}
        for key, value in pares:
            require(key not in result, "JSON_REPETIDO")
            result[key] = value
        return result

    result = json.loads(path.read_bytes(), object_pairs_hook=unique)
    require(isinstance(result, dict), "JSON_FORMATO")
    return result


def fichero(root: Path, nombre: str) -> Path:
    path = root / nombre
    require(
        Path(nombre).is_absolute() is False and path.resolve().is_relative_to(root.resolve())
        and path.is_file() and not path.is_symlink(), "FICHERO_AUSENTE_O_FUERA_DEL_PERIMETRO",
    )
    return path


def huellas_fuente(infra: Path, backend: Path) -> dict:
    root = infra / "terraform"
    roots = [infra / nombre for nombre in ROOTS]
    sources = [p for item in roots for p in item.glob("*.tf") if p.name != "backend.generado.tf"]
    for modulo in MODULOS:
        module_dir = root / "modulos" / modulo
        members = [*module_dir.glob("*.tf"), *module_dir.glob("*.tftpl")]
        require(bool(members), "MODULO_AUSENTE")
        sources.extend(members)
    sources.extend(item / ".terraform.lock.hcl" for item in roots)
    require((backend / "app").is_dir(), "FUENTES_BACKEND_AUSENTES")
    app_paths = {
        path.relative_to(backend).as_posix()
        for path in (backend / "app").rglob("*")
        if path.is_file() and path.suffix not in {".pyc", ".pyo"}
        and not any(part == "__pycache__" or part.startswith(".env") for part in path.relative_to(backend).parts)
    }
    require(app_paths, "FUENTES_BACKEND_VACIAS")
    return {
        "infra": {path.relative_to(infra).as_posix(): sha(path) for path in sources},
        "backend": {name: sha(fichero(backend, name)) for name in sorted(CHECK_BACKEND | app_paths)},
    }


def verificar_zip(carpeta: Path, backend: Path, digest: str) -> None:
    manifest = leer(carpeta / "manifiesto.json")
    require(manifest["sha256"] == digest and sha(carpeta / "reproducido.zip") == digest, "ZIP_REPRODUCIBILIDAD")
    lock = (backend / "requirements.lock").read_text(encoding="utf-8")
    require(manifest["lock"]["sha256"] == hashlib.sha256(lock.encode()).hexdigest(), "RUNTIME_LOCK")
    with ZipFile(carpeta / ZIP) as package:
        entries = package.infolist()
        expect = {item["ruta"]: item for item in manifest["archivos"]}
        require(
            len(entries) == len(expect) == len(manifest["archivos"])
            and {z.filename for z in entries} == expect.keys() and CA_RDS in expect
            and sum(i.file_size for i in entries) <= 250 * 1024 * 1024, "ZIP_INVENTARIO",
        )
        for entry in entries:
            info = expect[entry.filename]
            with package.open(entry) as stream:
                actual = hashlib.file_digest(stream, "sha256").hexdigest()
            require(actual == info["sha256"] and entry.file_size == info["bytes"], "ZIP_CONTENIDO")
            if entry.filename.startswith("app/"):
                require(sha(fichero(backend, entry.filename)) == actual, "ZIP_FUENTES")
        require(expect[CA_RDS]["sha256"] == CA_SHA256, "CA_RDS")
    script = fichero(backend, "scripts/empaquetar_lambda.py")
    p = subprocess.run([sys.executable, "-I", "-B", str(script), "verificar", str(carpeta)],
                       capture_output=True, timeout=90, cwd=backend)
    require(p.returncode == 0, "VERIFICADOR_OFICIAL_DEL_ZIP")
    dependencias = leer(carpeta / "pip-audit.json")["dependencies"]
    observed = {re.sub(r"[-_.]+", "-", d["name"]).lower(): d["version"] for d in dependencias}
    require(len(observed) == len(dependencias) and observed == manifest["distribuciones"]
            and all(d["vulns"] == [] for d in dependencias), "PIP_AUDIT_INCOMPLETO_O_CON_HALLAZGOS")


def bin_sha(bundle: Path, prefix: str) -> str:
    with ZipFile(bundle) as z:
        (member,) = [name for name in z.namelist() if name.split("/")[-1].startswith(prefix)]
        with z.open(member) as stream:
            return hashlib.file_digest(stream, "sha256").hexdigest()


def verificar_roots(infra: Path) -> None:
    """La misma version de Terraform, del provider y de su lock en cada root que se despliega."""
    pins_zip = {platform: "zh:" + checksum for platform, checksum in herramientas.CHECKSUMS_DEL_PROVIDER.items()}
    for root in ROOTS:
        version = (infra / root / "versions.tf").read_text(encoding="utf-8")
        require(f'required_version = "= {TF}"' in version and f'version = "= {AWS}"' in version, "VERSION_ROOT")
        lock = (infra / root / ".terraform.lock.hcl").read_text(encoding="utf-8")
        herramientas.verificar_lock(lock, zip_por_plataforma=pins_zip)


def verificar_herramientas(carpeta: Path, infra: Path) -> dict[str, str]:
    pin = herramientas.CHECKSUMS_DE_TERRAFORM[PLATAFORMA]
    herramientas.verificar_checksum(carpeta / TF_ZIP, pin)
    herramientas.verificar_checksum(carpeta / AWS_ZIP, herramientas.CHECKSUMS_DEL_PROVIDER[PLATAFORMA])
    verificar_roots(infra)
    entries = leer(infra / "security/vulnerability-baseline.json")["images"]
    (terra,) = [entry for entry in entries if entry["key"] == "terraform"]
    require(terra["expected_sha256"] == pin and terra["reference"] == "terraform:" + TF, "IDENTIDAD_COMPARTIDA_S09")
    return {
        "terraform": bin_sha(carpeta / TF_ZIP, "terraform"),
        "provider": bin_sha(carpeta / AWS_ZIP, "terraform-provider-aws_"),
    }


def verificar_evidencias(
    infra: Path, backend: Path, carpeta: Path, huella: str, *, exigir_vigencia: bool, fase: str = "aplicacion",
) -> tuple[dict, bool]:
    """Exige cero hallazgos, salvo los que `excepcion` admite en esta fase. Dice además si hubo alguno."""
    index = fichero(carpeta, "evidencias.json")
    require(re.fullmatch(r"[0-9a-f]{64}", huella) and sha(index) == huella, "MANIFIESTO_NO_REVISADO")
    evidence = leer(index)
    require(evidence["schema"] == "personal-blog/lambda-gate-v1" and evidence["fuentes"] == huellas_fuente(infra, backend),
            "FUENTES")
    archivos = evidence["archivos"]
    require(set(archivos) == PAQUETE, "INVENTARIO_DE_DESPLIEGUE")
    for name, checksum in archivos.items():
        require(sha(fichero(carpeta, name)) == checksum, "HASH_ARTEFACTO")
    manifesto = leer(carpeta / "manifiesto.json")
    require(
        {item["ruta"] for item in manifesto["archivos"] if item["ruta"].startswith("app/")}
        == {path for path in evidence["fuentes"]["backend"] if path.startswith("app/")},
        "ZIP_FUENTES_INCOMPLETAS",
    )
    verificar_zip(carpeta, backend, archivos[ZIP])
    subjects = {"zip": archivos[ZIP], **verificar_herramientas(carpeta, infra)}
    # SHA-256 de los dos ZIP oficiales, que `verificar_herramientas` acaba de comprobar.
    oficiales = {"terraform": herramientas.CHECKSUMS_DE_TERRAFORM[PLATAFORMA],
                 "provider": herramientas.CHECKSUMS_DEL_PROVIDER[PLATAFORMA]}
    require(set(evidence["trivy"]) == SCANS, "FALTAN_ESCANEOS")
    con_excepcion = False
    for name, digest in subjects.items():
        report = leer(carpeta / f"trivy-{name}.json")
        claim = evidence["trivy"][name]
        require(claim["subject_sha256"] == digest and report["SchemaVersion"] == 2 and report["Results"], "TRIVY_IDENTIDAD")
        accionables = extraer_accionables(report)
        if accionables:
            admitir_en_binario(fase, infra, name, oficiales.get(name), accionables)
            con_excepcion = True
        if exigir_vigencia:
            expiry = datetime.fromisoformat(claim["db_next_update"].replace("Z", "+00:00"))
            require(expiry > datetime.now(timezone.utc), "TRIVY_DB_VENCIDA")
    return subjects, con_excepcion


def revisar_expediente(
    infra: Path, artifacts: Path, folder: Path, digest: str, subjects: dict, fase: str = "aplicacion",
    *, con_excepcion: bool = False,
) -> None:
    """Deriva la representación del plan y el estado con los binarios verificados, sin backend."""
    files = {"plan.tfplan", "estado.tfstate", "contrato.json"} | ({"aplicacion.tfstate"} if fase == "api" else set())
    pin = fichero(folder, "revision.json")
    require(re.fullmatch(r"[0-9a-f]{64}", digest) and sha(pin) == digest, "REVISION_NO_VINCULADA")
    index = leer(pin)
    require(index["zip_sha256"] == subjects["zip"] and set(index["archivos"]) == files
            and index["fase"] == fase and fase in ROOT_DE_FASE, "REVISION_INVENTARIO")
    for name in files:
        require(sha(fichero(folder, name)) == index["archivos"][name], "REVISION_HASH")
    contract = leer(folder / "contrato.json")
    if con_excepcion and fase == "actualizacion-lambda":
        require(contract["zip_anterior_sha256"] == ZIP_DE_TASK033, "EXCEPCION_YA_USADA")
    require(herramientas.plataforma_actual() == PLATAFORMA, "REVISION_REQUIERE_LINUX_AMD64")
    with tempfile.TemporaryDirectory(prefix="lambda-show-") as directory:
        root = Path(directory)
        archive = artifacts / TF_ZIP
        herramientas.verificar_checksum(archive, herramientas.CHECKSUMS_DE_TERRAFORM[PLATAFORMA])
        with ZipFile(archive) as zip_file, zip_file.open("terraform") as source:
            cli = root / "terraform"
            with cli.open("wb") as dest:
                shutil.copyfileobj(source, dest)
        cli.chmod(0o700)
        require(sha(cli) == subjects["terraform"], "REVISION_TERRAFORM")
        mirror = root / "mirror/registry.terraform.io/hashicorp/aws"
        mirror.mkdir(parents=True)
        plugin = mirror / AWS_ZIP
        shutil.copyfile(artifacts / AWS_ZIP, plugin)
        herramientas.verificar_checksum(plugin, herramientas.CHECKSUMS_DEL_PROVIDER[PLATAFORMA])
        config = root / "exclusivamente-local.tfrc"
        config.write_text('provider_installation {\n  filesystem_mirror {\n    path = '
                          + json.dumps(str(root / "mirror")) + '\n    include = ["' + herramientas.PROVIDER
                          + '"]\n  }\n}\n', encoding="utf-8")
        for name in ("versions.tf", ".terraform.lock.hcl"):
            shutil.copyfile(infra / ROOT_DE_FASE[fase] / name, root / name)
        environment = {
            "PATH": os.defpath, "CHECKPOINT_DISABLE": "1", "TF_IN_AUTOMATION": "1",
            "TF_CLI_CONFIG_FILE": str(config), "AWS_EC2_METADATA_DISABLED": "true",
            "AWS_CONFIG_FILE": os.devnull, "AWS_SHARED_CREDENTIALS_FILE": os.devnull,
        }

        def correr(*args):
            result = subprocess.run([str(cli), *args], cwd=root, env=environment,
                                    capture_output=True, timeout=90)
            require(result.returncode == 0, "LECTURA_OFFLINE_TERRAFORM")
            return result.stdout

        correr("init", "-backend=false", "-lockfile=readonly", "-input=false", "-no-color")
        (installed,) = list((root / ".terraform/providers").glob("**/terraform-provider-aws_*"))
        require(sha(installed) == subjects["provider"], "REVISION_PROVIDER")
        plan = json.loads(correr("show", "-json", str(fichero(folder, "plan.tfplan"))))

        def leer_estado(nombre, versiones, *, vacio):
            path_state = fichero(folder, nombre)
            stored_state = leer(path_state)
            require(
                stored_state["version"] == 4 and stored_state["terraform_version"] in versiones
                and type(stored_state["serial"]) is int and stored_state["serial"] >= 0
                and (not vacio or (stored_state["resources"] == [] and stored_state["outputs"] == {})),
                "ESTADO_INCOHERENTE_CON_FASE",
            )
            if fase == "red":
                comprobar_estado_persistido(stored_state)
            state = json.loads(correr("show", "-json", str(path_state)))
            if set(state) == {"format_version"}:
                # El show de un v4 vacío omite la representación de los valores.
                state.update(terraform_version=TF, values={"outputs": {}})
            return state

        versiones = {"red": VERSIONES_DE_ESTADO, "actualizacion-lambda": VERSIONES_DE_APLICACION,
                     "aviso-api": VERSIONES_DE_APLICACION}.get(fase, {TF})
        state = leer_estado("estado.tfstate", versiones, vacio=fase in {"aplicacion", "api"})
        aplicacion = leer_estado("aplicacion.tfstate", VERSIONES_DE_APLICACION, vacio=False) if fase == "api" else None
    if fase == "red":
        comprobar_plan_de_red(plan, state, contract)
    elif fase == "actualizacion-lambda":
        comprobar_actualizacion(plan, state, contract, subjects["zip"])
    elif fase == "aviso-api":
        comprobar_aviso(plan, state, contract, subjects["zip"])
    elif fase == "api":
        comprobar_alta_de_api(plan, state, aplicacion, contract, subjects["zip"])
    else:
        comprobar_plan(plan, state, contract, subjects["zip"], reparacion_iam=fase == "reparacion-iam")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidencias", type=Path)
    parser.add_argument("--sha256-revisado", required=True)
    parser.add_argument("--backend", required=True, type=Path)
    parser.add_argument("--preplan", action="store_true", help="Exige informes vigentes antes de preparar un plan.")
    parser.add_argument("--revision", type=Path, help="Expediente local con plan guardado y copia de estado.")
    parser.add_argument("--fase", choices=tuple(ROOT_DE_FASE), default="aplicacion")
    parser.add_argument("--sha256-revision", help="Huella revisada de revision.json que liga el plan y estado exactos.")
    args = parser.parse_args()
    infra = Path(__file__).resolve().parents[2]
    try:
        subjects, con_excepcion = verificar_evidencias(
            infra, args.backend.resolve(), args.evidencias.resolve(), args.sha256_revisado,
            exigir_vigencia=args.preplan or args.revision is not None, fase=args.fase,
        )
        if args.revision is not None:
            require(bool(args.sha256_revision), "REVISION_NO_VINCULADA")
            revisar_expediente(infra, args.evidencias.resolve(), args.revision.resolve(),
                               args.sha256_revision, subjects, args.fase, con_excepcion=con_excepcion)
            print(f"Guardas del plan guardado y estado exactos aprobadas para {args.fase}.")
        else:
            print("Identidades y auditorías del expediente offline aprobadas en las fechas registradas.")
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, BadZipFile, subprocess.TimeoutExpired) as exc:
        diagnostic = str(exc) if isinstance(exc, GateError) else type(exc).__name__
        print(f"Gate Lambda bloqueado ({diagnostic}).", file=sys.stderr)
        return 1
    print("La autorización de plan real corresponde a una revisión humana separada.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
