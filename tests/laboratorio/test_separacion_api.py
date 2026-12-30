"""DH-032-1: ownership, contrato y validacion de Lambda independiente de API."""
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import inspect
import json
import sys
import tempfile
import unittest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from laboratorio import laboratorio as lab

CONTRATO = {
    "nombre_de_la_funcion": "blog-lab-backend",
    "arn_de_invocacion_de_la_funcion": "arn:aws:apigateway:us-east-1:lambda:path/2015-03-31/functions/arn:aws:lambda:us-east-1:000000000000:function:blog-lab-backend/invocations",
    "lambda_timeout_s": 30,
}


class SeparacionDeRootsTests(unittest.TestCase):
    def test_aplicacion_no_declara_api_ni_sus_outputs(self):
        main = (RAIZ / "terraform/main.tf").read_text(encoding="utf-8")
        self.assertNotIn('module "api_http"', main)
        outputs = (RAIZ / "terraform/outputs.tf").read_text(encoding="utf-8")
        self.assertNotIn("module.api_http", outputs)
        for nombre in CONTRATO:
            self.assertIn(f'output "{nombre}"', outputs)

    def test_api_reutiliza_el_modulo_sin_recursos_duplicados(self):
        root = RAIZ / "terraform-api"
        self.assertTrue((root / "main.tf").is_file(), "falta el root independiente de API")
        main = (root / "main.tf").read_text(encoding="utf-8")
        self.assertIn('source = "../terraform/modulos/api_http"', main)
        self.assertNotIn('resource "', main)
        self.assertNotIn("terraform_remote_state", main)
        self.assertNotIn("count", main)
        self.assertNotIn("for_each", main)

    def test_hay_que_declarar_si_la_api_esta_cerrada(self):
        """Con un valor por omision, un apply sin el archivo de variables podria reabrirla."""
        variables = (RAIZ / "terraform-api/variables.tf").read_text(encoding="utf-8")
        bloque = variables.split('variable "api_cerrada" {')[1].split("\n}\n")[0]
        self.assertRegex(bloque, r"nullable\s+= false")
        self.assertNotIn("default", bloque)
        modulo = (RAIZ / "terraform/modulos/api_http/variables.tf").read_text(encoding="utf-8")
        self.assertNotIn("default", modulo.split('variable "cerrada" {')[1].split("\n}\n")[0])
        self.assertRegex((RAIZ / "terraform-api/entornos/produccion/produccion.tfvars.example").read_text(encoding="utf-8"),
                         r"(?m)^api_cerrada = true$")

    def test_el_stage_espera_a_que_existan_sus_rutas(self):
        """AWS rechaza el limite de una ruta que aun no existe; ni Floci ni `terraform test` lo muestran."""
        main = (RAIZ / "terraform/modulos/api_http/main.tf").read_text(encoding="utf-8")
        stage = main.split('resource "aws_apigatewayv2_stage" "principal" {')[1].split("\n}\n")[0]
        self.assertIn("\n  depends_on = [aws_apigatewayv2_route.publicada]", stage)

    def test_orden_de_cuatro_roots_y_destruccion_inversa(self):
        nombres = [r.nombre for r in lab.secuencia_de_roots("crear")]
        self.assertEqual(nombres, ["medios", "datos", "aplicacion", "api"])
        self.assertEqual([r.nombre for r in lab.secuencia_de_roots("destruir")], nombres[::-1])

    def test_api_en_state_antiguo_de_aplicacion_se_rechaza(self):
        for tipo in ("aws_apigatewayv2_api", "aws_apigatewayv2_route", "aws_lambda_permission",
                     "aws_sns_topic", "aws_sns_topic_policy"):
            with self.subTest(tipo=tipo), self.assertRaises(lab.ErrorDelLaboratorio):
                lab.exigir_ownership_disjunto({"aplicacion": [f"module.api_http.{tipo}.backend"]}, exigir_duennos=False)

    def test_registro_y_alarmas_de_la_api_solo_viven_en_su_root(self):
        propios = ["module.api_http.aws_cloudwatch_log_group.acceso", 'module.api_http.aws_cloudwatch_metric_alarm.this["5xx"]']
        lab.exigir_ownership_disjunto({"api": propios}, exigir_duennos=False)
        for direccion in propios:
            for root in ("aplicacion", "datos", "medios"):
                with self.subTest(direccion=direccion, root=root), self.assertRaises(lab.ErrorDelLaboratorio):
                    lab.exigir_ownership_disjunto({root: [direccion]}, exigir_duennos=False)

    def test_root_api_no_admite_registros_ni_alarmas_de_otros(self):
        for ajeno in ("module.registro.aws_cloudwatch_log_group.funcion", 'module.alarmas_rds.aws_cloudwatch_metric_alarm.this["cpu"]'):
            with self.subTest(ajeno=ajeno), self.assertRaises(lab.ErrorDelLaboratorio):
                lab.exigir_ownership_disjunto({"api": [ajeno]}, exigir_duennos=False)

    def test_una_api_sin_registro_o_sin_alarmas_esta_incompleta(self):
        completa = [f"module.api_http.{tipo}.x" for tipo in lab.TIPOS_QUE_DEFINEN_A_CADA_ROOT["api"]]
        lab.exigir_ownership_disjunto({"api": completa})
        for tipo in ("aws_cloudwatch_log_group", "aws_cloudwatch_metric_alarm", "aws_sns_topic", "aws_sns_topic_policy"):
            with self.subTest(tipo=tipo), self.assertRaises(lab.ErrorDelLaboratorio):
                lab.exigir_ownership_disjunto({"api": [d for d in completa if d.split(".")[2] != tipo]})

    def test_root_api_no_puede_administrar_lambda_ni_parametros(self):
        for tipo in ("aws_lambda_function", "aws_ssm_parameter", "aws_iam_role"):
            with self.subTest(tipo=tipo), self.assertRaises(lab.ErrorDelLaboratorio):
                lab.exigir_ownership_disjunto({"api": [f"module.intruso.{tipo}.backend"]}, exigir_duennos=False)

    def test_ownership_correcto_no_requiere_api_para_validar_aplicacion(self):
        lab.exigir_ownership_disjunto({"aplicacion": ["module.computo.aws_lambda_function.backend"]})


class ContratoDeAplicacionTests(unittest.TestCase):
    def destino(self):
        return SimpleNamespace(region="us-east-1", cuenta_esperada="000000000000")

    def validar(self, valores):
        self.assertTrue(callable(getattr(lab, "validar_contrato_de_aplicacion", None)), "falta validacion del contrato")
        return lab.validar_contrato_de_aplicacion(valores, self.destino())

    def test_contrato_correcto_se_transporta_sin_valores_adicionales(self):
        self.assertEqual(self.validar({**CONTRATO, "otros": "no transportar"}), CONTRATO)

    def test_ausencia_incoherencia_o_timeout_invalido_aborta(self):
        variantes = [
            {}, {**CONTRATO, "nombre_de_la_funcion": "otra"},
            {**CONTRATO, "lambda_timeout_s": 0},
            {**CONTRATO, "lambda_timeout_s": 901},
            {**CONTRATO, "lambda_timeout_s": 1.5},
            {**CONTRATO, "lambda_timeout_s": True},
            {**CONTRATO, "arn_de_invocacion_de_la_funcion": CONTRATO["arn_de_invocacion_de_la_funcion"].replace("us-east-1", "us-east-2")},
            {**CONTRATO, "arn_de_invocacion_de_la_funcion": CONTRATO["arn_de_invocacion_de_la_funcion"].replace("000000000000", "111111111111")},
        ]
        for valores in variantes:
            with self.subTest(valores=list(valores)):
                with self.assertRaises(lab.ErrorDelLaboratorio):
                    self.validar(valores)

    def test_generador_api_solo_transporta_contrato_y_endpoints_propios(self):
        self.assertTrue(hasattr(lab, "escribir_variables_de_api"), "falta transporte separado de API")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            destino = SimpleNamespace(region="us-east-1", cuenta_esperada="000000000000", endpoints={s: "http://127.0.0.1:4566" for s in ("apigatewayv2", "cloudwatch", "lambda", "logs", "sns", "sts", "ssm", "s3")})
            with patch.object(lab, "DIRECTORIO_GENERADO_DE_API", root), patch.object(lab, "VARIABLES_GENERADAS_DE_API", root / "destino.tfvars.json"):
                lab.escribir_variables_de_api(destino, CONTRATO)
                recibido = json.loads((root / "destino.tfvars.json").read_text(encoding="utf-8"))
            self.assertEqual(recibido, {**CONTRATO, "endpoints_aws": {s: "http://127.0.0.1:4566" for s in ("apigatewayv2", "cloudwatch", "lambda", "logs", "sns", "sts")}})


#: Lo que espera la via HTTP. Tambien puede ser la primera llamada a la funcion.
ESPERA_HTTP = inspect.signature(lab.mod_verificacion.solicitar_camino_critico).parameters["tiempo_limite"].default


class LambdaIndependienteTests(unittest.TestCase):
    def ejecutar(self, respuesta):
        self.assertTrue(hasattr(lab, "comprobar_health_de_lambda"), "falta probe independiente de API")
        with patch.object(lab.mod_verificacion, "invocar_funcion", return_value=respuesta) as invocar:
            resultado = lab.comprobar_health_de_lambda(SimpleNamespace(es_local=True), CONTRATO)
            self.assertEqual(invocar.call_args.kwargs["evento"]["rawPath"], "/health")
            self.assertEqual(invocar.call_args.kwargs["evento"]["routeKey"], "GET /health")
            self.assertEqual(invocar.call_args.kwargs["tiempo_limite"], ESPERA_HTTP)
            invocar.assert_called_once()
            return resultado

    def test_la_espera_cubre_la_primera_llamada_mas_lenta_observada(self):
        """La primera llamada copia el codigo a un volumen: 45,9 y 47,5 s con respuesta 200."""
        self.assertEqual(ESPERA_HTTP, 120)
        self.assertGreater(lab.TIEMPO_DE_TRANSPORTE_HEALTH_FLOCI, 47.5)

    def test_no_invoca_destino_productivo(self):
        with patch.object(lab.mod_verificacion, "invocar_funcion") as invocar:
            with self.assertRaises(lab.ErrorDelLaboratorio):
                lab.comprobar_health_de_lambda(SimpleNamespace(es_local=False), CONTRATO)
        invocar.assert_not_called()

    def test_respuesta_correcta_se_acepta(self):
        self.assertEqual(self.ejecutar((200, {"statusCode": 200, "body": '{"status":"ok"}'}))["statusCode"], 200)

    def test_transporte_fallo_de_funcion_o_respuesta_falsa_se_rechaza(self):
        for respuesta in ((500, {}), (200, {"errorMessage": "fallo"}), (200, {"statusCode": 503, "body": '{}'}), (200, {"statusCode": 200, "body": '{"status":"error"}'})):
            with self.subTest(respuesta=respuesta), self.assertRaises(lab.ErrorDelLaboratorio):
                self.ejecutar(respuesta)


class ImagenesLocalesTests(unittest.TestCase):
    def test_digest_ya_disponible_no_consulta_el_registro(self):
        docker = lab.DockerDelLaboratorio()
        referencia = "floci/floci@sha256:" + "a" * 64
        with patch.object(docker, "identificador", return_value="sha256:" + "b" * 64), patch.object(lab, "ejecutar") as ejecutar:
            docker.descargar(referencia)
        ejecutar.assert_not_called()

    def test_imagen_ausente_conserva_el_camino_de_preparacion(self):
        docker = lab.DockerDelLaboratorio()
        referencia = "floci/floci@sha256:" + "a" * 64
        with patch.object(docker, "identificador", return_value=None), patch.object(lab, "ejecutar") as ejecutar:
            docker.descargar(referencia)
        ejecutar.assert_called_once_with(["docker", "pull", "--platform", "linux/amd64", referencia])
