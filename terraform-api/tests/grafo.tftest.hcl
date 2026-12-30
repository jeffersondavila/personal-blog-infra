# Grafo aprobado en Task033, probado OFFLINE sobre el mismo modulo que usan el laboratorio y produccion.
#
# Lo que demuestran: las cuatro rutas y ninguna mas, los limites, que el gateway no configura CORS, los campos
# exactos del registro de acceso, las dos alarmas con su aviso y el permiso acotado al stage. Lo que NO demuestran:
# que AWS aplique los limites, escriba el registro, evalue las alarmas, envie el correo o acepte el permiso. Eso
# exige AWS real.

mock_provider "aws" {
  override_during = plan

  mock_resource "aws_apigatewayv2_api" {
    defaults = {
      id            = "apisimulada"
      api_endpoint  = "https://apisimulada.execute-api.us-east-2.amazonaws.com"
      execution_arn = "arn:aws:execute-api:us-east-2:111122223333:apisimulada"
    }
  }

  mock_resource "aws_apigatewayv2_integration" {
    defaults = { id = "integracion" }
  }

  mock_resource "aws_apigatewayv2_stage" {
    defaults = { execution_arn = "arn:aws:execute-api:us-east-2:111122223333:apisimulada/$default" }
  }

  mock_resource "aws_cloudwatch_log_group" {
    defaults = { arn = "arn:aws:logs:us-east-2:111122223333:log-group:/aws/apigateway/blog-prod-api" }
  }

  mock_resource "aws_sns_topic" {
    defaults = { arn = "arn:aws:sns:us-east-2:111122223333:blog-prod-api-avisos" }
  }
}

variables {
  nombre                          = "blog-prod-api"
  cuenta                          = "111122223333"
  region                          = "us-east-2"
  cerrada                         = false
  nombre_de_la_funcion            = "blog-prod-backend"
  arn_de_invocacion_de_la_funcion = "arn:aws:apigateway:us-east-2:lambda:path/2015-03-31/functions/arn:aws:lambda:us-east-2:111122223333:function:blog-prod-backend/invocations"
  timeout_ms                      = 30000
  limites = {
    general    = { rafaga = 20, por_segundo = 10 }
    login      = { rafaga = 5, por_segundo = 1 }
    auxiliares = { rafaga = 2, por_segundo = 1 }
  }
}

run "solo_las_cuatro_rutas_aprobadas" {
  command = plan
  module { source = "../terraform/modulos/api_http" }

  assert {
    condition = toset([for ruta in values(aws_apigatewayv2_route.publicada) : ruta.route_key]) == toset([
      "ANY /api/v1/{proxy+}", "POST /api/v1/admin/auth/login", "GET /health", "GET /sitemap.xml",
    ]) && length(aws_apigatewayv2_route.publicada) == 4
    error_message = "Solo se publican las rutas de DH-033-1. Sin $default: lo demas responde 404 sin ejecutar la Lambda."
  }

  assert {
    condition = alltrue([for ruta in values(aws_apigatewayv2_route.publicada) :
    ruta.api_id == "apisimulada" && ruta.target == "integrations/integracion" && ruta.authorization_type == "NONE"])
    error_message = "Todas las rutas van a la misma integracion y la sesion la comprueba el backend."
  }
}

run "api_e_integracion" {
  command = plan
  module { source = "../terraform/modulos/api_http" }

  assert {
    condition = (
      aws_apigatewayv2_api.backend.name == "blog-prod-api" &&
      aws_apigatewayv2_api.backend.protocol_type == "HTTP" &&
      aws_apigatewayv2_api.backend.ip_address_type == "ipv4" &&
      aws_apigatewayv2_api.backend.disable_execute_api_endpoint == false
    )
    error_message = "HTTP API, solo IPv4 y con la direccion de AWS abierta cuando se declara abierta."
  }

  assert {
    condition     = length(aws_apigatewayv2_api.backend.cors_configuration) == 0
    error_message = "El CORS es solo del backend (DH-033-3): si el gateway lo configura, descarta sus cabeceras."
  }

  assert {
    condition = (
      aws_apigatewayv2_integration.backend.integration_type == "AWS_PROXY" &&
      aws_apigatewayv2_integration.backend.integration_method == "POST" &&
      aws_apigatewayv2_integration.backend.payload_format_version == "2.0" &&
      aws_apigatewayv2_integration.backend.timeout_milliseconds == 30000 &&
      aws_apigatewayv2_integration.backend.integration_uri == var.arn_de_invocacion_de_la_funcion
    )
    error_message = "Integracion proxy con el formato 2.0 y la funcion recibida por contrato."
  }
}

run "declarada_cerrada_sigue_cerrada" {
  command = plan
  module { source = "../terraform/modulos/api_http" }
  variables { cerrada = true }

  assert {
    condition     = aws_apigatewayv2_api.backend.disable_execute_api_endpoint == true
    error_message = "Cerrada por comando y declarada cerrada: el plan no propone reabrirla (DH-034-9)."
  }

  assert {
    condition     = length(aws_apigatewayv2_route.publicada) == 4 && length(aws_cloudwatch_metric_alarm.this) == 2
    error_message = "Cerrarla no cambia nada mas."
  }
}

run "stage_con_los_limites_aprobados" {
  command = plan
  module { source = "../terraform/modulos/api_http" }

  assert {
    condition     = aws_apigatewayv2_stage.principal.name == "$default" && aws_apigatewayv2_stage.principal.auto_deploy
    error_message = "El stage es $default, sin prefijo en la direccion, y se despliega solo."
  }

  assert {
    condition = [for ajuste in aws_apigatewayv2_stage.principal.default_route_settings :
      [ajuste.throttling_burst_limit, ajuste.throttling_rate_limit, ajuste.detailed_metrics_enabled]] == [
      [20, 10, false],
    ]
    error_message = "Limite general de DH-033-2, sin metricas detalladas: se cobran."
  }

  assert {
    condition = { for ajuste in aws_apigatewayv2_stage.principal.route_settings :
      ajuste.route_key => [ajuste.throttling_burst_limit, ajuste.throttling_rate_limit, ajuste.detailed_metrics_enabled]
      } == {
      "POST /api/v1/admin/auth/login" = [5, 1, false]
      "GET /health"                   = [2, 1, false]
      "GET /sitemap.xml"              = [2, 1, false]
    }
    error_message = "Login, /health y /sitemap.xml tienen limite propio; el resto usa el general."
  }
}

run "registro_de_acceso_sin_datos_personales" {
  command = plan
  module { source = "../terraform/modulos/api_http" }

  assert {
    condition = (
      aws_cloudwatch_log_group.acceso.name == "/aws/apigateway/blog-prod-api" &&
      aws_cloudwatch_log_group.acceso.retention_in_days == 14
    )
    error_message = "Grupo propio de la API con 14 dias de retencion (D-11), nunca infinita."
  }

  assert {
    condition     = one(aws_apigatewayv2_stage.principal.access_log_settings).destination_arn == aws_cloudwatch_log_group.acceso.arn
    error_message = "El stage escribe en el grupo que declara este modulo."
  }

  assert {
    condition = toset(values(jsondecode(one(aws_apigatewayv2_stage.principal.access_log_settings).format))) == toset([
      "$context.requestId", "$context.requestTime", "$context.httpMethod", "$context.routeKey", "$context.protocol",
      "$context.status", "$context.responseLength", "$context.responseLatency", "$context.integrationLatency",
      "$context.integration.status", "$context.integration.requestId", "$context.error.responseType",
      "$context.integrationErrorMessage",
    ])
    error_message = "El registro lleva exactamente los campos de DH-033-4."
  }

  assert {
    condition = !can(regex(
      "(?i)identity|\\$context\\.path|authorizer|domain|header|cookie|querystring|body|error\\.message",
      one(aws_apigatewayv2_stage.principal.access_log_settings).format
    ))
    error_message = "Sin IP, User-Agent, ruta concreta, parametros, cabeceras, cookies ni cuerpo."
  }
}

run "dos_alarmas_que_avisan" {
  command = plan
  module { source = "../terraform/modulos/api_http" }

  assert {
    condition = { for alarma in values(aws_cloudwatch_metric_alarm.this) : alarma.alarm_name => [
      alarma.namespace, alarma.metric_name, alarma.statistic, alarma.period, alarma.evaluation_periods,
      alarma.datapoints_to_alarm, alarma.threshold, alarma.comparison_operator, alarma.treat_missing_data] } == {
      "blog-prod-api-5xx"        = ["AWS/ApiGateway", "5xx", "Sum", 300, 1, 1, 5, "GreaterThanOrEqualToThreshold", "notBreaching"]
      "blog-prod-api-peticiones" = ["AWS/ApiGateway", "Count", "Sum", 3600, 3, 3, 625, "GreaterThanOrEqualToThreshold", "notBreaching"]
    }
    error_message = "Las dos alarmas de DH-033-5: con las ocho de RDS suman las 10 gratuitas."
  }

  assert {
    condition = alltrue([for alarma in values(aws_cloudwatch_metric_alarm.this) :
      alarma.dimensions == tomap({ ApiId = "apisimulada" }) && length(alarma.alarm_description) > 40
      && alarma.actions_enabled && alarma.alarm_actions == toset([aws_sns_topic.avisos.arn])
      && alarma.ok_actions == toset([aws_sns_topic.avisos.arn])
    && length(alarma.insufficient_data_actions) == 0])
    error_message = "Vigilan solo esta API y avisan al saltar y al volver a la normalidad, no por falta de datos."
  }
}

run "topico_de_avisos_cerrado_a_las_dos_alarmas" {
  command = plan
  module { source = "../terraform/modulos/api_http" }

  assert {
    condition     = aws_sns_topic.avisos.name == "blog-prod-api-avisos" && aws_sns_topic.avisos.kms_master_key_id == null
    error_message = "Topico propio de la API. Sin clave: CloudWatch no puede publicar con la que administra AWS."
  }

  # La politica se compara entera: una sentencia, un principal, una accion y las dos condiciones.
  assert {
    condition = (
      aws_sns_topic_policy.avisos.arn == aws_sns_topic.avisos.arn &&
      jsondecode(aws_sns_topic_policy.avisos.policy) == {
        Version = "2012-10-17"
        Statement = [{
          Sid       = "PublicarDesdeLasAlarmasDeLaApi"
          Effect    = "Allow"
          Principal = { Service = "cloudwatch.amazonaws.com" }
          Action    = "sns:Publish"
          Resource  = "arn:aws:sns:us-east-2:111122223333:blog-prod-api-avisos"
          Condition = {
            StringEquals = { "aws:SourceAccount" = "111122223333" }
            ArnEquals = { "aws:SourceArn" = [
              "arn:aws:cloudwatch:us-east-2:111122223333:alarm:blog-prod-api-5xx",
              "arn:aws:cloudwatch:us-east-2:111122223333:alarm:blog-prod-api-peticiones",
            ] }
          }
        }]
      }
    )
    error_message = "Solo publica CloudWatch, y solo desde estas dos alarmas de esta cuenta."
  }
}

run "permiso_limitado_al_stage" {
  command = plan
  module { source = "../terraform/modulos/api_http" }

  assert {
    condition = (
      aws_lambda_permission.api.principal == "apigateway.amazonaws.com" &&
      aws_lambda_permission.api.action == "lambda:InvokeFunction" &&
      aws_lambda_permission.api.function_name == "blog-prod-backend" &&
      aws_lambda_permission.api.source_arn == "arn:aws:execute-api:us-east-2:111122223333:apisimulada/$default/*"
    )
    error_message = "Solo el stage $default de esta API puede invocar la funcion."
  }
}
