variable "nombre" {
  type        = string
  description = "Nombre de la funcion."
}

variable "arn_del_rol" {
  type        = string
  description = "ARN del rol de ejecucion."
}

variable "lambda_zip_path" {
  type        = string
  description = "Ruta explicita al artefacto ZIP de Task/024."
}

variable "handler" {
  type        = string
  description = "Punto de entrada, fijado por Task/023."

  validation {
    condition     = var.handler == "app.lambda_handler.handler"
    error_message = "El ZIP del backend exige app.lambda_handler.handler."
  }
}

variable "runtime" {
  type        = string
  description = "Runtime, fijado por Task/024."

  validation {
    condition     = var.runtime == "python3.12"
    error_message = "El artefacto se construye y valida para Python 3.12."
  }
}

variable "arquitectura" {
  type        = string
  description = "Arquitectura de ejecucion."

  validation {
    condition     = var.arquitectura == "x86_64"
    error_message = "Las dependencias nativas del ZIP exigen x86_64."
  }
}

variable "memoria_mb" {
  type        = number
  description = "Memoria. Valor de laboratorio; D-12 sigue abierta."

  validation {
    condition     = var.memoria_mb >= 128 && var.memoria_mb <= 10240 && floor(var.memoria_mb) == var.memoria_mb
    error_message = "La memoria debe ser un entero de 128 a 10240 MB; D-12 fija el valor medido."
  }
}

variable "timeout_s" {
  type        = number
  description = "Timeout. Valor de laboratorio; D-12 sigue abierta."

  validation {
    condition     = var.timeout_s >= 1 && var.timeout_s <= 900 && floor(var.timeout_s) == var.timeout_s
    error_message = "El timeout debe ser un entero de 1 a 900 segundos; D-12 fija el valor medido."
  }
}

variable "variables_de_la_aplicacion" {
  type        = map(string)
  default     = {}
  description = "Variables BLOG_* que lee la aplicacion."
}

variable "variables_del_sdk" {
  type        = map(string)
  default     = {}
  description = "Variables que el SDK necesita dentro del contenedor."
}

variable "dependencia_del_grupo_de_logs" {
  type        = any
  description = <<-DESC
    Referencia al grupo de logs, usada solo para ordenar la creacion. Se pasa
    como valor y no como `depends_on` del modulo para que la dependencia quede
    explicita en el grafo sin acoplar los modulos entre si.
  DESC
}

variable "red_de_lambda" {
  type = object({
    ids_de_subredes = list(string)
    id_sg_lambda    = string
  })
  description = "Dos subredes privadas y sg-lambda del contrato de terraform-datos."

  validation {
    condition = (
      length(var.red_de_lambda.ids_de_subredes) == 2 &&
      length(toset(var.red_de_lambda.ids_de_subredes)) == 2 &&
      alltrue([for id in var.red_de_lambda.ids_de_subredes : can(regex("^subnet-([0-9a-f]{8}|[0-9a-f]{17})$", id))]) &&
      can(regex("^sg-([0-9a-f]{8}|[0-9a-f]{17})$", var.red_de_lambda.id_sg_lambda))
    )
    error_message = "Es obligatorio declarar dos subredes distintas y el ID de sg-lambda."
  }
}

variable "concurrencia_reservada" {
  type        = number
  default     = null
  description = "Envolvente provisional D-12; el plan real exige aprobación explícita."
  validation {
    condition     = var.concurrencia_reservada == null ? true : var.concurrencia_reservada >= 1 && floor(var.concurrencia_reservada) == var.concurrencia_reservada
    error_message = "La concurrencia reservada explícita debe ser un entero positivo."
  }
}
