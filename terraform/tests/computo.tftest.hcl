# Contrato del ZIP Task024. No configura recursos, VPC, secretos ni D-12.
mock_provider "aws" {}

variables {
  nombre          = "prueba-backend"
  arn_del_rol     = "arn:aws:iam::000000000000:role/prueba"
  lambda_zip_path = "tests/artefacto-simulado.txt"
  red_de_lambda = {
    ids_de_subredes = ["subnet-00000000000000001", "subnet-00000000000000002"]
    id_sg_lambda    = "sg-00000000000000001"
  }
  handler                       = "app.lambda_handler.handler"
  runtime                       = "python3.12"
  arquitectura                  = "x86_64"
  memoria_mb                    = 512
  timeout_s                     = 30
  dependencia_del_grupo_de_logs = "arn:aws:logs:us-east-2:000000000000:log-group:/aws/lambda/prueba"
}

run "contrato_valido" {
  command = plan
  module { source = "./modulos/computo" }
  assert {
    condition     = aws_lambda_function.backend.package_type == "Zip" && aws_lambda_function.backend.runtime == "python3.12"
    error_message = "El artefacto exige ZIP y Python 3.12."
  }
}

run "red_privada_explicitamente_adjunta" {
  command = plan
  module { source = "./modulos/computo" }
  assert {
    condition = (
      toset(aws_lambda_function.backend.vpc_config[0].subnet_ids) == toset(var.red_de_lambda.ids_de_subredes) &&
      aws_lambda_function.backend.vpc_config[0].security_group_ids == toset([var.red_de_lambda.id_sg_lambda]) &&
      !aws_lambda_function.backend.vpc_config[0].ipv6_allowed_for_dual_stack
    )
    error_message = "Exige dos subredes y exactamente sg-lambda con IPv6 deshabilitado."
  }
}

run "subredes_duplicadas" {
  command = plan
  module { source = "./modulos/computo" }
  variables {
    red_de_lambda = {
      ids_de_subredes = ["subnet-00000000000000001", "subnet-00000000000000001"]
      id_sg_lambda    = "sg-00000000000000001"
    }
  }
  expect_failures = [var.red_de_lambda]
}

run "grupo_invalido" {
  command = plan
  module { source = "./modulos/computo" }
  variables {
    red_de_lambda = {
      ids_de_subredes = ["subnet-00000000000000001", "subnet-00000000000000002"]
      id_sg_lambda    = "default"
    }
  }
  expect_failures = [var.red_de_lambda]
}

run "runtime_incompatible" {
  command = plan
  module { source = "./modulos/computo" }
  variables { runtime = "python3.13" }
  expect_failures = [var.runtime]
}

run "handler_incompatible" {
  command = plan
  module { source = "./modulos/computo" }
  variables { handler = "lambda_function.handler" }
  expect_failures = [var.handler]
}

run "arquitectura_incompatible" {
  command = plan
  module { source = "./modulos/computo" }
  variables { arquitectura = "arm64" }
  expect_failures = [var.arquitectura]
}

run "memoria_fraccional" {
  command = plan
  module { source = "./modulos/computo" }
  variables { memoria_mb = 512.5 }
  expect_failures = [var.memoria_mb]
}

run "memoria_fuera_de_rango" {
  command = plan
  module { source = "./modulos/computo" }
  variables { memoria_mb = 127 }
  expect_failures = [var.memoria_mb]
}

run "timeout_fraccional" {
  command = plan
  module { source = "./modulos/computo" }
  variables { timeout_s = 1.5 }
  expect_failures = [var.timeout_s]
}

run "timeout_fuera_de_rango" {
  command = plan
  module { source = "./modulos/computo" }
  variables { timeout_s = 901 }
  expect_failures = [var.timeout_s]
}
