"""Comando local que consulta si ya salieron versiones corregidas. Sin red: las respuestas son simuladas."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import unittest
from urllib.parse import urlsplit

RAIZ = Path(__file__).resolve().parents[2]
_ESPECIFICACION = importlib.util.spec_from_file_location(
    "versiones_corregidas", RAIZ / "scripts/security/versiones_corregidas.py")
comando = importlib.util.module_from_spec(_ESPECIFICACION)
_ESPECIFICACION.loader.exec_module(comando)

GO = "1.26.12, 1.27.5"


def aceptado(paquete, corregida, cve="CVE-2026-1"):
    return {"id": cve, "package": paquete, "fixed_version": corregida}


def baseline(terraform=(), provider=()):
    return {"images": [
        {"key": "terraform", "reference": "terraform:1.17.1", "accepted_findings": list(terraform)},
        {"key": "provider-aws", "reference": "provider-aws:6.72.0", "accepted_findings": list(provider)},
    ]}


PENDIENTES = baseline(
    terraform=[aceptado("stdlib", GO), aceptado("golang.org/x/net", "0.64.0"), aceptado("github.com/klauspost/compress", "1.20.2")],
    provider=[aceptado("stdlib", "1.27.5", "CVE-2026-2"), aceptado("stdlib", GO), aceptado("golang.org/x/net", "0.64.0")],
)


def publicacion(version, **cambios):
    return {"version": version, "is_prerelease": False, "license_class": "oss", "status": {"state": "supported"},
            "builds": [{"os": so, "arch": "amd64"} for so in ("linux", "windows")], **cambios}


def go_mod(net="0.64.0", compress="1.20.2", extra=""):
    return (f"module ejemplo\n\nrequire (\n\tgolang.org/x/net v{net}\n"
            f"\tgithub.com/klauspost/compress v{compress} // indirect\n)\n{extra}")


def pillow(version, vulnerabilidades=(), rueda="manylinux_2_28_x86_64"):
    return {"vulnerabilities": list(vulnerabilidades),
            "urls": [{"filename": f"pillow-{version}-cp312-cp312-{rueda}.whl", "yanked": False}]}


class Internet:
    """Responde solo lo que se le haya preparado y anota cada consulta."""

    def __init__(self):
        self.respuestas, self.consultas = {}, []
        self.publicar("terraform", "1.17.4", "1.26.12")
        self.publicar("terraform-provider-aws", "6.76.0", "1.27.5")
        self.publicar_pillow("13.1.0")

    def publicar(self, producto, version, go, mod=None, *, ademas=(), **cambios):
        self.respuestas[f"https://api.releases.hashicorp.com/v1/releases/{producto}?limit=20"] = json.dumps(
            [publicacion(version, **cambios), *map(publicacion, ademas)])
        self.fuentes(producto, version, go, mod)

    def fuentes(self, producto, version, go, mod=None):
        base = f"https://raw.githubusercontent.com/hashicorp/{producto}/v{version}/"
        self.respuestas[base + ".go-version"] = go + "\n"
        self.respuestas[base + "go.mod"] = go_mod() if mod is None else mod

    def publicar_pillow(self, version, *, retirada=False, **cambios):
        self.respuestas["https://pypi.org/pypi/pillow/json"] = json.dumps(
            {"releases": {"13.0.0": [{"yanked": False}], version: [{"yanked": retirada}]}})
        self.respuestas[f"https://pypi.org/pypi/pillow/{version}/json"] = json.dumps(pillow(version, **cambios))

    def leer(self, url):
        self.consultas.append(url)
        if url not in self.respuestas:
            raise OSError(f"sin respuesta preparada para {url}")
        return self.respuestas[url].encode()


class ComparacionTests(unittest.TestCase):
    def test_cada_rama_de_go_tiene_su_propia_correccion(self):
        for version, esperado in (("1.26.11", False), ("1.26.12", True), ("1.27.4", False), ("1.27.5", True),
                                  ("1.27.10", True), ("1.28.0", True), ("1.25.99", False)):
            with self.subTest(version=version):
                self.assertIs(comando.corregida(version, GO), esperado)

    def test_una_rama_sin_correccion_declarada_no_se_da_por_corregida(self):
        self.assertFalse(comando.corregida("1.26.12", "1.27.5"))

    def test_un_modulo_se_compara_como_numero_y_no_como_texto(self):
        for version, esperado in (("0.63.0", False), ("v0.64.0", True), ("0.100.0", True), ("0.9.0", False)):
            with self.subTest(version=version):
                self.assertIs(comando.corregida(version, "0.64.0"), esperado)

    def test_una_version_que_no_se_entiende_no_se_compara(self):
        for version in ("1.27", "1.28rc1", "v0.64.1-0.20261228000000-abcdef", ""):
            with self.subTest(version=version), self.assertRaises(comando.SinComprobar):
                comando.corregida(version, "0.64.0")


class ComandoTests(unittest.TestCase):
    def setUp(self):
        self.internet = Internet()

    def ejecutar(self, aceptaciones=PENDIENTES):
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            codigo = comando.ejecutar(aceptaciones, self.internet.leer)
        return codigo, salida.getvalue()

    def exigir(self, codigo, *textos, aceptaciones=PENDIENTES):
        obtenido, salida = self.ejecutar(aceptaciones)
        self.assertEqual(obtenido, codigo, salida)
        for texto in textos:
            self.assertIn(texto, salida)
        return salida

    def test_las_tres_cumplen(self):
        self.exigir(0, "Pillow 13.1.0: CUMPLE", "Terraform 1.17.4: CUMPLE", "Provider de AWS 6.76.0: CUMPLE", "Cumplen 3 de 3",
                    "Como adoptarlas")

    def test_solo_consulta_fuentes_oficiales_por_https(self):
        self.ejecutar()
        self.assertEqual({urlsplit(url)[:2] for url in self.internet.consultas}, {
            ("https", "pypi.org"), ("https", "api.releases.hashicorp.com"), ("https", "raw.githubusercontent.com")})

    def test_dice_que_paquete_falta_y_que_version_necesita(self):
        self.internet.publicar("terraform", "1.17.3", "1.26.11", go_mod(net="0.62.0"))
        salida = self.exigir(1, "Terraform 1.17.3: NO CUMPLE", "Go 1.26.11; hace falta al menos 1.26.12 o 1.27.5",
                             "golang.org/x/net 0.62.0; hace falta al menos 0.64.0", "Cumplen 2 de 3")
        self.assertNotIn("klauspost/compress", salida)

    def test_el_provider_necesita_la_rama_que_corrige_todos_sus_hallazgos(self):
        self.internet.publicar("terraform-provider-aws", "6.76.0", "1.26.12")
        self.exigir(1, "Provider de AWS 6.76.0: NO CUMPLE", "Go 1.26.12; hace falta al menos 1.27.5")

    def test_un_solo_modulo_sin_corregir_basta_para_no_cumplir(self):
        self.internet.publicar("terraform-provider-aws", "6.76.0", "1.27.5", go_mod(net="0.63.0"))
        self.exigir(1, "Provider de AWS 6.76.0: NO CUMPLE", "golang.org/x/net 0.63.0; hace falta al menos 0.64.0")

    def test_revisa_tambien_la_rama_fijada(self):
        self.internet.publicar("terraform", "1.18.0", "1.27.4", ademas=["1.17.4", "1.17.3"])
        self.internet.fuentes("terraform", "1.17.4", "1.26.12")
        self.exigir(0, "Terraform 1.18.0: NO CUMPLE", "Terraform 1.17.4: CUMPLE", "Cumplen 3 de 3")

    def test_sin_version_nueva_lo_dice(self):
        self.internet.publicar("terraform", "1.17.1", "1.26.10")
        self.exigir(1, "Terraform: no hay ninguna posterior a la 1.17.1")

    def test_ignora_lo_que_no_se_puede_adoptar(self):
        for cambios in ({"is_prerelease": True}, {"license_class": "enterprise"}, {"status": {"state": "withdrawn"}},
                        {"builds": [{"os": "linux", "arch": "amd64"}]}):
            with self.subTest(cambios=cambios):
                self.internet.publicar("terraform", "1.17.4", "1.26.12", **cambios)
                self.exigir(1, "Terraform: no hay ninguna posterior")
        for version in ("1.17.4-rc1", "2.0.0"):
            with self.subTest(version=version):
                self.internet.publicar("terraform", version, "1.26.12")
                self.exigir(1, "Terraform: no hay ninguna posterior")

    def test_un_modulo_que_ya_no_se_usa_no_bloquea(self):
        self.internet.publicar("terraform", "1.17.4", "1.26.12", "module ejemplo\n\nrequire golang.org/x/net v0.64.0\n")
        self.exigir(0, "Terraform 1.17.4: CUMPLE")

    def test_un_modulo_sustituido_no_se_da_por_corregido(self):
        for sustitucion in ("replace golang.org/x/net => example.com/net v0.64.0\n",
                            "replace (\n\tgolang.org/x/net v0.64.0 => ../net\n)\n"):
            with self.subTest(sustitucion=sustitucion):
                self.internet.publicar("terraform", "1.17.4", "1.26.12", go_mod(extra=sustitucion))
                self.exigir(2, "Terraform: NO SE PUDO COMPROBAR", "golang.org/x/net")

    def test_pillow_con_aviso_retirada_o_sin_paquete_para_lambda_no_cumple(self):
        aviso = {"id": "GHSA-x", "aliases": ["CVE-2026-9"]}
        self.internet.publicar_pillow("13.1.0", vulnerabilidades=[aviso])
        self.exigir(1, "Pillow 13.1.0: NO CUMPLE", "CVE-2026-9")
        self.internet.publicar_pillow("13.1.0", rueda="win_amd64")
        self.exigir(1, "Pillow 13.1.0: NO CUMPLE", "Lambda")
        self.internet.publicar_pillow("13.1.0", retirada=True)
        self.exigir(1, "Pillow: no hay ninguna posterior a la 13.0.0")
        self.internet.publicar_pillow("13.1.0rc1")
        self.exigir(1, "Pillow: no hay ninguna posterior a la 13.0.0")

    def test_un_aviso_retirado_por_su_autor_no_cuenta(self):
        self.internet.publicar_pillow("13.1.0", vulnerabilidades=[{"id": "GHSA-x", "aliases": [], "withdrawn": "2026-12-01T00:00:00Z"}])
        self.exigir(0, "Pillow 13.1.0: CUMPLE")

    def test_una_respuesta_inesperada_nunca_es_un_si(self):
        for url in list(self.internet.respuestas):
            for respuesta in ("<html>mantenimiento</html>", "[]", "{}", '{"releases": {}}', ""):
                with self.subTest(url=url, respuesta=respuesta):
                    self.setUp()
                    self.internet.respuestas[url] = respuesta
                    self.exigir(2, "NO SE PUDO COMPROBAR", "Cumplen 2 de 3")

    def test_un_fallo_no_oculta_el_resultado_de_los_demas(self):
        del self.internet.respuestas["https://pypi.org/pypi/pillow/json"]
        self.exigir(2, "Pillow: NO SE PUDO COMPROBAR", "Terraform 1.17.4: CUMPLE", "Provider de AWS 6.76.0: CUMPLE")

    def test_lo_ya_adoptado_no_se_consulta(self):
        self.internet.publicar_pillow("13.0.0")
        salida = self.exigir(1, "Terraform 1.17.1: ya adoptada", "Provider de AWS 6.72.0: ya adoptada", "Cumplen 2 de 3",
                             aceptaciones=baseline())
        self.assertFalse([url for url in self.internet.consultas if "hashicorp" in url])
        self.assertNotIn("Como adoptarlas", salida)

    def test_entiende_el_baseline_del_repositorio(self):
        real = json.loads((RAIZ / "security/vulnerability-baseline.json").read_text(encoding="utf-8"))
        self.assertIn(self.ejecutar(real)[0], (0, 1))


if __name__ == "__main__":
    unittest.main()
