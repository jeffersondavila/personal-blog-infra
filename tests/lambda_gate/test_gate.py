"""Contratos y negativos sintéticos del gate independiente de Lambda."""

import base64
import copy
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.lambda_gate import gate, plan, red
from scripts.laboratorio.herramientas import PROVIDER, VERSION_DE_TERRAFORM

DIGEST = "a" * 64
CUENTA = "111122223333"
SG, RDS, ADMIN = ("sg-" + str(i) * 17 for i in range(1, 4))
SSM_SG, SSM_ID = "sg-" + "6" * 17, "vpce-" + "7" * 17
VPC, ENDPOINT, PREFIX = "vpc-" + "1" * 17, "vpce-" + "2" * 17, "pl-" + "3" * 17
SUBNETS = ["subnet-" + str(i) * 17 for i in (4, 5)]


def contrato():
    config = {
        "cuenta": CUENTA, "region": "us-east-2", "prefijo": "prueba", "bucket": "prueba-medios",
        "origen_del_sitio": "https://prueba.example", "pool": 1, "overflow": 1, "memoria_mb": 512,
        "timeout_s": 30, "concurrencia": 20, "vpc": VPC, "gateway_s3": ENDPOINT, "prefix_list_s3": PREFIX,
        "sg_lambda": SG, "sg_rds": RDS, "sg_admin": ADMIN,
        "sg_lambda_ingress": [], "sg_lambda_egress": [
            ["tcp", 5432, RDS], ["tcp", 443, PREFIX], ["tcp", 443, SSM_SG],
        ],
        "sg_rds_ingress": [["tcp", 5432, SG], ["tcp", 5432, ADMIN]], "sg_rds_egress": [],
        "rds_publico": False,
        "subredes_privadas": [
            {"id": id_, "az": "us-east-2" + az, "vpc": VPC, "ip_publica": False,
             "ruta_publica": False, "gateway_s3": ENDPOINT} for id_, az in zip(SUBNETS, "ab")
        ],
    }
    config["alias_kms_ssm"] = "alias/aws/ssm"
    config["sql_de_lambda"] = {
        "arn_del_parametro": f"arn:aws:ssm:us-east-2:{CUENTA}:parameter/prueba/datos/blog_app",
        "id_endpoint_ssm": SSM_ID, "puerto": 5432, "base": "blog",
        "host": "prueba-postgres.abcdefgh.us-east-2.rds.amazonaws.com",
        "arn_de_clave": f"arn:aws:kms:us-east-2:{CUENTA}:key/00000000-0000-0000-0000-000000000000",
    }
    config["endpoint_ssm"] = {
        "id": SSM_ID, "sg": SSM_SG, "vpc": VPC, "state": "available", "type": "Interface",
        "service": "com.amazonaws.us-east-2.ssm", "private_dns": True, "ipv4": True,
        "subnets": SUBNETS, "policy": plan.politica_endpoint_ssm(config),
        "ingress": [["tcp", 443, SG]], "egress": [],
    }
    return config


def caso_sintetico():
    config = contrato()
    state = {"format_version": "1.0", "terraform_version": VERSION_DE_TERRAFORM, "values": {"outputs": {}}}
    env = plan.entorno_aprobado(config)
    trust = {"Version": "2012-10-17", "Statement": [{"Sid": "PermitirQueLambdaAsumaElRol",
        "Effect": "Allow", "Action": "sts:AssumeRole", "Principal": {"Service": "lambda.amazonaws.com"}}]}
    policy = {"Version": "2012-10-17", "Statement": []}
    for sid, (effect, actions, resource, conditions) in plan.politica_esperada(
        CUENTA, "us-east-2", "prueba-backend", "prueba-medios", config["sql_de_lambda"]
    ).items():
        target = "NotResource" if sid in plan.DENEGACIONES_DE_ENTORNO_LAMBDA else "Resource"
        entry = {"Sid": sid, "Effect": effect, "Action": sorted(actions), target: resource}
        if conditions:
            entry["Condition"] = conditions
        policy["Statement"].append(entry)
    values = {
        plan.LAMBDA: {
            "function_name": "prueba-backend", "role": f"arn:aws:iam::{CUENTA}:role/prueba-lambda",
            "package_type": "Zip", "runtime": "python3.12", "handler": "app.lambda_handler.handler",
            "architectures": ["x86_64"], "source_code_hash": base64.b64encode(bytes.fromhex(DIGEST)).decode(),
            "vpc_config": [{"subnet_ids": SUBNETS, "security_group_ids": [SG], "ipv6_allowed_for_dual_stack": False}],
            "memory_size": 512, "timeout": 30, "reserved_concurrent_executions": 20,
            "environment": [{"variables": env.copy()}],
        },
        plan.LOG: {"name": "/aws/lambda/prueba-backend", "retention_in_days": 14},
        plan.ROLE: {"name": "prueba-lambda", "path": "/", "assume_role_policy": json.dumps(trust)},
        plan.POLICY: {"role": "prueba-lambda", "name": "prueba-lambda-permisos", "policy": json.dumps(policy)},
    }
    variables = {"cuenta_esperada": CUENTA, "region": "us-east-2", "prefijo": "prueba",
                 "laboratorio": False, "nombre_del_bucket_de_medios": "prueba-medios",
                 "arn_del_bucket_de_medios": "arn:aws:s3:::prueba-medios", "variables_de_la_aplicacion": env.copy(),
                 "sql_de_lambda": config["sql_de_lambda"].copy()}
    outputs = {"nombre_de_la_funcion": "prueba-backend", "lambda_timeout_s": 30, "hash_del_codigo_desplegado": values[plan.LAMBDA]["source_code_hash"],
               "arn_de_invocacion_de_la_funcion": None, "bucket_de_medios": "prueba-medios",
               "grupo_de_logs": "/aws/lambda/prueba-backend", "rol_de_ejecucion": "prueba-lambda", "parametros": []}
    documento = {
        "format_version": "1.2", "terraform_version": VERSION_DE_TERRAFORM,
        "complete": True, "applyable": True, "errored": False, "prior_state": copy.deepcopy(state),
        "variables": {k: {"value": v} for k, v in variables.items()},
        "configuration": {"provider_config": {"aws": {"name": "aws", "full_name": PROVIDER}}},
        "output_changes": {k: {"actions": ["create"], "after": v, "after_unknown": v is None} for k, v in outputs.items()},
        "resource_changes": [
            {"mode": "managed", "provider_name": PROVIDER, "address": k,
             "change": {"actions": ["create"], "before": None, "after": v}} for k, v in values.items()
        ],
        "planned_values": {"root_module": {"child_modules": [
            {"resources": [{"mode": "managed", "address": k, "values": v}]} for k, v in values.items()
        ]}},
    }
    return documento, state, config


def caso_de_reparacion_iam():
    doc, state, config = caso_sintetico()
    before = copy.deepcopy(doc["planned_values"]["root_module"])
    resources = [r for module in before["child_modules"] for r in module["resources"]]
    policy = next(r["values"] for r in resources if r["address"] == plan.POLICY)
    original = json.loads(policy["policy"])
    original["Statement"] = [s for s in original["Statement"]
                             if s["Sid"] not in plan.DENEGACIONES_DE_ENTORNO_LAMBDA
                             or s["Sid"] == "DenegarDescifradoConOtraClave"]
    next(s for s in original["Statement"] if s["Sid"] == "DenegarDescifradoConOtraClave").pop("Condition")
    policy["policy"] = json.dumps(original)
    before_values = {r["address"]: r["values"] for r in resources}
    for resource in resources:
        resource["provider_name"] = PROVIDER
    for row in doc["resource_changes"]:
        address, change = row["address"], row["change"]
        change.update(actions=["update"] if address == plan.POLICY else ["no-op"],
                      before=copy.deepcopy(before_values[address]), after_unknown={})
    name = f"arn:aws:lambda:us-east-2:{CUENTA}:function:prueba-backend"
    doc["output_changes"]["arn_de_invocacion_de_la_funcion"]["after"] = (
        f"arn:aws:apigateway:us-east-2:lambda:path/2015-03-31/functions/{name}/invocations"
    )
    for change in doc["output_changes"].values():
        change.update(actions=["no-op"], before=change["after"], after_unknown=False)
    outputs = {k: {"value": change["after"], "sensitive": False} for k, change in doc["output_changes"].items()}
    state["values"] = {"root_module": before, "outputs": outputs}
    doc["prior_state"] = copy.deepcopy(state)
    doc["planned_values"]["outputs"] = copy.deepcopy(outputs)
    return doc, state, config


class PlanLambda(unittest.TestCase):
    def test_kms_solo_excluye_el_cifrado_propio_de_lambda_de_las_denegaciones(self):
        config = contrato()
        expected = plan.politica_esperada(
            CUENTA, "us-east-2", "prueba-backend", "prueba-medios", config["sql_de_lambda"]
        )
        key = config["sql_de_lambda"]["arn_de_clave"]
        self.assertEqual(expected["DenegarDescifradoConOtraClave"], (
            "Deny", {"kms:Decrypt"}, key, {"ForAllValues:StringNotEquals": {"kms:ResourceAliases": "alias/aws/lambda"}},
        ))
        self.assertEqual(expected["DenegarDescifradoDelEntornoDeOtraFuncion"], (
            "Deny", {"kms:Decrypt"}, key, {"ArnNotEquals": {
                "kms:EncryptionContext:aws:lambda:FunctionArn": f"arn:aws:lambda:us-east-2:{CUENTA}:function:prueba-backend",
            }},
        ))
        self.assertEqual(expected["DenegarDescifradoDelEntornoDesdeElCodigo"], (
            "Deny", {"kms:Decrypt"}, key, {"Null": {"lambda:SourceFunctionArn": "false"}},
        ))
        self.assertEqual([sid for sid, (effect, actions, _, _) in expected.items()
                          if effect == "Allow" and "kms:Decrypt" in actions], ["DescifrarSoloBlogAppViaSSM"])

    def test_alta_sintetica_con_subredes_sg_y_iam_exactos(self):
        plan.comprobar_plan(*caso_sintetico(), DIGEST)

    def test_reparacion_solo_admite_la_politica_y_su_estado_exacto(self):
        plan.comprobar_plan(*caso_de_reparacion_iam(), DIGEST, reparacion_iam=True)
        for defecto in ("alta", "cambio_lambda", "otra_politica", "deriva", "estado", "otra_salida", "valor_desconocido"):
            with self.subTest(defecto=defecto):
                doc, state, config = caso_de_reparacion_iam()
                changes = {r["address"]: r["change"] for r in doc["resource_changes"]}
                if defecto == "alta":
                    changes[plan.LOG]["actions"] = ["create"]
                elif defecto == "cambio_lambda":
                    changes[plan.LAMBDA]["after"]["timeout"] = 60
                elif defecto == "otra_politica":
                    changes[plan.POLICY]["after"]["name"] = "politica-de-otro-rol"
                elif defecto == "deriva":
                    doc["resource_drift"] = [{"address": plan.POLICY}]
                elif defecto == "estado":
                    doc["prior_state"]["values"]["root_module"]["child_modules"][0]["resources"][0]["values"]["timeout"] = 60
                elif defecto == "otra_salida":
                    doc["output_changes"]["lambda_timeout_s"]["after"] = 60
                else:
                    changes[plan.POLICY]["after_unknown"] = {"policy": True}
                with self.assertRaises(plan.GateError):
                    plan.comprobar_plan(doc, state, config, DIGEST, reparacion_iam=True)
        with self.assertRaises(plan.GateError):
            plan.comprobar_plan(*caso_de_reparacion_iam(), DIGEST)

    def test_reparacion_coteja_el_reflejo_de_la_politica_inline(self):
        doc, state, config = caso_de_reparacion_iam()
        changes = {r["address"]: r["change"] for r in doc["resource_changes"]}
        state_role = next(r["values"] for m in state["values"]["root_module"]["child_modules"]
                          for r in m["resources"] if r["address"] == plan.ROLE)
        prior_role = next(r["values"] for m in doc["prior_state"]["values"]["root_module"]["child_modules"]
                          for r in m["resources"] if r["address"] == plan.ROLE)
        policy = changes[plan.POLICY]["before"]
        state_role.update(inline_policy=[], tags=None)
        prior_role.update(inline_policy=[{"name": policy["name"], "policy": policy["policy"]}], tags={})
        changes[plan.ROLE].update(before=copy.deepcopy(prior_role), after=copy.deepcopy(prior_role))
        for child in doc["planned_values"]["root_module"]["child_modules"]:
            for resource in child["resources"]:
                if resource["address"] == plan.ROLE:
                    resource["values"] = changes[plan.ROLE]["after"]
        doc["resource_drift"] = [{
            "address": plan.ROLE, "mode": "managed", "provider_name": PROVIDER,
            "change": {"actions": ["update"], "before": copy.deepcopy(state_role), "after": copy.deepcopy(prior_role)},
        }]
        plan.comprobar_plan(doc, state, config, DIGEST, reparacion_iam=True)
        prior_role["inline_policy"][0]["name"] = "otra"
        with self.assertRaisesRegex(plan.GateError, "REPARACION_REFRESH"):
            plan.comprobar_plan(doc, state, config, DIGEST, reparacion_iam=True)

    def test_impide_sustitucion_drift_api_y_red_ajena(self):
        for field, reason in [
            ("deferred_changes", "PLAN_INCOMPLETO_O_DRIFT"), ("resource_drift", "PLAN_INCOMPLETO_O_DRIFT"),
            ("replace", "ACCION_O_DIRECCION_NO_PREVISTA"), ("api", "ACCION_O_DIRECCION_NO_PREVISTA"),
            ("red", "LAMBDA_VPC"), ("egress", "REGLAS_VPC"), ("source", "ZIP_O_CONFIG_LAMBDA"),
        ]:
            with self.subTest(field=field):
                doc, state, config = caso_sintetico()
                change = doc["resource_changes"][0]
                if field in ("deferred_changes", "resource_drift"):
                    doc[field] = [{}]
                elif field == "replace":
                    change["change"]["actions"] = ["delete", "create"]
                elif field == "api":
                    change["address"] = "module.api_http.aws_apigatewayv2_api.prohibida"
                elif field == "red":
                    change["change"]["after"]["vpc_config"][0]["security_group_ids"] = [ADMIN]
                elif field == "egress":
                    config["sg_lambda_egress"].append(["tcp", 443, "0.0.0.0/0"])
                else:
                    change["change"]["after"]["source_code_hash"] = "a"
                with self.assertRaisesRegex(plan.GateError, reason):
                    plan.comprobar_plan(doc, state, config, DIGEST)

    def test_rechaza_secretos_en_plan_entorno_estado_y_outputs(self):
        for location in ("plan", "environment", "estado", "output"):
            with self.subTest(location=location):
                doc, state, config = caso_sintetico()
                if location == "plan":
                    doc["variables"]["ajena"] = {"value": "postgresql://usuario:canario@db.example/base"}
                elif location == "environment":
                    doc["resource_changes"][0]["change"]["after"]["environment"][0]["variables"]["BLOG_DATABASE_URL"] = "canario"
                elif location == "estado":
                    state["values"]["outputs"] = {"otro": {"value": "canario", "sensitive": True}}
                else:
                    doc["output_changes"]["rol_de_ejecucion"]["after"] = "canario"
                with self.assertRaises(plan.GateError) as failure:
                    plan.comprobar_plan(doc, state, config, DIGEST)
                self.assertNotIn("canario", str(failure.exception))

    def test_role_general_y_funcion_sin_deny(self):
        for variant in ("wildcard", "deny"):
            doc, state, config = caso_sintetico()
            entry = doc["resource_changes"][-1]["change"]["after"]
            doc_iam = json.loads(entry["policy"])
            if variant == "wildcard":
                doc_iam["Statement"][0]["Resource"] = "*"
            else:
                doc_iam["Statement"].pop()
            entry["policy"] = json.dumps(doc_iam)
            with self.assertRaisesRegex(plan.GateError, "POLICY"):
                plan.comprobar_plan(doc, state, config, DIGEST)


    def test_falla_si_cambia_el_parametro_o_el_endpoint(self):
        for defecto in ("arn", "vpce", "ssm", "kms"):
            with self.subTest(defecto=defecto):
                doc, state, config = caso_sintetico()
                if defecto == "arn":
                    config["sql_de_lambda"]["arn_del_parametro"] += "_ajeno"
                elif defecto == "vpce":
                    config["endpoint_ssm"]["private_dns"] = False
                elif defecto == "ssm":
                    config["endpoint_ssm"]["policy"]["Statement"][0]["Action"] = "ssm:GetParametersByPath"
                else:
                    item = doc["resource_changes"][-1]["change"]["after"]
                    policy = json.loads(item["policy"])
                    policy["Statement"][1]["Condition"] = {"StringEquals": {"kms:ViaService": "ssm.us-east-2.amazonaws.com"}}
                    item["policy"] = json.dumps(policy)
                with self.assertRaises(plan.GateError):
                    plan.comprobar_plan(doc, state, config, DIGEST)


class PlanDeRed(unittest.TestCase):
    @staticmethod
    def malla():
        config = contrato()
        subnets = {address: {"id": id_, "availability_zone": "us-east-2"+az,
                             "vpc_id": VPC, "map_public_ip_on_launch": False}
                   for address, id_, az in zip(sorted(red.SUBREDES), SUBNETS, "ab")}
        before = {red.VPC: {"id": VPC, "enable_dns_support": True, "enable_dns_hostnames": True},
                  red.SG_LAMBDA: {"id": SG},
                  "module.credenciales_sql.aws_ssm_parameter.blog_app": {
                      "type":"SecureString","name":"/prueba/datos/blog_app","value":"","value_wo_version":1,
                  }, **subnets}
        https = {"ip_protocol": "tcp", "from_port": 443, "to_port": 443}
        new = {
            red.SG: {"name": "prueba-ssm", "vpc_id": VPC},
            red.ENDPOINT: {"vpc_id": VPC, "vpc_endpoint_type": "Interface",
                 "service_name": "com.amazonaws.us-east-2.ssm", "private_dns_enabled": True,
                 "ip_address_type": "ipv4", "subnet_ids": SUBNETS,
                 "policy": json.dumps(plan.politica_endpoint_ssm(config))},
            red.INGRESS: {**https, "referenced_security_group_id": SG},
            red.EGRESS: {**https, "security_group_id": SG},
        }
        def values(resources):
            return {"root_module": {"resources": [{"address": a,"mode":"managed","type":a.split(".")[-2],"values":v}
                                                 for a,v in resources.items()]}}
        state = {"format_version":"1.0","terraform_version":VERSION_DE_TERRAFORM,"values":values(before)}
        edges = {red.INGRESS: "security_group_id", red.EGRESS: "referenced_security_group_id",
                 red.ENDPOINT: "security_group_ids"}
        config_red = [{"address": a.removeprefix("module.red."), "expressions": {
            attr: {"references": ["aws_security_group.endpoint_ssm.id", "aws_security_group.endpoint_ssm"]},
        }} for a,attr in edges.items()]
        tfvars = {"cuentas_permitidas":[CUENTA], "region":"us-east-2", "prefijo":"prueba",
                  "laboratorio":False,"rol_operativo":"PersonalBlogAdministrator"}
        planned = {
            "format_version":"1.2","terraform_version":VERSION_DE_TERRAFORM,"complete":True,
            "applyable":True,"errored":False,"prior_state":copy.deepcopy(state),
            "planned_values":values(before|new),"variables":{k:{"value":v} for k,v in tfvars.items()},
            "output_changes":{red.SSM_ALTA:{"actions":["create"]}},
            "resource_changes":[{"address":a,"mode":"managed","provider_name":PROVIDER,"change":{
                "actions":["create"],"after":v,"before":None,"after_unknown":{edges[a]:True} if a in edges else {},
            }} for a,v in new.items()],
            "configuration":{"root_module":{"module_calls":{"red":{"module":{"resources":config_red}}}}},
        }
        return planned,state,config

    def test_solo_cuatro_altas(self):
        red.comprobar_plan_de_red(*self.malla())

    def test_bloque_de_alarma_vacio_conserva_el_estado_previo(self):
        document, state, config = self.malla()
        alarm = {"address": 'module.alarmas_rds.aws_cloudwatch_metric_alarm.this["cpu"]',
                 "mode": "managed", "type": "aws_cloudwatch_metric_alarm"}
        state["values"]["root_module"]["resources"].append({
            **alarm, "values": {"threshold": 75, "evaluation_window": None},
        })
        changed = {**alarm, "values": {"threshold": 75, "evaluation_window": []}}
        for values in (document["prior_state"]["values"], document["planned_values"]):
            values["root_module"]["resources"].append(changed)
        red.comprobar_plan_de_red(document, state, config)
        changed["values"]["evaluation_window"].append({"calendar": []})
        with self.assertRaisesRegex(plan.GateError, "RED_ESTADO_PREVIO"):
            red.comprobar_plan_de_red(document, state, config)

    def test_refresh_cotejado_no_es_una_accion_del_plan(self):
        document, state, config = self.malla()
        now = datetime.now(timezone.utc)
        previous_rds = {
            "engine": "postgres", "identifier": "prueba-postgres",
            "multi_tenant": None, "latest_restorable_time": (now - timedelta(days=2)).isoformat(),
        }
        refreshed_rds = {
            **previous_rds, "multi_tenant": False,
            "latest_restorable_time": (now - timedelta(minutes=15)).isoformat(),
        }
        previous_gateway = {
            "id": ENDPOINT, "vpc_id": VPC, "owner_id": CUENTA,
            "service_name": "com.amazonaws.us-east-2.s3", "vpc_endpoint_type": "Gateway",
            "prefix_list_id": PREFIX, "route_table_ids": ["rtb-12345678"], "cidr_blocks": ["192.0.2.0/24"],
        }
        refreshed_gateway = {**previous_gateway, "cidr_blocks": ["192.0.2.0/24", "198.51.100.0/24"]}
        config["metadatos_refresh"] = {
            "rds": {**refreshed_rds, "latest_restorable_time": (now - timedelta(minutes=5)).isoformat()},
            "gateway_s3": refreshed_gateway,
        }
        changes = []
        for address, before, after, marks in (
            ("module.base_de_datos.aws_db_instance.this", previous_rds, refreshed_rds, {"password_wo": True}),
            ("module.red.aws_vpc_endpoint.s3", previous_gateway, refreshed_gateway, {}),
        ):
            resource = {"address": address, "type": address.split(".")[-2], "mode": "managed", "provider_name": PROVIDER}
            state["values"]["root_module"]["resources"].append({**resource, "values": before})
            for values in (document["prior_state"]["values"], document["planned_values"]):
                values["root_module"]["resources"].append({**resource, "values": after})
            changes.append({**resource, "change": {
                "actions": ["update"], "before": before, "after": after,
                "before_sensitive": marks, "after_sensitive": marks,
            }})
            document["resource_changes"].append({**resource, "change": {
                "actions": ["no-op"], "before": after, "after": after,
            }})
        document["resource_drift"] = changes
        red.comprobar_plan_de_red(document, state, config)
        config["metadatos_refresh"]["gateway_s3"] = {**refreshed_gateway, "cidr_blocks": ["203.0.113.0/24"]}
        with self.assertRaisesRegex(plan.GateError, "RED_REFRESH_GATEWAY"):
            red.comprobar_plan_de_red(document, state, config)
        config["metadatos_refresh"]["gateway_s3"] = refreshed_gateway
        document["resource_changes"][-1]["change"]["actions"] = ["update"]
        with self.assertRaisesRegex(plan.GateError, "RED_ACCION_AJENA"):
            red.comprobar_plan_de_red(document, state, config)

    def test_metadatos_write_only_del_provider_fijado(self):
        document, state, config = self.malla()
        for values in (state["values"], document["prior_state"]["values"], document["planned_values"]):
            item = next(r for r in values["root_module"]["resources"] if r["address"].endswith(".blog_app"))
            item.update(type="aws_ssm_parameter", sensitive_values={"value": True, "value_wo": True})
        document["resource_changes"].append({
            "address": item["address"], "mode": "managed", "type": "aws_ssm_parameter",
            "provider_name": PROVIDER,
            "change": {
                "actions": ["no-op"], "before": item["values"], "after": item["values"],
                "before_sensitive": item["sensitive_values"], "after_sensitive": item["sensitive_values"],
            },
        })
        module = document["configuration"]["root_module"]
        module["variables"] = {"contrasena_blog_app": {"description": "Efímera", "sensitive": True}}
        module["module_calls"]["credenciales_sql"] = {
            "module": {"variables": copy.deepcopy(module["variables"])},
        }
        state["terraform_version"] = "1.16.2"
        red.comprobar_plan_de_red(document, state, config)

        # Un marcador legítimo no permite un valor persistido.
        item["values"]["value"] = "canario-sintetico"
        with self.assertRaisesRegex(ValueError, "SECRET_IN_PLAN"):
            red.comprobar_plan_de_red(document, state, config)
        item["values"]["value"] = ""
        # Un atributo inesperado sigue siendo un rechazo aunque esté vacío.
        item["sensitive_values"]["otra_credencial"] = True
        with self.assertRaisesRegex(plan.GateError, "SENSITIVE_VALUE"):
            red.comprobar_plan_de_red(document, state, config)

    def test_detecta_valor_ssm_en_estado_crudo(self):
        attrs = {"name": "/prueba/datos/blog_app", "value": "", "value_wo_version": 1}
        state = {"resources": [{"type": "aws_ssm_parameter", "instances": [{"attributes": attrs}]}]}
        red.comprobar_estado_persistido(state)
        attrs["value"] = "canario-sintetico"
        with self.assertRaisesRegex(plan.GateError, "SECRET_IN_PLAN"):
            red.comprobar_estado_persistido(state)

    def test_rechaza_drift_reglas_abiertas_y_rotacion_sql(self):
        for change in ("drift","internet","referencia","rotacion"):
            with self.subTest(change=change):
                document,state,config=self.malla()
                if change=="drift":
                    document["resource_drift"]=[{}]
                elif change=="internet":
                    document["resource_changes"][-1]["change"]["after"]["cidr_ipv4"]="0.0.0.0/0"
                elif change=="referencia":
                    document["configuration"]["root_module"]["module_calls"]["red"]["module"]["resources"][0][
                        "expressions"]["security_group_id"]["references"]=["aws_security_group.admin.id"]
                else:
                    parameter = document["planned_values"]["root_module"]["resources"][2]
                    parameter["values"]["value_wo_version"]=2
                    # Separar el estado previo de planned_values antes de comparar.
                    state["values"]["root_module"]["resources"][2]["values"]={"type":"SecureString",
                       "name":"/prueba/datos/blog_app","value":"","value_wo_version":1}
                with self.assertRaises(plan.GateError):
                    red.comprobar_plan_de_red(document,state,config)


class GateEvidencias(unittest.TestCase):
    def test_no_acepta_manifesto_ajeno_o_json_ambiguo(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            index = root / "evidencias.json"
            index.write_text('{"schema": 1, "schema": 2}', encoding="utf-8")
            with self.assertRaisesRegex(plan.GateError, "MANIFIESTO_NO_REVISADO"):
                gate.verificar_evidencias(root, root, root, DIGEST, exigir_vigencia=False)
            with self.assertRaisesRegex(plan.GateError, "JSON_REPETIDO"):
                gate.verificar_evidencias(root, root, root, gate.sha(index), exigir_vigencia=False)

    def test_faltan_artefactos(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = root / "evidencias.json"
            manifest.write_text(json.dumps({"schema": "personal-blog/lambda-gate-v1", "fuentes": {},
                                            "archivos": {"ajeno.tar": DIGEST}}), encoding="utf-8")
            with patch.object(gate, "huellas_fuente", return_value={}):
                with self.assertRaisesRegex(plan.GateError, "INVENTARIO_DE_DESPLIEGUE"):
                    gate.verificar_evidencias(root, root, root, gate.sha(manifest), exigir_vigencia=False)
