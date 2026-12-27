output "arn" {
  value       = aws_iam_role.ejecucion.arn
  description = "ARN del rol de ejecucion, disponible cuando se adjunta su política de ENI."
  depends_on  = [aws_iam_role_policy.permisos]
}

output "nombre" {
  value       = aws_iam_role.ejecucion.name
  description = "Nombre del rol, usado al verificar su existencia tras el apply."
}
