"""Fase `api`: exactamente las trece altas aprobadas, sobre una función ya actualizada.

`plan_de_api_observado.json` es un plan de `terraform-api` que Terraform 1.17.1
produjo contra Floci con valores con forma de producción. Se redujo a las claves
que lee el gate, sin cambiar ningún valor.
"""

import copy
import json
from pathlib import Path
import unittest

from scripts.lambda_gate import plan
from scripts.lambda_gate.actualizacion import hash_de_codigo
from scripts.lambda_gate.api import (
    API,
    INTEGRACION,
    PERMISO,
    POLITICA_DEL_TOPICO,
    REGISTRO,
    RUTAS,
    STAGE,
    TOPICO,
    comprobar_alta_de_api,
    direccion_de_alarma,
    direccion_de_ruta,
)
from scripts.laboratorio.herramientas import VERSION_DE_TERRAFORM
from tests.lambda_gate.test_actualizacion import ANTERIOR, NUEVO, Escenario

OBSERVADO = json.loads((Path(__file__).parent / "plan_de_api_observado.json").read_text(encoding="utf-8"))


class Expediente:
    """Plan, state vacío, state de la aplicación ya actualizada y contrato."""

    def __init__(self):
        self.plan = copy.deepcopy(OBSERVADO)
        self.plan["terraform_version"] = self.plan["prior_state"]["terraform_version"] = VERSION_DE_TERRAFORM
        self.estado = {"format_version": "1.0", "terraform_version": VERSION_DE_TERRAFORM, "values": {"outputs": {}}}
        self.escenario = Escenario()
        self.contrato = self.escenario.contrato
        self.funcion = self.escenario.final[plan.LAMBDA]
        self.funcion.update(code_sha256=self.funcion["source_code_hash"], last_modified="2027-01-15T00:00:00.000+0000")
        self.aplicacion = None

    def recurso(self, direccion: str) -> dict:
        return next(r for r in self.plan["resource_changes"] if r["address"] == direccion)

    def valores(self, direccion: str) -> dict:
        return self.recurso(direccion)["change"]["after"]

    def modulo(self) -> dict:
        return self.plan["configuration"]["root_module"]["module_calls"]["api_http"]

    def expresiones(self, direccion: str) -> dict:
        return next(r for r in self.modulo()["module"]["resources"] if r["address"] == direccion)["expressions"]

    def comprobar(self) -> None:
        # Terraform repite en planned_values lo que ya dice cada cambio: un defecto llega coherente.
        self.plan.setdefault("planned_values", {"root_module": {"child_modules": [{"resources": [
            {"address": r["address"], "values": r["change"]["after"]} for r in self.plan["resource_changes"]
        ]}]}})
        aplicacion = self.aplicacion or self.escenario.foto(self.escenario.final, NUEVO)
        comprobar_alta_de_api(self.plan, self.estado, aplicacion, self.contrato, NUEVO)


class AltaDeLaApi(unittest.TestCase):
    def comprobar_bloqueo(self, codigo: str, desviar) -> None:
        expediente = Expediente()
        desviar(expediente)
        with self.assertRaisesRegex(plan.GateError, f"^{codigo}( |$)"):
            expediente.comprobar()

    def comprobar_casos(self, codigo: str, casos: dict) -> None:
        for nombre, desviar in casos.items():
            with self.subTest(defecto=nombre):
                self.comprobar_bloqueo(codigo, desviar)

    def test_admite_el_plan_observado(self):
        Expediente().comprobar()

    def test_el_plan_esta_completo_y_lo_genero_la_version_fijada(self):
        for cambios in (
            {"applyable": False}, {"complete": False}, {"errored": True}, {"terraform_version": "1.0.0"},
            {"format_version": "2.0"}, {"resource_drift": [{}]}, {"deferred_changes": [{}]}, {"action_invocations": [{}]},
        ):
            with self.subTest(cambios=cambios):
                self.comprobar_bloqueo("API_PLAN_INCOMPLETO_O_DRIFT", lambda e: e.plan.update(cambios))

    def test_solo_las_trece_altas(self):
        def cambio(**valores):
            return lambda e: e.recurso(API)["change"].update(valores)

        def ruta_nueva(expediente):
            nueva = copy.deepcopy(expediente.recurso(direccion_de_ruta("salud")))
            nueva["address"] = direccion_de_ruta("documentacion")
            nueva["change"]["after"]["route_key"] = "GET /docs"
            expediente.plan["resource_changes"].append(nueva)

        self.comprobar_casos("API_ACCION_O_DIRECCION", {
            "sustitucion": cambio(actions=["delete", "create"]), "actualizacion": cambio(actions=["update"]),
            "existente": cambio(before={"name": "prueba-api"}), "importacion": cambio(importing={"id": "abc"}),
            "ruta_nueva": ruta_nueva, "repetida": lambda e: e.plan["resource_changes"].append(e.recurso(STAGE)),
            "movida": lambda e: e.recurso(API).update(previous_address="module.api_http.aws_apigatewayv2_api.otra"),
            "depuesta": lambda e: e.recurso(API).update(deposed="1234abcd"),
            "lectura": lambda e: e.recurso(REGISTRO).update(mode="data"),
            "otro_provider": lambda e: e.recurso(API).update(provider_name="registry.terraform.io/otro/aws"),
        })
        for recurso in OBSERVADO["resource_changes"]:
            with self.subTest(ausente=recurso["address"]):
                self.comprobar_bloqueo(
                    "API_INVENTARIO", lambda e: e.plan["resource_changes"].remove(e.recurso(recurso["address"])),
                )

    def test_cada_valor_es_el_aprobado(self):
        otra = "arn:aws:apigateway:us-east-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-east-2:111122223333:function:otra/invocations"
        for direccion, valores in {
            API: {
                "name": "otra", "protocol_type": "WEBSOCKET", "ip_address_type": "dualstack", "region": "us-east-1",
                "disable_execute_api_endpoint": False, "cors_configuration": [{"allow_origins": ["*"]}],
                "route_key": "$default", "target": otra, "body": "{}", "tags": {"ajena": "si"},
            },
            INTEGRACION: {
                "integration_uri": otra, "integration_type": "HTTP_PROXY", "connection_type": "VPC_LINK",
                "payload_format_version": "1.0", "timeout_milliseconds": 29000, "credentials_arn": "arn:aws:iam::111122223333:role/x",
                "request_parameters": {"overwrite:path": "/"},
            },
            direccion_de_ruta("api"): {"route_key": "ANY /{proxy+}", "authorization_type": "AWS_IAM", "api_key_required": True},
            direccion_de_ruta("login"): {"route_key": "$default"},
            direccion_de_ruta("salud"): {"route_key": "GET /ready"},
            direccion_de_ruta("sitemap"): {"route_key": "GET /openapi.json"},
            STAGE: {"name": "prod", "auto_deploy": False, "stage_variables": {"x": "y"}, "route_settings": [],
                    "default_route_settings": [], "access_log_settings": []},
            PERMISO: {"principal": "*", "action": "lambda:*", "function_name": "otra", "statement_id": "Otro",
                      "function_url_auth_type": "NONE", "qualifier": "1"},
            REGISTRO: {"name": "/aws/apigateway/otra", "retention_in_days": 0, "skip_destroy": True},
            direccion_de_alarma("5xx"): {
                "threshold": 500, "period": 3600, "metric_name": "4xx", "actions_enabled": False,
                "alarm_actions": ["arn:aws:sns:us-east-2:111122223333:otro"], "treat_missing_data": "breaching",
            },
            direccion_de_alarma("peticiones"): {"threshold": 1000000, "datapoints_to_alarm": 1, "statistic": "Average"},
            TOPICO: {"name": "otro", "fifo_topic": True, "kms_master_key_id": "alias/aws/sns"},
            POLITICA_DEL_TOPICO: {"policy": '{"Version": "2012-10-17", "Statement": []}'},
        }.items():
            for atributo, valor in valores.items():
                with self.subTest(recurso=direccion, atributo=atributo):
                    self.comprobar_bloqueo("API_VALORES", lambda e: e.valores(direccion).update({atributo: valor}))

    def test_los_limites_y_metricas_del_stage_son_los_aprobados(self):
        def general(expediente):
            return expediente.valores(STAGE)["default_route_settings"][0]

        def de_ruta(expediente, clave):
            return next(r for r in expediente.valores(STAGE)["route_settings"] if r["route_key"] == RUTAS[clave])

        self.comprobar_casos("API_VALORES", {
            "sin_limite_general": lambda e: general(e).update(throttling_rate_limit=None),
            "tasa_general": lambda e: general(e).update(throttling_rate_limit=10000),
            "rafaga_general": lambda e: general(e).update(throttling_burst_limit=5000),
            "metricas_detalladas": lambda e: general(e).update(detailed_metrics_enabled=True),
            "traza_de_datos": lambda e: general(e).update(data_trace_enabled=True),
            "login_abierto": lambda e: de_ruta(e, "login").update(throttling_rate_limit=10),
            "login_sin_limite_propio": lambda e: e.valores(STAGE)["route_settings"].remove(de_ruta(e, "login")),
            "salud_sin_limite_propio": lambda e: de_ruta(e, "salud").update(route_key="GET /sitemap.xml"),
        })

    def test_el_registro_no_admite_campos_nuevos_ni_ausentes(self):
        def formato(cambiar):
            def desviar(expediente):
                (registro,) = expediente.valores(STAGE)["access_log_settings"]
                campos = json.loads(registro["format"])
                cambiar(campos)
                registro["format"] = json.dumps(campos)
            return desviar

        self.comprobar_casos("API_VALORES", {
            "direccion_ip": formato(lambda c: c.update(ip="$context.identity.sourceIp")),
            "agente": formato(lambda c: c.update(agente="$context.identity.userAgent")),
            "ruta_completa": formato(lambda c: c.update(ruta="$context.path")),
            "sin_estado": formato(lambda c: c.pop("estado")),
        })

    def test_una_descripcion_de_alarma_puede_cambiar(self):
        expediente = Expediente()
        expediente.valores(direccion_de_alarma("5xx"))["alarm_description"] = "Otra redacción."
        expediente.comprobar()

    def test_las_etiquetas_son_las_que_declara_el_root(self):
        self.comprobar_bloqueo("API_ETIQUETAS", lambda e: e.valores(API)["tags_all"].update(ajena="si"))
        self.comprobar_bloqueo("API_ETIQUETAS", lambda e: e.plan["variables"].update(etiquetas={"value": {"Otra": "si"}}))

    def test_un_valor_que_no_puede_verse_bloquea(self):
        def desconocido(direccion, marcas):
            return lambda e: e.recurso(direccion)["change"]["after_unknown"].update(marcas)

        self.comprobar_casos("API_DESCONOCIDO", {
            "cors": desconocido(API, {"cors_configuration": True}),
            "limite": desconocido(STAGE, {"default_route_settings": [{"logging_level": True, "throttling_rate_limit": True}]}),
            "autorizador": desconocido(direccion_de_ruta("api"), {"authorizer_id": True}),
            "cuenta_del_permiso": desconocido(PERMISO, {"source_account": True}),
        })

    def test_las_referencias_enlazan_los_recursos_del_modulo(self):
        def referencia(direccion, atributo, destino):
            def desviar(expediente):
                expresiones = expediente.expresiones(direccion)
                bloque = expresiones["access_log_settings"][0] if atributo == "destination_arn" else expresiones
                bloque[atributo] = {"references": [destino, destino.rpartition(".")[0]]}
            return desviar

        self.comprobar_casos("API_REFERENCIA", {
            # El permiso debe limitarse al stage; con el ARN de la API valdría para cualquiera.
            "permiso": referencia("aws_lambda_permission.api", "source_arn", "aws_apigatewayv2_api.backend.execution_arn"),
            "integracion": referencia("aws_apigatewayv2_integration.backend", "api_id", "var.otra_api"),
            "ruta": referencia("aws_apigatewayv2_route.publicada", "target", "aws_apigatewayv2_integration.otra.id"),
            "api_de_la_ruta": referencia("aws_apigatewayv2_route.publicada", "api_id", "var.otra_api"),
            "stage": referencia("aws_apigatewayv2_stage.principal", "api_id", "var.otra_api"),
            "registro": referencia("aws_apigatewayv2_stage.principal", "destination_arn", "aws_cloudwatch_log_group.otro.arn"),
            "alarma": referencia("aws_cloudwatch_metric_alarm.this", "dimensions", "var.otra_api"),
            "aviso": referencia("aws_cloudwatch_metric_alarm.this", "alarm_actions", "aws_sns_topic.otro.arn"),
            "vuelta": referencia("aws_cloudwatch_metric_alarm.this", "ok_actions", "aws_sns_topic.otro.arn"),
            "politica": referencia("aws_sns_topic_policy.avisos", "arn", "aws_sns_topic.otro.arn"),
        })

    def test_la_configuracion_es_la_del_modulo_compartido(self):
        def raiz(expediente):
            return expediente.plan["configuration"]["root_module"]

        self.comprobar_casos("API_CONFIGURACION", {
            "otra_fuente": lambda e: e.modulo().update(source="../otro"),
            "repetido": lambda e: e.modulo().update(count_expression={"constant_value": 2}),
            "por_clave": lambda e: e.modulo().update(for_each_expression={"references": ["var.x"]}),
            "modulo_anidado": lambda e: e.modulo()["module"].update(module_calls={"otro": {}}),
            "otro_modulo": lambda e: raiz(e)["module_calls"].update(otro={}),
            "recurso_en_la_raiz": lambda e: raiz(e).update(resources=[{"address": "aws_s3_bucket.x"}]),
        })
        self.comprobar_casos("PROVIDER_CONFIG", {
            "alias": lambda e: e.plan["configuration"]["provider_config"]["aws"].update(alias="otro"),
            "ajeno": lambda e: e.plan["configuration"]["provider_config"]["aws"].update(full_name="otro/aws"),
            "otro_nombre": lambda e: e.plan["configuration"]["provider_config"]["aws"].update(name="otro"),
        })

    def test_las_entradas_son_las_del_contrato_y_las_de_la_funcion(self):
        limites = copy.deepcopy(OBSERVADO["variables"]["limites"]["value"])
        limites["general"]["por_segundo"] = 100
        for nombre, valor in {
            "cuenta": "444455556666", "region": "us-east-1", "prefijo": "otro", "laboratorio": True, "limites": limites,
            "endpoints_aws": {"apigatewayv2": "http://127.0.0.1:4566"}, "nombre_de_la_funcion": "otra",
            "arn_de_invocacion_de_la_funcion": "arn:aws:apigateway:us-east-2:lambda:path/otra", "lambda_timeout_s": 60,
            "api_cerrada": False,
        }.items():
            with self.subTest(variable=nombre):
                self.comprobar_bloqueo("API_INPUTS", lambda e: e.plan["variables"].update({nombre: {"value": valor}}))

    def test_las_salidas_son_las_previstas(self):
        def salida(nombre, **cambios):
            return lambda e: e.plan["output_changes"][nombre].update(cambios)

        self.comprobar_casos("API_SALIDAS", {
            "otro_stage": salida("nombre_del_stage", after="prod"), "ya_conocida": salida("id_del_api", after_unknown=False),
            "existente": salida("nombre_del_stage", before="prod"), "otra_accion": salida("id_del_api", actions=["update"]),
            "ausente": lambda e: e.plan["output_changes"].pop("id_del_api"),
            "nueva": lambda e: e.plan["output_changes"].update(nueva={"actions": ["create"], "after": "x"}),
        })

    def test_el_estado_de_la_api_esta_vacio(self):
        existente = {"resources": [{"address": API, "mode": "managed"}]}
        self.comprobar_casos("API_STATE_NO_VACIO", {
            "guardado": lambda e: e.estado["values"].update(root_module=existente),
            "leido": lambda e: e.plan["prior_state"]["values"].update(root_module=existente),
        })
        self.comprobar_casos("STATE_OUTPUTS", {
            "salidas_guardadas": lambda e: e.estado["values"]["outputs"].update(id_del_api={"value": "abc"}),
            "salidas_leidas": lambda e: e.plan["prior_state"]["values"]["outputs"].update(id_del_api={"value": "abc"}),
        })

    def test_la_funcion_ya_ejecuta_el_zip_y_el_entorno_aprobados(self):
        """Publicar antes de actualizar dejaría expuesta la función anterior."""
        def sin_actualizar(expediente):
            expediente.aplicacion = expediente.escenario.foto(expediente.escenario.persistido, ANTERIOR)

        def entorno(expediente):
            return expediente.funcion["environment"][0]["variables"]

        for codigo, desviar in (
            ("STATE_OUTPUTS", sin_actualizar),
            ("APLICACION_ZIP", lambda e: e.funcion.update(code_sha256=hash_de_codigo(ANTERIOR))),
            ("LAMBDA_ENVIRONMENT", lambda e: entorno(e).pop("BLOG_TRUSTED_PROXY_HOP_COUNT")),
            ("LAMBDA_ENVIRONMENT", lambda e: entorno(e).update(BLOG_TRUSTED_PROXY_HOP_COUNT="1")),
            ("D12", lambda e: e.funcion.update(reserved_concurrent_executions=-1)),
            ("APLICACION_INVENTARIO", lambda e: e.escenario.final.pop(plan.LOG)),
        ):
            with self.subTest(codigo=codigo):
                self.comprobar_bloqueo(codigo, desviar)

    def test_los_valores_planificados_coinciden_con_los_cambios(self):
        self.comprobar_casos("PLAN_VALORES_INCOHERENTES", {
            "vacios": lambda e: e.plan.update(planned_values={"root_module": {"child_modules": []}}),
            "recurso_en_la_raiz": lambda e: e.plan.update(planned_values={"root_module": {
                "resources": [{"address": "aws_s3_bucket.x", "values": {}}],
                "child_modules": [{"resources": [
                    {"address": r["address"], "values": r["change"]["after"]} for r in e.plan["resource_changes"]
                ]}],
            }}),
        })

    def test_un_secreto_bloquea_sin_mostrarse(self):
        secreto = "postgresql://usuario:canario@db.example/base"
        self.comprobar_casos("SECRET_VALUE", {
            "plan": lambda e: e.valores(API).update(description=secreto),
            "estado": lambda e: e.estado["values"]["outputs"].update(x={"value": secreto}),
            "aplicacion": lambda e: e.funcion.update(description=secreto),
        })
        self.comprobar_bloqueo(
            "SENSITIVE_VALUE", lambda e: e.recurso(API)["change"].update(after_sensitive={"description": True}),
        )
