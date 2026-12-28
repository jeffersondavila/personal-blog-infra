"""Guarda de la primera creación de `terraform-api` (Task/033, DH-033-9).

Fija los valores del diseño aprobado (`task033-api-gateway-design.md`). Un valor
distinto bloquea: cambiarlo exige otra decisión, no otro expediente.
"""

from __future__ import annotations

import json

from scripts.laboratorio.herramientas import PROVIDER, VERSION_DE_TERRAFORM

from .actualizacion import (
    comprobar_aplicacion,
    entorno_actualizado,
    inventario_de_aplicacion,
    salidas_de_aplicacion,
)
from .plan import identidad_del_contrato, recursos_del_estado, require, sin_secretos

MODULO = "module.api_http."
API = MODULO + "aws_apigatewayv2_api.backend"
INTEGRACION = MODULO + "aws_apigatewayv2_integration.backend"
STAGE = MODULO + "aws_apigatewayv2_stage.principal"
PERMISO = MODULO + "aws_lambda_permission.api"
REGISTRO = MODULO + "aws_cloudwatch_log_group.acceso"

RUTAS = {
    "api": "ANY /api/v1/{proxy+}",
    "login": "POST /api/v1/admin/auth/login",
    "salud": "GET /health",
    "sitemap": "GET /sitemap.xml",
}
LIMITES = {
    "general": {"rafaga": 20, "por_segundo": 10},
    "login": {"rafaga": 5, "por_segundo": 1},
    "auxiliares": {"rafaga": 2, "por_segundo": 1},
}
LIMITE_PROPIO = {"login": "login", "salud": "auxiliares", "sitemap": "auxiliares"}
CAMPOS_DEL_REGISTRO = {
    "peticion": "$context.requestId",
    "fecha": "$context.requestTime",
    "metodo": "$context.httpMethod",
    "ruta": "$context.routeKey",
    "protocolo": "$context.protocol",
    "estado": "$context.status",
    "bytes": "$context.responseLength",
    "latencia_ms": "$context.responseLatency",
    "integracion_ms": "$context.integrationLatency",
    "integracion_estado": "$context.integration.status",
    "integracion_peticion": "$context.integration.requestId",
    "integracion_error": "$context.integrationErrorMessage",
    "error": "$context.error.responseType",
}
ALARMAS = {"5xx": ("5xx", 300, 1, 5), "peticiones": ("Count", 3600, 3, 625)}

SALIDAS = {"endpoint_del_api": None, "id_del_api": None, "nombre_del_stage": "$default"}


def direccion_de_ruta(clave: str) -> str:
    return f'{MODULO}aws_apigatewayv2_route.publicada["{clave}"]'


def direccion_de_alarma(clave: str) -> str:
    return f'{MODULO}aws_cloudwatch_metric_alarm.this["{clave}"]'


#: Lo que solo se conoce al crear, por tipo. Una referencia desconocida se
#: comprueba ademas en la configuracion: el plan no muestra su valor.
COMPUTADOS = {
    "aws_apigatewayv2_api": {"api_endpoint", "arn", "execution_arn", "id"},
    "aws_apigatewayv2_integration": {"api_id", "id", "integration_response_selection_expression"},
    "aws_apigatewayv2_route": {"api_id", "id", "target"},
    "aws_apigatewayv2_stage": {
        "access_log_settings.destination_arn", "api_id", "arn", "default_route_settings.logging_level", "deployment_id",
        "execution_arn", "id", "invoke_url", "route_settings.logging_level",
    },
    "aws_lambda_permission": {"id", "source_arn", "statement_id_prefix"},
    "aws_cloudwatch_log_group": {"arn", "deletion_protection_enabled", "id", "log_group_class", "name_prefix"},
    "aws_cloudwatch_metric_alarm": {"arn", "dimensions", "evaluate_low_sample_count_percentiles", "id"},
}
REFERENCIAS = {
    "aws_apigatewayv2_integration.backend": {"api_id": "aws_apigatewayv2_api.backend.id"},
    "aws_apigatewayv2_route.publicada": {
        "api_id": "aws_apigatewayv2_api.backend.id", "target": "aws_apigatewayv2_integration.backend.id",
    },
    "aws_apigatewayv2_stage.principal": {
        "api_id": "aws_apigatewayv2_api.backend.id",
        "access_log_settings.destination_arn": "aws_cloudwatch_log_group.acceso.arn",
    },
    "aws_lambda_permission.api": {"source_arn": "aws_apigatewayv2_stage.principal.execution_arn"},
    "aws_cloudwatch_metric_alarm.this": {"dimensions": "aws_apigatewayv2_api.backend.id"},
}


def valores_aprobados(contrato: dict, zip_sha256: str) -> dict[str, dict]:
    """Todo lo que el plan declara de cada recurso, salvo lo nulo, lo vacío y las etiquetas."""
    _, region, prefijo, _ = identidad_del_contrato(contrato)
    funcion = salidas_de_aplicacion(contrato, zip_sha256)
    nombre = prefijo + "-api"

    def limite(clave: str) -> dict:
        return {"throttling_burst_limit": LIMITES[clave]["rafaga"], "throttling_rate_limit": LIMITES[clave]["por_segundo"],
                "detailed_metrics_enabled": False, "data_trace_enabled": False}

    recursos = {
        API: {
            "name": nombre, "description": "Puerta de entrada HTTP del backend del blog.", "protocol_type": "HTTP",
            "ip_address_type": "ipv4", "disable_execute_api_endpoint": False,
            "api_key_selection_expression": "$request.header.x-api-key",
            "route_selection_expression": "$request.method $request.path",
        },
        INTEGRACION: {
            "integration_type": "AWS_PROXY", "integration_method": "POST", "connection_type": "INTERNET",
            "integration_uri": funcion["arn_de_invocacion_de_la_funcion"], "payload_format_version": "2.0",
            "timeout_milliseconds": min(contrato["timeout_s"] * 1000, 30000),
        },
        **{direccion_de_ruta(clave): {"route_key": ruta, "authorization_type": "NONE", "api_key_required": False}
           for clave, ruta in RUTAS.items()},
        STAGE: {
            "name": "$default", "auto_deploy": True, "access_log_settings": [{"format": CAMPOS_DEL_REGISTRO}],
            "default_route_settings": [limite("general")],
            "route_settings": [{"route_key": RUTAS[ruta], **limite(clave)} for ruta, clave in LIMITE_PROPIO.items()],
        },
        PERMISO: {
            "statement_id": "PermitirInvocacionDesdeApiGateway", "action": "lambda:InvokeFunction",
            "function_name": funcion["nombre_de_la_funcion"], "principal": "apigateway.amazonaws.com",
        },
        REGISTRO: {"name": "/aws/apigateway/" + nombre, "retention_in_days": 14, "skip_destroy": False},
        **{direccion_de_alarma(clave): {
            "alarm_name": f"{nombre}-{clave}", "namespace": "AWS/ApiGateway", "metric_name": metrica,
            "statistic": "Sum", "period": periodo, "evaluation_periods": puntos, "datapoints_to_alarm": puntos,
            "threshold": umbral, "comparison_operator": "GreaterThanOrEqualToThreshold",
            "treat_missing_data": "notBreaching", "actions_enabled": False,
        } for clave, (metrica, periodo, puntos, umbral) in ALARMAS.items()},
    }
    return {direccion: {"region": region, **valores} for direccion, valores in recursos.items()}


def limpio(valor):
    """Retira lo nulo y lo vacío y ordena los bloques; `False` y 0 son valores y se conservan."""
    if isinstance(valor, dict):
        limpios = {k: limpio(v) for k, v in valor.items()}
        return {k: v for k, v in limpios.items() if v is not None and v != "" and v != [] and v != {}}
    if isinstance(valor, list):
        return sorted((limpio(v) for v in valor), key=lambda v: json.dumps(v, sort_keys=True))
    return valor


def desconocidos(marcas, prefijo: str = "") -> set[str]:
    if isinstance(marcas, dict):
        return set().union(*(desconocidos(v, f"{prefijo}.{k}" if prefijo else k) for k, v in marcas.items()))
    if isinstance(marcas, list):
        return set().union(*(desconocidos(v, prefijo) for v in marcas))
    return {prefijo} if marcas is True else set()


def expresion(expresiones, ruta: str) -> dict:
    for parte in ruta.split("."):
        expresiones = expresiones[0] if isinstance(expresiones, list) else expresiones
        expresiones = expresiones[parte]
    return expresiones


def comprobar_referencias(plan: dict) -> None:
    raiz = plan["configuration"]["root_module"]
    require(not raiz.get("resources") and set(raiz["module_calls"]) == {"api_http"}, "API_CONFIGURACION")
    llamada = raiz["module_calls"]["api_http"]
    require(
        llamada["source"] == "../terraform/modulos/api_http"
        and not any(k in llamada for k in ("count_expression", "for_each_expression"))
        and not llamada["module"].get("module_calls"), "API_CONFIGURACION",
    )
    recursos = {r["address"]: r for r in llamada["module"]["resources"]}
    for direccion, atributos in REFERENCIAS.items():
        for ruta, esperada in atributos.items():
            referencias = set(expresion(recursos[direccion]["expressions"], ruta)["references"])
            require(referencias == {esperada, esperada.rpartition(".")[0]}, f"API_REFERENCIA {direccion} {ruta}")


def comprobar_alta_de_api(plan: dict, estado: dict, aplicacion: dict, contrato: dict, zip_sha256: str) -> None:
    """Exactamente las once altas aprobadas, sobre una función que ya ejecuta el ZIP aprobado."""
    for documento in (plan, estado, aplicacion):
        sin_secretos(documento)
    require(
        plan["format_version"].split(".")[0] == "1" and plan["terraform_version"] == VERSION_DE_TERRAFORM
        and plan["complete"] is True and plan["applyable"] is True and plan["errored"] is False
        and not any(plan.get(k) for k in ("resource_drift", "deferred_changes", "action_invocations")),
        "API_PLAN_INCOMPLETO_O_DRIFT",
    )
    require(not recursos_del_estado(estado), "API_STATE_NO_VACIO")
    if previo := plan.get("prior_state"):
        # Terraform adelanta aqui las salidas que ya puede calcular, aunque el state este vacio.
        require(not recursos_del_estado(previo, salidas_esperadas=SALIDAS), "API_STATE_NO_VACIO")

    funcion = inventario_de_aplicacion(aplicacion, contrato, zip_sha256)
    comprobar_aplicacion(contrato, funcion, zip_sha256, entorno_actualizado(contrato))

    cuenta, region, prefijo, _ = identidad_del_contrato(contrato)
    variables = {k: v.get("value") for k, v in plan["variables"].items()}
    salidas_de_lambda = salidas_de_aplicacion(contrato, zip_sha256)
    require(
        variables["cuenta"] == cuenta and variables["region"] == region and variables["prefijo"] == prefijo
        and variables["laboratorio"] is False and not any((variables.get("endpoints_aws") or {}).values())
        and variables["limites"] == LIMITES
        and all(variables[k] == salidas_de_lambda[k]
                for k in ("nombre_de_la_funcion", "arn_de_invocacion_de_la_funcion", "lambda_timeout_s")),
        "API_INPUTS",
    )
    provider = plan["configuration"]["provider_config"]["aws"]
    require(provider["full_name"] == PROVIDER and provider["name"] == "aws" and not provider.get("alias"), "PROVIDER_CONFIG")
    comprobar_referencias(plan)

    salidas = plan["output_changes"]
    require(
        set(salidas) == SALIDAS.keys() and all(
            c["actions"] == ["create"] and c.get("before") is None and c.get("after") == SALIDAS[k]
            and c.get("after_unknown") is (SALIDAS[k] is None) for k, c in salidas.items()
        ), "API_SALIDAS",
    )

    aprobados = valores_aprobados(contrato, zip_sha256)
    altas = {}
    for recurso in plan["resource_changes"]:
        direccion, cambio = recurso["address"], recurso["change"]
        require(
            recurso["mode"] == "managed" and recurso["provider_name"] == PROVIDER
            and direccion in aprobados and direccion not in altas
            and cambio["actions"] == ["create"] and cambio["before"] is None
            and not any(recurso.get(k) for k in ("previous_address", "deposed"))
            and not cambio.get("importing"), "API_ACCION_O_DIRECCION",
        )
        valores = limpio(cambio["after"])
        etiquetas = valores.pop("tags_all", {})
        require(etiquetas == limpio(variables.get("etiquetas") or {}) or not etiquetas, f"API_ETIQUETAS {direccion}")
        # AWS prefiere que el formato sea un texto; se compara su contenido, no su orden.
        for registro in valores.get("access_log_settings", []):
            registro["format"] = json.loads(registro["format"])
        valores.pop("alarm_description", None)
        require(valores == limpio(aprobados[direccion]), f"API_VALORES {direccion}")
        require(desconocidos(cambio["after_unknown"]) <= COMPUTADOS[recurso["type"]], f"API_DESCONOCIDO {direccion}")
        altas[direccion] = cambio["after"]
    require(altas.keys() == aprobados.keys(), "API_INVENTARIO")
    planificado = plan["planned_values"]["root_module"]
    futuro = {r["address"]: r["values"] for m in planificado["child_modules"] for r in m.get("resources", [])}
    require(not planificado.get("resources") and futuro == altas, "PLAN_VALORES_INCOHERENTES")
