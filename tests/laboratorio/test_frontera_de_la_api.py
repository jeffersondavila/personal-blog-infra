"""Task033 en el laboratorio: que publica la API, que rechaza y como se cierra y se reabre.

Las rutas cerradas deben contestarlas el gateway, no el backend: un 404 del backend significaria que
la peticion llego a ejecutar la Lambda. El backend firma todas sus respuestas con `X-Request-ID`.
"""
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from laboratorio import inventario, laboratorio as lab, verificacion

LOCAL = SimpleNamespace(es_local=True, endpoints={"apigatewayv2": "http://127.0.0.1:4566"})
VALORES = {"id_del_api": "api-lab", "nombre_de_la_funcion": "blog-lab-backend"}
GATEWAY = (404, b'{"message":"Not Found"}', {"Content-Type": "application/json"}, "dns")


def backend(estado=200):
    return (estado, b"{}", {"x-request-id": "abc"}, "dns")


def respuestas(**cambios):
    """Respuesta por ruta: las publicadas llegan al backend y las demas las corta el gateway."""
    publicadas = {ruta for _, ruta in lab.RUTAS_PUBLICADAS_DE_API}
    return lambda **peticion: cambios.get(
        peticion["ruta"], backend(401) if peticion["ruta"] in publicadas else GATEWAY)


class RutasTests(unittest.TestCase):
    def comprobar(self, contestar):
        with patch.object(lab.mod_verificacion, "solicitar_camino_critico", side_effect=contestar) as pedir:
            return lab.comprobar_rutas_de_la_api(LOCAL, VALORES), pedir

    def test_las_aprobadas_llegan_al_backend_y_las_demas_no(self):
        informe, pedir = self.comprobar(respuestas())
        pedidas = {(c.kwargs["metodo"], c.kwargs["ruta"]) for c in pedir.call_args_list}
        self.assertLessEqual({
            ("GET", "/"), ("GET", "/ready"), ("GET", "/docs"), ("GET", "/openapi.json"), ("POST", "/health"),
            ("GET", "/api/v1/admin/auth/me"), ("POST", "/api/v1/admin/auth/login"), ("GET", "/sitemap.xml"),
        }, pedidas)
        self.assertEqual(set(informe["cerradas"].values()), {404})
        self.assertEqual(set(informe["publicadas"]), {"GET /api/v1/admin/auth/me", "POST /api/v1/admin/auth/login",
                                                      "GET /sitemap.xml"})

    def test_una_ruta_cerrada_que_ejecuta_la_lambda_aborta(self):
        for respuesta in (backend(200), backend(404), (200, b"{}", {}, "dns")):
            with self.subTest(respuesta=respuesta), self.assertRaises(lab.ErrorDelLaboratorio):
                self.comprobar(respuestas(**{"/ready": respuesta}))

    def test_una_ruta_publicada_que_no_llega_al_backend_aborta(self):
        with self.assertRaises(lab.ErrorDelLaboratorio):
            self.comprobar(respuestas(**{"/sitemap.xml": GATEWAY}))


#: Segundo plan de `terraform-api` con Floci 2.3.0 (2026-12-27): lo que el provider completa al leer.
DERIVA_OBSERVADA = {
    "aws_apigatewayv2_api.backend": {"tags": {}},
    "aws_apigatewayv2_integration.backend": {"request_parameters": {}, "request_templates": {}},
    **{f'aws_apigatewayv2_route.publicada["{ruta}"]': {"authorization_scopes": [], "request_models": {}}
       for ruta in ("api", "login", "salud", "sitemap")},
    "aws_apigatewayv2_stage.principal": {"stage_variables": {}, "tags": {}},
    "aws_cloudwatch_log_group.acceso": {"tags": {}},
    **{f'aws_cloudwatch_metric_alarm.this["{alarma}"]': {
        "insufficient_data_actions": [], "tags": {}} for alarma in ("5xx", "peticiones")},
}
TOPICO, POLITICA = "aws_sns_topic.avisos", "aws_sns_topic_policy.avisos"
APROBADA = '{"Version": "2012-10-17", "Statement": [{"Sid": "PublicarDesdeLasAlarmasDeLaApi"}]}'
DECLARADO = {"diferencias_toleradas": lab.DIFERENCIAS_DEL_DESTINO_LOCAL_DE_API,
             "drift_tolerado": lab.DRIFT_DEL_DESTINO_LOCAL_DE_API}


def plan_abierto(*, cerrada=False):
    """El segundo plan observado. Cerrada por comando, Terraform lo ve al leer y propone reabrirla."""
    def recurso(nombre, acciones, antes, despues):
        return {"address": "module.api_http." + nombre, "mode": "managed", "type": nombre.split(".")[0],
                "change": {"actions": acciones, "before": antes, "after": despues, "after_unknown": {}}}

    deriva, cambios = [], []
    for nombre, leido in DERIVA_OBSERVADA.items():
        guardado = {"id": nombre, **dict.fromkeys(leido)}
        if nombre == "aws_apigatewayv2_api.backend":
            guardado.update(name="blog-lab-api", ip_address_type="", disable_execute_api_endpoint=False)
            leido = {**leido, "disable_execute_api_endpoint": cerrada}
            deseado = {**guardado, **leido, "ip_address_type": "ipv4", "disable_execute_api_endpoint": False}
            cambios.append(recurso(nombre, ["update"], {**guardado, **leido}, deseado))
        else:
            cambios.append(recurso(nombre, ["no-op"], {**guardado, **leido}, {**guardado, **leido}))
        deriva.append(recurso(nombre, ["update"], guardado, {**guardado, **leido}))
    # El topico nace con la politica por omision; al leer muestra la que se administra aparte.
    topico = {"id": "arn:topico", "arn": "arn:topico", "tags": None, "policy": '{"Statement": []}'}
    leido = {**topico, "tags": {}, "policy": APROBADA}
    deriva.append(recurso(TOPICO, ["update"], topico, leido))
    cambios.append(recurso(TOPICO, ["no-op"], leido, leido))
    politica = {"address": "module.api_http." + POLITICA, "mode": "managed", "type": "aws_sns_topic_policy",
                "values": {"arn": "arn:topico", "policy": APROBADA}}
    return {"resource_changes": cambios, "resource_drift": deriva, "output_changes": {"id_del_api": {"actions": ["no-op"]}},
            "prior_state": {"values": {"root_module": {"child_modules": [{"resources": [politica]}]}}}}


def plan_cerrado():
    return plan_abierto(cerrada=True)


def plan_declarado():
    """Cerrada por comando y declarada cerrada: se ve el cierre al leer, y no se propone reabrirla."""
    plan = plan_cerrado()
    cambio_de(plan, "resource_changes")["after"]["disable_execute_api_endpoint"] = True
    return plan


def cambio_de(plan, seccion, nombre="aws_apigatewayv2_api.backend"):
    return next(r for r in plan[seccion] if r["address"] == "module.api_http." + nombre)["change"]


class SegundoPlanTests(unittest.TestCase):
    """La API converge salvo lo que se vio en el laboratorio, y nada mas."""

    def test_admite_exactamente_lo_observado(self):
        self.assertEqual(inventario.exigir_sin_cambios(2, plan=plan_abierto(), **DECLARADO),
                         {"aws_apigatewayv2_api.ip_address_type": 1})
        informe = inventario.revisar_drift(plan_abierto(), drift_tolerado=lab.DRIFT_DEL_DESTINO_LOCAL_DE_API)
        self.assertEqual(informe, {"module.api_http." + n: sorted(leido)
                                   for n, leido in {**DERIVA_OBSERVADA, TOPICO: ("policy", "tags")}.items()})

    def test_la_politica_del_topico_solo_puede_ser_la_que_administra_el_modulo(self):
        def otra(p): cambio_de(p, "resource_drift", TOPICO)["after"]["policy"] = '{"Statement": [{"Principal": "*"}]}'
        def ilegible(p): cambio_de(p, "resource_drift", TOPICO)["after"]["policy"] = "no-json"
        def sin_recurso(p): p["prior_state"] = {}
        def de_otro_topico(p):
            p["prior_state"]["values"]["root_module"]["child_modules"][0]["resources"][0]["values"]["arn"] = "arn:otro"
        for alterar in (otra, ilegible, sin_recurso, de_otro_topico):
            plan = plan_abierto()
            alterar(plan)
            with self.subTest(caso=alterar.__name__), self.assertRaises(inventario.ErrorDeInventario):
                inventario.exigir_sin_cambios(2, plan=plan, **DECLARADO)
        with self.assertRaises(ValueError):
            inventario.DriftDelDestino(direccion="x", tipo="aws_sns_topic", acciones=("update",),
                                       transiciones=(("name", "refleja_politica_del_topico"),), motivo="m")

    def test_cada_declaracion_es_necesaria(self):
        for omitida in DECLARADO:
            with self.subTest(omitida=omitida), self.assertRaises(inventario.ErrorDeInventario):
                inventario.exigir_sin_cambios(2, plan=plan_abierto(), **{**DECLARADO, omitida: ()})

    def test_otro_valor_en_un_atributo_declarado_aborta(self):
        for nombre, leido in DERIVA_OBSERVADA.items():
            for atributo in leido:
                plan = plan_abierto()
                cambio_de(plan, "resource_drift", nombre)["after"][atributo] = {"ajeno": "si"}
                with self.subTest(recurso=nombre, atributo=atributo), self.assertRaises(inventario.ErrorDeInventario):
                    inventario.exigir_sin_cambios(2, plan=plan, **DECLARADO)


class PlanConLaApiCerradaTests(unittest.TestCase):
    def test_solo_admite_la_diferencia_del_cierre(self):
        inventario.exigir_solo_api_cerrada(plan_cerrado(), **DECLARADO)

    def test_no_depende_de_las_diferencias_del_emulador(self):
        """En un destino que devuelve todo, el cierre es la unica diferencia."""
        plan = plan_cerrado()
        cambio_de(plan, "resource_changes")["before"]["ip_address_type"] = "ipv4"
        for recurso in plan["resource_drift"]:
            cierre = recurso["change"]["after"].get("disable_execute_api_endpoint")
            recurso["change"]["after"] = dict(recurso["change"]["before"])
            if cierre:
                recurso["change"]["after"]["disable_execute_api_endpoint"] = True
        plan["resource_drift"] = plan["resource_drift"][:1]
        inventario.exigir_solo_api_cerrada(plan)

    def test_cualquier_otra_diferencia_aborta(self):
        def otro_atributo(p): cambio_de(p, "resource_changes")["after"]["name"] = "otro"
        def al_reves(p):
            c = cambio_de(p, "resource_changes"); c["before"], c["after"] = c["after"], c["before"]
        def reemplazo(p): cambio_de(p, "resource_changes")["actions"] = ["delete", "create"]
        def otro_recurso(p): cambio_de(p, "resource_changes", "aws_apigatewayv2_stage.principal").update(
            actions=["update"], after={"auto_deploy": False})
        def sin_reapertura(p): cambio_de(p, "resource_changes")["after"]["disable_execute_api_endpoint"] = True
        def sin_cierre(p): cambio_de(p, "resource_drift")["after"]["disable_execute_api_endpoint"] = False
        def sin_deriva(p): p["resource_drift"] = []
        def drift_ajeno(p): p["resource_drift"].append({**p["resource_drift"][0], "address": "module.api_http.otro"})
        def drift_de_otro_atributo(p): cambio_de(p, "resource_drift")["after"]["name"] = "otro"
        def salida(p): p["output_changes"]["id_del_api"]["actions"] = ["update"]
        def diferido(p): p["deferred_changes"] = [{}]
        for alterar in (otro_atributo, al_reves, reemplazo, otro_recurso, sin_reapertura, sin_cierre, sin_deriva,
                        drift_ajeno, drift_de_otro_atributo, salida, diferido):
            plan = plan_cerrado()
            alterar(plan)
            with self.subTest(caso=alterar.__name__), self.assertRaises(inventario.ErrorDeInventario):
                inventario.exigir_solo_api_cerrada(plan, **DECLARADO)

    def test_declarada_cerrada_no_se_reabre(self):
        inventario.exigir_api_cerrada_declarada(plan_declarado(), **DECLARADO)
        for ajeno in (plan_cerrado(), plan_abierto()):
            with self.assertRaises(inventario.ErrorDeInventario):
                inventario.exigir_api_cerrada_declarada(ajeno, **DECLARADO)

    def test_declarada_cerrada_no_admite_otra_diferencia(self):
        def otro_atributo(p): cambio_de(p, "resource_changes")["after"]["name"] = "otro"
        def otro_recurso(p): cambio_de(p, "resource_changes", "aws_apigatewayv2_stage.principal").update(
            actions=["update"], after={"auto_deploy": False})
        def sin_deriva(p): p["resource_drift"] = []
        def salida(p): p["output_changes"]["id_del_api"]["actions"] = ["update"]
        for alterar in (otro_atributo, otro_recurso, sin_deriva, salida):
            plan = plan_declarado()
            alterar(plan)
            with self.subTest(caso=alterar.__name__), self.assertRaises(inventario.ErrorDeInventario):
                inventario.exigir_api_cerrada_declarada(plan, **DECLARADO)

    def test_una_api_abierta_no_pasa_por_cerrada(self):
        with self.assertRaises(inventario.ErrorDeInventario):
            inventario.exigir_solo_api_cerrada(plan_abierto(), **DECLARADO)


class CierreYReaperturaTests(unittest.TestCase):
    """La reversion de emergencia del runbook, en orden: cerrar, comprobar, ver el plan y reabrir."""

    def ensayar(self, *, cerrada=GATEWAY, reabierta=backend(), plan=None, declarado=None, plan_final=None, destino=LOCAL):
        self.pasos = []
        self.cerrada = False

        def fijar(_, *, id_api, cerrada, **resto):
            self.pasos.append("cerrar" if cerrada else "reabrir")
            self.assertEqual(id_api, "api-lab")
            self.cerrada = cerrada

        def pedir(**peticion):
            self.pasos.append("pedir /health")
            return cerrada if self.cerrada else reabierta

        def planificar(*_, api_cerrada=False):
            self.pasos.append("plan declarada cerrada" if api_cerrada else "plan")
            if api_cerrada:
                return 2, declarado or plan_declarado()
            return 2, (plan or plan_cerrado()) if self.cerrada else (plan_final or plan_abierto())

        with patch.object(lab.mod_verificacion, "fijar_cierre_de_la_api", side_effect=fijar), \
             patch.object(lab.mod_verificacion, "solicitar_camino_critico", side_effect=pedir), \
             patch.object(lab, "segundo_plan_de_api", side_effect=planificar):
            return lab.ensayar_cierre_y_reapertura(Path("terraform.exe"), destino, VALORES)

    def test_cierra_comprueba_y_reabre(self):
        informe = self.ensayar()
        self.assertEqual(self.pasos, ["cerrar", "pedir /health", "plan", "plan declarada cerrada", "reabrir", "pedir /health", "plan"])
        self.assertEqual((informe["cerrada"], informe["reabierta"]), (404, 200))

    def test_una_api_que_sigue_respondiendo_no_esta_cerrada(self):
        for respuesta in (backend(200), backend(503)):
            with self.subTest(respuesta=respuesta), self.assertRaises(lab.ErrorDelLaboratorio):
                self.ensayar(cerrada=respuesta)

    def test_otra_diferencia_en_el_plan_detiene_el_ensayo(self):
        plan = plan_cerrado()
        cambio_de(plan, "resource_changes")["after"]["name"] = "otro"
        with self.assertRaises(inventario.ErrorDeInventario):
            self.ensayar(plan=plan)

    def test_un_plan_que_la_reabre_aunque_se_declare_cerrada_detiene_el_ensayo(self):
        with self.assertRaises(inventario.ErrorDeInventario):
            self.ensayar(declarado=plan_cerrado())

    def test_una_reapertura_que_no_responde_o_no_converge_aborta(self):
        with self.assertRaises(lab.ErrorDelLaboratorio):
            self.ensayar(reabierta=GATEWAY)
        with self.assertRaises(inventario.ErrorDeInventario):
            self.ensayar(plan_final=plan_cerrado())

    def test_solo_se_ensaya_en_el_laboratorio(self):
        with self.assertRaises(lab.ErrorDelLaboratorio):
            self.ensayar(destino=SimpleNamespace(es_local=False))
        self.assertEqual(self.pasos, [])


class OperacionesDeLaApiTests(unittest.TestCase):
    COMUN = {"clave_aws": "test", "secreto": "test"}

    def test_el_cierre_solo_cambia_el_endpoint_y_se_vuelve_a_leer(self):
        for pedido in (True, False):
            with self.subTest(cerrada=pedido), patch.object(verificacion, "cliente") as crear:
                crear.return_value.llamar.side_effect = [
                    (200, b"{}"), (200, json.dumps({"disableExecuteApiEndpoint": pedido}).encode())]
                verificacion.fijar_cierre_de_la_api(LOCAL, id_api="api-lab", cerrada=pedido, **self.COMUN)
                escritura, lectura = (c.kwargs for c in crear.return_value.llamar.call_args_list)
                self.assertEqual((escritura["metodo"], escritura["ruta"]), ("PATCH", "/v2/apis/api-lab"))
                self.assertEqual(json.loads(escritura["cuerpo"]), {"disableExecuteApiEndpoint": pedido})
                self.assertEqual((lectura["metodo"], lectura["ruta"]), ("GET", "/v2/apis/api-lab"))

    def test_un_cierre_que_no_se_puede_leer_no_se_da_por_hecho(self):
        for secuencia in ([(403, b"{}")], [(200, b"{}"), (500, b"{}")], [(200, b"{}"), (200, b"no-json")],
                          [(200, b"{}"), (200, b"{}")],
                          [(200, b"{}"), (200, b'{"disableExecuteApiEndpoint": false}')]):
            with self.subTest(secuencia=secuencia), patch.object(verificacion, "cliente") as crear:
                crear.return_value.llamar.side_effect = secuencia
                with self.assertRaises(verificacion.ErrorDeVerificacion):
                    verificacion.fijar_cierre_de_la_api(LOCAL, id_api="api-lab", cerrada=True, **self.COMUN)

    def test_el_registro_las_alarmas_y_el_topico_tambien_son_restos_de_la_api(self):
        vacio = {"apis_presentes": [], "grupos_de_logs": [], "alarmas_presentes": [], "topicos_presentes": []}
        for sonda, resto in (("apis_presentes", "blog-lab-api"), ("grupos_de_logs", "/aws/apigateway/blog-lab-api"),
                             ("alarmas_presentes", "blog-lab-api-5xx"), ("topicos_presentes", "blog-lab-api-avisos")):
            with self.subTest(sonda=sonda), patch.multiple(
                verificacion, **{n: (lambda *a, _v=v, **k: _v) for n, v in {**vacio, sonda: [resto]}.items()}
            ):
                self.assertEqual(verificacion.restos_de_la_api(LOCAL, prefijo="blog-lab", **self.COMUN), [resto])

    def test_los_topicos_se_reconocen_por_su_nombre(self):
        arn = "arn:aws:sns:us-east-1:000000000000:"
        xml = "<ListTopicsResponse><ListTopicsResult><Topics>" + "".join(
            f"<member><TopicArn>{arn}{n}</TopicArn></member>" for n in ("blog-lab-api-avisos", "otro-blog-lab-api")
        ) + "</Topics></ListTopicsResult></ListTopicsResponse>"
        for respuesta, esperado in (((200, xml.encode()), ["blog-lab-api-avisos"]),
                                    ((200, b"<ListTopicsResult><Topics/></ListTopicsResult>"), [])):
            with patch.object(verificacion, "cliente") as crear:
                crear.return_value.llamar.return_value = respuesta
                self.assertEqual(verificacion.topicos_presentes(LOCAL, prefijo="blog-lab", **self.COMUN), esperado)
        siguiente = xml.replace("</Topics>", "</Topics><NextToken>mas</NextToken>").encode()
        for respuesta in ((403, b""), (200, b"<html>"), (200, siguiente)):
            with self.subTest(respuesta=respuesta), patch.object(verificacion, "cliente") as crear:
                crear.return_value.llamar.return_value = respuesta
                with self.assertRaises(verificacion.ErrorDeVerificacion):
                    verificacion.topicos_presentes(LOCAL, prefijo="blog-lab", **self.COMUN)

    def test_no_poder_leer_los_grupos_no_demuestra_su_ausencia(self):
        with patch.object(verificacion, "cliente") as crear:
            crear.return_value.json_de_servicio.return_value = (500, {})
            with self.assertRaises(verificacion.ErrorDeVerificacion):
                verificacion.grupos_de_logs(LOCAL, prefijo="/aws/apigateway/blog-lab", **self.COMUN)


if __name__ == "__main__":
    unittest.main()
