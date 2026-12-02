# DH-032-1: mismo modulo y cinco recursos del grafo anterior, con state propio.
# No configura dominios, CORS ni decisiones productivas de Task033.
module "api_http" {
  source = "../terraform/modulos/api_http"

  nombre                          = "${var.prefijo}-api"
  nombre_de_la_funcion            = var.nombre_de_la_funcion
  arn_de_invocacion_de_la_funcion = var.arn_de_invocacion_de_la_funcion
  nombre_del_stage                = var.nombre_del_stage
  timeout_ms                      = min(var.lambda_timeout_s * 1000, 30000)
}
