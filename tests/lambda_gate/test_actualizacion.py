"""Fase `actualizacion-lambda`: solo el ZIP aprobado y las variables aprobadas.

El caso reproduce la forma de un plan de Terraform 1.17.1 obtenido contra Floci:
lo que el provider completa al leer, el reflejo de la política en el rol y las
salidas ya calculadas dentro de `prior_state`.
"""

import copy
import json
import unittest

from scripts.lambda_gate import plan
from scripts.lambda_gate.actualizacion import comprobar_actualizacion, hash_de_codigo, salidas_de_aplicacion
from scripts.laboratorio.herramientas import PROVIDER, VERSION_DE_TERRAFORM
from tests.lambda_gate.test_gate import ADMIN, CUENTA, DIGEST as ANTERIOR, caso_sintetico

NUEVO = "b" * 64
LECTURA = {"address": "data.aws_caller_identity.destino", "mode": "data", "provider_name": PROVIDER,
           "values": {"account_id": CUENTA}}


class Escenario:
    """Tres fotos de los recursos: el state guardado, lo que lee Terraform y el resultado.

    El plan se deriva de ellas, de modo que un defecto siempre llega coherente.
    """

    def __init__(self, origenes=()):
        documento, _, self.contrato = caso_sintetico()
        self.contrato.update(zip_anterior_sha256=ANTERIOR, origenes_del_panel=list(origenes))
        self.variables = {k: v["value"] for k, v in documento["variables"].items()}
        self.configuracion = documento["configuration"]
        self.persistido = {r["address"]: r["change"]["after"] for r in documento["resource_changes"]}
        funcion = self.persistido[plan.LAMBDA]
        funcion.update(code_sha256=funcion["source_code_hash"], filename="/zips/anterior.zip", layers=None,
                       last_modified="2026-11-30T00:00:00.000+0000")
        self.persistido[plan.ROLE]["inline_policy"] = []
        for direccion in (plan.LAMBDA, plan.ROLE, plan.LOG):
            self.persistido[direccion]["tags"] = None

        self.previo = copy.deepcopy(self.persistido)
        self.previo[plan.LAMBDA]["layers"] = []
        politica = self.previo[plan.POLICY]
        self.previo[plan.ROLE]["inline_policy"] = [{"name": politica["name"], "policy": politica["policy"]}]
        for direccion in (plan.LAMBDA, plan.ROLE, plan.LOG):
            self.previo[direccion]["tags"] = {}

        self.final = copy.deepcopy(self.previo)
        entorno = self.final[plan.LAMBDA]["environment"][0]["variables"]
        entorno["BLOG_TRUSTED_PROXY_HOP_COUNT"] = "0"
        if origenes:
            entorno["BLOG_ADMIN_ALLOWED_ORIGINS"] = ",".join(origenes)
        self.variables["variables_de_la_aplicacion"] = dict(entorno)
        self.final[plan.LAMBDA].update(source_code_hash=hash_de_codigo(NUEVO), filename="/zips/nuevo.zip", last_modified=None)

    def foto(self, recursos: dict, zip_de_las_salidas: str) -> dict:
        salidas = salidas_de_aplicacion(self.contrato, zip_de_las_salidas)
        return {"format_version": "1.0", "terraform_version": VERSION_DE_TERRAFORM, "values": {
            "outputs": {k: {"sensitive": False, "value": v} for k, v in salidas.items()},
            "root_module": {"resources": [copy.deepcopy(LECTURA)], "child_modules": [{"resources": [
                {"address": d, "mode": "managed", "provider_name": PROVIDER, "values": copy.deepcopy(v)}
                for d, v in recursos.items()
            ]}]},
        }}

    def plan(self) -> dict:
        antes, despues = (salidas_de_aplicacion(self.contrato, z) for z in (ANTERIOR, NUEVO))

        def cambio(direccion, previo, final, desconocidos):
            return {"address": direccion, "mode": "managed", "provider_name": PROVIDER, "change": {
                "actions": ["no-op"] if previo == final else ["update"], "before": previo, "after": final,
                "after_unknown": desconocidos,
            }}

        calculados = {plan.LAMBDA: {"last_modified": True, "environment": [{"variables": {}}]}}
        return copy.deepcopy({
            "format_version": "1.2", "terraform_version": VERSION_DE_TERRAFORM,
            "complete": True, "applyable": True, "errored": False,
            "variables": {k: {"value": v} for k, v in self.variables.items()}, "configuration": self.configuracion,
            "prior_state": self.foto(self.previo, NUEVO), "planned_values": self.foto(self.final, NUEVO)["values"],
            "output_changes": {k: {
                "actions": ["no-op"] if antes[k] == v else ["update"], "before": antes[k], "after": v, "after_unknown": False,
            } for k, v in despues.items()},
            "resource_changes": [cambio(d, self.previo[d], v, calculados.get(d, {})) for d, v in self.final.items()],
            "resource_drift": [cambio(d, v, self.previo[d], {}) for d, v in self.persistido.items() if v != self.previo[d]],
        })

    def estado(self) -> dict:
        return self.foto(self.persistido, ANTERIOR)

    def comprobar(self, documento: dict | None = None, estado: dict | None = None) -> None:
        comprobar_actualizacion(documento or self.plan(), estado or self.estado(), self.contrato, NUEVO)


def cambio_de(documento: dict, direccion: str) -> dict:
    return next(r for r in documento["resource_changes"] if r["address"] == direccion)


class ActualizacionAprobada(unittest.TestCase):
    def test_admite_el_zip_aprobado_y_los_cero_saltos_de_proxy(self):
        Escenario().comprobar()

    def test_admite_los_origenes_del_panel_que_declara_el_contrato(self):
        Escenario(origenes=("https://panel.example", "https://otro.panel.example")).comprobar()

    def test_admite_un_estado_que_ya_coincide_con_la_lectura(self):
        escenario = Escenario()
        escenario.persistido = copy.deepcopy(escenario.previo)
        self.assertEqual(escenario.plan()["resource_drift"], [])
        escenario.comprobar()

    def test_admite_el_reflejo_anterior_de_la_misma_politica(self):
        """La reparación IAM de Task/032 dejó en el state el reflejo previo a su propio cambio."""
        escenario = Escenario()
        escenario.persistido[plan.ROLE]["inline_policy"] = [{
            "name": escenario.previo[plan.POLICY]["name"], "policy": '{"Version":"2012-10-17","Statement":[]}',
        }]
        escenario.comprobar()

    def test_admite_un_rol_leido_sin_politicas_en_linea(self):
        escenario = Escenario()
        for foto in (escenario.previo, escenario.final):
            foto[plan.ROLE]["inline_policy"] = []
        escenario.comprobar()


class DesviacionesDelCambio(unittest.TestCase):
    def comprobar_bloqueo(self, codigo: str, desviar, **opciones) -> None:
        escenario = Escenario(**opciones)
        desviar(escenario)
        with self.assertRaisesRegex(plan.GateError, f"^{codigo}$"):
            escenario.comprobar()

    def test_de_la_funcion_solo_cambian_el_codigo_y_el_entorno(self):
        for atributo, valor in {
            "memory_size": 1024, "timeout": 60, "reserved_concurrent_executions": 5, "runtime": "python3.13",
            "handler": "otro.handler", "role": f"arn:aws:iam::{CUENTA}:role/otro", "architectures": ["arm64"],
            "layers": ["arn:aws:lambda:us-east-2:111122223333:layer:ajena:1"], "publish": True, "tags": {"nueva": "etiqueta"},
            "vpc_config": [{"subnet_ids": [], "security_group_ids": [ADMIN], "ipv6_allowed_for_dual_stack": False}],
        }.items():
            with self.subTest(atributo=atributo):
                self.comprobar_bloqueo(
                    "ACTUALIZACION_SOLO_CODIGO_Y_ENTORNO", lambda e: e.final[plan.LAMBDA].update({atributo: valor}),
                )

    def test_los_demas_recursos_no_cambian(self):
        for direccion, atributos in {
            plan.ROLE: {"assume_role_policy": "{}"}, plan.POLICY: {"policy": "{}"}, plan.LOG: {"retention_in_days": 1},
        }.items():
            with self.subTest(recurso=direccion):
                self.comprobar_bloqueo("ACTUALIZACION_ACCION_O_DIRECCION", lambda e: e.final[direccion].update(atributos))

    def test_el_codigo_es_exactamente_el_zip_aprobado(self):
        otro = hash_de_codigo("c" * 64)
        self.comprobar_bloqueo("ZIP_O_CONFIG_LAMBDA", lambda e: e.final[plan.LAMBDA].update(source_code_hash=otro))

    def test_la_funcion_desplegada_ejecuta_el_zip_anterior_declarado(self):
        def codigo_cambiado_fuera_de_terraform(escenario):
            for foto in (escenario.persistido, escenario.previo, escenario.final):
                foto[plan.LAMBDA]["code_sha256"] = hash_de_codigo("c" * 64)

        self.comprobar_bloqueo("APLICACION_ZIP", codigo_cambiado_fuera_de_terraform)
        for anterior in (None, "", ANTERIOR.upper(), "corto"):
            with self.subTest(anterior=anterior):
                self.comprobar_bloqueo("ZIP_ANTERIOR", lambda e: e.contrato.update(zip_anterior_sha256=anterior))
        escenario = Escenario()
        documento, estado = escenario.plan(), escenario.estado()
        escenario.contrato["zip_anterior_sha256"] = "c" * 64
        with self.assertRaisesRegex(plan.GateError, "^STATE_OUTPUTS$"):
            escenario.comprobar(documento, estado)

    def test_el_entorno_es_exactamente_el_aprobado(self):
        def variable(nombre, valor, *, tambien_en_la_entrada):
            def desviar(escenario):
                destinos = [escenario.final[plan.LAMBDA]["environment"][0]["variables"]]
                if tambien_en_la_entrada:
                    destinos.append(escenario.variables["variables_de_la_aplicacion"])
                for destino in destinos:
                    destino.pop(nombre, None)
                    if valor is not None:
                        destino[nombre] = valor
            return desviar

        for nombre, valor in (
            ("BLOG_TRUSTED_PROXY_HOP_COUNT", None), ("BLOG_TRUSTED_PROXY_HOP_COUNT", "1"),
            ("BLOG_ADMIN_ALLOWED_ORIGINS", "https://ajeno.example"), ("BLOG_APP_DEBUG", "true"),
            ("BLOG_DATABASE_POOL_SIZE", "5"),
        ):
            for entrada, codigo in ((True, "INPUTS_DEL_PLAN"), (False, "LAMBDA_ENVIRONMENT")):
                with self.subTest(variable=nombre, valor=valor, codigo=codigo):
                    self.comprobar_bloqueo(codigo, variable(nombre, valor, tambien_en_la_entrada=entrada))

    def test_los_origenes_del_panel_son_https_exactos(self):
        for origenes in (
            ["*"], ["http://panel.example"], ["https://panel.example/ruta"], ["https://panel.example:8443"],
            ["https://*.example"], ["https://panel.example", "https://panel.example"], "https://panel.example", None, [5],
        ):
            with self.subTest(origenes=origenes):
                self.comprobar_bloqueo("ORIGENES_DEL_PANEL", lambda e: e.contrato.update(origenes_del_panel=origenes))


class DerivaAntesDeActualizar(unittest.TestCase):
    """Un cambio hecho fuera de Terraform se investiga; no se cuela con el despliegue."""

    def comprobar_bloqueo(self, escenario: Escenario, documento: dict | None = None) -> None:
        with self.assertRaisesRegex(plan.GateError, "^ACTUALIZACION_REFRESH$"):
            escenario.comprobar(documento)

    def test_un_cambio_real_bloquea(self):
        politica_ajena = {"name": "ajena", "policy": "{}"}
        for direccion, atributo, valor in (
            (plan.LAMBDA, "memory_size", 128), (plan.LAMBDA, "layers", ["arn:aws:lambda:us-east-2:111122223333:layer:x:1"]),
            (plan.LAMBDA, "tags", {"ajena": "si"}), (plan.LOG, "retention_in_days", 1),
            # Un vacío en otro atributo no se ha observado nunca: se analiza, no se da por bueno.
            (plan.LAMBDA, "timeouts", {}), (plan.LAMBDA, "file_system_config", []), (plan.ROLE, "layers", []),
            (plan.ROLE, "assume_role_policy", "{}"), (plan.ROLE, "inline_policy", [politica_ajena]),
            (plan.POLICY, "policy", "{}"),
        ):
            with self.subTest(recurso=direccion, atributo=atributo):
                escenario = Escenario()
                escenario.previo[direccion][atributo] = escenario.final[direccion][atributo] = valor
                self.comprobar_bloqueo(escenario)

    def test_una_politica_ajena_junto_al_reflejo_bloquea(self):
        escenario = Escenario()
        for foto in (escenario.previo, escenario.final):
            foto[plan.ROLE]["inline_policy"] = [*foto[plan.ROLE]["inline_policy"], {"name": "ajena", "policy": "{}"}]
        self.comprobar_bloqueo(escenario)

    def test_el_estado_guardaba_una_politica_con_otro_nombre(self):
        escenario = Escenario()
        escenario.persistido[plan.ROLE]["inline_policy"] = [{"name": "ajena", "policy": "{}"}]
        self.comprobar_bloqueo(escenario)

    def test_la_deriva_se_mide_desde_el_estado_revisado_hasta_la_lectura_del_plan(self):
        """Un plan hecho sobre otro estado, u otra lectura, no puede esconder la diferencia."""
        escenario = Escenario()
        documento = escenario.plan()
        escenario.persistido[plan.LAMBDA]["description"] = "cambiada fuera de Terraform"
        self.comprobar_bloqueo(escenario, documento)

        escenario = Escenario()
        deriva = escenario.plan()["resource_drift"]
        for foto in (escenario.previo, escenario.final):
            foto[plan.LAMBDA]["description"] = "cambiada fuera de Terraform"
        self.comprobar_bloqueo(escenario, {**escenario.plan(), "resource_drift": deriva})

    def test_la_deriva_declarada_es_completa_y_no_se_repite(self):
        escenario = Escenario()
        for defecto in ("omitida", "repetida", "ajena", "borrado", "movida", "otro_estado", "desconocido"):
            with self.subTest(defecto=defecto):
                documento = escenario.plan()
                deriva = documento["resource_drift"]
                if defecto == "omitida":
                    deriva.pop()
                elif defecto == "repetida":
                    deriva.append(deriva[0])
                elif defecto == "ajena":
                    deriva.append({**deriva[0], "address": "module.computo.aws_lambda_function.otra"})
                elif defecto == "borrado":
                    deriva[0]["change"]["actions"] = ["delete"]
                elif defecto == "movida":
                    deriva[0]["previous_address"] = "module.computo.aws_lambda_function.otra"
                elif defecto == "otro_estado":
                    deriva[0]["change"]["before"]["description"] = "no es el state revisado"
                else:
                    deriva[0]["change"]["after_unknown"] = {"layers": True}
                self.comprobar_bloqueo(escenario, documento)


class DesviacionesDelPlan(unittest.TestCase):
    def comprobar_bloqueo(self, codigo: str, desviar, *, en_el_estado: bool = False) -> None:
        escenario = Escenario()
        documento, estado = escenario.plan(), escenario.estado()
        desviar(estado if en_el_estado else documento)
        with self.assertRaisesRegex(plan.GateError, f"^{codigo}$"):
            escenario.comprobar(documento, estado)

    def test_el_plan_esta_completo_y_lo_genero_la_version_fijada(self):
        for cambios in (
            {"applyable": False}, {"complete": False}, {"errored": True}, {"deferred_changes": [{}]},
            {"action_invocations": [{}]}, {"terraform_version": "1.0.0"}, {"format_version": "2.0"},
        ):
            with self.subTest(cambios=cambios):
                self.comprobar_bloqueo("ACTUALIZACION_PLAN_INCOMPLETO", lambda d: d.update(cambios))

    def test_solo_una_actualizacion_en_sitio_de_la_funcion(self):
        def en_la_funcion(**cambios):
            return lambda d: cambio_de(d, plan.LAMBDA)["change"].update(cambios)

        def recurso(direccion, **cambios):
            return lambda d: cambio_de(d, direccion).update(cambios)

        for nombre, desviar in {
            "sustitucion": en_la_funcion(actions=["delete", "create"]), "borrado": en_la_funcion(actions=["delete"]),
            "alta": en_la_funcion(actions=["create"]), "ruta_de_sustitucion": en_la_funcion(replace_paths=[["function_name"]]),
            "importacion": en_la_funcion(importing={"id": "prueba-backend"}),
            "otro_punto_de_partida": en_la_funcion(before={"function_name": "otra"}),
            "movida": recurso(plan.LAMBDA, previous_address="module.computo.aws_lambda_function.otra"),
            "depuesta": recurso(plan.LAMBDA, deposed="1234abcd"),
            "ajena": recurso(plan.LOG, address="module.registro.aws_cloudwatch_log_group.otro"),
            "repetida": lambda d: d["resource_changes"].append(cambio_de(d, plan.LOG)),
            "otro_modo": recurso(plan.LOG, mode="ephemeral"),
        }.items():
            with self.subTest(defecto=nombre):
                self.comprobar_bloqueo("ACTUALIZACION_ACCION_O_DIRECCION", desviar)

    def test_un_cambio_escondido_en_un_no_op_bloquea(self):
        for cambios in ({"after": {}}, {"after_unknown": {"arn": True}}):
            with self.subTest(cambios=cambios):
                self.comprobar_bloqueo(
                    "ACTUALIZACION_SOLO_LA_FUNCION", lambda d: cambio_de(d, plan.POLICY)["change"].update(cambios),
                )

    def test_lo_desconocido_se_limita_a_lo_que_calcula_aws(self):
        self.comprobar_bloqueo(
            "ACTUALIZACION_SOLO_CODIGO_Y_ENTORNO",
            lambda d: cambio_de(d, plan.LAMBDA)["change"]["after_unknown"].update(environment=[{"variables": True}]),
        )

    def test_inventario_lecturas_y_provider(self):
        def sin(direccion):
            return lambda d: d["resource_changes"].remove(cambio_de(d, direccion))

        def lectura(**cambios):
            base = {"address": LECTURA["address"], "mode": "data", "provider_name": PROVIDER, "change": {"actions": ["read"]}}
            return lambda d: d["resource_changes"].append({**base, **cambios})

        for codigo, desviar in (
            ("ACTUALIZACION_INVENTARIO", sin(plan.LOG)), ("ACTUALIZACION_INVENTARIO", sin(plan.LAMBDA)),
            ("LECTURA_NO_PREVISTA", lectura(address="data.aws_secretsmanager_secret_version.x")),
            ("LECTURA_NO_PREVISTA", lectura(change={"actions": ["no-op"]})),
            ("PROVIDER", lambda d: cambio_de(d, plan.LAMBDA).update(provider_name="registry.terraform.io/otro/aws")),
            ("PROVIDER_CONFIG", lambda d: d["configuration"]["provider_config"]["aws"].update(alias="otro")),
            ("PROVIDER_CONFIG", lambda d: d["configuration"]["provider_config"]["aws"].update(full_name="otro/aws")),
            ("PROVIDER_CONFIG", lambda d: d["configuration"]["provider_config"]["aws"].update(name="otro")),
            ("PLAN_VALORES_INCOHERENTES",
             lambda d: d["planned_values"]["root_module"]["child_modules"][0]["resources"][0]["values"].update(timeout=60)),
        ):
            with self.subTest(codigo=codigo):
                self.comprobar_bloqueo(codigo, desviar)

    def test_las_entradas_son_las_del_contrato(self):
        for nombre, valor in {
            "cuenta_esperada": "444455556666", "region": "us-east-1", "prefijo": "otro", "laboratorio": True,
            "endpoints_aws": {"lambda": "http://127.0.0.1:4566"}, "nombre_del_bucket_de_medios": "otro",
            "parametros": {"x": "y"}, "variables_del_sdk": {"AWS_ENDPOINT_URL": "http://ajeno.example"},
        }.items():
            with self.subTest(variable=nombre):
                self.comprobar_bloqueo("INPUTS_DEL_PLAN", lambda d: d["variables"].update({nombre: {"value": valor}}))

    def test_de_las_salidas_solo_cambia_el_hash_del_codigo(self):
        def salida(nombre, **cambios):
            return lambda d: d["output_changes"][nombre].update(cambios)

        for nombre, desviar in {
            "otro_valor": salida("lambda_timeout_s", after=60), "otra_accion": salida("lambda_timeout_s", actions=["update"]),
            "otro_punto_de_partida": salida("hash_del_codigo_desplegado", before="otro"),
            "otro_zip": salida("hash_del_codigo_desplegado", after=hash_de_codigo("c" * 64)),
            "desconocida": salida("nombre_de_la_funcion", after_unknown=True),
            "ausente": lambda d: d["output_changes"].pop("parametros"),
            "nueva": lambda d: d["output_changes"].update(nueva={"actions": ["create"], "before": None, "after": "x"}),
        }.items():
            with self.subTest(defecto=nombre):
                self.comprobar_bloqueo("ACTUALIZACION_SALIDAS", desviar)

    def test_el_estado_es_el_de_la_aplicacion_desplegada(self):
        def recursos(estado):
            return estado["values"]["root_module"]["child_modules"][0]["resources"]

        for codigo, desviar in (
            ("STATE_FORMAT", lambda e: e.update(terraform_version="1.0.0")),
            ("STATE_OUTPUTS", lambda e: e["values"]["outputs"]["bucket_de_medios"].update(value="otro")),
            ("STATE_OUTPUTS", lambda e: e["values"]["outputs"]["bucket_de_medios"].update(sensitive=None, value=None)),
            ("APLICACION_SALIDAS", lambda e: e["values"]["outputs"].pop("parametros")),
            ("APLICACION_INVENTARIO", lambda e: recursos(e).pop()),
            ("APLICACION_INVENTARIO", lambda e: recursos(e).append({**recursos(e)[0], "address": "module.x.aws_s3_bucket.y"})),
            ("APLICACION_INVENTARIO", lambda e: recursos(e)[0].update(provider_name="otro/aws")),
            ("APLICACION_INVENTARIO", lambda e: e["values"]["root_module"]["resources"][0]["values"].update(account_id="0")),
            ("APLICACION_INVENTARIO", lambda e: e["values"]["root_module"]["resources"][0].update(address="data.otra.lectura")),
        ):
            with self.subTest(codigo=codigo):
                self.comprobar_bloqueo(codigo, desviar, en_el_estado=True)

    def test_un_secreto_bloquea_sin_mostrarse(self):
        secreto = "postgresql://usuario:canario@db.example/base"

        def politica_con_secreto(documento):
            cambio_de(documento, plan.POLICY)["change"]["before"]["policy"] = secreto

        for codigo, desviar, en_el_estado in (
            ("SECRET_VALUE", politica_con_secreto, False),
            ("SECRET_VALUE", lambda e: e["values"]["outputs"]["bucket_de_medios"].update(value=secreto), True),
            ("SENSITIVE_VALUE", lambda d: cambio_de(d, plan.LOG)["change"].update(after_sensitive={"name": True}), False),
        ):
            with self.subTest(codigo=codigo, en_el_estado=en_el_estado):
                self.comprobar_bloqueo(codigo, desviar, en_el_estado=en_el_estado)


class PermisosDelRol(unittest.TestCase):
    def test_el_rol_ya_desviado_no_se_da_por_bueno(self):
        """Una política gestionada adjunta antes de Task/033 no es deriva, pero tampoco está aprobada."""
        escenario = Escenario()
        for foto in (escenario.persistido, escenario.previo, escenario.final):
            foto[plan.ROLE]["managed_policy_arns"] = ["arn:aws:iam::aws:policy/AdministratorAccess"]
        with self.assertRaisesRegex(plan.GateError, "^ROL_PERMISOS$"):
            escenario.comprobar()

    def test_el_reflejo_corresponde_a_la_politica_aprobada(self):
        escenario = Escenario()
        documento = json.loads(escenario.previo[plan.POLICY]["policy"])
        documento["Statement"][0]["Resource"] = "*"
        for foto in (escenario.persistido, escenario.previo, escenario.final):
            foto[plan.POLICY]["policy"] = json.dumps(documento)
        for foto in (escenario.previo, escenario.final):
            foto[plan.ROLE]["inline_policy"][0]["policy"] = json.dumps(documento)
        with self.assertRaisesRegex(plan.GateError, "^POLICY_STATEMENT$"):
            escenario.comprobar()
