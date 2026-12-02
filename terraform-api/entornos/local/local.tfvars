# Contrato nombre/invoke_arn/timeout lo escribe el orquestador tras aplicar Lambda.
region           = "us-east-1"
cuenta           = "000000000000"
laboratorio      = true
prefijo          = "blog-lab"
nombre_del_stage = "$default"
etiquetas = {
  Proyecto = "personal-blog"
  Entorno  = "laboratorio"
  Gestion  = "terraform"
  Tarea    = "Task-025"
}
