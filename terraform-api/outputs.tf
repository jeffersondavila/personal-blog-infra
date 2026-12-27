output "endpoint_del_api" {
  value       = module.api_http.endpoint
  description = "Endpoint de HTTP API; pertenece a este state, no a aplicacion."
}

output "id_del_api" {
  value = module.api_http.id
}

output "nombre_del_stage" {
  value = module.api_http.nombre_del_stage
}
