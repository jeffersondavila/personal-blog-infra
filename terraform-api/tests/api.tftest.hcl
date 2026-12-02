mock_provider "aws" {}

variables {
  region                          = "us-east-1"
  cuenta                          = "000000000000"
  laboratorio                     = true
  prefijo                         = "blog-lab"
  nombre_del_stage                = "$default"
  nombre_de_la_funcion            = "blog-lab-backend"
  arn_de_invocacion_de_la_funcion = "arn:aws:apigateway:us-east-1:lambda:path/2015-03-31/functions/arn:aws:lambda:us-east-1:000000000000:function:blog-lab-backend/invocations"
  lambda_timeout_s                = 30
}

run "contrato_local_valido" {
  command = plan
  assert {
    condition     = output.nombre_del_stage == "$default"
    error_message = "El root debe conservar el stage recibido, sin decidir uno productivo."
  }
}

run "misma_topologia_aws" {
  command = plan
  variables { laboratorio = false }
  assert {
    condition     = output.nombre_del_stage == "$default"
    error_message = "El destino solo cambia el provider."
  }
}

run "lambda_mayor_30s_no_impide_separacion" {
  command = plan
  variables { lambda_timeout_s = 900 }
}

run "nombre_incoherente" {
  command = plan
  variables { nombre_de_la_funcion = "otra" }
  expect_failures = [var.arn_de_invocacion_de_la_funcion]
}

run "region_incoherente" {
  command = plan
  variables { region = "us-east-2" }
  expect_failures = [var.arn_de_invocacion_de_la_funcion]
}

run "cuenta_incoherente" {
  command = plan
  variables { cuenta = "111111111111" }
  expect_failures = [var.arn_de_invocacion_de_la_funcion]
}

run "timeout_invalido" {
  command = plan
  variables { lambda_timeout_s = 1.5 }
  expect_failures = [var.lambda_timeout_s]
}
