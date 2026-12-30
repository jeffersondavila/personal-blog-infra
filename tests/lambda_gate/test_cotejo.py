"""Cotejo del contrato con AWS, con respuestas sinteticas que tienen la forma de las reales."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.lambda_gate import cotejo
from tests.lambda_gate.test_gate import contrato


def respuestas(c: dict) -> dict:
    """Lo que responderia AWS si nada hubiera cambiado desde que se escribio el contrato."""
    ssm, sql = c["endpoint_ssm"], c["sql_de_lambda"]

    def regla(grupo, salida, protocolo, puerto, extremo):
        campo = {"PrefixListId": extremo} if extremo.startswith("pl-") else {
            "ReferencedGroupInfo": {"GroupId": extremo, "UserId": c["cuenta"]}}
        return {"GroupId": grupo, "IsEgress": salida, "IpProtocol": protocolo, "FromPort": puerto, "ToPort": puerto, **campo}

    reglas = [regla(grupo, salida, *valores) for grupo, salida, lista in (
        (c["sg_lambda"], False, c["sg_lambda_ingress"]), (c["sg_lambda"], True, c["sg_lambda_egress"]),
        (c["sg_rds"], False, c["sg_rds_ingress"]), (c["sg_rds"], True, c["sg_rds_egress"]),
        (ssm["sg"], False, ssm["ingress"]), (ssm["sg"], True, ssm["egress"]),
    ) for valores in lista]
    return {
        "get-caller-identity": {"Account": c["cuenta"], "Arn": "sintetico", "UserId": "sintetico"},
        "describe-security-group-rules": {"SecurityGroupRules": reglas},
        "describe-vpc-endpoints": {"VpcEndpoints": [
            {"VpcEndpointId": c["gateway_s3"], "VpcEndpointType": "Gateway", "VpcId": c["vpc"], "State": "available",
             "ServiceName": "com.amazonaws.us-east-2.s3"},
            {"VpcEndpointId": ssm["id"], "VpcEndpointType": "Interface", "VpcId": c["vpc"], "State": "available",
             "ServiceName": ssm["service"], "PrivateDnsEnabled": True, "IpAddressType": "ipv4",
             "SubnetIds": list(reversed(ssm["subnets"])), "Groups": [{"GroupId": ssm["sg"], "GroupName": "sintetico"}],
             "PolicyDocument": json.dumps(ssm["policy"])},
        ]},
        "describe-subnets": {"Subnets": [
            {"SubnetId": s["id"], "AvailabilityZone": s["az"], "VpcId": s["vpc"], "MapPublicIpOnLaunch": False}
            for s in c["subredes_privadas"]]},
        "describe-route-tables": {"RouteTables": [
            {"Associations": [{"SubnetId": s["id"], "Main": False}], "Routes": [
                {"DestinationCidrBlock": "10.0.0.0/16", "GatewayId": "local", "State": "active"},
                {"DestinationPrefixListId": c["prefix_list_s3"], "GatewayId": c["gateway_s3"], "State": "active"},
            ]} for s in c["subredes_privadas"]]},
        "describe-db-instances": {"DBInstances": [{
            "PubliclyAccessible": False, "DBName": sql["base"], "Endpoint": {"Address": sql["host"], "Port": sql["puerto"]},
            "VpcSecurityGroups": [{"VpcSecurityGroupId": c["sg_rds"], "Status": "active"}]}]},
        "describe-parameters": {"Parameters": [{
            "Name": "/prueba/datos/blog_app", "Type": "SecureString", "KeyId": "alias/aws/ssm", "Version": 1}]},
        "describe-key": {"KeyMetadata": {"Arn": sql["arn_de_clave"], "KeyManager": "AWS"}},
    }


class CotejoTests(unittest.TestCase):
    def setUp(self):
        self.contrato, self.aws, self.ordenes = contrato(), respuestas(contrato()), []

    def leer(self, *orden):
        self.ordenes.append(orden)
        return self.aws[orden[1]]

    def correr(self, leer=None):
        """Ejecuta el comando con esas respuestas. Devuelve su codigo y todo lo que escribe."""
        lectura = leer or self.leer
        with tempfile.TemporaryDirectory() as carpeta, \
                patch.object(cotejo, "leer_aws", lambda region, *orden: lectura(*orden)), \
                contextlib.redirect_stdout(io.StringIO()) as salida, contextlib.redirect_stderr(salida):
            archivo = Path(carpeta) / "contrato.json"
            archivo.write_text(json.dumps(self.contrato), encoding="utf-8")
            codigo = cotejo.main([str(archivo)])
        return codigo, salida.getvalue()

    def test_sin_cambios_en_aws_el_contrato_coincide(self):
        codigo, salida = self.correr()
        self.assertEqual((codigo, "coincide con AWS" in salida), (0, True), salida)

    def test_solo_lee(self):
        self.correr()
        self.assertEqual(len(self.ordenes), 8)
        for servicio, operacion, *_ in self.ordenes:
            self.assertRegex(operacion, "^(describe|get)-", f"{servicio} {operacion}")

    def test_nombra_cada_campo_que_cambio(self):
        def abrir_rds(r):
            r["describe-security-group-rules"]["SecurityGroupRules"].append({
                "GroupId": self.contrato["sg_rds"], "IsEgress": False, "IpProtocol": "tcp",
                "FromPort": 5432, "ToPort": 5432, "CidrIpv4": "0.0.0.0/0"})

        def en(operacion, lista, cambio):
            return lambda r: r[operacion][lista][-1].update(cambio)

        politica = json.dumps({"Statement": [{"Effect": "Allow", "Principal": "*", "Action": "*", "Resource": "*"}]})
        ruta_publica = {"DestinationCidrBlock": "0.0.0.0/0", "GatewayId": "igw-1", "State": "active"}
        casos = {
            "regla nueva en RDS": (abrir_rds, "sg_rds_ingress"),
            "rango de puertos": (en("describe-security-group-rules", "SecurityGroupRules", {"ToPort": 65535}), "endpoint_ssm.ingress"),
            "RDS publico": (en("describe-db-instances", "DBInstances", {"PubliclyAccessible": True}), "rds_publico"),
            "otro servidor": (en("describe-db-instances", "DBInstances", {"Endpoint": {"Address": "otro", "Port": 5432}}), "sql_de_lambda.host"),
            "otro grupo en RDS": (en("describe-db-instances", "DBInstances", {"VpcSecurityGroups": []}), "sg_rds"),
            "politica del endpoint": (en("describe-vpc-endpoints", "VpcEndpoints", {"PolicyDocument": politica}), "endpoint_ssm.policy"),
            "endpoint sin DNS privado": (en("describe-vpc-endpoints", "VpcEndpoints", {"PrivateDnsEnabled": False}), "endpoint_ssm.private_dns"),
            "gateway de S3 caido": (lambda r: r["describe-vpc-endpoints"]["VpcEndpoints"][0].update(State="deleting"), "gateway_s3"),
            "IP publica en una subred": (en("describe-subnets", "Subnets", {"MapPublicIpOnLaunch": True}), "subredes_privadas"),
            "ruta a internet": (lambda r: r["describe-route-tables"]["RouteTables"][-1]["Routes"].append(ruta_publica), "subredes_privadas"),
            "sin ruta a S3": (lambda r: r["describe-route-tables"]["RouteTables"][-1]["Routes"].pop(), "subredes_privadas"),
            "subred sin tabla propia": (lambda r: r["describe-route-tables"]["RouteTables"].pop(), "subredes_privadas"),
            "otro parametro": (en("describe-parameters", "Parameters", {"Name": "/otro"}), "sql_de_lambda.arn_del_parametro"),
            "otra clave del parametro": (en("describe-parameters", "Parameters", {"KeyId": "alias/otra"}), "alias_kms_ssm"),
            "otra clave de AWS": (lambda r: r["describe-key"]["KeyMetadata"].update(Arn="otra"), "sql_de_lambda.arn_de_clave"),
            "otra cuenta": (lambda r: r["get-caller-identity"].update(Account="999999999999"), "cuenta, sql_de_lambda.arn_del_parametro"),
        }
        for nombre, (cambiar, campo) in casos.items():
            with self.subTest(nombre):
                self.aws = respuestas(self.contrato)
                cambiar(self.aws)
                codigo, salida = self.correr()
                self.assertEqual((codigo, salida.strip()), (1, f"Distinto en AWS: {campo}"))

    def test_no_muestra_valores(self):
        self.aws["describe-db-instances"]["DBInstances"][0]["Endpoint"] = {"Address": "servidor-real", "Port": 1}
        _, salida = self.correr()
        for valor in ("servidor-real", self.contrato["cuenta"], self.contrato["sg_rds"], self.contrato["vpc"]):
            self.assertNotIn(valor, salida)

    def test_si_no_puede_leer_no_dice_que_coincide(self):
        def negar(*orden):
            raise cotejo.SinLectura(f"{orden[0]} {orden[1]}")

        def incompleta(*orden):
            return {}

        def sin_base_de_datos(*orden):
            return {"DBInstances": []} if orden[0] == "rds" else self.leer(*orden)

        for nombre, leer in {"sin permiso": negar, "respuesta incompleta": incompleta, "recurso ausente": sin_base_de_datos}.items():
            with self.subTest(nombre):
                codigo, salida = self.correr(leer)
                self.assertEqual((codigo, "coincide" in salida, "Sin cotejar" in salida), (2, False, True), salida)


if __name__ == "__main__":
    unittest.main()
