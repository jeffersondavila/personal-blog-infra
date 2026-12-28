"""Guardas de solo lectura para el primer plan del root de Lambda."""

from __future__ import annotations

import base64
import json
import re
from urllib.parse import urlsplit

from scripts.laboratorio.herramientas import PROVIDER, VERSION_DE_TERRAFORM
from scripts.terraform_datos.check_plan_h0316 import _sin_secretos

LAMBDA = "module.computo.aws_lambda_function.backend"
LOG = "module.registro.aws_cloudwatch_log_group.funcion"
ROLE = "module.identidad.aws_iam_role.ejecucion"
POLICY = "module.identidad.aws_iam_role_policy.permisos"
RECURSOS = {LAMBDA, LOG, ROLE, POLICY}
LECTURAS = {"data.aws_caller_identity.destino"}
OUTPUTS = {
    "nombre_de_la_funcion", "arn_de_invocacion_de_la_funcion", "lambda_timeout_s",
    "hash_del_codigo_desplegado", "bucket_de_medios", "grupo_de_logs", "rol_de_ejecucion", "parametros",
}
ENI = {
    "ec2:AssignPrivateIpAddresses", "ec2:CreateNetworkInterface", "ec2:DeleteNetworkInterface",
    "ec2:DescribeNetworkInterfaces", "ec2:DescribeSubnets", "ec2:UnassignPrivateIpAddresses",
}
ID_SUBRED = r"subnet-(?:[0-9a-f]{8}|[0-9a-f]{17})"
ID_SG = r"sg-(?:[0-9a-f]{8}|[0-9a-f]{17})"
SECRETO = re.compile(
    r"(?i)(?:postgres(?:ql)?(?:\+\w+)?://[^/\s]*:[^/@\s]+@|"
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:AKIA|ASIA)[0-9A-Z]{16}\b|"
    r"\b(?:gh[pousr]_|github_pat_)[0-9a-z_]{20,})"
)


class GateError(ValueError):
    """Error identificable sin mostrar valores del plan ni del estado."""


def require(value, code: str) -> None:
    if not value:
        raise GateError(code)


def conjunto_exactamente(valores, esperados) -> bool:
    return isinstance(valores, (list, tuple)) and len(valores) == len(esperados) and set(valores) == esperados


def sin_secretos(documento: dict) -> None:
    # Reutiliza la inspección de claves ocultas en prior_state/planned_values.
    _sin_secretos(documento)
    require(not SECRETO.search(json.dumps(documento, ensure_ascii=False)), "SECRET_VALUE")
    # Terraform conserva valores marcados sensitive. Un marcador positivo
    # constituye evidencia de que este contrato no puede demostrar ausencia.
    def visitar(nodo):
        if isinstance(nodo, dict):
            for key, valor in nodo.items():
                if key in {"before_sensitive", "after_sensitive", "sensitive_values", "sensitive"}:
                    require(not hay_booleano_verdadero(valor), "SENSITIVE_VALUE")
                visitar(valor)
        elif isinstance(nodo, list):
            for valor in nodo:
                visitar(valor)

    visitar(documento)


def hay_booleano_verdadero(nodo) -> bool:
    if isinstance(nodo, dict):
        return any(hay_booleano_verdadero(valor) for valor in nodo.values())
    if isinstance(nodo, list):
        return any(hay_booleano_verdadero(valor) for valor in nodo)
    return nodo is True


def identidad_del_contrato(contrato: dict) -> tuple[str, str, str, str]:
    cuenta, region, prefijo, bucket = (contrato[k] for k in ("cuenta", "region", "prefijo", "bucket"))
    require(isinstance(cuenta, str) and re.fullmatch(r"[0-9]{12}", cuenta), "CUENTA")
    require(region == "us-east-2", "REGION")
    require(isinstance(prefijo, str) and re.fullmatch(r"[a-z][a-z0-9-]{1,32}", prefijo), "PREFIJO")
    require(isinstance(bucket, str) and re.fullmatch(r"[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]", bucket), "BUCKET")
    return cuenta, region, prefijo, bucket


def contrato_sql(contrato: dict) -> dict:
    cuenta, region, prefijo, _ = identidad_del_contrato(contrato)
    sql = contrato["sql_de_lambda"]
    require(
        set(sql) == {"arn_del_parametro", "id_endpoint_ssm", "arn_de_clave", "host", "puerto", "base"}
        and sql["arn_del_parametro"] == f"arn:aws:ssm:{region}:{cuenta}:parameter/{prefijo}/datos/blog_app"
        and re.fullmatch(r"vpce-(?:[0-9a-f]{8}|[0-9a-f]{17})", sql["id_endpoint_ssm"])
        and re.fullmatch(rf"arn:aws:kms:{region}:{cuenta}:key/[0-9a-f-]{{36}}", sql["arn_de_clave"])
        and contrato["alias_kms_ssm"] == "alias/aws/ssm"
        and re.fullmatch(rf"[a-z0-9-]+\.[a-z0-9-]+\.{region}\.rds\.amazonaws\.com", sql["host"])
        and sql["puerto"] == 5432 and re.fullmatch(r"[a-z_][a-z0-9_]*", sql["base"]),
        "CONTRATO_SQL",
    )
    return sql


def politica_endpoint_ssm(contrato: dict) -> dict:
    cuenta, region, prefijo, _ = identidad_del_contrato(contrato)
    return {"Version": "2012-10-17", "Statement": [{
        "Sid": "SoloBlogApp", "Effect": "Allow", "Principal": "*", "Action": "ssm:GetParameter",
        "Resource": f"arn:aws:ssm:{region}:{cuenta}:parameter/{prefijo}/datos/blog_app",
        "Condition": {"ArnEquals": {"aws:PrincipalArn": f"arn:aws:iam::{cuenta}:role/{prefijo}-lambda"}},
    }]}


def entorno_aprobado(contrato: dict) -> dict[str, str]:
    _, region, _, bucket = identidad_del_contrato(contrato)
    origen = urlsplit(contrato["origen_del_sitio"])
    require(
        origen.scheme == "https" and origen.hostname and "." in origen.hostname
        and not (origen.username or origen.password or origen.port or origen.path or origen.query or origen.fragment),
        "ORIGEN_DEL_SITIO",
    )
    sql = contrato_sql(contrato)
    size, overflow = (contrato[k] for k in ("pool", "overflow"))
    require(type(size) is int and 1 <= size <= 50 and type(overflow) is int and 0 <= overflow <= 50, "POOL")
    return {
        "BLOG_DATABASE_URL": "postgresql://blog_app@{host}:5432/{base}".format(**sql),
        "BLOG_DATABASE_PARAMETER_ARN": sql["arn_del_parametro"],
        "BLOG_APP_ENV": "production", "BLOG_APP_DEBUG": "false", "BLOG_LOG_FORMAT": "json",
        "BLOG_LOG_LEVEL": "INFO", "BLOG_DATABASE_ECHO": "false", "BLOG_AUTH_COOKIE_SECURE": "true",
        "BLOG_STORAGE_PROVIDER": "s3", "BLOG_STORAGE_BUCKET": bucket, "BLOG_STORAGE_REGION": region,
        "BLOG_PUBLIC_SITE_BASE_URL": contrato["origen_del_sitio"],
        "BLOG_DATABASE_POOL_SIZE": str(size), "BLOG_DATABASE_POOL_MAX_OVERFLOW": str(overflow),
    }


def comprobar_red(contrato: dict, vpc_config: list) -> None:
    subredes = contrato["subredes_privadas"]
    ids = {subred["id"] for subred in subredes}
    sg = contrato["sg_lambda"]
    require(
        len(subredes) == 2 and len(ids) == 2 and len({s["az"] for s in subredes}) == 2
        and all(re.fullmatch(ID_SUBRED, i) for i in ids) and re.fullmatch(ID_SG, sg),
        "RED_DEL_CONTRATO",
    )
    for subred in subredes:
        require(
            subred["vpc"] == contrato["vpc"] and subred["ip_publica"] is False
            and subred["ruta_publica"] is False and subred["gateway_s3"] == contrato["gateway_s3"]
            and re.fullmatch(contrato["region"] + "[a-z]", subred["az"]),
            "SUBRED_PRIVADA",
        )
    require(
        all(re.fullmatch(ID_SG, contrato[k]) for k in ("sg_admin", "sg_rds"))
        and len({sg, contrato["sg_rds"], contrato["sg_admin"]}) == 3
        and re.fullmatch(r"vpc-[0-9a-f]{8}(?:[0-9a-f]{9})?", contrato["vpc"])
        and re.fullmatch(r"vpce-[0-9a-f]{8}(?:[0-9a-f]{9})?", contrato["gateway_s3"]),
        "OWNERSHIP_RED",
    )
    vpc_endpoint = contrato["endpoint_ssm"]
    sql = contrato_sql(contrato)
    sg_ssm = vpc_endpoint["sg"]
    require(
        re.fullmatch(ID_SG, sg_ssm) and sg_ssm not in {sg, contrato["sg_rds"], contrato["sg_admin"]}
        and vpc_endpoint["id"] == sql["id_endpoint_ssm"] and vpc_endpoint["vpc"] == contrato["vpc"]
        and vpc_endpoint["state"] == "available" and vpc_endpoint["type"] == "Interface"
        and vpc_endpoint["service"] == f"com.amazonaws.{contrato['region']}.ssm"
        and vpc_endpoint["private_dns"] is True and vpc_endpoint["ipv4"] is True
        and conjunto_exactamente(vpc_endpoint["subnets"], ids)
        and vpc_endpoint["policy"] == politica_endpoint_ssm(contrato)
        and vpc_endpoint["ingress"] == [["tcp", 443, sg]] and vpc_endpoint["egress"] == [],
        "ENDPOINT_SSM",
    )
    prefix = contrato["prefix_list_s3"]
    require(re.fullmatch(r"pl-[0-9a-f]{8}(?:[0-9a-f]{9})?", prefix), "PREFIX_LIST")
    require(
        contrato["sg_lambda_ingress"] == []
        and sorted(tuple(v) for v in contrato["sg_lambda_egress"]) == sorted([
            ("tcp", 5432, contrato["sg_rds"]), ("tcp", 443, prefix), ("tcp", 443, sg_ssm),
        ])
        and sorted(tuple(v) for v in contrato["sg_rds_ingress"]) == sorted([
            ("tcp", 5432, sg), ("tcp", 5432, contrato["sg_admin"]),
        ])
        and contrato["sg_rds_egress"] == [] and contrato["rds_publico"] is False,
        "REGLAS_VPC",
    )
    require(len(vpc_config) == 1, "LAMBDA_VPC")
    (red,) = vpc_config
    require(
        conjunto_exactamente(red["subnet_ids"], ids) and red["security_group_ids"] == [sg]
        and red["ipv6_allowed_for_dual_stack"] is False,
        "LAMBDA_VPC",
    )


DENEGACIONES_DE_ENTORNO_LAMBDA = {
    "DenegarDescifradoConOtraClave",
    "DenegarDescifradoDelEntornoDeOtraFuncion",
    "DenegarDescifradoDelEntornoDesdeElCodigo",
}


def politica_esperada(cuenta: str, region: str, nombre: str, bucket: str, sql: dict) -> dict:
    servicio = f"ssm.{region}.amazonaws.com"
    funcion = f"arn:aws:lambda:{region}:{cuenta}:function:{nombre}"
    parametro, clave = sql["arn_del_parametro"], sql["arn_de_clave"]
    contexto = "kms:EncryptionContext:PARAMETER_ARN"
    arn_bucket = "arn:aws:s3:::" + bucket
    return {
        "LeerSoloBlogAppPorVpce": (
            "Allow", {"ssm:GetParameter"}, parametro, {"StringEquals": {"aws:SourceVpce": sql["id_endpoint_ssm"]}},
        ),
        "DescifrarSoloBlogAppViaSSM": (
            "Allow", {"kms:Decrypt"}, clave, {"StringEquals": {"kms:ViaService": servicio, contexto: parametro}},
        ),
        "DenegarDescifradoConOtraClave": (
            "Deny", {"kms:Decrypt"}, clave, {"ForAllValues:StringNotEquals": {"kms:ResourceAliases": "alias/aws/lambda"}},
        ),
        "DenegarDescifradoDelEntornoDeOtraFuncion": (
            "Deny", {"kms:Decrypt"}, clave, {"ArnNotEquals": {"kms:EncryptionContext:aws:lambda:FunctionArn": funcion}},
        ),
        "DenegarDescifradoDelEntornoDesdeElCodigo": (
            "Deny", {"kms:Decrypt"}, clave, {"Null": {"lambda:SourceFunctionArn": "false"}},
        ),
        "DenegarDescifradoFueraDeSSM": (
            "Deny", {"kms:Decrypt"}, clave, {"StringNotEquals": {"kms:ViaService": servicio}},
        ),
        "DenegarDescifradoDeOtroParametro": (
            "Deny", {"kms:Decrypt"}, clave, {"StringNotEquals": {contexto: parametro}},
        ),
        "ObjetosDeMedios": ("Allow", {"s3:GetObject", "s3:PutObject", "s3:DeleteObject"}, arn_bucket + "/medios/*", None),
        "SondaDeDisponibilidad": ("Allow", {"s3:ListBucket"}, arn_bucket, {"StringLike": {"s3:prefix": "_readiness/*"}}),
        "EscrituraDeLogs": (
            "Allow", {"logs:CreateLogStream", "logs:PutLogEvents"},
            f"arn:aws:logs:{region}:{cuenta}:log-group:/aws/lambda/{nombre}:log-stream:*", None,
        ),
        "InterfacesDeRedDeLambdaEnVpc": ("Allow", ENI, "*", None),
        "SinApisDeEc2DesdeElCodigo": (
            "Deny", ENI | {"ec2:DetachNetworkInterface"}, "*",
            {"ArnEquals": {"lambda:SourceFunctionArn": funcion}},
        ),
    }


def comprobar_iam(contrato: dict, rol: dict, politica: dict, *, anterior_a_reparacion: bool = False) -> None:
    cuenta, region, prefijo, bucket = identidad_del_contrato(contrato)
    require(rol["name"] == politica["role"] == prefijo + "-lambda" and rol["path"] == "/", "ROL")
    require(politica["name"] == prefijo + "-lambda-permisos", "POLICY_NAME")
    require(not any(rol.get(k) for k in ("permissions_boundary", "managed_policy_arns", "inline_policy")), "ROL_PERMISOS")
    trust = json.loads(rol["assume_role_policy"])
    require(
        trust == {"Version": "2012-10-17", "Statement": [{
            "Sid": "PermitirQueLambdaAsumaElRol", "Effect": "Allow", "Action": "sts:AssumeRole",
            "Principal": {"Service": "lambda.amazonaws.com"},
        }]}, "TRUST",
    )
    document = json.loads(politica["policy"])
    expected = politica_esperada(cuenta, region, prefijo + "-backend", bucket, contrato_sql(contrato))
    if anterior_a_reparacion:
        for sid in DENEGACIONES_DE_ENTORNO_LAMBDA:
            del expected[sid]
        expected["DenegarDescifradoConOtraClave"] = ("Deny", {"kms:Decrypt"}, contrato_sql(contrato)["arn_de_clave"], None)
    statements = document["Statement"]
    require(
        set(document) == {"Version", "Statement"} and document["Version"] == "2012-10-17"
        and len(statements) == len(expected) and {s["Sid"] for s in statements} == expected.keys(),
        "POLICY",
    )
    for item in statements:
        effect, actions, resource, condition = expected[item["Sid"]]
        actual = item["Action"] if isinstance(item["Action"], list) else [item["Action"]]
        target = "NotResource" if item["Sid"] in DENEGACIONES_DE_ENTORNO_LAMBDA else "Resource"
        keys = {"Sid", "Effect", "Action", target} | ({"Condition"} if condition is not None else set())
        require(
            set(item) == keys and item["Effect"] == effect and conjunto_exactamente(actual, actions)
            and item[target] == resource and item.get("Condition") == condition,
            "POLICY_STATEMENT",
        )


def recursos_del_estado(
    estado: dict, *, salidas_esperadas: dict | None = None, con_modulos: bool = False,
    versiones: tuple[str, ...] = (VERSION_DE_TERRAFORM,),
) -> list:
    require(
        estado["format_version"].split(".")[0] == "1" and estado["terraform_version"] in versiones,
        "STATE_FORMAT",
    )
    values = estado["values"]
    require(set(values) <= {"outputs", "root_module"}, "STATE_FORMAT")
    salidas = values.get("outputs", {})
    require(
        isinstance(salidas, dict) and set(salidas) <= (salidas_esperadas or {}).keys()
        and all(not x.get("sensitive") and x["value"] == salidas_esperadas[k] for k, x in salidas.items()),
        "STATE_OUTPUTS",
    )
    root = values.get("root_module", {})
    if con_modulos:
        children = root.get("child_modules", [])
        require(not any(m.get("child_modules") for m in children), "STATE_MODULES")
        return [*root.get("resources", []), *(r for m in children for r in m.get("resources", []))]
    require(not root.get("child_modules"), "STATE_MODULES")
    return root.get("resources", [])


def comprobar_refresh_de_reparacion(plan: dict, estado: dict, previo: dict) -> None:
    """Coteja colecciones vacías y el reflejo de la política administrada aparte."""
    vistos = set()
    for recurso in plan.get("resource_drift", []):
        direccion = recurso["address"]
        require(direccion in {LAMBDA, ROLE, LOG} and direccion not in vistos
                and recurso["provider_name"] == PROVIDER and recurso["mode"] == "managed"
                and not (recurso.get("previous_address") or recurso.get("deposed")), "REPARACION_REFRESH")
        vistos.add(direccion)
        cambio = recurso["change"]
        antes, despues = estado[direccion], previo[direccion]
        require(cambio["actions"] == ["update"] and cambio["before"] == antes and cambio["after"] == despues
                and not hay_booleano_verdadero(cambio.get("after_unknown")), "REPARACION_REFRESH")
        esperados = dict(antes)
        if antes.get("tags") is None and despues.get("tags") == {}:
            esperados["tags"] = {}
        if direccion == LAMBDA and antes.get("layers") is None and despues.get("layers") == []:
            esperados["layers"] = []
        if direccion == ROLE and antes.get("inline_policy") == [] and despues.get("inline_policy"):
            (reflejo,) = despues["inline_policy"]
            policy = estado[POLICY]
            require(set(reflejo) == {"name", "policy"} and reflejo["name"] == policy["name"]
                    and json.loads(reflejo["policy"]) == json.loads(policy["policy"]), "REPARACION_REFRESH")
            esperados["inline_policy"] = [reflejo]
        require(despues == esperados and despues != antes, "REPARACION_REFRESH")
    require(all(estado[k] == previo[k] for k in RECURSOS - vistos), "REPARACION_REFRESH")


def comprobar_entradas(plan: dict, contrato: dict, entorno: dict[str, str]) -> None:
    cuenta, region, prefijo, bucket = identidad_del_contrato(contrato)
    variables = {k: v["value"] for k, v in plan["variables"].items()}
    require(
        variables["cuenta_esperada"] == cuenta and variables["region"] == region and variables["prefijo"] == prefijo
        and variables["laboratorio"] is False and not any(variables.get("endpoints_aws", {}).values())
        and variables["nombre_del_bucket_de_medios"] == bucket
        and variables["arn_del_bucket_de_medios"] == "arn:aws:s3:::" + bucket
        and variables["variables_de_la_aplicacion"] == entorno
        and variables["sql_de_lambda"] == contrato_sql(contrato)
        and not any(variables.get(k) for k in ("parametros", "variables_del_sdk")),
        "INPUTS_DEL_PLAN",
    )


def comprobar_recursos(contrato: dict, recursos: dict, zip_sha256: str, entorno: dict[str, str]) -> None:
    """Valores aprobados de los cuatro recursos, procedan de un plan o de un estado."""
    cuenta, _, prefijo, _ = identidad_del_contrato(contrato)
    app, logs, rol, policy = (recursos[k] for k in (LAMBDA, LOG, ROLE, POLICY))
    name = prefijo + "-backend"
    capacidad = [contrato[k] for k in ("memoria_mb", "timeout_s", "concurrencia")]
    require(
        all(type(v) is int and v > 0 for v in capacidad)
        and [app["memory_size"], app["timeout"], app["reserved_concurrent_executions"]] == capacidad, "D12",
    )
    require(
        app["function_name"] == name and app["role"] == f"arn:aws:iam::{cuenta}:role/{prefijo}-lambda"
        and app["package_type"] == "Zip" and app["runtime"] == "python3.12"
        and app["handler"] == "app.lambda_handler.handler" and app["architectures"] == ["x86_64"]
        and app["source_code_hash"] == base64.b64encode(bytes.fromhex(zip_sha256)).decode("ascii")
        and not any(app.get(k) for k in (
            "layers", "image_uri", "s3_bucket", "s3_key", "s3_object_version", "file_system_config",
            "dead_letter_config", "snap_start", "publish", "code_signing_config_arn", "kms_key_arn",
        )), "ZIP_O_CONFIG_LAMBDA",
    )
    require(app["environment"] == [{"variables": entorno}], "LAMBDA_ENVIRONMENT")
    comprobar_red(contrato, app["vpc_config"])
    require(logs["name"] == "/aws/lambda/" + name and logs["retention_in_days"] == 14, "LOGS")
    comprobar_iam(contrato, rol, policy)


def comprobar_plan(plan: dict, estado: dict, contrato: dict, zip_sha256: str, *, reparacion_iam: bool = False) -> None:
    """Revisa cuatro altas iniciales o la corrección exacta del arranque KMS."""
    sin_secretos(plan)
    sin_secretos(estado)
    require(
        plan["format_version"].split(".")[0] == "1" and plan["terraform_version"] == VERSION_DE_TERRAFORM
        and plan["complete"] is True and plan["applyable"] is True and plan["errored"] is False
        and (reparacion_iam or not plan.get("resource_drift"))
        and not any(plan.get(k) for k in ("deferred_changes", "action_invocations")),
        "PLAN_INCOMPLETO_O_DRIFT",
    )
    if not reparacion_iam:
        require(not recursos_del_estado(estado), "STATE_NO_VACIO")
    cuenta, region, prefijo, bucket = identidad_del_contrato(contrato)
    comprobar_entradas(plan, contrato, entorno_aprobado(contrato))
    salidas = plan["output_changes"]
    require(set(salidas) == OUTPUTS, "OUTPUT_NO_PREVISTO")
    esperadas = {
        "nombre_de_la_funcion": prefijo + "-backend",
        "lambda_timeout_s": contrato["timeout_s"], "bucket_de_medios": bucket,
        "grupo_de_logs": "/aws/lambda/" + prefijo + "-backend",
        "rol_de_ejecucion": prefijo + "-lambda", "parametros": [],
        "hash_del_codigo_desplegado": base64.b64encode(bytes.fromhex(zip_sha256)).decode("ascii"),
    }
    anteriores = {}
    if reparacion_iam:
        arn = f"arn:aws:lambda:{region}:{cuenta}:function:{prefijo}-backend"
        esperadas["arn_de_invocacion_de_la_funcion"] = (
            f"arn:aws:apigateway:{region}:lambda:path/2015-03-31/functions/{arn}/invocations"
        )
        inventarios = []
        for snapshot in (estado, plan["prior_state"]):
            require(set(snapshot["values"]["outputs"]) == OUTPUTS, "STATE_OUTPUTS")
            recursos = recursos_del_estado(snapshot, salidas_esperadas=esperadas, con_modulos=True)
            managed = [r for r in recursos if r["mode"] == "managed"]
            require(conjunto_exactamente([r["address"] for r in managed], RECURSOS)
                    and all(r["provider_name"] == PROVIDER for r in recursos)
                    and all(r["mode"] == "managed"
                            or (r["mode"] == "data" and r["address"] in LECTURAS and r["values"]["account_id"] == cuenta)
                            for r in recursos), "REPARACION_STATE")
            inventarios.append({r["address"]: r["values"] for r in managed})
        anteriores, previo = inventarios
        comprobar_iam(contrato, anteriores[ROLE], anteriores[POLICY], anterior_a_reparacion=True)
        comprobar_refresh_de_reparacion(plan, anteriores, previo)
        anteriores = previo
        require(all(c["actions"] == ["no-op"] and c["before"] == c["after"]
                    and not hay_booleano_verdadero(c.get("after_unknown")) for c in salidas.values()), "OUTPUT_ACCION")
    elif prior := plan.get("prior_state"):
        # Terraform incluye en prior_state una lectura de identidad y outputs
        # evaluables del plan, incluso cuando el state anterior está vacío.
        recursos = recursos_del_estado(prior, salidas_esperadas=esperadas)
        require(
            len(recursos) <= 1 and all(
                r["mode"] == "data" and r["address"] in LECTURAS and r["provider_name"] == PROVIDER
                and r["values"]["account_id"] == cuenta for r in recursos
            ), "STATE_PREVIO_NO_VACIO",
        )
    for key, value in esperadas.items():
        require(salidas[key]["after"] == value, "OUTPUT_INCOHERENTE")
    if not reparacion_iam:
        invoke = salidas["arn_de_invocacion_de_la_funcion"]
        require(invoke.get("after_unknown") is True and invoke.get("after") is None, "OUTPUT_COMPUTADO")
        require(all(c["actions"] == ["create"] and c.get("before") is None for c in salidas.values()), "OUTPUT_ACCION")
    provider = plan["configuration"]["provider_config"]["aws"]
    require(provider["full_name"] == PROVIDER and provider["name"] == "aws" and not provider.get("alias"), "PROVIDER_CONFIG")
    cambios = {}
    for cambio in plan["resource_changes"]:
        direccion = cambio["address"]
        require(cambio["provider_name"] == PROVIDER, "PROVIDER")
        if cambio["mode"] == "data":
            require(direccion in LECTURAS and cambio["change"]["actions"] == ["read"], "LECTURA_NO_PREVISTA")
            continue
        detalle = cambio["change"]
        require(
            cambio["mode"] == "managed" and direccion in RECURSOS and direccion not in cambios
            and not any(cambio.get(k) for k in ("previous_address", "deposed"))
            and not detalle.get("importing"),
            "ACCION_O_DIRECCION_NO_PREVISTA",
        )
        if reparacion_iam:
            before = anteriores[direccion]
            expected = ["update"] if direccion == POLICY else ["no-op"]
            require(detalle["actions"] == expected and detalle["before"] == before
                    and not hay_booleano_verdadero(detalle.get("after_unknown"))
                    and not detalle.get("replace_paths"), "REPARACION_ACCION")
            if direccion == POLICY:
                require(detalle["after"] == {**before, "policy": detalle["after"]["policy"]}
                        and detalle["after"]["policy"] != before["policy"], "REPARACION_SOLO_POLITICA")
            else:
                require(detalle["after"] == before, "REPARACION_SOLO_POLITICA")
        else:
            require(detalle["actions"] == ["create"] and detalle["before"] is None, "ACCION_O_DIRECCION_NO_PREVISTA")
        cambios[direccion] = detalle["after"]
    require(cambios.keys() == RECURSOS, "INVENTARIO_PLAN")
    planned = plan["planned_values"]["root_module"]
    planned_resources = {r["address"]: r["values"] for module in planned["child_modules"]
                         for r in module.get("resources", []) if r["mode"] == "managed"}
    require(not planned.get("resources") or all(r["mode"] == "data" for r in planned["resources"]), "ROOT_RECURSOS")
    require(planned_resources == cambios, "PLAN_VALORES_INCOHERENTES")
    if reparacion_iam:
        # El reflejo de IAM se contrastó con la política anterior. Terraform lo
        # refresca al leer el rol, sin administrarlo a través del recurso rol.
        cambios[ROLE] = {k: v for k, v in cambios[ROLE].items() if k != "inline_policy"}
    comprobar_recursos(contrato, cambios, zip_sha256, entorno_aprobado(contrato))
