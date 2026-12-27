variable "nombre_del_rol" {
  type        = string
  description = "Nombre del rol de ejecucion."
}

variable "arn_del_bucket" {
  type        = string
  description = "ARN del bucket de medios, para acotar los permisos de objeto."
}

variable "prefijo_de_medios" {
  type        = string
  description = "Prefijo real de las claves de medios que genera el backend."
}

variable "prefijo_de_sonda" {
  type        = string
  description = "Prefijo que consulta la sonda de disponibilidad de /ready."
}

variable "arn_del_grupo_de_logs" {
  type        = string
  description = "ARN del grupo de logs de la funcion."
}

variable "arn_de_la_funcion" {
  type        = string
  description = "ARN exacto de la función, usado para impedir llamadas EC2 desde su código."
}

variable "credencial_sql" {
  type = object({
    arn_del_parametro = string
    id_endpoint_ssm   = string
    arn_de_clave      = string
    servicio_kms      = string
  })
  description = "Identidades exactas del parámetro de blog_app, endpoint y clave aws/ssm."
}
