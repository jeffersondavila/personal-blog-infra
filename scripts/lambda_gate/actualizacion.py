"""Guarda de la actualización en sitio de la Lambda desplegada (Task/033, DH-033-9).

Admite un solo cambio: el de la función, y dentro de ella solo el ZIP aprobado y
las variables de entorno aprobadas. La fase `api` reutiliza el inventario para
exigir que la función ya esté actualizada antes de publicarla.
"""

from __future__ import annotations

import base64
import json
import re

from scripts.laboratorio.herramientas import PROVIDER, VERSION_DE_TERRAFORM
from scripts.terraform_datos.check_plan_h0316 import CALCULADOS_FUNCION

from .plan import (
    LAMBDA,
    LECTURAS,
    OUTPUTS,
    POLICY,
    RECURSOS,
    ROLE,
    comprobar_entradas,
    comprobar_recursos,
    conjunto_exactamente,
    entorno_aprobado,
    hay_booleano_verdadero,
    identidad_del_contrato,
    recursos_del_estado,
    require,
    sin_secretos,
)

# El state de aplicación lo escribió 1.17.1 en Task/032. La revisión usa el CLI fijado.
VERSIONES_DE_ESTADO = {"1.17.1", VERSION_DE_TERRAFORM}
CODIGO_Y_ENTORNO = {"source_code_hash", "filename", "environment"}
ORIGEN = re.compile(r"https://[a-z0-9-]+(?:\.[a-z0-9-]+)+")


def entorno_actualizado(contrato: dict) -> dict[str, str]:
    """Las variables de Task/032, los 0 saltos de proxy (DH-033-6) y los orígenes del panel, si los hay."""
    entorno = {**entorno_aprobado(contrato), "BLOG_TRUSTED_PROXY_HOP_COUNT": "0"}
    origenes = contrato.get("origenes_del_panel", [])
    require(
        isinstance(origenes, list) and all(isinstance(o, str) and ORIGEN.fullmatch(o) for o in origenes)
        and len(set(origenes)) == len(origenes), "ORIGENES_DEL_PANEL",
    )
    if origenes:
        entorno["BLOG_ADMIN_ALLOWED_ORIGINS"] = ",".join(origenes)
    return entorno


def hash_de_codigo(zip_sha256: str) -> str:
    return base64.b64encode(bytes.fromhex(zip_sha256)).decode("ascii")


def salidas_de_aplicacion(contrato: dict, zip_sha256: str) -> dict:
    cuenta, region, prefijo, bucket = identidad_del_contrato(contrato)
    nombre = prefijo + "-backend"
    return {
        "nombre_de_la_funcion": nombre, "lambda_timeout_s": contrato["timeout_s"], "bucket_de_medios": bucket,
        "grupo_de_logs": "/aws/lambda/" + nombre, "rol_de_ejecucion": prefijo + "-lambda", "parametros": [],
        "hash_del_codigo_desplegado": hash_de_codigo(zip_sha256),
        "arn_de_invocacion_de_la_funcion": (
            f"arn:aws:apigateway:{region}:lambda:path/2015-03-31/functions/"
            f"arn:aws:lambda:{region}:{cuenta}:function:{nombre}/invocations"
        ),
    }


def inventario_de_aplicacion(
    estado: dict, contrato: dict, zip_sha256: str, *, versiones=VERSIONES_DE_ESTADO, zip_de_las_salidas: str | None = None,
) -> dict:
    """Los cuatro recursos de Task/032 con sus salidas, ejecutando exactamente el ZIP indicado.

    `zip_de_las_salidas` solo cambia en `prior_state`: Terraform escribe ahí las
    salidas que ya calculó el plan, junto a los recursos tal como están hoy.
    """
    salidas = salidas_de_aplicacion(contrato, zip_de_las_salidas or zip_sha256)
    require(set(estado["values"]["outputs"]) == OUTPUTS, "APLICACION_SALIDAS")
    recursos = recursos_del_estado(estado, salidas_esperadas=salidas, con_modulos=True, versiones=versiones)
    gestionados = [r for r in recursos if r["mode"] == "managed"]
    require(
        conjunto_exactamente([r["address"] for r in gestionados], RECURSOS)
        and all(r["provider_name"] == PROVIDER for r in recursos)
        and all(r["mode"] == "managed" or (r["address"] in LECTURAS and r["values"]["account_id"] == contrato["cuenta"])
                for r in recursos),
        "APLICACION_INVENTARIO",
    )
    valores = {r["address"]: r["values"] for r in gestionados}
    # `source_code_hash` es lo que Terraform envió; `code_sha256`, lo que Lambda dice que ejecuta.
    funcion = valores[LAMBDA]
    require(funcion["source_code_hash"] == funcion["code_sha256"] == hash_de_codigo(zip_sha256), "APLICACION_ZIP")
    return valores


def es_reflejo(bloques: list, politica: dict) -> bool:
    """Terraform repite en el rol la política que administra aparte. Ninguna otra está permitida."""
    return len(bloques) == 1 and set(bloques[0]) == {"name", "policy"} and bloques[0]["name"] == politica["name"] \
        and json.loads(bloques[0]["policy"]) == json.loads(politica["policy"])


def comprobar_aplicacion(contrato: dict, recursos: dict, zip_sha256: str, entorno: dict[str, str]) -> None:
    rol = dict(recursos[ROLE])
    reflejo = rol.pop("inline_policy", None)
    require(not reflejo or es_reflejo(reflejo, recursos[POLICY]), "ROL_PERMISOS")
    comprobar_recursos(contrato, {**recursos, ROLE: rol}, zip_sha256, entorno)


def comprobar_refresh(deriva: list, persistido: dict, previo: dict) -> None:
    """Admite lo que el provider completa al leer, nunca un cambio hecho fuera de Terraform."""
    vistos = set()
    for recurso in deriva:
        direccion, cambio = recurso["address"], recurso["change"]
        require(
            direccion in RECURSOS and direccion not in vistos and cambio["actions"] == ["update"]
            and not (recurso.get("previous_address") or recurso.get("deposed"))
            and cambio["before"] == persistido[direccion] and cambio["after"] == previo[direccion]
            and not hay_booleano_verdadero(cambio.get("after_unknown")), "ACTUALIZACION_REFRESH",
        )
        vistos.add(direccion)
        antes, despues = cambio["before"], cambio["after"]
        for clave in antes.keys() | despues.keys():
            valores = antes.get(clave), despues.get(clave)
            require(
                valores[0] == valores[1]
                or (clave == "tags" and valores == (None, {}))
                or ((direccion, clave) == (LAMBDA, "layers") and valores == (None, []))
                # El state puede guardar el reflejo de una versión anterior de la misma política.
                or ((direccion, clave) == (ROLE, "inline_policy") and es_reflejo(valores[1], previo[POLICY])
                    and all(b["name"] == previo[POLICY]["name"] for b in valores[0] or [])),
                "ACTUALIZACION_REFRESH",
            )
    require(all(persistido[d] == previo[d] for d in RECURSOS - vistos), "ACTUALIZACION_REFRESH")


def comprobar_actualizacion(plan: dict, estado: dict, contrato: dict, zip_sha256: str) -> None:
    sin_secretos(plan)
    sin_secretos(estado)
    require(
        plan["format_version"].split(".")[0] == "1" and plan["terraform_version"] == VERSION_DE_TERRAFORM
        and plan["complete"] is True and plan["applyable"] is True and plan["errored"] is False
        and not any(plan.get(k) for k in ("deferred_changes", "action_invocations")),
        "ACTUALIZACION_PLAN_INCOMPLETO",
    )
    anterior = contrato["zip_anterior_sha256"]
    require(isinstance(anterior, str) and re.fullmatch(r"[0-9a-f]{64}", anterior), "ZIP_ANTERIOR")
    entorno = entorno_actualizado(contrato)
    comprobar_entradas(plan, contrato, entorno)
    provider = plan["configuration"]["provider_config"]["aws"]
    require(provider["full_name"] == PROVIDER and provider["name"] == "aws" and not provider.get("alias"), "PROVIDER_CONFIG")

    persistido = inventario_de_aplicacion(estado, contrato, anterior)
    previo = inventario_de_aplicacion(
        plan["prior_state"], contrato, anterior, versiones={VERSION_DE_TERRAFORM}, zip_de_las_salidas=zip_sha256,
    )
    comprobar_refresh(plan.get("resource_drift") or [], persistido, previo)

    antes, despues = (salidas_de_aplicacion(contrato, z) for z in (anterior, zip_sha256))
    salidas = plan["output_changes"]
    require(
        set(salidas) == OUTPUTS and all(
            cambio["before"] == antes[k] and cambio["after"] == despues[k]
            and not hay_booleano_verdadero(cambio.get("after_unknown"))
            and cambio["actions"] == (["no-op"] if antes[k] == despues[k] else ["update"])
            for k, cambio in salidas.items()
        ), "ACTUALIZACION_SALIDAS",
    )

    finales = {}
    for recurso in plan["resource_changes"]:
        direccion, cambio = recurso["address"], recurso["change"]
        require(recurso["provider_name"] == PROVIDER, "PROVIDER")
        if recurso["mode"] == "data":
            require(direccion in LECTURAS and cambio["actions"] == ["read"], "LECTURA_NO_PREVISTA")
            continue
        require(
            recurso["mode"] == "managed" and direccion in RECURSOS and direccion not in finales
            and not any(recurso.get(k) for k in ("previous_address", "deposed"))
            and not any(cambio.get(k) for k in ("importing", "replace_paths"))
            and cambio["actions"] == (["update"] if direccion == LAMBDA else ["no-op"])
            and cambio["before"] == previo[direccion], "ACTUALIZACION_ACCION_O_DIRECCION",
        )
        desconocidos = {k for k, v in (cambio.get("after_unknown") or {}).items() if hay_booleano_verdadero(v)}
        distintos = {k for k in cambio["before"].keys() | cambio["after"].keys()
                     if cambio["before"].get(k) != cambio["after"].get(k)}
        if direccion == LAMBDA:
            require(desconocidos <= CALCULADOS_FUNCION and distintos <= CODIGO_Y_ENTORNO | desconocidos,
                    "ACTUALIZACION_SOLO_CODIGO_Y_ENTORNO")
        else:
            require(not desconocidos and not distintos, "ACTUALIZACION_SOLO_LA_FUNCION")
        finales[direccion] = cambio["after"]
    require(finales.keys() == RECURSOS, "ACTUALIZACION_INVENTARIO")
    futuro = {r["address"]: r["values"] for m in plan["planned_values"]["root_module"]["child_modules"]
              for r in m.get("resources", []) if r["mode"] == "managed"}
    require(futuro == finales, "PLAN_VALORES_INCOHERENTES")
    comprobar_aplicacion(contrato, finales, zip_sha256, entorno)
