# ---------------------------------------------------------------------------
# personal-blog-infra — Terraform: salidas (Task/025)
#
# Las salidas no son decoracion: son el contrato que consume el verificador del
# laboratorio y el root HTTP separado. El endpoint pertenece a terraform-api;
# estos nombres permiten comprobar la AUSENCIA de los recursos de aplicacion.
# ---------------------------------------------------------------------------

output "arn_de_invocacion_de_la_funcion" {
  value       = module.computo.arn_de_invocacion
  description = "Contrato explicito hacia terraform-api; no otorga permiso de invocacion."
}

output "lambda_timeout_s" {
  value       = var.lambda_timeout_s
  description = "Limite de Lambda que consume el root API para acotar su espera."
}

output "nombre_de_la_funcion" {
  value       = module.computo.nombre
  description = "Nombre de la funcion Lambda."
}

output "hash_del_codigo_desplegado" {
  value       = module.computo.hash_del_codigo
  description = "Hash del artefacto efectivamente desplegado, registrado como evidencia."
}

# El bucket lo administra `../terraform-medios`. Esta salida se conserva porque el
# verificador del laboratorio la consume, pero ahora es un ECO de la entrada
# recibida, no la propiedad de un recurso de este state.
output "bucket_de_medios" {
  value       = var.nombre_del_bucket_de_medios
  description = "Nombre del bucket de medios, recibido del root de almacenamiento."
}

output "grupo_de_logs" {
  value       = module.registro.nombre
  description = "Grupo de logs de la funcion."
}

output "rol_de_ejecucion" {
  value       = module.identidad.nombre
  description = "Nombre del rol de ejecucion."
}

output "parametros" {
  value       = module.parametros.nombres
  description = "Nombres completos de los parametros provisionados."
}
