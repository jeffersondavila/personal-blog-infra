"""Expediente de las fases con reglas propias: lo que bloquea antes de mirar el plan.

Los hallazgos conocidos que el propietario acepto tienen sus propias pruebas en
`test_excepcion.py`. Aqui el expediente esta limpio.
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

from scripts.lambda_gate import excepcion, gate, plan

INFRA = Path(__file__).resolve().parents[2]
FASES = ("actualizacion-lambda", "aviso-api", "api")
HERRAMIENTAS = {"terraform": "c" * 64, "provider": "d" * 64}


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
            "scripts/empaquetar_lambda.py": b"raise SystemExit(0)\n", "scripts/auditar_dependencias.py": b"",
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
        self.pip_audit()
        for nombre in gate.SCANS:
            self.escribir(f"trivy-{nombre}.json", informe())

    def escribir(self, nombre: str, documento: dict) -> None:
        (self.carpeta / nombre).write_text(json.dumps(documento), encoding="utf-8")

    def pip_audit(self, *hallazgos, version="13.0.0") -> None:
        self.escribir("pip-audit.json", {"dependencies": [
            {"name": "Pillow", "version": version, "vulns": list(hallazgos)}]})

    def ejecutar(self, *alcance: str):
        """Sella el indice y recorre `main`. Devuelve codigo, diagnostico y si llego a leer el plan.

        `alcance` es la fase, que revisa tambien el plan, o los argumentos exactos de otro modo.
        """
        archivos = {nombre: gate.sha(self.carpeta / nombre) for nombre in gate.PAQUETE}
        sujetos = {"zip": archivos[gate.ZIP], **HERRAMIENTAS}
        self.escribir("evidencias.json", {
            "schema": "personal-blog/lambda-gate-v1", "fuentes": gate.huellas_fuente(INFRA, self.backend),
            "archivos": archivos,
            "trivy": {k: {"subject_sha256": v, "db_next_update": self.vencimiento.isoformat()} for k, v in sujetos.items()},
        })
        if len(alcance) == 1 and not alcance[0].startswith("--"):
            alcance = ("--fase", alcance[0], "--revision", str(self.carpeta), "--sha256-revision", "e" * 64)
        argumentos = [
            "gate", str(self.carpeta), "--backend", str(self.backend),
            "--sha256-revisado", gate.sha(self.carpeta / "evidencias.json"), *alcance,
        ]
        salida, diagnostico = io.StringIO(), io.StringIO()
        with (
            patch("sys.argv", argumentos), patch.object(gate, "CA_SHA256", gate.sha(self.backend / gate.CA_RDS)),
            patch.object(gate, "verificar_herramientas", return_value=HERRAMIENTAS),
            patch.object(gate, "revisar_expediente") as revision,
            contextlib.redirect_stdout(salida), contextlib.redirect_stderr(diagnostico),
        ):
            codigo = gate.main()
        self.salida = salida.getvalue()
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

    def test_una_base_de_trivy_vencida_bloquea(self):
        self.expediente.vencimiento = datetime.now(timezone.utc) - timedelta(minutes=1)
        self.comprobar_bloqueo("TRIVY_DB_VENCIDA")

    def test_un_informe_de_pip_audit_incompleto_o_mal_formado_bloquea(self):
        self.expediente.pip_audit(version="13.0.1")
        self.comprobar_bloqueo("PIP_AUDIT_INCOMPLETO_O_CON_HALLAZGOS")
        # `vulns` vacio pero que no es una lista: no demuestra que se haya auditado.
        self.expediente.escribir("pip-audit.json", {"dependencies": [{"name": "Pillow", "version": "13.0.0", "vulns": {}}]})
        self.comprobar_bloqueo("PIP_AUDIT_INCOMPLETO_O_CON_HALLAZGOS")

    def test_las_huellas_incluyen_el_control_s09_del_backend(self):
        fuentes = gate.huellas_fuente(INFRA, self.expediente.backend)["backend"]
        self.assertIn("scripts/auditar_dependencias.py", fuentes)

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

    def revisar(self, fase: str, declarada: str, nombres: set[str], *, anterior="b" * 64, con_excepcion=False) -> None:
        with tempfile.TemporaryDirectory() as directorio:
            carpeta = Path(directorio)
            for nombre in nombres:
                (carpeta / nombre).write_text(json.dumps({"zip_anterior_sha256": anterior}), encoding="utf-8")
            indice = carpeta / "revision.json"
            indice.write_text(json.dumps({"fase": declarada, "zip_sha256": "a" * 64, "archivos": {
                nombre: gate.sha(carpeta / nombre) for nombre in nombres}}), encoding="utf-8")
            with patch.object(gate.herramientas, "plataforma_actual", return_value="ninguna"):
                gate.revisar_expediente(INFRA, carpeta, carpeta, gate.sha(indice), {"zip": "a" * 64}, fase,
                                        con_excepcion=con_excepcion)

    def test_la_fase_api_exige_ademas_el_estado_de_la_aplicacion(self):
        completo = self.BASE | {"aplicacion.tfstate"}
        for fase, nombres in (("api", completo), ("aviso-api", self.BASE), ("actualizacion-lambda", self.BASE)):
            with self.subTest(fase=fase, inventario="exacto"):
                # Pasa el inventario y se detiene en la plataforma, que aqui es ficticia.
                with self.assertRaisesRegex(plan.GateError, "REVISION_REQUIERE_LINUX_AMD64"):
                    self.revisar(fase, fase, nombres)
        for fase, nombres in (("api", self.BASE), ("aviso-api", completo), ("actualizacion-lambda", completo), ("aplicacion", completo)):
            with self.subTest(fase=fase, inventario="ajeno"):
                with self.assertRaisesRegex(plan.GateError, "REVISION_INVENTARIO"):
                    self.revisar(fase, fase, nombres)

    def test_la_excepcion_vale_para_una_sola_actualizacion_de_la_lambda(self):
        """La de Task/034 sustituye el ZIP de Task/033. Con otro ZIP desplegado, ya se uso."""
        def revisar(anterior, con_excepcion):
            self.revisar("actualizacion-lambda", "actualizacion-lambda", self.BASE, anterior=anterior, con_excepcion=con_excepcion)

        for anterior, con_excepcion in ((excepcion.ZIP_DE_TASK033, True), ("b" * 64, False)):
            with self.assertRaisesRegex(plan.GateError, "REVISION_REQUIERE_LINUX_AMD64"):
                revisar(anterior, con_excepcion)
        with self.assertRaisesRegex(plan.GateError, "EXCEPCION_YA_USADA"):
            revisar("b" * 64, True)

    def test_un_expediente_de_otra_fase_no_sirve(self):
        for fase, declarada in (("api", "aviso-api"), ("aviso-api", "api"), ("actualizacion-lambda", "aplicacion"), ("otra", "otra")):
            with self.subTest(fase=fase, declarada=declarada):
                nombres = self.BASE | ({"aplicacion.tfstate"} if fase == "api" else set())
                with self.assertRaisesRegex(plan.GateError, "REVISION_INVENTARIO"):
                    self.revisar(fase, declarada, nombres)
