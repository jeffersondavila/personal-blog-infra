"""Compara el contrato del gate con la red, la base de datos y las claves que hay en AWS. Solo lee.

    python -B -m scripts.lambda_gate.cotejo <contrato.json>

El gate no contacta con AWS: confia en el contrato. Este comando comprueba antes que sigue siendo
cierto. Usa el AWS CLI con la sesion de la consola. CI ejecuta sus pruebas, no el comando.

Termina con 0 si todo coincide, con 1 si algo cambio y con 2 si no pudo leer. Nombra los campos
distintos y no muestra sus valores.
"""

from __future__ import annotations

import argparse
from functools import partial
import json
import os
from pathlib import Path
import subprocess
import sys


class SinLectura(Exception):
    """AWS no respondio a una lectura."""


def leer_aws(region: str, *orden: str) -> dict:
    # Sin PYTHONUTF8, el AWS CLI de Windows no escribe en UTF-8.
    entorno = {**os.environ, "PYTHONUTF8": "1", "AWS_PAGER": ""}
    proceso = subprocess.run(["aws", *orden, "--region", region, "--output", "json"],
                             capture_output=True, encoding="utf-8", errors="replace", env=entorno, timeout=60)
    if proceso.returncode:
        raise SinLectura(f"{orden[0]} {orden[1]}. {proceso.stderr.strip()}")
    return json.loads(proceso.stdout)


def observar(contrato: dict, leer) -> dict:
    """Los campos del contrato que se pueden leer en AWS, con la misma forma."""
    ssm, sql = contrato["endpoint_ssm"], contrato["sql_de_lambda"]
    ids = [subred["id"] for subred in contrato["subredes_privadas"]]
    grupos = ",".join([contrato["sg_lambda"], contrato["sg_rds"], ssm["sg"]])
    cuenta = leer("sts", "get-caller-identity")["Account"]
    reglas = leer("ec2", "describe-security-group-rules", "--filters", f"Name=group-id,Values={grupos}")["SecurityGroupRules"]
    endpoints = leer("ec2", "describe-vpc-endpoints", "--vpc-endpoint-ids", contrato["gateway_s3"], ssm["id"])["VpcEndpoints"]
    subredes = leer("ec2", "describe-subnets", "--subnet-ids", *ids)["Subnets"]
    tablas = leer("ec2", "describe-route-tables", "--filters", f"Name=association.subnet-id,Values={','.join(ids)}")["RouteTables"]
    (rds,) = leer("rds", "describe-db-instances", "--db-instance-identifier", sql["host"].split(".")[0])["DBInstances"]
    (parametro,) = leer("ssm", "describe-parameters", "--parameter-filters",
                        "Key=Name,Option=Equals,Values=" + sql["arn_del_parametro"].split(":parameter")[1])["Parameters"]
    clave = leer("kms", "describe-key", "--key-id", contrato["alias_kms_ssm"])["KeyMetadata"]
    (interfaz,) = [e for e in endpoints if e["VpcEndpointId"] == ssm["id"]]
    (gateway,) = [e for e in endpoints if e["VpcEndpointId"] == contrato["gateway_s3"]]
    rutas = {a.get("SubnetId"): tabla["Routes"] for tabla in tablas for a in tabla["Associations"]}

    def de(grupo: str, salida: bool) -> list:
        """Reglas de un grupo como [protocolo, puerto, extremo]. Ni un rango ni un CIDR caben en el contrato."""
        return [[r["IpProtocol"], r["FromPort"] if r["FromPort"] == r["ToPort"] else [r["FromPort"], r["ToPort"]],
                 r.get("ReferencedGroupInfo", {}).get("GroupId") or r.get("PrefixListId")]
                for r in reglas if r["GroupId"] == grupo and r["IsEgress"] is salida]

    def subred(s: dict) -> dict:
        propias = rutas.get(s["SubnetId"], [])
        return {
            "id": s["SubnetId"], "az": s["AvailabilityZone"], "vpc": s["VpcId"], "ip_publica": s["MapPublicIpOnLaunch"],
            "ruta_publica": any(r.get("DestinationCidrBlock") == "0.0.0.0/0" or r.get("DestinationIpv6CidrBlock") == "::/0"
                                for r in propias),
            "gateway_s3": next((r.get("GatewayId") for r in propias
                                if r.get("DestinationPrefixListId") == contrato["prefix_list_s3"]), None),
        }

    return {
        "cuenta": cuenta,
        "sg_lambda_ingress": de(contrato["sg_lambda"], False), "sg_lambda_egress": de(contrato["sg_lambda"], True),
        "sg_rds_ingress": de(contrato["sg_rds"], False), "sg_rds_egress": de(contrato["sg_rds"], True),
        "sg_rds": ",".join(g["VpcSecurityGroupId"] for g in rds["VpcSecurityGroups"]),
        "rds_publico": rds["PubliclyAccessible"],
        "subredes_privadas": [subred(s) for s in subredes],
        "gateway_s3": gateway["VpcEndpointId"] if (gateway["State"], gateway["VpcId"]) == ("available", contrato["vpc"]) else None,
        "alias_kms_ssm": parametro["KeyId"],
        "sql_de_lambda": {
            "arn_del_parametro": f"arn:aws:ssm:{contrato['region']}:{cuenta}:parameter{parametro['Name']}",
            "arn_de_clave": clave["Arn"], "id_endpoint_ssm": interfaz["VpcEndpointId"],
            "host": rds["Endpoint"]["Address"], "puerto": rds["Endpoint"]["Port"], "base": rds["DBName"],
        },
        "endpoint_ssm": {
            "id": interfaz["VpcEndpointId"], "sg": ",".join(g["GroupId"] for g in interfaz["Groups"]), "vpc": interfaz["VpcId"],
            "state": interfaz["State"], "type": interfaz["VpcEndpointType"], "service": interfaz["ServiceName"],
            "private_dns": interfaz["PrivateDnsEnabled"], "ipv4": interfaz["IpAddressType"] == "ipv4",
            "subnets": interfaz["SubnetIds"], "policy": json.loads(interfaz["PolicyDocument"]),
            "ingress": de(ssm["sg"], False), "egress": de(ssm["sg"], True),
        },
    }


def normal(valor):
    """AWS no garantiza el orden de sus listas."""
    if isinstance(valor, dict):
        return {clave: normal(v) for clave, v in valor.items()}
    return sorted(map(normal, valor), key=lambda v: json.dumps(v, sort_keys=True)) if isinstance(valor, list) else valor


def distintos(contrato: dict, observado: dict) -> list[str]:
    campos = []
    for nombre, valor in observado.items():
        partes = {f"{nombre}.{k}": (contrato[nombre].get(k), v) for k, v in valor.items()} if isinstance(valor, dict) \
            else {nombre: (contrato[nombre], valor)}
        campos += [campo for campo, (escrito, leido) in partes.items() if normal(escrito) != normal(leido)]
    return campos


def main(argumentos: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("contrato", type=Path)
    contrato = json.loads(parser.parse_args(argumentos).contrato.read_text(encoding="utf-8"))
    try:
        observado = observar(contrato, partial(leer_aws, contrato["region"]))
    except (SinLectura, OSError, ValueError, LookupError, TypeError, subprocess.TimeoutExpired) as error:
        print(f"Sin cotejar ({type(error).__name__}): {error}", file=sys.stderr)
        return 2
    if campos := distintos(contrato, observado):
        print("Distinto en AWS: " + ", ".join(campos))
        return 1
    print(f"El contrato coincide con AWS en sus {len(observado)} campos comprobables.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
