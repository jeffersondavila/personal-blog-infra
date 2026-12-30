output "id" {
  value       = aws_apigatewayv2_api.backend.id
  description = "Identificador de la API, usado al verificar su ausencia tras el destroy."
}

output "endpoint" {
  value       = aws_apigatewayv2_api.backend.api_endpoint
  description = "Endpoint que devuelve el destino. Es la URL del smoke del camino critico."
}

output "cerrada" {
  value       = aws_apigatewayv2_api.backend.disable_execute_api_endpoint
  description = "Si la API quedo declarada cerrada, para comprobar lo que transporta el root."
}

output "nombre_del_stage" {
  value       = aws_apigatewayv2_stage.principal.name
  description = "Stage desplegado."
}

output "limites_por_ruta" {
  description = "Limites que recibe el stage, para comprobar lo que transporta el root. `$default` es el general."
  value = tomap(merge(
    { for general in aws_apigatewayv2_stage.principal.default_route_settings : "$default" => {
      rafaga = general.throttling_burst_limit, por_segundo = general.throttling_rate_limit
    } },
    { for propio in aws_apigatewayv2_stage.principal.route_settings : propio.route_key => {
      rafaga = propio.throttling_burst_limit, por_segundo = propio.throttling_rate_limit
    } },
  ))
}
