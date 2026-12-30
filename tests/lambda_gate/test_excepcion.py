"""Excepcion del propietario para los dos cambios de Task/034: que pasa y que sigue bloqueando.

Los informes llevan los hallazgos reales de Terraform, del provider y de Pillow, que ya no se admite. El reloj se
fija aqui para que el resultado no dependa del dia en que se ejecuten las pruebas.
"""

import copy
from datetime import date
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.lambda_gate import excepcion, gate
from scripts.security import vulnerability_gate as s09
from tests.lambda_gate.test_expediente import INFRA, Expediente, informe

HOY = date(2026, 12, 30)
FASES = ("actualizacion-lambda", "aviso-api")
OTRAS_FASES = ("aplicacion", "red", "reparacion-iam", "api")
PILLOW = {"id": "CVE-2026-137940", "fix_versions": [], "aliases": ["GHSA-rr9w-vmjp-9cg9"], "description": ""}
BASELINE = json.loads((INFRA / "security/vulnerability-baseline.json").read_text(encoding="utf-8"))
CLAVES = {"terraform": "terraform", "provider": "provider-aws"}
PIP, TRIVY = "PIP_AUDIT_INCOMPLETO_O_CON_HALLAZGOS", "TRIVY_ACCIONABLES"


def entrada(baseline, artefacto):
    return next(e for e in baseline["images"] if e["key"] == CLAVES[artefacto])


CONOCIDOS = {nombre: copy.deepcopy(entrada(BASELINE, nombre)["accepted_findings"]) for nombre in CLAVES}


class ExcepcionDeTask034(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.expediente = Expediente(Path(temporal.name))
        self.hoy, self.baseline = HOY, copy.deepcopy(BASELINE)
        for sustituto in (
            patch.object(s09, "_hoy", side_effect=lambda: self.hoy),
            patch.object(excepcion, "_baseline", side_effect=lambda infra: self.baseline),
            # Las huellas de Terraform no intervienen: con un solo root, cada caso tarda la mitad.
            patch.multiple(gate, ROOTS=("terraform-api",), MODULOS=()),
        ):
            sustituto.start()
            self.addCleanup(sustituto.stop)

    def informes(self, *artefactos):
        """Hallazgos conocidos en esos artefactos y ninguno en los demas."""
        self.expediente.pip_audit()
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
        self.informes(*CLAVES)
        self.pasa()
        lineas = [linea for linea in self.expediente.salida.splitlines() if linea.startswith("ACEPTADO TEMPORALMENTE, NO CORREGIDO")]
        self.assertEqual(len(lineas), 12)
        self.assertEqual(sum("2027-01-31" in linea for linea in lineas), 12)

    def test_antes_del_plan_solo_vale_si_se_nombra_la_fase(self):
        self.informes(*CLAVES)
        for fase in FASES:
            with self.subTest(fase=fase):
                self.assertEqual(self.expediente.ejecutar("--preplan", "--fase", fase), (0, "", False))
        codigo, diagnostico, _ = self.expediente.ejecutar("--preplan")
        self.assertEqual((codigo, f"({TRIVY})" in diagnostico), (1, True))

    def test_el_ultimo_dia_aun_vale(self):
        self.hoy = date(2027, 1, 31)
        self.informes(*CLAVES)
        self.pasa()

    # Lo que sigue bloqueando

    def test_las_demas_fases_no_tienen_excepcion(self):
        for artefacto in CLAVES:
            with self.subTest(artefacto=artefacto):
                self.informes(artefacto)
                self.bloquea(TRIVY, OTRAS_FASES)
        self.assertEqual({*OTRAS_FASES, *FASES}, gate.ROOT_DE_FASE.keys())

    def test_un_hallazgo_nuevo_bloquea(self):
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

    def test_pillow_ya_no_se_admite_en_ninguna_fase(self):
        """Task/034 espera a la version corregida: ni el hallazgo que S-09 acepta ni ningun otro."""
        for hallazgo in (PILLOW, {**PILLOW, "fix_versions": ["13.1.0"]}, {**PILLOW, "id": "CVE-2026-999999"}):
            with self.subTest(hallazgo=hallazgo["id"], correccion=hallazgo["fix_versions"]):
                self.informes()
                self.expediente.pip_audit(hallazgo)
                self.bloquea(PIP, (*FASES, *OTRAS_FASES))

    def test_cada_hallazgo_vale_solo_en_su_artefacto(self):
        for origen, destino in (("terraform", "provider"), ("provider", "terraform"), ("terraform", "zip"), ("provider", "zip")):
            with self.subTest(origen=origen, destino=destino):
                self.escaneo(destino, CONOCIDOS[origen])
                self.bloquea(TRIVY)

    def test_vencida_bloquea_aunque_s09_se_haya_ampliado(self):
        for artefacto in CLAVES:
            for hallazgo in entrada(self.baseline, artefacto)["accepted_findings"]:
                hallazgo["expires_after"] = "2027-12-31"
        for artefacto, dia in (("terraform", date(2027, 2, 1)), ("provider", date(2027, 2, 1))):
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

    # La lista

    def test_la_lista_es_exactamente_la_que_acepta_s09(self):
        for artefacto in CLAVES:
            with self.subTest(artefacto=artefacto):
                aprobada, vigente = excepcion.EXCEPCIONES[artefacto], entrada(BASELINE, artefacto)
                self.assertEqual(aprobada.hallazgos, {s09.identidad(h) for h in vigente["accepted_findings"]})
                self.assertEqual(aprobada.sha256, vigente["expected_sha256"])
                self.assertEqual({aprobada.vence.isoformat()}, {h["expires_after"] for h in vigente["accepted_findings"]})
        self.assertEqual({nombre: len(una.hallazgos) for nombre, una in excepcion.EXCEPCIONES.items()},
                         {"terraform": 6, "provider": 6})


if __name__ == "__main__":
    unittest.main()
