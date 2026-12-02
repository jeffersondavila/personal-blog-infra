# La confianza y la política se calculan sin llamadas al plano de control.
# Floci prueba la forma del contrato. La evaluación efectiva de IAM queda en AWS.
locals {
  acciones_eni = [
    "ec2:AssignPrivateIpAddresses",
    "ec2:CreateNetworkInterface",
    "ec2:DeleteNetworkInterface",
    "ec2:DescribeNetworkInterfaces",
    "ec2:DescribeSubnets",
    "ec2:UnassignPrivateIpAddresses",
  ]

  confianza = {
    Version = "2012-10-17"
    Statement = [{
      Sid       = "PermitirQueLambdaAsumaElRol"
      Effect    = "Allow"
      Action    = "sts:AssumeRole"
      Principal = { Service = "lambda.amazonaws.com" }
    }]
  }

  permisos = {
    Version = "2012-10-17"
    Statement = [
      {
        Sid      = "ObjetosDeMedios"
        Effect   = "Allow"
        Action   = ["s3:GetObject", "s3:PutObject", "s3:DeleteObject"]
        Resource = "${var.arn_del_bucket}/${var.prefijo_de_medios}*"
      },
      {
        Sid       = "SondaDeDisponibilidad"
        Effect    = "Allow"
        Action    = "s3:ListBucket"
        Resource  = var.arn_del_bucket
        Condition = { StringLike = { "s3:prefix" = "${var.prefijo_de_sonda}*" } }
      },
      {
        Sid      = "EscrituraDeLogs"
        Effect   = "Allow"
        Action   = ["logs:CreateLogStream", "logs:PutLogEvents"]
        Resource = "${var.arn_del_grupo_de_logs}:log-stream:*"
      },
      {
        Sid       = "LeerSoloBlogAppPorVpce"
        Effect    = "Allow"
        Action    = "ssm:GetParameter"
        Resource  = var.credencial_sql.arn_del_parametro
        Condition = { StringEquals = { "aws:SourceVpce" = var.credencial_sql.id_endpoint_ssm } }
      },
      {
        Sid      = "DescifrarSoloBlogAppViaSSM"
        Effect   = "Allow"
        Action   = "kms:Decrypt"
        Resource = var.credencial_sql.arn_de_clave
        Condition = { StringEquals = {
          "kms:ViaService"                      = var.credencial_sql.servicio_kms
          "kms:EncryptionContext:PARAMETER_ARN" = var.credencial_sql.arn_del_parametro
        } }
      },
      {
        # El servicio Lambda usa su clave administrada para abrir el entorno.
        # Las tres denegaciones dejan pasar solo esa clave, este ARN y el servicio.
        Sid         = "DenegarDescifradoConOtraClave"
        Effect      = "Deny"
        Action      = "kms:Decrypt"
        NotResource = var.credencial_sql.arn_de_clave
        Condition   = { "ForAllValues:StringNotEquals" = { "kms:ResourceAliases" = "alias/aws/lambda" } }
      },
      {
        Sid         = "DenegarDescifradoDelEntornoDeOtraFuncion"
        Effect      = "Deny"
        Action      = "kms:Decrypt"
        NotResource = var.credencial_sql.arn_de_clave
        Condition   = { ArnNotEquals = { "kms:EncryptionContext:aws:lambda:FunctionArn" = var.arn_de_la_funcion } }
      },
      {
        Sid         = "DenegarDescifradoDelEntornoDesdeElCodigo"
        Effect      = "Deny"
        Action      = "kms:Decrypt"
        NotResource = var.credencial_sql.arn_de_clave
        Condition   = { Null = { "lambda:SourceFunctionArn" = "false" } }
      },
      {
        Sid       = "DenegarDescifradoFueraDeSSM"
        Effect    = "Deny"
        Action    = "kms:Decrypt"
        Resource  = var.credencial_sql.arn_de_clave
        Condition = { StringNotEquals = { "kms:ViaService" = var.credencial_sql.servicio_kms } }
      },
      {
        Sid       = "DenegarDescifradoDeOtroParametro"
        Effect    = "Deny"
        Action    = "kms:Decrypt"
        Resource  = var.credencial_sql.arn_de_clave
        Condition = { StringNotEquals = { "kms:EncryptionContext:PARAMETER_ARN" = var.credencial_sql.arn_del_parametro } }
      },
      {
        # Hyperplane requiere estos permisos para administrar las ENI.
        Sid      = "InterfacesDeRedDeLambdaEnVpc"
        Effect   = "Allow"
        Action   = local.acciones_eni
        Resource = "*"
      },
      {
        # AWS solo establece esta clave para las llamadas hechas por el runtime.
        Sid       = "SinApisDeEc2DesdeElCodigo"
        Effect    = "Deny"
        Action    = sort(concat(local.acciones_eni, ["ec2:DetachNetworkInterface"]))
        Resource  = "*"
        Condition = { ArnEquals = { "lambda:SourceFunctionArn" = var.arn_de_la_funcion } }
      }
    ]
  }
}

resource "aws_iam_role" "ejecucion" {
  name               = var.nombre_del_rol
  description        = "Rol de ejecucion de la funcion del backend del blog."
  assume_role_policy = jsonencode(local.confianza)
}

resource "aws_iam_role_policy" "permisos" {
  name   = "${var.nombre_del_rol}-permisos"
  role   = aws_iam_role.ejecucion.name
  policy = jsonencode(local.permisos)
}
