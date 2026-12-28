"""Expediente de las fases de Task/033: lo que bloquea antes de mirar el plan.

El gate no conoce las aceptaciones de S-09. Un hallazgo aceptado alli para
recuperar CI sigue impidiendo aqui cualquier despliegue.
"""

import contextlib
from datetime import datetime, timedelta, timezone
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from scripts.lambda_gate import gate, plan
from scripts.security import vulnerability_gate as s09

INFRA = Path(__file__).resolve().parents[2]
FASES = ("actualizacion-lambda", "api")
HERRAMIENTAS = {"terraform": "c" * 64, "provider": "d" * 64}
#: Copia de una aceptacion temporal del 2026-12-27. Se fija aqui para que la
#: prueba conserve su sentido cuando las aceptaciones se retiren del baseline.
HALLAZGO = {
    "scope": "terraform", "id": "CVE-2026-97044", "package": "golang.org/x/net", "package_path": "",
    "installed_version": "v0.62.0", "severity": "HIGH", "fixed_version": "0.64.0",
}


def informe(hallazgos=()):
    """Informe de Trivy con esos hallazgos. Sin ninguno, sigue inventariando un binario."""
    return {"SchemaVersion": 2, "Results": [{"Target": "sintetico", "Class": "lang-pkgs", "Type": "gobinary"}, *(
        {"Target": h["scope"], "Class": "lang-pkgs", "Type": "gobinary", "Vulnerabilities": [{
            "VulnerabilityID": h["id"], "PkgName": h["package"], "PkgPath": h["package_path"],
            "InstalledVersion": h["installed_version"], "Severity": h["severity"], "FixedVersion": h["fixed_version"],
        }]} for h in hallazgos
    )]}


class Expediente:
    """Evidencias completas y limpias, en miniatura. Cada prueba introduce un solo defecto."""

    def __init__(self, raiz: Path):
        self.backend, self.carpeta = raiz / "backend", raiz / "evidencias"
        self.vencimiento = datetime.now(timezone.utc) + timedelta(hours=6)
        for nombre, contenido in {
            "app/__init__.py": b"", gate.CA_RDS: b"autoridad sintetica\n", "pyproject.toml": b"",
            "requirements.lock": b"pillow==13.0.0\n", "requirements-dev.lock": b"",
            "scripts/empaquetar_lambda.py": b"raise SystemExit(0)\n",
        }.items():
            ruta = self.backend / nombre
            ruta.parent.mkdir(parents=True, exist_ok=True)
            ruta.write_bytes(contenido)
        self.carpeta.mkdir()
        empaquetados = ["app/__init__.py", gate.CA_RDS]
        with ZipFile(self.carpeta / gate.ZIP, "w") as paquete:
            for nombre in empaquetados:
                paquete.write(self.backend / nombre, nombre)
        shutil.copyfile(self.carpeta / gate.ZIP, self.carpeta / "reproducido.zip")
        for nombre in (gate.ZIP + ".sha256", gate.TF_ZIP, gate.AWS_ZIP):
            (self.carpeta / nombre).write_text("sintetico\n", encoding="utf-8")
        self.escribir("manifiesto.json", {
            "sha256": gate.sha(self.carpeta / gate.ZIP), "distribuciones": {"pillow": "13.0.0"},
            "lock": {"sha256": gate.sha(self.backend / "requirements.lock")},
            "archivos": [{"ruta": n, "sha256": gate.sha(self.backend / n), "bytes": (self.backend / n).stat().st_size}
                         for n in empaquetados],
        })
        self.escribir("pip-audit.json", {"dependencies": [{"name": "Pillow", "version": "13.0.0", "vulns": []}]})
        for nombre in gate.SCANS:
            self.escribir(f"trivy-{nombre}.json", informe())

    def escribir(self, nombre: str, documento: dict) -> None:
        (self.carpeta / nombre).write_text(json.dumps(documento), encoding="utf-8")

    def ejecutar(self, fase: str):
        """Sella el indice y recorre `main`. Devuelve codigo, diagnostico y si llego a leer el plan."""
        archivos = {nombre: gate.sha(self.carpeta / nombre) for nombre in gate.PAQUETE}
        sujetos = {"zip": archivos[gate.ZIP], **HERRAMIENTAS}
        self.escribir("evidencias.json", {
            "schema": "personal-blog/lambda-gate-v1", "fuentes": gate.huellas_fuente(INFRA, self.backend),
            "archivos": archivos,
            "trivy": {k: {"subject_sha256": v, "db_next_update": self.vencimiento.isoformat()} for k, v in sujetos.items()},
        })
        argumentos = [
            "gate", str(self.carpeta), "--backend", str(self.backend), "--fase", fase,
            "--sha256-revisado", gate.sha(self.carpeta / "evidencias.json"),
            "--revision", str(self.carpeta), "--sha256-revision", "e" * 64,
        ]
        diagnostico = io.StringIO()
        with (
            patch("sys.argv", argumentos), patch.object(gate, "CA_SHA256", gate.sha(self.backend / gate.CA_RDS)),
            patch.object(gate, "verificar_herramientas", return_value=HERRAMIENTAS),
            patch.object(gate, "revisar_expediente") as revision,
            contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(diagnostico),
        ):
            codigo = gate.main()
        return codigo, diagnostico.getvalue(), revision.called


class RequisitosComunes(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.raiz = Path(temporal.name)
        self.expediente = Expediente(self.raiz)

    def comprobar_bloqueo(self, codigo_esperado: str) -> None:
        for fase in FASES:
            with self.subTest(fase=fase):
                codigo, diagnostico, leyo_el_plan = self.expediente.ejecutar(fase)
                self.assertEqual(codigo, 1)
                self.assertIn(f"({codigo_esperado})", diagnostico)
                self.assertFalse(leyo_el_plan)

    def test_un_expediente_limpio_llega_a_la_revision_del_plan(self):
        for fase in FASES:
            with self.subTest(fase=fase):
                self.assertEqual(self.expediente.ejecutar(fase), (0, "", True))

    def test_un_hallazgo_aceptado_en_s09_sigue_bloqueando(self):
        baseline = json.loads((INFRA / "security/vulnerability-baseline.json").read_text(encoding="utf-8"))
        for clave, escaneo in (("terraform", "terraform"), ("provider-aws", "provider")):
            entrada = next(e for e in baseline["images"] if e["key"] == clave)
            for aceptados in ([HALLAZGO], entrada["accepted_findings"] or [HALLAZGO]):
                with self.subTest(artefacto=clave, hallazgos=len(aceptados)):
                    # Control: S-09 acepta exactamente este mismo informe.
                    informes = self.raiz / "s09"
                    informes.mkdir(exist_ok=True)
                    (informes / f"{clave}.json").write_text(json.dumps(informe(aceptados)), encoding="utf-8")
                    with contextlib.redirect_stdout(io.StringIO()):
                        evaluado = s09.evaluar_imagen({**entrada, "accepted_findings": aceptados}, informes)
                    self.assertEqual(evaluado, (False, len(aceptados)))
                    self.expediente.escribir(f"trivy-{escaneo}.json", informe(aceptados))
                    self.comprobar_bloqueo("TRIVY_ACCIONABLES")
            self.expediente.escribir(f"trivy-{escaneo}.json", informe())

    def test_el_hallazgo_de_pillow_aceptado_en_backend_sigue_bloqueando(self):
        self.expediente.escribir("pip-audit.json", {"dependencies": [{
            "name": "Pillow", "version": "13.0.0", "vulns": [{"id": "CVE-2026-137940", "fix_versions": ["13.1.0"]}],
        }]})
        self.comprobar_bloqueo("PIP_AUDIT_INCOMPLETO_O_CON_HALLAZGOS")

    def test_una_base_de_trivy_vencida_bloquea(self):
        self.expediente.vencimiento = datetime.now(timezone.utc) - timedelta(minutes=1)
        self.comprobar_bloqueo("TRIVY_DB_VENCIDA")

    def test_las_huellas_incluyen_el_root_y_el_modulo_de_la_api(self):
        fuentes = gate.huellas_fuente(INFRA, self.expediente.backend)["infra"]
        self.assertLessEqual({
            "terraform-api/main.tf", "terraform-api/variables.tf", "terraform-api/providers.tf",
            "terraform-api/versions.tf", "terraform-api/.terraform.lock.hcl", "terraform/modulos/api_http/main.tf",
        }, fuentes.keys())

    def test_los_tres_roots_fijan_la_misma_version_y_el_mismo_lock(self):
        gate.verificar_roots(INFRA)
        for root in ("terraform", "terraform-datos", "terraform-api"):
            for archivo, viejo, nuevo in (
                ("versions.tf", f'"= {gate.TF}"', '"= 1.0.0"'), ("versions.tf", f'"= {gate.AWS}"', '"= 6.0.0"'),
                (".terraform.lock.hcl", f'"{gate.AWS}"', '"6.0.0"'),
            ):
                with self.subTest(root=root, archivo=archivo, valor=nuevo):
                    copia = self.raiz / "infra"
                    for nombre in ("terraform", "terraform-datos", "terraform-api"):
                        (copia / nombre).mkdir(parents=True, exist_ok=True)
                        for fuente in ("versions.tf", ".terraform.lock.hcl"):
                            shutil.copyfile(INFRA / nombre / fuente, copia / nombre / fuente)
                    ruta = copia / root / archivo
                    texto = ruta.read_text(encoding="utf-8")
                    self.assertIn(viejo, texto)
                    ruta.write_text(texto.replace(viejo, nuevo), encoding="utf-8")
                    with self.assertRaises((plan.GateError, gate.herramientas.ErrorDeHerramienta)):
                        gate.verificar_roots(copia)


class InventarioDeCadaFase(unittest.TestCase):
    BASE = {"plan.tfplan", "estado.tfstate", "contrato.json"}

    def revisar(self, fase: str, declarada: str, nombres: set[str]) -> None:
        with tempfile.TemporaryDirectory() as directorio:
            carpeta = Path(directorio)
            for nombre in nombres:
                (carpeta / nombre).write_text("{}", encoding="utf-8")
            indice = carpeta / "revision.json"
            indice.write_text(json.dumps({"fase": declarada, "zip_sha256": "a" * 64, "archivos": {
                nombre: gate.sha(carpeta / nombre) for nombre in nombres}}), encoding="utf-8")
            with patch.object(gate.herramientas, "plataforma_actual", return_value="ninguna"):
                gate.revisar_expediente(INFRA, carpeta, carpeta, gate.sha(indice), {"zip": "a" * 64}, fase)

    def test_la_fase_api_exige_ademas_el_estado_de_la_aplicacion(self):
        completo = self.BASE | {"aplicacion.tfstate"}
        for fase, nombres in (("api", completo), ("actualizacion-lambda", self.BASE)):
            with self.subTest(fase=fase, inventario="exacto"):
                # Pasa el inventario y se detiene en la plataforma, que aqui es ficticia.
                with self.assertRaisesRegex(plan.GateError, "REVISION_REQUIERE_LINUX_AMD64"):
                    self.revisar(fase, fase, nombres)
        for fase, nombres in (("api", self.BASE), ("actualizacion-lambda", completo), ("aplicacion", completo)):
            with self.subTest(fase=fase, inventario="ajeno"):
                with self.assertRaisesRegex(plan.GateError, "REVISION_INVENTARIO"):
                    self.revisar(fase, fase, nombres)

    def test_un_expediente_de_otra_fase_no_sirve(self):
        for fase, declarada in (("api", "actualizacion-lambda"), ("actualizacion-lambda", "aplicacion"), ("otra", "otra")):
            with self.subTest(fase=fase, declarada=declarada):
                nombres = self.BASE | ({"aplicacion.tfstate"} if fase == "api" else set())
                with self.assertRaisesRegex(plan.GateError, "REVISION_INVENTARIO"):
                    self.revisar(fase, declarada, nombres)
