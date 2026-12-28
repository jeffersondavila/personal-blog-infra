"""Floci 2.3.0: H-025-6 sigue cerrada por remediacion y solo hay seis aceptaciones, temporales, de glibc."""

import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
DIGEST = "sha256:e0b292df4dc9559b7b1bf4f51bdda4bb8e269276236438cd03cae661260ea8a9"


class FlociAddendumTests(unittest.TestCase):
    def setUp(self):
        baseline = json.loads((ROOT / "security/vulnerability-baseline.json").read_text(encoding="utf-8"))
        self.floci = next(e for e in baseline["images"] if e["key"] == "floci")

    def test_solo_acepta_las_seis_identidades_temporales_de_glibc(self):
        """2026-12-27. Sus fechas y su lista exacta estan en RealBaselineTemporaryAcceptanceTests."""
        aceptadas = self.floci["accepted_findings"]
        self.assertEqual([item for item in aceptadas if item.get("temporary") is not True], [])
        self.assertEqual({(item["id"], item["package"]) for item in aceptadas}, {
            (cve, paquete) for cve in ("CVE-2026-136270", "CVE-2026-146838")
            for paquete in ("glibc", "glibc-common", "glibc-minimal-langpack")
        })
        self.assertEqual(len(aceptadas), 6)

    def test_baseline_compose_y_ci_apuntan_al_mismo_release(self):
        self.assertEqual(self.floci["reference"], "floci/floci:2.3.0@" + DIGEST)
        self.assertEqual(self.floci["expected_digest"], DIGEST)
        env = (ROOT / "laboratorio/.env.laboratorio.example").read_text(encoding="utf-8")
        self.assertIn("LAB_EMULADOR_DIGEST=" + DIGEST + "\n", env)
        compose = (ROOT / "laboratorio/docker-compose.laboratorio.yml").read_text(encoding="utf-8")
        self.assertIn("image: floci/floci@${LAB_EMULADOR_DIGEST", compose)
        self.assertIn("platform: linux/amd64", compose)
        workflow = (ROOT / ".github/workflows/ci-infra.yml").read_text(encoding="utf-8")
        self.assertIn('floci="floci/floci:2.3.0@$(grep', workflow)


if __name__ == "__main__":
    unittest.main()
