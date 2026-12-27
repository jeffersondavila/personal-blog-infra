# Root completo: cuatro modulos de aplicacion, sin ninguna entrada de API.
# El mock verifica el grafo y la cuenta. IAM efectivo requiere AWS.
mock_provider "aws" {
  mock_data "aws_caller_identity" {
    defaults = { account_id = "000000000000" }
  }
  mock_resource "aws_iam_role" {
    defaults = {
      arn = "arn:aws:iam::000000000000:role/prueba-lambda"
    }
  }
}

variables {
  region                      = "us-east-1"
  laboratorio                 = true
  prefijo                     = "prueba"
  nombre_del_bucket_de_medios = "prueba-medios"
  arn_del_bucket_de_medios    = "arn:aws:s3:::prueba-medios"
  lambda_zip_path             = "tests/artefacto-simulado.txt"
  cuenta_esperada             = "000000000000"
  sql_de_lambda = {
    arn_del_parametro = "arn:aws:ssm:us-east-1:000000000000:parameter/prueba/datos/blog_app"
    id_endpoint_ssm   = "vpce-00000000000000001"
    arn_de_clave      = "arn:aws:kms:us-east-1:000000000000:key/00000000-0000-0000-0000-000000000000"
    host              = "db-sintetica"
    puerto            = 5432
    base              = "blog"
  }
  red_de_lambda = {
    ids_de_subredes = ["subnet-00000000000000001", "subnet-00000000000000002"]
    id_sg_lambda    = "sg-00000000000000001"
  }
}

run "contrato_de_lambda_sin_api" {
  command = plan
  assert {
    condition     = output.nombre_de_la_funcion == "prueba-backend"
    error_message = "La funcion conserva su identidad sin depender de API Gateway."
  }
  assert {
    condition     = output.lambda_timeout_s == 30
    error_message = "La API recibe el timeout por contrato explicito, no por state remoto."
  }
  assert {
    condition     = output.bucket_de_medios == "prueba-medios"
    error_message = "El bucket sigue siendo recibido desde su root propietario."
  }
}

run "lambda_900s_independiente_del_limite_http" {
  command = plan
  variables { lambda_timeout_s = 900 }
  assert {
    condition     = output.lambda_timeout_s == 900
    error_message = "La capacidad de Lambda no puede quedar restringida por el root HTTP separado."
  }
}


run "rechaza_cuenta_distinta" {
  command = plan
  variables { cuenta_esperada = "999999999999" }
  expect_failures = [data.aws_caller_identity.destino, var.sql_de_lambda]
}

run "rechaza_parametro_de_migraciones" {
  command = plan
  variables {
    sql_de_lambda = {
      arn_del_parametro = "arn:aws:ssm:us-east-1:000000000000:parameter/prueba/datos/blog_migrate"
      id_endpoint_ssm   = "vpce-00000000000000001"
      arn_de_clave      = "arn:aws:kms:us-east-1:000000000000:key/00000000-0000-0000-0000-000000000000"
      host              = "db-sintetica"
      puerto            = 5432
      base              = "blog"
    }
  }
  expect_failures = [var.sql_de_lambda]
}
