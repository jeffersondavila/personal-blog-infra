"""Contratos de integridad para el PostgreSQL local de Task/032."""

import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.postgres import artifact


class PostgresArtifactTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.blobs = self.root / "blobs/sha256"
        self.blobs.mkdir(parents=True)
        self.diff_id = "sha256:" + "c" * 64
        self.config = {
            "os": "linux", "architecture": "amd64",
            "config": {"User": "postgres", "Env": ["PG_VERSION=17.11"]},
            "rootfs": {"diff_ids": [self.diff_id]},
        }
        config = self.blob(json.dumps(self.config).encode())
        self.layer = self.blob(b"layer")
        manifest = self.blob(json.dumps({"config": config, "layers": [self.layer]}).encode())
        self.identity = {"manifest": manifest["digest"], "config": config["digest"]}
        (self.root / "oci-layout").write_text('{"imageLayoutVersion":"1.0.0"}', encoding="utf-8")
        (self.root / "index.json").write_text(json.dumps({"manifests": [manifest]}), encoding="utf-8")

    def blob(self, contents):
        digest = hashlib.sha256(contents).hexdigest()
        (self.blobs / digest).write_bytes(contents)
        return {"digest": f"sha256:{digest}", "size": len(contents)}

    def test_valid_layout_and_corrupted_layer(self):
        artifact.verify_layout(self.root, self.identity)
        (self.blobs / self.layer["digest"].split(":")[1]).write_bytes(b"other")
        with self.assertRaisesRegex(ValueError, "blob"):
            artifact.verify_layout(self.root, self.identity)

    def test_another_manifest_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "manifiesto"):
            artifact.verify_layout(self.root, {**self.identity, "manifest": "sha256:" + "0" * 64})

    def test_missing_layout_fails_before_build(self):
        (self.root / "index.json").unlink()
        with self.assertRaises((OSError, ValueError)):
            artifact.verify_layout(self.root, self.identity)

    def test_unavailable_registry_does_not_start_builder_or_use_fallback(self):
        docker_config = self.root / "docker-config"
        docker_config.mkdir()
        (docker_config / "config.json").write_text("{}", encoding="utf-8")
        output = self.root / "output"
        with (
            patch.dict(artifact.os.environ, {"DOCKER_CONFIG": str(docker_config)}),
            patch.object(artifact, "install_oras", return_value=Path("oras")),
            patch.object(artifact.subprocess, "run",
                         side_effect=subprocess.CalledProcessError(1, "oras cp")) as copy,
            patch.object(artifact, "build_archive") as build,
        ):
            with self.assertRaises(subprocess.CalledProcessError):
                artifact.build(output, None, False)
            build.assert_not_called()
            copy.assert_called_once()
            base = artifact.MANIFEST["base_oci"]
            self.assertIn(f"{base['repository']}@{base['manifest']}", copy.call_args.args[0])
        self.assertFalse(output.exists())

    def test_unexpected_archive_is_not_exported_or_loaded(self):
        def bad_build(scratch):
            (scratch / "candidate.oci.tar").write_bytes(b"unexpected content")

        output = self.root / "output"
        with (
            patch.object(artifact, "prepare_base"),
            patch.object(artifact, "build_archive", side_effect=bad_build),
            patch.object(artifact.subprocess, "check_output", return_value=(
                b'[["driver-type", "io.containerd.snapshotter.v1"]]'
            )),
            patch.object(artifact.subprocess, "run") as docker,
        ):
            with self.assertRaisesRegex(ValueError, "candidate.oci.tar"):
                artifact.build(output, None, True)
            docker.assert_not_called()
        self.assertFalse(output.exists())

    def test_altered_recipe_or_apk_is_rejected(self):
        recipe = self.root / "recipe"
        (recipe / "apks").mkdir(parents=True)
        for name in artifact.MANIFEST["packages"] | {"SHA256SUMS": None}:
            (recipe / "apks" / name).write_bytes((artifact.RECIPE / "apks" / name).read_bytes())
        dockerfile = recipe / "Dockerfile"
        dockerfile.write_bytes((artifact.RECIPE / "Dockerfile").read_bytes())
        with patch.object(artifact, "RECIPE", recipe):
            artifact.verify_recipe()
            apk = recipe / "apks/libxml2-2.13.9-r5.apk"
            contents = apk.read_bytes()
            apk.write_bytes(contents[:-1] + bytes([contents[-1] ^ 1]))
            with self.assertRaisesRegex(ValueError, "libxml2"):
                artifact.verify_recipe()
            apk.write_bytes(contents)
            dockerfile.write_bytes(dockerfile.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "Dockerfile"):
                artifact.verify_recipe()

    def test_trivy_report_requires_identity_and_complete_inventory(self):
        packages = [{"Name": name, "Version": version}
                    for name, version in artifact.MANIFEST["installed_packages"].items()]
        report = {
            "ArtifactType": "container_image",
            "Metadata": {"ImageID": self.identity["config"], "DiffIDs": [self.diff_id],
                         "OS": {"Family": "alpine", "Name": artifact.MANIFEST["alpine"]}},
            "Results": [{"Type": "alpine", "Class": "os-pkgs", "Packages": packages}],
        }
        artifact.verify_report(report, self.config, self.identity["config"])
        with self.assertRaisesRegex(ValueError, "identidad"):
            artifact.verify_report(report, self.config, "sha256:" + "d" * 64)
        packages.pop()
        with self.assertRaisesRegex(ValueError, "inventario"):
            artifact.verify_report(report, self.config, self.identity["config"])


@unittest.skipUnless(shutil.which("sh"), "requiere una shell POSIX")
class PostgresRecipeDateTests(unittest.TestCase):
    """El RUN real de la receta, con un `apk` simulado que crea cuentas como lo haría `adduser` en otro día.

    El 2026-12-28 UTC la CI de `main` obtuvo un manifiesto distinto del aprobado la víspera: busybox crea la cuenta
    `klogd` y `/etc/shadow` guardaba el día de la construcción. Dos construcciones del mismo día no lo detectan.
    """

    USERS = "root:*::0:::::\npostgres:!:20678:0:99999:7:::\n"

    def run_recipe(self, after):
        """Ejecuta el RUN suponiendo que `apk add` deja `after` en `/etc/shadow`."""
        dockerfile = (artifact.RECIPE / "Dockerfile").read_text(encoding="utf-8")
        (instruction,) = re.findall(r"^RUN ((?:.*\\\n)*.*)$", dockerfile, re.M)
        script = re.sub(r"^(?:--\S+ )+", "", instruction.replace("\\\n", ""))
        script = script.replace("/offline-apks", '"$APKS"').replace("/etc/shadow", '"$SHADOW"')
        fake_apk = 'apk() { [ "$1" = verify ] || printf %s "$AFTER" > "$SHADOW"; }; '
        with tempfile.TemporaryDirectory() as scratch:
            shadow = Path(scratch) / "shadow"
            shadow.write_bytes(self.USERS.encode())
            shadow.chmod(0o640)
            mode = shadow.stat().st_mode
            result = subprocess.run(["sh", "-c", fake_apk + script], capture_output=True, check=False,
                                    env={**os.environ, "AFTER": after, "SHADOW": shadow.as_posix(),
                                         "APKS": (artifact.RECIPE / "apks").as_posix()})
            self.assertEqual(shadow.stat().st_mode, mode)
            return result.returncode, shadow.read_bytes().decode()

    def test_the_build_day_does_not_reach_the_image(self):
        epoch_day = artifact.MANIFEST["source_date_epoch"] // 86400
        for build_day in (20814, 20815, 21915):
            with self.subTest(build_day=build_day):
                self.assertEqual(self.run_recipe(self.USERS + f"klogd:!:{build_day}:0:99999:7:::\n"),
                                 (0, self.USERS + f"klogd:!:{epoch_day}:0:99999:7:::\n"))

    def test_any_other_account_change_fails_the_build(self):
        klogd = "klogd:!:20815:0:99999:7:::\n"
        for name, after in {
            "sin klogd": self.USERS,
            "klogd con otro formato": self.USERS + klogd.replace("!", "*"),
            "klogd sin fecha": self.USERS + klogd.replace("20815", ""),
            "otra cuenta nueva con la fecha del día": self.USERS + klogd + klogd.replace("klogd", "otra"),
            "una cuenta existente con la fecha del día": self.USERS.replace("20678", "20815") + klogd,
        }.items():
            with self.subTest(name):
                self.assertNotEqual(self.run_recipe(after)[0], 0)
