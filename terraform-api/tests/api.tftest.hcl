mock_provider "aws" {}

variables {
  region                          = "us-east-1"
  cuenta                          = "000000000000"
  laboratorio                     = true
  prefijo                         = "blog-lab"
  nombre_de_la_funcion            = "blog-lab-backend"
  arn_de_invocacion_de_la_funcion = "arn:aws:apigateway:us-east-1:lambda:path/2015-03-31/functions/arn:aws:lambda:us-east-1:000000000000:function:blog-lab-backend/invocations"
  lambda_timeout_s                = 30
  api_cerrada                     = false
  limites = {
    general    = { rafaga = 20, por_segundo = 10 }
    login      = { rafaga = 5, por_segundo = 1 }
    auxiliares = { rafaga = 2, por_segundo = 1 }
  }
}

run "contrato_local_valido" {
  command = plan
  assert {
    condition     = output.nombre_del_stage == "$default"
    error_message = "El stage es el que aprobo Task033, sin prefijo en la direccion."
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

run "los_limites_llegan_al_stage" {
  command = plan
  variables {
    limites = {
      general    = { rafaga = 7, por_segundo = 6 }
      login      = { rafaga = 5, por_segundo = 4 }
      auxiliares = { rafaga = 3, por_segundo = 0.5 }
    }
  }
  assert {
    condition = module.api_http.limites_por_ruta == tomap({
      "$default"                      = { rafaga = 7, por_segundo = 6 }
      "POST /api/v1/admin/auth/login" = { rafaga = 5, por_segundo = 4 }
      "GET /health"                   = { rafaga = 3, por_segundo = 0.5 }
      "GET /sitemap.xml"              = { rafaga = 3, por_segundo = 0.5 }
    })
    error_message = "El root transporta los limites sin cambiarlos ni mezclarlos."
  }
}

run "el_root_transporta_si_la_api_esta_cerrada" {
  command = plan
  variables { api_cerrada = true }
  assert {
    condition     = module.api_http.cerrada
    error_message = "Con la API declarada cerrada, aplicar este root no la reabre."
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

# Un limite omitido llega a AWS como 0 y la ruta rechaza todo con 429. Se corta antes del plan.
run "limite_omitido" {
  command = plan
  variables {
    limites = {
      general    = { rafaga = 20, por_segundo = 10 }
      login      = { rafaga = null, por_segundo = 1 }
      auxiliares = { rafaga = 2, por_segundo = 1 }
    }
  }
  expect_failures = [var.limites]
}

run "limite_cero" {
  command = plan
  variables {
    limites = {
      general    = { rafaga = 20, por_segundo = 0 }
      login      = { rafaga = 5, por_segundo = 1 }
      auxiliares = { rafaga = 2, por_segundo = 1 }
    }
  }
  expect_failures = [var.limites]
}

run "rafaga_cero" {
  command = plan
  variables {
    limites = {
      general    = { rafaga = 20, por_segundo = 10 }
      login      = { rafaga = 0, por_segundo = 1 }
      auxiliares = { rafaga = 2, por_segundo = 1 }
    }
  }
  expect_failures = [var.limites]
}

run "limite_negativo" {
  command = plan
  variables {
    limites = {
      general    = { rafaga = 20, por_segundo = 10 }
      login      = { rafaga = 5, por_segundo = 1 }
      auxiliares = { rafaga = -2, por_segundo = 1 }
    }
  }
  expect_failures = [var.limites]
}

run "rafaga_fraccionaria" {
  command = plan
  variables {
    limites = {
      general    = { rafaga = 20.5, por_segundo = 10 }
      login      = { rafaga = 5, por_segundo = 1 }
      auxiliares = { rafaga = 2, por_segundo = 1 }
    }
  }
  expect_failures = [var.limites]
}

run "grupo_de_limites_nulo" {
  command = plan
  variables {
    limites = {
      general    = { rafaga = 20, por_segundo = 10 }
      login      = null
      auxiliares = { rafaga = 2, por_segundo = 1 }
    }
  }
  expect_failures = [var.limites]
}
