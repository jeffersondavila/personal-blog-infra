"""Excepcion del propietario para desplegar Task/033: que pasa y que sigue bloqueando.

Los informes llevan los hallazgos reales de Pillow, de Terraform y del provider. El reloj se
fija aqui para que el resultado no dependa del dia en que se ejecuten las pruebas.
"""

import copy
from dataclasses import replace
from datetime import date
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.lambda_gate import excepcion, gate
from scripts.security import vulnerability_gate as s09
from tests.lambda_gate.test_expediente import FASES, INFRA, Expediente, informe

HOY = date(2026, 12, 30)
OTRAS_FASES = ("aplicacion", "red", "reparacion-iam")
PILLOW = {"id": "CVE-2026-137940", "fix_versions": [], "aliases": ["GHSA-rr9w-vmjp-9cg9"], "description": ""}
BASELINE = json.loads((INFRA / "security/vulnerability-baseline.json").read_text(encoding="utf-8"))
CLAVES = {"terraform": "terraform", "provider": "provider-aws"}
TODOS = ("lock", "terraform", "provider")
PIP, TRIVY = "PIP_AUDIT_INCOMPLETO_O_CON_HALLAZGOS", "TRIVY_ACCIONABLES"


def entrada(baseline, artefacto):
    return next(e for e in baseline["images"] if e["key"] == CLAVES[artefacto])


LOCK = excepcion.EXCEPCIONES["lock"]
CONOCIDOS = {nombre: copy.deepcopy(entrada(BASELINE, nombre)["accepted_findings"]) for nombre in CLAVES}


class ExcepcionDeTask033(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.expediente = Expediente(Path(temporal.name))
        self.hoy, self.baseline = HOY, copy.deepcopy(BASELINE)
        lock = replace(LOCK, sha256=gate.sha(self.expediente.backend / "requirements.lock"))
        for sustituto in (
            patch.object(s09, "_hoy", side_effect=lambda: self.hoy),
            patch.object(excepcion, "_baseline", side_effect=lambda infra: self.baseline),
            # El lock sintetico ocupa el lugar del real. Lo demas de la lista es lo aprobado.
            patch.dict(excepcion.EXCEPCIONES, lock=lock),
            # Las huellas de Terraform no intervienen: con un solo root, cada caso tarda la mitad.
            patch.multiple(gate, ROOTS=("terraform-api",), MODULOS=()),
        ):
            sustituto.start()
            self.addCleanup(sustituto.stop)

    def informes(self, *artefactos):
        """Hallazgos conocidos en esos artefactos y ninguno en los demas."""
        self.expediente.pip_audit(*([PILLOW] if "lock" in artefactos else []))
        for nombre in CLAVES:
            self.expediente.escribir(f"trivy-{nombre}.json", informe(CONOCIDOS[nombre] if nombre in artefactos else ()))
        self.expediente.escribir("trivy-zip.json", informe())

    def escaneo(self, artefacto, hallazgos):
        self.informes()
        self.expediente.escribir(f"trivy-{artefacto}.json", informe(hallazgos))

    def pasa(self):
        for fase in FASES:
            with self.subTest(fase=fase):
                self.assertEqual(self.expediente.ejecutar(fase), (0, "", True))

    def bloquea(self, codigo_esperado, fases=FASES):
        for fase in fases:
            with self.subTest(fase=fase):
                codigo, diagnostico, leyo_el_plan = self.expediente.ejecutar(fase)
                self.assertEqual(codigo, 1)
                self.assertIn(f"({codigo_esperado})", diagnostico)
                self.assertFalse(leyo_el_plan)

    # Lo que pasa

    def test_los_hallazgos_exactos_pasan_en_las_dos_fases_y_se_imprimen(self):
        self.informes(*TODOS)
        self.pasa()
        lineas = [linea for linea in self.expediente.salida.splitlines() if linea.startswith("ACEPTADO TEMPORALMENTE, NO CORREGIDO")]
        self.assertEqual(len(lineas), 13)
        self.assertEqual(sum("CVE-2026-137940" in linea and "2027-01-09" in linea for linea in lineas), 1)
        self.assertEqual(sum("2027-01-31" in linea for linea in lineas), 12)

    def test_antes_del_plan_solo_vale_si_se_nombra_la_fase(self):
        self.informes(*TODOS)
        for fase in FASES:
            with self.subTest(fase=fase):
                self.assertEqual(self.expediente.ejecutar("--preplan", "--fase", fase), (0, "", False))
        codigo, diagnostico, _ = self.expediente.ejecutar("--preplan")
        self.assertEqual((codigo, f"({PIP})" in diagnostico), (1, True))

    def test_el_ultimo_dia_aun_vale(self):
        for artefactos, dia in ((TODOS, date(2027, 1, 9)), (tuple(CLAVES), date(2027, 1, 31))):
            with self.subTest(dia=dia):
                self.hoy = dia
                self.informes(*artefactos)
                self.pasa()

    def test_el_cve_de_pillow_vale_aunque_el_aviso_cambie_de_identificador(self):
        self.informes("lock")
        self.expediente.pip_audit({**PILLOW, "id": "PYSEC-2026-1", "aliases": ["GHSA-rr9w-vmjp-9cg9", "CVE-2026-137940"]})
        self.pasa()

    # Lo que sigue bloqueando

    def test_las_demas_fases_no_tienen_excepcion(self):
        for artefacto, codigo in (("lock", PIP), ("terraform", TRIVY), ("provider", TRIVY)):
            with self.subTest(artefacto=artefacto):
                self.informes(artefacto)
                self.bloquea(codigo, OTRAS_FASES)
        self.assertEqual({*OTRAS_FASES, *FASES}, gate.ROOT_DE_FASE.keys())

    def test_un_hallazgo_nuevo_bloquea(self):
        self.expediente.pip_audit(PILLOW, {**PILLOW, "id": "CVE-2026-999999"})
        self.bloquea(PIP)
        for artefacto, conocidos in CONOCIDOS.items():
            with self.subTest(artefacto=artefacto):
                self.escaneo(artefacto, [*conocidos, {**conocidos[0], "id": "CVE-2026-999999"}])
                self.bloquea(TRIVY)

    def test_un_hallazgo_distinto_en_un_solo_campo_bloquea(self):
        cambios = {
            "id": "CVE-2026-999999", "package": "otro", "severity": "CRITICAL", "installed_version": "v0.0.1",
            "fixed_version": "9.9.9", "scope": "otro-binario", "package_path": "otra/ruta",
        }
        for artefacto, conocidos in CONOCIDOS.items():
            for campo, valor in cambios.items():
                with self.subTest(artefacto=artefacto, campo=campo):
                    self.escaneo(artefacto, [{**conocidos[0], campo: valor}, *conocidos[1:]])
                    self.bloquea(TRIVY)

    def test_otro_hallazgo_de_dependencias_bloquea(self):
        otro_cve = {**PILLOW, "id": "CVE-2026-999999"}
        dos_cve = {**PILLOW, "aliases": ["CVE-2026-999999"]}
        ya_corregido = {**PILLOW, "fix_versions": ["13.1.0"]}
        casos = {
            "otro CVE": ("pillow", "13.0.0", otro_cve), "dos CVE": ("pillow", "13.0.0", dos_cve),
            "con correccion": ("pillow", "13.0.0", ya_corregido),
            "otra version": ("pillow", "12.9.0", PILLOW), "otro paquete": ("otro", "13.0.0", PILLOW),
        }
        manifiesto = json.loads((self.expediente.carpeta / "manifiesto.json").read_text(encoding="utf-8"))
        for caso, (nombre, version, hallazgo) in casos.items():
            with self.subTest(caso=caso):
                self.expediente.escribir("manifiesto.json", {**manifiesto, "distribuciones": {nombre: version}})
                self.expediente.escribir("pip-audit.json", {"dependencies": [
                    {"name": nombre, "version": version, "vulns": [hallazgo]}]})
                self.bloquea(PIP)

    def test_cada_hallazgo_vale_solo_en_su_artefacto(self):
        for origen, destino in (("terraform", "provider"), ("provider", "terraform"), ("terraform", "zip"), ("provider", "zip")):
            with self.subTest(origen=origen, destino=destino):
                self.escaneo(destino, CONOCIDOS[origen])
                self.bloquea(TRIVY)

    def test_vencida_bloquea_aunque_s09_se_haya_ampliado(self):
        for artefacto in CLAVES:
            for hallazgo in entrada(self.baseline, artefacto)["accepted_findings"]:
                hallazgo["expires_after"] = "2027-12-31"
        for artefacto, dia in (("lock", date(2027, 1, 10)), ("terraform", date(2027, 2, 1)), ("provider", date(2027, 2, 1))):
            with self.subTest(artefacto=artefacto):
                self.hoy = dia
                self.informes(artefacto)
                self.bloquea("EXCEPCION_VENCIDA")

    def test_sin_la_aceptacion_vigente_de_s09_bloquea(self):
        def retirar(e): e["accepted_findings"].pop()
        def vaciar(e): e["accepted_findings"].clear()
        def vencer(e): e["accepted_findings"][0]["expires_after"] = e["accepted_findings"][0]["review_on"] = "2026-12-29"
        def sin_fecha(e): del e["accepted_findings"][0]["expires_after"]
        def otro_artefacto(e): e["expected_sha256"] = "f" * 64
        def quitar(e): e["key"] = "retirada"

        for artefacto in CLAVES:
            self.informes(artefacto)
            for cambio in (retirar, vaciar, vencer, sin_fecha, otro_artefacto, quitar):
                with self.subTest(artefacto=artefacto, cambio=cambio.__name__):
                    self.baseline = copy.deepcopy(BASELINE)
                    cambio(entrada(self.baseline, artefacto))
                    self.bloquea("EXCEPCION_SIN_S09")

    def test_si_el_control_s09_del_backend_la_rechaza_bloquea(self):
        self.informes("lock")
        self.pasa()
        (self.expediente.backend / "scripts/auditar_dependencias.py").write_bytes(b"raise SystemExit(1)\n")
        self.bloquea("EXCEPCION_SIN_S09")

    def test_ampliar_s09_no_amplia_la_excepcion(self):
        for artefacto, conocidos in CONOCIDOS.items():
            with self.subTest(artefacto=artefacto):
                nuevo = {**conocidos[0], "id": "CVE-2026-999999"}
                self.baseline = copy.deepcopy(BASELINE)
                entrada(self.baseline, artefacto)["accepted_findings"].append(nuevo)
                self.escaneo(artefacto, [*conocidos, nuevo])
                self.bloquea(TRIVY)

    def test_otro_artefacto_bloquea_aunque_s09_lo_acepte(self):
        pines = {"terraform": gate.herramientas.CHECKSUMS_DE_TERRAFORM, "provider": gate.herramientas.CHECKSUMS_DEL_PROVIDER}
        for artefacto, pin in pines.items():
            with self.subTest(artefacto=artefacto), patch.dict(pin, {gate.PLATAFORMA: "f" * 64}):
                self.baseline = copy.deepcopy(BASELINE)
                entrada(self.baseline, artefacto)["expected_sha256"] = "f" * 64
                self.informes(artefacto)
                self.bloquea("EXCEPCION_OTRO_ARTEFACTO")
        self.informes("lock")
        lock = self.expediente.backend / "requirements.lock"
        lock.write_bytes(lock.read_bytes() + b"otra==1.0\n")
        manifiesto = json.loads((self.expediente.carpeta / "manifiesto.json").read_text(encoding="utf-8"))
        self.expediente.escribir("manifiesto.json", {**manifiesto, "lock": {"sha256": gate.sha(lock)}})
        self.bloquea("EXCEPCION_OTRO_ARTEFACTO")

    # La lista

    def test_la_lista_es_exactamente_la_que_acepta_s09(self):
        for artefacto in CLAVES:
            with self.subTest(artefacto=artefacto):
                aprobada, vigente = excepcion.EXCEPCIONES[artefacto], entrada(BASELINE, artefacto)
                self.assertEqual(aprobada.hallazgos, {s09.identidad(h) for h in vigente["accepted_findings"]})
                self.assertEqual(aprobada.sha256, vigente["expected_sha256"])
                self.assertEqual({aprobada.vence.isoformat()}, {h["expires_after"] for h in vigente["accepted_findings"]})
        self.assertEqual({nombre: len(una.hallazgos) for nombre, una in excepcion.EXCEPCIONES.items()},
                         {"lock": 1, "terraform": 6, "provider": 6})

    def test_la_parte_de_pillow_es_la_aprobada(self):
        # El backend es otro repositorio: aqui se fija el valor y el gate lo contrasta con su control S-09.
        self.assertEqual(LOCK, excepcion.Excepcion(
            clave_s09="requirements.lock", sha256="0ade5176f705c424633c514cc868cd383fef18e8f260fce1b18ac8a32b6d78f3",
            vence=date(2027, 1, 9), hallazgos=frozenset({("CVE-2026-137940", "pillow", "13.0.0", "")}),
        ))


if __name__ == "__main__":
    unittest.main()
