# ---------------------------------------------------------------------------
# Modulo: api_http — API Gateway HTTP API (v2) delante de la funcion
#
# Que crea y por que existe
#   La puerta de entrada HTTP del backend en la nube. Es el equivalente
#   productivo de Traefik en el entorno local: mismo papel, distinto componente
#   (docs/architecture/local-to-cloud-mapping.md).
#
# Por que HTTP API (v2) y no REST API (v1)
#   ADR-003 la fija por costo: la HTTP API es sensiblemente mas barata y el
#   proyecto no usa nada exclusivo de v1. El adaptador de Task/023 traduce el
#   payload format 2.0, que es el de v2.
#
# Diseno aprobado el 2026-12-27: docs/architecture/task033-api-gateway-design.md
#   api          - el contenedor logico de la API, sin CORS: es del backend
#   integration  - AWS_PROXY: entrega el evento entero al handler, sin plantillas
#   route        - solo las rutas publicadas; lo demas recibe 404 sin ejecutar
#                  la funcion. Dentro de ellas enruta FastAPI
#   stage        - $default, con los limites de peticiones y el registro de acceso
#   permission   - sin ella API Gateway no puede invocar la funcion
#   log group    - el registro de acceso, con retencion declarada desde el inicio
#   alarmas      - errores 5xx y ritmo de peticiones
#   topico       - recibe el aviso de esas dos alarmas y lo envia por correo
#
# El emulador guarda los limites, la configuracion del registro y las alarmas,
# pero no los aplica. Que actuen de verdad solo lo demuestra AWS (aws-local-parity.md §7).
# ---------------------------------------------------------------------------

locals {
  rutas = {
    api     = "ANY /api/v1/{proxy+}"
    login   = "POST /api/v1/admin/auth/login"
    salud   = "GET /health"
    sitemap = "GET /sitemap.xml"
  }

  # Rutas con limite propio. El resto usa el general, que es el del stage.
  limites_propios = {
    (local.rutas.login)   = var.limites.login
    (local.rutas.salud)   = var.limites.auxiliares
    (local.rutas.sitemap) = var.limites.auxiliares
  }

  # `routeKey` dice que ruta de arriba se uso, no lo que escribio el visitante.
  # Sin IP, User-Agent, ruta concreta, parametros, cabeceras, cookies ni cuerpo.
  campos_del_registro = {
    peticion             = "$context.requestId"
    fecha                = "$context.requestTime"
    metodo               = "$context.httpMethod"
    ruta                 = "$context.routeKey"
    protocolo            = "$context.protocol"
    estado               = "$context.status"
    bytes                = "$context.responseLength"
    latencia_ms          = "$context.responseLatency"
    integracion_ms       = "$context.integrationLatency"
    integracion_estado   = "$context.integration.status"
    integracion_peticion = "$context.integration.requestId"
    integracion_error    = "$context.integrationErrorMessage"
    error                = "$context.error.responseType"
  }

  # Los dos ARN se escriben con lo que recibe el modulo, sin leer el recurso: asi
  # la politica del topico se ve entera en el plan que se revisa.
  arn_de_avisos  = "arn:aws:sns:${var.region}:${var.cuenta}:${var.nombre}-avisos"
  arn_de_alarmas = [for clave in keys(local.alarmas) : "arn:aws:cloudwatch:${var.region}:${var.cuenta}:alarm:${var.nombre}-${clave}"]

  alarmas = {
    "5xx" = {
      metrica = "5xx", periodo = 300, puntos = 1, umbral = 5
      razon   = "Cinco o mas respuestas 5xx en cinco minutos: fallan la API o la funcion, tambien por falta de concurrencia."
    }
    peticiones = {
      metrica = "Count", periodo = 3600, puntos = 3, umbral = 625
      razon   = "625 o mas peticiones por hora durante tres horas seguidas: ese ritmo agota el margen mensual del presupuesto."
    }
  }
}

resource "aws_apigatewayv2_api" "backend" {
  name          = var.nombre
  protocol_type = "HTTP"
  description   = "Puerta de entrada HTTP del backend del blog."

  ip_address_type = "ipv4"

  # Se declara siempre. Un cierre de emergencia hecho por comando aparece como
  # diferencia en el siguiente plan, y aplicar este root no la reabre sin querer.
  disable_execute_api_endpoint = var.cerrada
}

resource "aws_apigatewayv2_integration" "backend" {
  api_id = aws_apigatewayv2_api.backend.id

  integration_type = "AWS_PROXY"
  integration_uri  = var.arn_de_invocacion_de_la_funcion

  # 2.0 es el formato que el adaptador de Task/023 traduce. Fijarlo evita que un
  # cambio del valor por omision del provider altere el evento en silencio.
  payload_format_version = "2.0"
  integration_method     = "POST"
  timeout_milliseconds   = var.timeout_ms
}

resource "aws_apigatewayv2_route" "publicada" {
  for_each = local.rutas

  api_id    = aws_apigatewayv2_api.backend.id
  route_key = each.value
  target    = "integrations/${aws_apigatewayv2_integration.backend.id}"

  # Sin autorizador: la sesion del panel la comprueba el backend.
  authorization_type = "NONE"
}

# El grupo se crea aqui y no en el modulo `registro`, que fija el prefijo de
# Lambda. Si lo creara el servicio, naceria con retencion infinita.
resource "aws_cloudwatch_log_group" "acceso" {
  name              = "/aws/apigateway/${var.nombre}"
  retention_in_days = 14
}

resource "aws_apigatewayv2_stage" "principal" {
  api_id      = aws_apigatewayv2_api.backend.id
  name        = "$default"
  auto_deploy = true

  access_log_settings {
    destination_arn = aws_cloudwatch_log_group.acceso.arn
    format          = jsonencode(local.campos_del_registro)
  }

  # Las dos cifras van siempre juntas: el provider envia 0 por la que falte y la
  # ruta rechazaria todo con 429.
  default_route_settings {
    throttling_burst_limit   = var.limites.general.rafaga
    throttling_rate_limit    = var.limites.general.por_segundo
    detailed_metrics_enabled = false
  }

  dynamic "route_settings" {
    for_each = local.limites_propios
    content {
      route_key                = route_settings.key
      throttling_burst_limit   = route_settings.value.rafaga
      throttling_rate_limit    = route_settings.value.por_segundo
      detailed_metrics_enabled = false
    }
  }

  # API Gateway rechaza el limite de una ruta que todavia no existe.
  depends_on = [aws_apigatewayv2_route.publicada]
}

# Politica de recurso de la funcion: sin ella la invocacion falla con 500 y el
# motivo no aparece en los logs de la funcion, porque la funcion no llega a
# ejecutarse.
#
# `source_arn` acota quien puede invocar: este stage de esta API y ningun otro.
resource "aws_lambda_permission" "api" {
  statement_id  = "PermitirInvocacionDesdeApiGateway"
  action        = "lambda:InvokeFunction"
  function_name = var.nombre_de_la_funcion
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_apigatewayv2_stage.principal.execution_arn}/*"
}

# Las alarmas avisan aqui (DH-034-9). La direccion de correo la suscribe el usuario
# por comando: no pasa por Terraform, ni por Git ni por el state.
#
# Sin cifrado propio: CloudWatch no puede publicar con la clave que administra AWS,
# y el mensaje solo lleva nombres, umbrales y el numero de cuenta.
resource "aws_sns_topic" "avisos" {
  name = "${var.nombre}-avisos"
}

# Sustituye a la politica que AWS pone por omision, que deja publicar a toda la cuenta.
resource "aws_sns_topic_policy" "avisos" {
  arn = aws_sns_topic.avisos.arn
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Sid       = "PublicarDesdeLasAlarmasDeLaApi"
      Effect    = "Allow"
      Principal = { Service = "cloudwatch.amazonaws.com" }
      Action    = "sns:Publish"
      Resource  = local.arn_de_avisos
      Condition = {
        StringEquals = { "aws:SourceAccount" = var.cuenta }
        ArnEquals    = { "aws:SourceArn" = local.arn_de_alarmas }
      }
    }]
  })
}

resource "aws_cloudwatch_metric_alarm" "this" {
  for_each = local.alarmas

  alarm_name          = "${var.nombre}-${each.key}"
  alarm_description   = each.value.razon
  namespace           = "AWS/ApiGateway"
  metric_name         = each.value.metrica
  dimensions          = { ApiId = aws_apigatewayv2_api.backend.id }
  statistic           = "Sum"
  period              = each.value.periodo
  evaluation_periods  = each.value.puntos
  datapoints_to_alarm = each.value.puntos
  threshold           = each.value.umbral
  comparison_operator = "GreaterThanOrEqualToThreshold"

  # Una API sin visitas no publica datos y no esta fallando.
  treat_missing_data = "notBreaching"

  # Al saltar y al volver a la normalidad. La falta de datos no avisa: es lo normal sin visitas.
  actions_enabled           = true
  alarm_actions             = [aws_sns_topic.avisos.arn]
  ok_actions                = [aws_sns_topic.avisos.arn]
  insufficient_data_actions = []
}
