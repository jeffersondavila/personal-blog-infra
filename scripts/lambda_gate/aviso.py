"""Guarda del aviso por correo sobre la API que ya existe (Task/034, DH-034-9).

Admite dos altas, el tópico y su política, y dos cambios, las acciones de las alarmas. Todo lo demás
debe seguir como lo aprobó Task/033 y la API, cerrada: este plan no puede reabrirla.
"""

from __future__ import annotations

from scripts.laboratorio.herramientas import PROVIDER, VERSION_DE_TERRAFORM

from .actualizacion import VERSIONES_DE_ESTADO
from .api import (
    ALARMAS,
    API,
    COMPUTADOS,
    POLITICA_DEL_TOPICO,
    SALIDAS,
    STAGE,
    TOPICO,
    comprobar_entradas_de_api,
    comprobar_etiquetas,
    declarado,
    desconocidos,
    direccion_de_alarma,
    limpio,
    valores_aprobados,
)
from .plan import conjunto_exactamente, identidad_del_contrato, recursos_del_estado, require, sin_secretos

NUEVOS = {TOPICO, POLITICA_DEL_TOPICO}
DE_ALARMA = {direccion_de_alarma(clave) for clave in ALARMAS}
CIERRE = "disable_execute_api_endpoint"


def inventario(estado: dict, existentes: set[str], region: str, versiones) -> dict[str, dict]:
    """Los once recursos de Task/033, con las salidas que les corresponden."""
    modulos = estado["values"].get("root_module", {}).get("child_modules", [])
    api = next((r["values"] for m in modulos for r in m.get("resources", []) if r["address"] == API), None)
    require(api is not None and set(estado["values"].get("outputs", {})) == SALIDAS.keys(), "AVISO_STATE")
    salidas = {**SALIDAS, "id_del_api": api["id"],
               "endpoint_del_api": f"https://{api['id']}.execute-api.{region}.amazonaws.com"}
    recursos = recursos_del_estado(estado, salidas_esperadas=salidas, con_modulos=True, versiones=versiones)
    require(
        conjunto_exactamente([r["address"] for r in recursos], existentes)
        and all(r["mode"] == "managed" and r["provider_name"] == PROVIDER for r in recursos), "AVISO_STATE",
    )
    return {r["address"]: r["values"] for r in recursos}


def admitido_al_leer(direccion: str, clave: str, antes, despues) -> bool:
    """El provider lee como vacío lo que no se declaró, y AWS asigna el despliegue después de crear el stage."""
    return (
        (antes is None and despues in ([], {}))
        or ((direccion, clave) == (API, CIERRE) and (antes, despues) == (False, True))
        or ((direccion, clave) == (STAGE, "deployment_id") and not antes and isinstance(despues, str) and despues != "")
    )


def comprobar_refresh(deriva: list, persistido: dict, previo: dict) -> None:
    vistos = set()
    for recurso in deriva:
        direccion, cambio = recurso["address"], recurso["change"]
        require(
            direccion in persistido and direccion not in vistos and cambio["actions"] == ["update"]
            and not (recurso.get("previous_address") or recurso.get("deposed"))
            and cambio["before"] == persistido[direccion] and cambio["after"] == previo[direccion]
            and not desconocidos(cambio.get("after_unknown") or {}), "AVISO_REFRESH",
        )
        vistos.add(direccion)
        antes, despues = cambio["before"], cambio["after"]
        require(
            all(antes.get(k) == despues.get(k) or admitido_al_leer(direccion, k, antes.get(k), despues.get(k))
                for k in antes.keys() | despues.keys()), "AVISO_REFRESH",
        )
    require(all(persistido[d] == previo[d] for d in persistido.keys() - vistos), "AVISO_REFRESH")


def sin_computados(valores: dict, tipo: str) -> dict:
    """Retira lo que solo se conoce al crear. En un recurso existente ya tiene valor."""
    for ruta in COMPUTADOS[tipo]:
        clave, _, interna = ruta.partition(".")
        if not interna:
            valores.pop(clave, None)
        for bloque in valores.get(clave, []) if interna else ():
            bloque.pop(interna, None)
    # CloudWatch lee como 0 un intervalo de evaluación que no se declaró. Observado en AWS el 2026-12-30.
    if valores.get("evaluation_interval") == 0:
        del valores["evaluation_interval"]
    return valores


def comprobar_aviso(plan: dict, estado: dict, contrato: dict, zip_sha256: str) -> None:
    sin_secretos(plan)
    sin_secretos(estado)
    require(
        plan["format_version"].split(".")[0] == "1" and plan["terraform_version"] == VERSION_DE_TERRAFORM
        and plan["complete"] is True and plan["applyable"] is True and plan["errored"] is False
        and not any(plan.get(k) for k in ("deferred_changes", "action_invocations")), "AVISO_PLAN_INCOMPLETO",
    )
    comprobar_entradas_de_api(plan, contrato, zip_sha256)
    aprobados = valores_aprobados(contrato, zip_sha256)
    existentes = aprobados.keys() - NUEVOS
    region = identidad_del_contrato(contrato)[1]
    persistido = inventario(estado, existentes, region, VERSIONES_DE_ESTADO)
    previo = inventario(plan["prior_state"], existentes, region, {VERSION_DE_TERRAFORM})
    comprobar_refresh(plan.get("resource_drift") or [], persistido, previo)
    require(previo[API][CIERRE] is True, "AVISO_API_NO_CERRADA")

    salidas = plan["output_changes"]
    require(
        set(salidas) == SALIDAS.keys()
        and all(c["actions"] == ["no-op"] and c["before"] == c["after"] for c in salidas.values()), "AVISO_SALIDAS",
    )

    finales = {}
    for recurso in plan["resource_changes"]:
        direccion, cambio = recurso["address"], recurso["change"]
        acciones = ["create"] if direccion in NUEVOS else ["update"] if direccion in DE_ALARMA else ["no-op"]
        require(
            recurso["mode"] == "managed" and recurso["provider_name"] == PROVIDER
            and direccion in aprobados and direccion not in finales
            and cambio["actions"] == acciones and cambio["before"] == previo.get(direccion)
            and not any(recurso.get(k) for k in ("previous_address", "deposed"))
            and not any(cambio.get(k) for k in ("importing", "replace_paths")), "AVISO_ACCION_O_DIRECCION",
        )
        antes, despues = cambio["before"], cambio["after"]
        ocultos = desconocidos(cambio.get("after_unknown") or {})
        if direccion not in NUEVOS:
            distintos = {k for k in antes.keys() | despues.keys() if antes.get(k) != despues.get(k)}
            acciones_de_aviso = {"alarm_actions", "ok_actions"} if direccion in DE_ALARMA else set()
            require(
                ocultos == acciones_de_aviso
                and distintos == (acciones_de_aviso | {"actions_enabled"} if acciones_de_aviso else set()),
                "AVISO_SOLO_LAS_ACCIONES",
            )
        valores = declarado(despues)
        comprobar_etiquetas(valores, plan, direccion)
        tipo = recurso["type"]
        require(sin_computados(valores, tipo) == limpio(aprobados[direccion]), f"API_VALORES {direccion}")
        require(ocultos <= COMPUTADOS[tipo], f"API_DESCONOCIDO {direccion}")
        if direccion in existentes:
            require(
                despues.get("api_id", previo[API]["id"]) == previo[API]["id"]
                and (direccion not in DE_ALARMA or despues["dimensions"] == {"ApiId": previo[API]["id"]}),
                f"AVISO_ENLACES {direccion}",
            )
        finales[direccion] = despues
    require(finales.keys() == aprobados.keys(), "AVISO_INVENTARIO")
    planificado = plan["planned_values"]["root_module"]
    futuro = {r["address"]: r["values"] for m in planificado["child_modules"] for r in m.get("resources", [])}
    require(not planificado.get("resources") and futuro == finales, "PLAN_VALORES_INCOHERENTES")
