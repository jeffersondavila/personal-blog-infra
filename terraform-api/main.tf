# DH-032-1: root propio para la entrada HTTP, separado del state de la funcion.
# Grafo y valores de Task033 (docs/architecture/task033-api-gateway-design.md) y aviso
# por correo de Task034 (docs/architecture/task034-cloudflare-pages-design.md §10).
# Sin CORS, que es del backend, ni dominio, que es de Task035.
module "api_http" {
  source = "../terraform/modulos/api_http"

  nombre                          = "${var.prefijo}-api"
  cuenta                          = var.cuenta
  region                          = var.region
  cerrada                         = var.api_cerrada
  nombre_de_la_funcion            = var.nombre_de_la_funcion
  arn_de_invocacion_de_la_funcion = var.arn_de_invocacion_de_la_funcion
  limites                         = var.limites
  timeout_ms                      = min(var.lambda_timeout_s * 1000, 30000)
}
