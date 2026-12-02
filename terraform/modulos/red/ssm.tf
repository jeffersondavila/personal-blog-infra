# DH-032-2. La red conserva ownership exclusivo de ambos endpoints.
locals {
  arn_app_sql = "arn:aws:ssm:${var.region}:${var.cuenta}:parameter/${var.nombre}/datos/blog_app"
  arn_app_rol = "arn:aws:iam::${var.cuenta}:role/${var.nombre}-lambda"
}

resource "aws_security_group" "endpoint_ssm" {
  vpc_id      = aws_vpc.this.id
  name        = "${var.nombre}-ssm"
  description = "Endpoint privado SSM para la Lambda de aplicacion"

  tags = { Name = "${var.nombre}-ssm" }
}

resource "aws_vpc_security_group_ingress_rule" "ssm_desde_lambda" {
  security_group_id            = aws_security_group.endpoint_ssm.id
  referenced_security_group_id = aws_security_group.lambda.id
  ip_protocol                  = "tcp"
  from_port                    = 443
  to_port                      = 443
  description                  = "HTTPS hacia SSM desde sg-lambda"
}

resource "aws_vpc_security_group_egress_rule" "lambda_a_ssm" {
  security_group_id            = aws_security_group.lambda.id
  referenced_security_group_id = aws_security_group.endpoint_ssm.id
  ip_protocol                  = "tcp"
  from_port                    = 443
  to_port                      = 443
  description                  = "HTTPS de sg-lambda hacia el endpoint SSM"
}

resource "aws_vpc_endpoint" "ssm" {
  vpc_id              = aws_vpc.this.id
  service_name        = "com.amazonaws.${var.region}.ssm"
  vpc_endpoint_type   = "Interface"
  subnet_ids          = [for subred in aws_subnet.privada : subred.id]
  security_group_ids  = [aws_security_group.endpoint_ssm.id]
  private_dns_enabled = true
  ip_address_type     = "ipv4"

  # Mantiene el ARN explícito incluso antes de que el root de Lambda cree el rol.
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Sid       = "SoloBlogApp"
      Effect    = "Allow"
      Principal = "*"
      Action    = "ssm:GetParameter"
      Resource  = local.arn_app_sql
      Condition = { ArnEquals = { "aws:PrincipalArn" = local.arn_app_rol } }
    }]
  })

  tags = { Name = "${var.nombre}-ssm" }
}
