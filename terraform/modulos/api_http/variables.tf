variable "nombre" {
  type        = string
  description = "Nombre de la HTTP API. Da nombre tambien a su registro, a sus alarmas y a su topico de avisos."
}

variable "cuenta" {
  type        = string
  description = "Cuenta del destino. Acota quien puede publicar en el topico de avisos."
}

variable "region" {
  type        = string
  description = "Region del destino, para lo mismo."
}

variable "cerrada" {
  type        = bool
  description = "Si es true, la direccion de AWS no atiende peticiones. Sin valor por omision: se declara siempre."
}

variable "nombre_de_la_funcion" {
  type        = string
  description = "Nombre de la funcion a invocar."
}

variable "arn_de_invocacion_de_la_funcion" {
  type        = string
  description = "invoke_arn de la funcion, que es lo que exige AWS_PROXY."
}

variable "limites" {
  type = object({
    general    = object({ rafaga = number, por_segundo = number })
    login      = object({ rafaga = number, por_segundo = number })
    auxiliares = object({ rafaga = number, por_segundo = number })
  })
  description = "Limites de peticiones ya validados por el root. `auxiliares` se aplica a /health y a /sitemap.xml, cada una."
}

variable "timeout_ms" {
  type        = number
  default     = 30000
  description = <<-DESC
    Timeout de la integracion. El maximo de una HTTP API son 30 s, que es tambien
    el timeout de laboratorio de la funcion: si la funcion agota su tiempo, la
    API responde 504 en lugar de esperar indefinidamente.
  DESC

  validation {
    condition     = var.timeout_ms >= 50 && var.timeout_ms <= 30000
    error_message = "El timeout de integracion de una HTTP API va de 50 a 30000 ms."
  }
}
