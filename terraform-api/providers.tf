# Destinos diferentes, mismo grafo. Sin credenciales en Terraform.
provider "aws" {
  region                      = var.region
  allowed_account_ids         = [var.cuenta]
  skip_credentials_validation = var.laboratorio
  skip_metadata_api_check     = var.laboratorio
  skip_requesting_account_id  = false
  skip_region_validation      = var.laboratorio

  endpoints {
    apigatewayv2 = var.endpoints_aws.apigatewayv2
    cloudwatch   = var.endpoints_aws.cloudwatch
    lambda       = var.endpoints_aws.lambda
    logs         = var.endpoints_aws.logs
    sns          = var.endpoints_aws.sns
    sts          = var.endpoints_aws.sts
  }

  default_tags {
    tags = var.etiquetas
  }
}
