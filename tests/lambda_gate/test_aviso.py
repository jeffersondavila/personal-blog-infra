"""Fase `aviso-api`: dos altas y dos cambios sobre la API ya creada, que sigue cerrada.

`plan_de_aviso_observado.json` es el plan que Terraform 1.17.1 produjo contra Floci sobre una API creada con
el codigo de Task/033 y cerrada por comando. Se redujo a las claves que lee el gate.
"""

import copy
import json
from pathlib import Path
import unittest

from scripts.lambda_gate import plan
from scripts.lambda_gate.api import (
    API, ALARMAS, INTEGRACION, PERMISO, POLITICA_DEL_TOPICO, REGISTRO, STAGE, TOPICO, direccion_de_alarma,
    direccion_de_ruta,
)
from scripts.lambda_gate.aviso import comprobar_aviso
from scripts.laboratorio.herramientas import VERSION_DE_TERRAFORM
from tests.lambda_gate.test_actualizacion import NUEVO, Escenario

OBSERVADO = json.loads((Path(__file__).parent / "plan_de_aviso_observado.json").read_text(encoding="utf-8"))
ALARMA = direccion_de_alarma("5xx")


class Expediente:
    """El plan observado, con las dos cosas en que AWS se comporta distinto que el emulador."""

    def __init__(self):
        observado = copy.deepcopy(OBSERVADO)
        self.plan, self.estado = observado["plan"], observado["estado"]
        for documento in (self.plan, self.plan["prior_state"], self.estado):
            documento["terraform_version"] = VERSION_DE_TERRAFORM
        self.contrato = Escenario().contrato
        # AWS devuelve la familia de direcciones. Floci no, y por eso propone otro cambio.
        for valores in self.todos_los_valores(API):
            valores["ip_address_type"] = "ipv4"
        self.cambio(API)["actions"] = ["no-op"]
        # AWS asigna el despliegue del stage un segundo despues de crearlo: el state lo guarda vacio.
        self.guardado(STAGE)["deployment_id"] = self.deriva(STAGE)["before"]["deployment_id"] = ""

    def guardado(self, direccion, estado=None) -> dict:
        (modulo,) = (estado or self.estado)["values"]["root_module"]["child_modules"]
        return next(r for r in modulo["resources"] if r["address"] == direccion)["values"]

    def previo(self, direccion) -> dict:
        return self.guardado(direccion, self.plan["prior_state"])

    def planificado(self, direccion) -> dict:
        (modulo,) = self.plan["planned_values"]["root_module"]["child_modules"]
        return next(r for r in modulo["resources"] if r["address"] == direccion)["values"]

    def recurso(self, direccion, seccion="resource_changes") -> dict:
        return next(r for r in self.plan[seccion] if r["address"] == direccion)

    def cambio(self, direccion) -> dict:
        return self.recurso(direccion)["change"]

    def deriva(self, direccion) -> dict:
        return self.recurso(direccion, "resource_drift")["change"]

    def todos_los_valores(self, direccion) -> list[dict]:
        """Todas las copias de un recurso existente. Un defecto anterior al plan llega a todas."""
        copias = [self.guardado(direccion), self.previo(direccion), self.planificado(direccion),
                  self.cambio(direccion)["before"], self.cambio(direccion)["after"]]
        if any(r["address"] == direccion for r in self.plan["resource_drift"]):
            copias += [self.deriva(direccion)["before"], self.deriva(direccion)["after"]]
        return copias

    def planificar(self, direccion, **valores) -> None:
        for copia in (self.cambio(direccion)["after"], self.planificado(direccion)):
            copia.update(valores)

    def comprobar(self) -> None:
        comprobar_aviso(self.plan, self.estado, self.contrato, NUEVO)


class AvisoPorCorreo(unittest.TestCase):
    def comprobar_casos(self, codigo: str, casos: dict) -> None:
        for nombre, desviar in casos.items():
            with self.subTest(defecto=nombre):
                expediente = Expediente()
                desviar(expediente)
                with self.assertRaisesRegex(plan.GateError, f"^{codigo}( |$)"):
                    expediente.comprobar()

    def test_admite_el_plan_observado(self):
        Expediente().comprobar()

    def test_admite_un_state_ya_refrescado(self):
        expediente = Expediente()
        expediente.estado["values"] = copy.deepcopy(expediente.plan["prior_state"]["values"])
        del expediente.plan["resource_drift"]
        expediente.comprobar()

    def test_el_plan_esta_completo_y_lo_genero_la_version_fijada(self):
        self.comprobar_casos("AVISO_PLAN_INCOMPLETO", {str(cambios): (lambda e, c=cambios: e.plan.update(c)) for cambios in (
            {"applyable": False}, {"complete": False}, {"errored": True}, {"terraform_version": "1.0.0"},
            {"format_version": "2.0"}, {"deferred_changes": [{}]}, {"action_invocations": [{}]},
        )})

    def test_la_api_debe_seguir_cerrada(self):
        def abierta(e):
            for valores in e.todos_los_valores(API):
                valores["disable_execute_api_endpoint"] = False

        def reabrirla(e):
            e.cambio(API)["actions"] = ["update"]
            e.planificar(API, disable_execute_api_endpoint=False)

        self.comprobar_casos("AVISO_API_NO_CERRADA", {"abierta": abierta})
        self.comprobar_casos("AVISO_ACCION_O_DIRECCION", {"reabrirla": reabrirla})
        self.comprobar_casos("API_INPUTS", {
            "declarada_abierta": lambda e: e.plan["variables"].update(api_cerrada={"value": False}),
            "sin_declarar": lambda e: e.plan["variables"].pop("api_cerrada"),
        })

    def test_solo_dos_altas_y_dos_cambios(self):
        def cambio(direccion, **valores):
            return lambda e: e.cambio(direccion).update(valores)

        def ajeno(e):
            nuevo = copy.deepcopy(e.recurso(TOPICO))
            nuevo["address"] = "module.api_http.aws_sns_topic_subscription.correo"
            e.plan["resource_changes"].append(nuevo)

        self.comprobar_casos("AVISO_ACCION_O_DIRECCION", {
            "sustituir_la_api": cambio(API, actions=["delete", "create"]), "cambiar_la_api": cambio(API, actions=["update"]),
            "borrar_una_ruta": cambio(direccion_de_ruta("login"), actions=["delete"]),
            "sustituir_una_alarma": cambio(ALARMA, actions=["delete", "create"], replace_paths=[["alarm_name"]]),
            "alarma_sin_cambio": cambio(ALARMA, actions=["no-op"]), "topico_existente": cambio(TOPICO, before={"name": "x"}),
            "importar": cambio(TOPICO, importing={"id": "x"}), "suscripcion": ajeno,
            "repetido": lambda e: e.plan["resource_changes"].append(e.recurso(TOPICO)),
            "movido": lambda e: e.recurso(STAGE).update(previous_address="module.api_http.aws_apigatewayv2_stage.otro"),
            "lectura": lambda e: e.recurso(TOPICO).update(mode="data"),
            "otro_provider": lambda e: e.recurso(TOPICO).update(provider_name="registry.terraform.io/otro/aws"),
        })
        self.comprobar_casos("AVISO_INVENTARIO", {
            f"sin {r['address']}": (lambda e, d=r["address"]: e.plan["resource_changes"].remove(e.recurso(d)))
            for r in OBSERVADO["plan"]["resource_changes"]
        })

    def test_las_alarmas_solo_cambian_su_aviso(self):
        self.comprobar_casos("AVISO_SOLO_LAS_ACCIONES", {
            "umbral": lambda e: e.planificar(ALARMA, threshold=500000),
            "intervalo": lambda e: e.planificar(ALARMA, evaluation_interval=60),
            "sin_datos": lambda e: e.cambio(ALARMA)["after_unknown"].update(insufficient_data_actions=True),
            "sigue_sin_avisar": lambda e: e.planificar(ALARMA, actions_enabled=False),
            "sin_vuelta_a_la_normalidad": lambda e: e.cambio(ALARMA)["after_unknown"].pop("ok_actions"),
            "otro_destino": lambda e: (e.cambio(ALARMA)["after_unknown"].pop("alarm_actions"),
                                       e.planificar(ALARMA, alarm_actions=["arn:aws:sns:us-east-2:111122223333:otro"])),
        })
        otro = {"references": ["aws_sns_topic.otro.arn", "aws_sns_topic.otro"]}
        self.comprobar_casos("API_REFERENCIA", {
            atributo: (lambda e, a=atributo: next(
                r for r in e.plan["configuration"]["root_module"]["module_calls"]["api_http"]["module"]["resources"]
                if r["address"] == "aws_cloudwatch_metric_alarm.this")["expressions"].update({a: otro}))
            for atributo in ("alarm_actions", "ok_actions")
        })

    def test_el_topico_y_su_politica_son_los_aprobados(self):
        def politica(cambiar):
            def desviar(e):
                documento = json.loads(e.cambio(POLITICA_DEL_TOPICO)["after"]["policy"])
                cambiar(documento["Statement"][0], documento)
                e.planificar(POLITICA_DEL_TOPICO, policy=json.dumps(documento))
            return desviar

        self.comprobar_casos("API_VALORES", {
            "nombre": lambda e: e.planificar(TOPICO, name="otro"), "fifo": lambda e: e.planificar(TOPICO, fifo_topic=True),
            "clave": lambda e: e.planificar(TOPICO, kms_master_key_id="alias/aws/sns"),
            "cualquiera_publica": politica(lambda s, _: s.update(Principal="*")),
            "cualquier_accion": politica(lambda s, _: s.update(Action="sns:*")),
            "otra_alarma": politica(lambda s, _: s["Condition"]["ArnEquals"]["aws:SourceArn"].append("arn:aws:cloudwatch:us-east-2:111122223333:alarm:x")),
            "sin_condicion": politica(lambda s, _: s.pop("Condition")),
            "otra_cuenta": politica(lambda s, _: s["Condition"]["StringEquals"].update({"aws:SourceAccount": "444455556666"})),
            "otra_sentencia": politica(lambda s, d: d["Statement"].append({**s, "Sid": "Otra"})),
        })
        self.comprobar_casos("API_DESCONOCIDO", {
            "politica_oculta": lambda e: e.cambio(POLITICA_DEL_TOPICO)["after_unknown"].update(policy=True),
            "clave_oculta": lambda e: e.cambio(TOPICO)["after_unknown"].update(kms_master_key_id=True),
        })

    def test_lo_que_ya_existe_es_lo_que_aprobo_task033(self):
        def existente(direccion, **valores):
            return lambda e: [copia.update(valores) for copia in e.todos_los_valores(direccion)]

        self.comprobar_casos("API_VALORES", {
            "cors": existente(API, cors_configuration=[{"allow_origins": ["*"]}]),
            "ruta": existente(direccion_de_ruta("api"), route_key="$default"),
            "limites": existente(STAGE, route_settings=[]), "permiso": existente(PERMISO, principal="*"),
            "retencion": existente(REGISTRO, retention_in_days=1), "integracion": existente(INTEGRACION, timeout_milliseconds=50),
        })
        self.comprobar_casos("AVISO_ENLACES", {
            "alarma_de_otra_api": existente(ALARMA, dimensions={"ApiId": "otra"}),
            "ruta_de_otra_api": existente(direccion_de_ruta("login"), api_id="otra"),
        })
        self.comprobar_casos("API_ETIQUETAS", {"etiquetas": existente(REGISTRO, tags_all={"Otra": "si"})})

    def test_solo_admite_el_cierre_y_lo_que_el_provider_completa(self):
        def deriva(direccion, **valores):
            """Un cambio hecho fuera de Terraform: lo ve al leer y ya esta en todas partes menos en el state."""
            def desviar(e):
                for copia in e.todos_los_valores(direccion)[1:]:
                    if copia is not e.deriva(direccion)["before"]:
                        copia.update(valores)
            return desviar

        self.comprobar_casos("AVISO_REFRESH", {
            "limite": deriva(STAGE, default_route_settings=[]), "retencion": deriva(REGISTRO, retention_in_days=0),
            "umbral": deriva(ALARMA, threshold=1), "accion_ajena": deriva(ALARMA, ok_actions=["arn:aws:sns:x"]),
            "etiqueta": deriva(REGISTRO, tags={"x": "y"}), "despliegue_vacio": deriva(STAGE, deployment_id=None),
            "borrado": lambda e: e.deriva(STAGE).update(actions=["delete"]),
            "repetido": lambda e: e.plan["resource_drift"].append(e.recurso(STAGE, "resource_drift")),
            "ajeno": lambda e: e.recurso(STAGE, "resource_drift").update(address="module.api_http.otro"),
            "oculto": lambda e: e.plan["resource_drift"].remove(e.recurso(STAGE, "resource_drift")),
            "otro_state": lambda e: e.guardado(REGISTRO).update(retention_in_days=7),
        })

    def test_el_state_es_el_de_la_api_de_task033(self):
        def recursos(e):
            return e.estado["values"]["root_module"]["child_modules"][0]["resources"]

        self.comprobar_casos("AVISO_STATE", {
            "falta_uno": lambda e: recursos(e).pop(), "repetido": lambda e: recursos(e).append(recursos(e)[0]),
            "sobra_uno": lambda e: recursos(e).append({**recursos(e)[0], "address": TOPICO}),
            "vacio": lambda e: e.estado["values"].update(root_module={}),
            "sin_salidas": lambda e: e.estado["values"].update(outputs={}),
        })
        self.comprobar_casos("STATE_OUTPUTS", {
            "otra_api": lambda e: e.estado["values"]["outputs"]["id_del_api"].update(value="otra"),
        })

    def test_las_entradas_son_las_del_contrato(self):
        for nombre, valor in {
            "cuenta": "444455556666", "region": "us-east-1", "prefijo": "otro", "laboratorio": True, "limites": {},
            "endpoints_aws": {"sns": "http://127.0.0.1:4566"}, "nombre_de_la_funcion": "otra", "lambda_timeout_s": 60,
        }.items():
            self.comprobar_casos("API_INPUTS", {nombre: lambda e: e.plan["variables"].update({nombre: {"value": valor}})})

    def test_las_salidas_no_cambian(self):
        self.comprobar_casos("AVISO_SALIDAS", {
            "cambia": lambda e: e.plan["output_changes"]["id_del_api"].update(actions=["update"], after="otra"),
            "nueva": lambda e: e.plan["output_changes"].update(nueva={"actions": ["create"], "after": "x"}),
            "ausente": lambda e: e.plan["output_changes"].pop("id_del_api"),
        })

    def test_los_valores_planificados_coinciden_con_los_cambios(self):
        self.comprobar_casos("PLAN_VALORES_INCOHERENTES", {
            "otro_valor": lambda e: e.planificado(TOPICO).update(name="otro"),
            "en_la_raiz": lambda e: e.plan["planned_values"]["root_module"].update(resources=[{"address": "x", "values": {}}]),
        })

    def test_un_secreto_bloquea_sin_mostrarse(self):
        secreto = "postgresql://usuario:canario@db.example/base"
        self.comprobar_casos("SECRET_VALUE", {
            "plan": lambda e: e.planificar(TOPICO, display_name=secreto),
            "estado": lambda e: e.guardado(API).update(description=secreto),
        })

    def test_vigila_las_mismas_alarmas_que_task033(self):
        self.assertEqual(set(ALARMAS), {"5xx", "peticiones"})


if __name__ == "__main__":
    unittest.main()
