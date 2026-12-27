"""Guarda del plan de red DH-032-2 en el root propietario terraform-datos."""

import json
import re
from copy import deepcopy
from datetime import datetime, timezone

from scripts.laboratorio.herramientas import PROVIDER, VERSION_DE_TERRAFORM
from scripts.terraform_datos.check_plan_alarmas import NUEVOS as ALARMAS_RDS
from scripts.terraform_datos.check_plan_h0316 import EFIMERAS
from scripts.terraform_datos.check_plan_refresh_instancia import instante_movil

from .plan import (
    ID_SG,
    ID_SUBRED,
    conjunto_exactamente,
    hay_booleano_verdadero,
    identidad_del_contrato,
    politica_endpoint_ssm,
    require,
    sin_secretos,
)

SG = "module.red.aws_security_group.endpoint_ssm"
INGRESS = "module.red.aws_vpc_security_group_ingress_rule.ssm_desde_lambda"
EGRESS = "module.red.aws_vpc_security_group_egress_rule.lambda_a_ssm"
ENDPOINT = "module.red.aws_vpc_endpoint.ssm"
NUEVOS = {SG, INGRESS, EGRESS, ENDPOINT}
VPC = "module.red.aws_vpc.this"
SG_LAMBDA = "module.red.aws_security_group.lambda"
SUBREDES = {'module.red.aws_subnet.privada["a"]', 'module.red.aws_subnet.privada["b"]'}
SSM_ALTA = "endpoint_ssm_de_lambda"
RDS = "module.base_de_datos.aws_db_instance.this"
GATEWAY_S3 = "module.red.aws_vpc_endpoint.s3"
# El state v4 de Task031 fue escrito con 1.16.2. La revisión usa el CLI fijado.
VERSIONES_DE_ESTADO = {"1.16.2", "1.16.7", VERSION_DE_TERRAFORM}
CAMPOS_SSM = {"value": (None, ""), "value_wo": (None,)}
CAMPOS_DE_CUSTODIA = {
    RDS: {"password": (None,), "password_wo": (None,)},
    "module.base_de_datos.aws_ssm_parameter.contrasena_master": CAMPOS_SSM,
    "module.credenciales_sql.aws_ssm_parameter.blog_app": CAMPOS_SSM,
    "module.credenciales_sql.aws_ssm_parameter.blog_migrate": CAMPOS_SSM,
}


def separar_marcas_de_esquema(recurso: dict) -> None:
    campos = CAMPOS_DE_CUSTODIA.get(recurso["address"])
    if campos is None or recurso.get("mode") != "managed":
        return
    tipo = recurso["address"].split(".")[-2]
    require(recurso.get("type") == tipo, "RED_CUSTODIA_TIPO")
    cambio = recurso.get("change", {})
    for atributos, marcas in (
        (recurso.get("values"), recurso.get("sensitive_values")),
        (cambio.get("before"), cambio.get("before_sensitive")),
        (cambio.get("after"), cambio.get("after_sensitive")),
    ):
        if not isinstance(atributos, dict) or not isinstance(marcas, dict):
            continue
        for campo, vacios in campos.items():
            if marcas.get(campo) is True:
                require(atributos.get(campo) in vacios, "SECRET_IN_PLAN")
                del marcas[campo]


def separar_declaraciones(modulo: dict, esperadas: tuple[str, ...]) -> None:
    for nombre in esperadas:
        declaracion = modulo.get("variables", {}).get(nombre, {})
        if declaracion.get("sensitive") is True:
            # terraform show registra la declaración de tipo, sin valor efímero.
            require(set(declaracion) <= {"description", "sensitive"}, "RED_CUSTODIA_DECLARACION")
            del declaracion["sensitive"]


def sin_secretos_de_red(documento: dict) -> None:
    # La copia retira solo marcadores de esquema comprobados sin cambiar valores.
    # El plan y el estado originales se usan para verificar acciones e inventario.
    inspeccion = deepcopy(documento)
    for atributos in (inspeccion.get("values"), inspeccion.get("planned_values"),
                      inspeccion.get("prior_state", {}).get("values")):
        if atributos:
            for recurso in recursos_gestionados(atributos["root_module"]).values():
                separar_marcas_de_esquema(recurso)
    for lista in ("resource_changes", "resource_drift"):
        for recurso in inspeccion.get(lista, []):
            if "address" in recurso:
                separar_marcas_de_esquema(recurso)
    raiz = inspeccion.get("configuration", {}).get("root_module", {})
    separar_declaraciones(raiz, EFIMERAS)
    llamadas = raiz.get("module_calls", {})
    separar_declaraciones(llamadas.get("base_de_datos", {}).get("module", {}), EFIMERAS[:1])
    separar_declaraciones(llamadas.get("credenciales_sql", {}).get("module", {}), EFIMERAS[1:])
    sin_secretos(inspeccion)


def comprobar_estado_persistido(estado: dict) -> None:
    sin_secretos(estado)
    for recurso in estado["resources"]:
        if recurso["type"] == "aws_ssm_parameter":
            for instancia in recurso["instances"]:
                require(instancia["attributes"].get("value") in (None, ""), "SECRET_IN_PLAN")


def recursos_gestionados(modulo: dict) -> dict:
    entries = {}
    for item in modulo.get("resources", []):
        if item["mode"] == "managed":
            require(item["address"] not in entries, "RED_STATE_DUPLICADO")
            entries[item["address"]] = item
    for child in modulo.get("child_modules", []):
        items = recursos_gestionados(child)
        require(not entries.keys() & items.keys(), "RED_STATE_DUPLICADO")
        entries.update(items)
    return entries


def gestionados(modulo: dict) -> dict:
    return {address: res["values"] for address, res in recursos_gestionados(modulo).items()}


def estado_equivalente(address: str, anterior: dict, refrescado: dict) -> bool:
    if address in ALARMAS_RDS and anterior.get("evaluation_window") is None:
        # El bloque opcional ausente aparece vacío en el state de Terraform actualizado.
        return refrescado == anterior or refrescado == {**anterior, "evaluation_window": []}
    return anterior == refrescado


def comprobar_refresh(plan: dict, anteriores: dict, previo: dict, contrato: dict) -> None:
    """Contrasta los atributos calculados con las lecturas de RDS y EC2 del expediente."""
    deriva = plan.get("resource_drift") or []
    direcciones = {entrada.get("address") for entrada in deriva}
    require(len(direcciones) == len(deriva) and direcciones <= {RDS, GATEWAY_S3}
            and anteriores.keys() == previo.keys(), "RED_REFRESH_INESPERADO")
    require(all(estado_equivalente(a, anteriores[a], previo[a]) for a in anteriores.keys() - direcciones),
            "RED_ESTADO_PREVIO")
    if not deriva:
        return
    meta = contrato["metadatos_refresh"]
    for entrada in deriva:
        address, cambio = entrada["address"], entrada["change"]
        antes, despues = cambio["before"], cambio["after"]
        require(
            entrada["mode"] == "managed" and entrada["type"] == address.split(".")[-2]
            and entrada["provider_name"] == PROVIDER and not (entrada.get("previous_address") or entrada.get("deposed"))
            and cambio["actions"] == ["update"] and not cambio.get("importing")
            and not hay_booleano_verdadero(cambio.get("after_unknown"))
            and antes == anteriores[address] and despues == previo[address],
            "RED_REFRESH_COTEJO",
        )
        diferencias = {k for k in antes.keys() | despues.keys() if antes.get(k) != despues.get(k)}
        if address == RDS:
            lectura = meta["rds"]
            require(
                diferencias and diferencias <= {"latest_restorable_time", "multi_tenant"}
                and despues["identifier"] == lectura["identifier"] == contrato["prefijo"] + "-postgres"
                and despues["engine"] == lectura["engine"] == "postgres",
                "RED_REFRESH_RDS",
            )
            if "multi_tenant" in diferencias:
                require(antes.get("multi_tenant") is None and despues["multi_tenant"] is False
                        and lectura["multi_tenant"] in (None, False), "RED_REFRESH_MULTI_TENANT")
            if "latest_restorable_time" in diferencias:
                ahora = datetime.now(timezone.utc)
                instante_movil(antes["latest_restorable_time"], despues["latest_restorable_time"], ahora)
                instante_movil(despues["latest_restorable_time"], lectura["latest_restorable_time"], ahora)
        else:
            lectura = meta["gateway_s3"]
            require(
                diferencias == {"cidr_blocks"} and despues["id"] == lectura["id"]
                and despues["vpc_id"] == lectura["vpc_id"] == contrato["vpc"]
                and despues["owner_id"] == lectura["owner_id"] == contrato["cuenta"]
                and despues["service_name"] == lectura["service_name"] == f"com.amazonaws.{contrato['region']}.s3"
                and despues["vpc_endpoint_type"] == lectura["vpc_endpoint_type"] == "Gateway"
                and despues["prefix_list_id"] == lectura["prefix_list_id"]
                and conjunto_exactamente(despues["route_table_ids"], set(lectura["route_table_ids"]))
                and bool(lectura["cidr_blocks"])
                and conjunto_exactamente(despues["cidr_blocks"], set(lectura["cidr_blocks"])),
                "RED_REFRESH_GATEWAY",
            )


def comprobar_vinculo(expressions: dict, atributo: str, esperado: str) -> None:
    refs = expressions[atributo]["references"]
    # La representación JSON conserva la referencia al atributo y al recurso.
    require(
        esperado in refs and set(refs) <= {esperado, esperado.removesuffix(".id")},
        "RED_REFERENCIA_SG",
    )


def comprobar_plan_de_red(plan: dict, estado: dict, contrato: dict) -> None:
    """Cuatro altas sobre la red existente. El estado se recibe como copia de solo lectura."""
    sin_secretos_de_red(plan)
    sin_secretos_de_red(estado)
    cuenta, region, prefijo, _ = identidad_del_contrato(contrato)
    require(
        plan["format_version"].split(".")[0] == "1" and estado["format_version"].split(".")[0] == "1"
        and plan["terraform_version"] == VERSION_DE_TERRAFORM
        and estado["terraform_version"] in VERSIONES_DE_ESTADO
        and plan["complete"] is True and plan["applyable"] is True and plan["errored"] is False
        and not any(plan.get(k) for k in ("deferred_changes", "action_invocations")),
        "RED_PLAN_O_DRIFT",
    )
    variables = {k: v["value"] for k, v in plan["variables"].items()}
    require(
        variables["region"] == region and variables["prefijo"] == prefijo
        and variables["cuentas_permitidas"] == [cuenta] and variables["laboratorio"] is False
        and variables["rol_operativo"] == "PersonalBlogAdministrator"
        and not any((variables.get("endpoints_aws") or {}).values()),
        "RED_DESTINO",
    )
    anteriores = gestionados(estado["values"]["root_module"])
    previo = gestionados(plan["prior_state"]["values"]["root_module"])
    futuro = gestionados(plan["planned_values"]["root_module"])
    require(not anteriores.keys() & NUEVOS, "RED_ESTADO_PREVIO")
    comprobar_refresh(plan, anteriores, previo, contrato)
    require(futuro.keys() == anteriores.keys() | NUEVOS, "RED_INVENTARIO")
    require(all(futuro[a] == v for a, v in previo.items()), "RED_RECURSO_PREVIO_ALTERADO")
    red = contrato["vpc"]
    sg_lambda = contrato["sg_lambda"]
    require(
        re.fullmatch(r"vpc-[0-9a-f]{8}(?:[0-9a-f]{9})?", red) and re.fullmatch(ID_SG, sg_lambda)
        and anteriores[VPC]["id"] == red and anteriores[SG_LAMBDA]["id"] == sg_lambda
        and anteriores[VPC]["enable_dns_support"] is True
        and anteriores[VPC]["enable_dns_hostnames"] is True,
        "RED_VPC_O_DNS",
    )
    ids = {subred["id"] for subred in contrato["subredes_privadas"]}
    require(len(ids) == 2 and all(re.fullmatch(ID_SUBRED, id_) for id_ in ids), "RED_SUBREDES")
    prev_subnets = [anteriores[x] for x in SUBREDES]
    require(
        {s["id"] for s in prev_subnets} == ids and len({s["availability_zone"] for s in prev_subnets}) == 2
        and all(s["vpc_id"] == red and s["map_public_ip_on_launch"] is False for s in prev_subnets)
        and all(s["ruta_publica"] is False for s in contrato["subredes_privadas"]),
        "RED_SUBREDES_PRIVADAS",
    )
    altas = {}
    for change in plan["resource_changes"]:
        address, detail = change["address"], change["change"]
        require(change["provider_name"] == PROVIDER and not change.get("previous_address")
                and not change.get("deposed"), "RED_PROVIDER_O_MOVIMIENTO")
        if change["mode"] == "data":
            require(address == "data.aws_caller_identity.operador" and detail["actions"] in (["read"], ["no-op"]),
                    "RED_LECTURA_AJENA")
        elif address in NUEVOS:
            require(address not in altas and detail["actions"] == ["create"] and detail["before"] is None,
                    "RED_ALTA")
            altas[address] = detail
        else:
            require(address in anteriores and detail["actions"] == ["no-op"], "RED_ACCION_AJENA")
    require(altas.keys() == NUEVOS, "RED_ALTAS_INCOMPLETAS")
    require(all(c["after"] == futuro[a] for a, c in altas.items()), "RED_VALORES_INCOHERENTES")
    require(
        plan["output_changes"][SSM_ALTA]["actions"] == ["create"]
        and all(k == SSM_ALTA or v["actions"] == ["no-op"] for k, v in plan["output_changes"].items()),
        "RED_SALIDAS",
    )
    grupo, entrada, salida, endpoint = (altas[k]["after"] for k in (SG, INGRESS, EGRESS, ENDPOINT))
    require(
        grupo["vpc_id"] == red and grupo["name"] == prefijo + "-ssm"
        and not (grupo.get("ingress") or grupo.get("egress")),
        "RED_GRUPO",
    )
    require(
        endpoint["vpc_id"] == red and endpoint["vpc_endpoint_type"] == "Interface"
        and endpoint["service_name"] == f"com.amazonaws.{region}.ssm"
        and endpoint["private_dns_enabled"] is True and endpoint["ip_address_type"] == "ipv4"
        and conjunto_exactamente(endpoint["subnet_ids"], ids) and not endpoint.get("route_table_ids")
        and json.loads(endpoint["policy"]) == politica_endpoint_ssm(contrato),
        "RED_ENDPOINT",
    )
    require(entrada["referenced_security_group_id"] == sg_lambda and salida["security_group_id"] == sg_lambda, "RED_SG_LAMBDA")
    for rule in (entrada, salida):
        require(
            rule["ip_protocol"] == "tcp" and rule["from_port"] == rule["to_port"] == 443
            and not any(rule.get(k) for k in ("cidr_ipv4", "cidr_ipv6", "prefix_list_id")),
            "RED_REGLA_HTTPS",
        )
    config = plan["configuration"]["root_module"]["module_calls"]["red"]["module"]["resources"]
    expresiones = {"module.red." + r["address"]: r["expressions"] for r in config if "expressions" in r}
    for address, attr in [(INGRESS, "security_group_id"), (EGRESS, "referenced_security_group_id"),
                          (ENDPOINT, "security_group_ids")]:
        comprobar_vinculo(expresiones[address], attr, "aws_security_group.endpoint_ssm.id")
        require(bool(altas[address]["after_unknown"].get(attr)), "RED_SG_NUEVO_NO_ES_COMPUTADO")
