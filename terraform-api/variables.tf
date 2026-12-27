variable "region" {
  type        = string
  description = "Region declarada del destino; igual a la del contrato de Lambda."
  validation {
    condition     = can(regex("^[a-z]{2}(-[a-z]+)+-[0-9]$", var.region))
    error_message = "Region AWS invalida."
  }
}

variable "cuenta" {
  type        = string
  description = "Cuenta verificada del destino, nunca una credencial."
  validation {
    condition     = can(regex("^[0-9]{12}$", var.cuenta))
    error_message = "Se exige una cuenta explicita de 12 digitos."
  }
}

variable "laboratorio" {
  type        = bool
  description = "Solo cambia el provider; nunca la topologia ni los recursos."
}

variable "endpoints_aws" {
  type = object({
    apigatewayv2 = optional(string)
    lambda       = optional(string)
    sts          = optional(string)
  })
  default     = {}
  description = "Endpoints locales validados; vacios en AWS. Lambda administra el permiso."
}

variable "prefijo" {
  type = string
  validation {
    condition     = can(regex("^[a-z0-9][a-z0-9-]{1,30}[a-z0-9]$", var.prefijo))
    error_message = "Prefijo invalido: 3 a 32 caracteres minusculos, digitos y guiones."
  }
}

variable "etiquetas" {
  type    = map(string)
  default = {}
}

variable "nombre_de_la_funcion" {
  type        = string
  description = "Output del root de aplicacion, transportado por el orquestador."
  validation {
    condition     = can(regex("^[A-Za-z0-9_-]{1,64}$", var.nombre_de_la_funcion))
    error_message = "Se exige un nombre de funcion Lambda sin alias ni ARN."
  }
}

variable "arn_de_invocacion_de_la_funcion" {
  type        = string
  description = "invoke_arn recibido de aplicacion; cuenta, region y nombre deben coincidir."
  validation {
    condition     = var.arn_de_invocacion_de_la_funcion == "arn:aws:apigateway:${var.region}:lambda:path/2015-03-31/functions/arn:aws:lambda:${var.region}:${var.cuenta}:function:${var.nombre_de_la_funcion}/invocations"
    error_message = "El invoke_arn no coincide con nombre, region y cuenta del contrato."
  }
}

variable "lambda_timeout_s" {
  type        = number
  description = "Timeout publicado por aplicacion. API espera como maximo ese tiempo o 30 s."
  validation {
    condition     = var.lambda_timeout_s >= 1 && var.lambda_timeout_s <= 900 && floor(var.lambda_timeout_s) == var.lambda_timeout_s
    error_message = "Timeout de Lambda invalido."
  }
}

variable "nombre_del_stage" {
  type        = string
  description = "Explicito: $default solo en el laboratorio; produccion la decide Task033."
}
