# Contrato nombre/invoke_arn/timeout lo escribe el orquestador tras aplicar Lambda.
region      = "us-east-1"
cuenta      = "000000000000"
laboratorio = true
prefijo     = "blog-lab"
etiquetas = {
  Proyecto = "personal-blog"
  Entorno  = "laboratorio"
  Gestion  = "terraform"
  Tarea    = "Task-025"
}

# El laboratorio la necesita abierta; el ensayo del cierre la declara cerrada.
api_cerrada = false

# Los mismos valores que produccion (DH-033-2). El emulador los guarda y no los aplica.
limites = {
  general    = { rafaga = 20, por_segundo = 10 }
  login      = { rafaga = 5, por_segundo = 1 }
  auxiliares = { rafaga = 2, por_segundo = 1 }
}
