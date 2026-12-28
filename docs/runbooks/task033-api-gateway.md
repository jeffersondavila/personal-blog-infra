# Task033 — Desplegar, validar y revertir API Gateway

**Preparado offline el 2026-12-27 (America/Guatemala). Nada de este documento se ha
ejecutado en AWS.** El despliegue sigue bloqueado por las condiciones de
[§1](#1-condiciones-de-entrada). [§10](#10-qué-se-ha-probado-y-dónde) dice qué comandos se
probaron y dónde.

Publica la Lambda de Task032 mediante API Gateway, según el
[diseño aprobado](../architecture/task033-api-gateway-design.md). Para una urgencia con la API
abierta, ve directamente a [§7](#7-cerrar-la-api-comprobarlo-y-reabrirla).

## 1. Condiciones de entrada

Si falta una, no se prepara ni siquiera el plan.

| # | Condición | Cómo se comprueba |
| --- | --- | --- |
| 1 | Terraform oficial con Go 1.26.12 o 1.27.5, `x/net` 0.64.0 y `klauspost/compress` 1.20.2 o posteriores | Trivy sobre el binario oficial: cero HIGH o CRITICAL con corrección |
| 2 | Provider de AWS oficial con Go 1.27.5 y `x/net` 0.64.0 o posteriores | Igual |
| 3 | Pillow 13.1.0 en el lock del backend y un ZIP nuevo, construido dos veces con el mismo resultado | `pip-audit` sin hallazgos y verificación del paquete |
| 4 | Las versiones nuevas de Terraform y del provider ya están en `main`, en todos los roots, y el CI pasó | `versions.tf`, `.terraform.lock.hcl` y `scripts/laboratorio/herramientas.py` |
| 5 | Base de vulnerabilidades de Trivy vigente ese día | El gate lo exige con `--revision` |
| 6 | La cuenta sigue activa. El plan gratuito termina el 2027-03-15 (**R-47**) | `aws freetier get-account-plan-state --region us-east-1` |
| 7 | Autorización expresa del usuario para cada plan y, después, para cada apply | Por escrito, con el SHA-256 del plan |

Las aceptaciones temporales de S-09 no cuentan y no se amplían para desplegar. Un CI en verde
tampoco autoriza nada.

**Al cambiar de versión del provider**, el plan puede traer atributos nuevos y el gate se
bloqueará. Es lo previsto: se analiza el atributo y se ajusta el gate en un cambio revisado.
Nunca se omite.

## 2. Orden

| Paso | Root | Cambio | Fase del gate |
| --- | --- | --- | --- |
| [4](#4-actualizar-la-lambda) | `terraform` | Una modificación: el ZIP nuevo y las variables aprobadas | `actualizacion-lambda` |
| [5](#5-crear-la-api) | `terraform-api` | Once altas | `api` |
| [6](#6-validar-en-aws) | — | Comprobaciones con la API abierta | — |
| [7](#7-cerrar-la-api-comprobarlo-y-reabrirla) | — | Cierre de la API | — |

La Lambda va primero para no publicar una función con vulnerabilidades conocidas. La fase `api`
lo exige: lee el state de la aplicación y comprueba que la función ya ejecuta el ZIP aprobado.

## 3. Preparar la ventana

### 3.1 Consola

Sesión federada de `PersonalBlogAdministrator` renovada con
`aws login --profile personal-blog --region us-east-2`. La carpeta privada está fuera de Git y
solo tienen acceso su propietario y `SYSTEM`.

```powershell
$ErrorActionPreference = 'Stop'
$Infra     = 'C:\Users\jeffe\Downloads\Blog_Personal\personal-blog-infra'
$Backend   = 'C:\Users\jeffe\Downloads\Blog_Personal\personal-blog-backend'
$Privado   = Join-Path $env:LOCALAPPDATA 'PersonalBlog\application\task033'
$Evidencia = Join-Path $Privado 'evidencias'
$Terraform = '<ruta del terraform.exe oficial ya verificado>'
$env:TF_WORKSPACE = 'default'
$env:TF_IN_AUTOMATION = '1'
$env:CHECKPOINT_DISABLE = '1'
$env:AWS_PROFILE = 'personal-blog'
$env:AWS_REGION = 'us-east-2'
$env:AWS_EC2_METADATA_DISABLED = 'true'
$env:AWS_IGNORE_CONFIGURED_ENDPOINT_URLS = 'true'
New-Item -ItemType Directory -Force $Evidencia, "$Privado\actualizacion-lambda", "$Privado\api" | Out-Null

aws sts get-caller-identity
```

Resultado esperado: la cuenta del proyecto y una sesión de `PersonalBlogAdministrator`.

### 3.2 Backends

Cada root usa su propia carpeta de datos y su propio archivo privado de backend, según
[`backend-s3.tfbackend.example`](../../terraform-api/backend-s3.tfbackend.example). La clave de
`terraform-api` es `application/api/terraform.tfstate`. La del root `terraform` no quedó escrita
en Task032: se lee en el bucket de state y se anota en el expediente.

```powershell
aws s3 ls s3://<bucket de state>/application/ --recursive

foreach ($Root in 'terraform', 'terraform-api') {
  [IO.File]::WriteAllText("$Infra\$Root\backend.generado.tf", "terraform {`n  backend `"s3`" {}`n}`n")
  $env:TF_DATA_DIR = "$Privado\datos-$Root"
  & $Terraform "-chdir=$Infra\$Root" init -reconfigure -input=false -lockfile=readonly "-backend-config=$Privado\$Root.tfbackend"
}
```

`-reconfigure` no migra nada: el state del laboratorio pertenece a otro destino. Antes de operar
con un root hay que volver a fijar `TF_DATA_DIR`.

### 3.3 Evidencias

Los 10 archivos de la carpeta `$Evidencia`, con estos nombres exactos:

| Archivo | Qué es |
| --- | --- |
| `personal-blog-backend-lambda.zip`, `personal-blog-backend-lambda.zip.sha256`, `manifiesto.json` | El paquete aprobado, tal como lo genera `empaquetar_lambda.py construir` |
| `reproducido.zip` | El mismo paquete, construido por segunda vez desde cero |
| `pip-audit.json` | Auditoría de `requirements.lock` |
| `terraform_<versión>_linux_amd64.zip`, `terraform-provider-aws_<versión>_linux_amd64.zip` | Descargas oficiales, con firma y SHA-256 comprobados |
| `trivy-zip.json`, `trivy-terraform.json`, `trivy-provider.json` | Informes de Trivy del ZIP extraído y de los dos binarios |

El índice `evidencias.json` une esos archivos con las fuentes exactas de los dos repositorios.
Se genera desde la raíz de infra, con los dos repositorios limpios y en el commit que se despliega:

```powershell
@'
import json, sys
from pathlib import Path
from scripts.lambda_gate import gate
backend, carpeta, vencimiento = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
sujetos = {"zip": gate.sha(carpeta / gate.ZIP), "terraform": gate.bin_sha(carpeta / gate.TF_ZIP, "terraform"),
           "provider": gate.bin_sha(carpeta / gate.AWS_ZIP, "terraform-provider-aws_")}
(carpeta / "evidencias.json").write_text(json.dumps({
    "schema": "personal-blog/lambda-gate-v1", "fuentes": gate.huellas_fuente(Path.cwd(), backend),
    "archivos": {n: gate.sha(carpeta / n) for n in sorted(gate.PAQUETE)},
    "trivy": {k: {"subject_sha256": v, "db_next_update": vencimiento} for k, v in sujetos.items()},
}, indent=1), encoding="utf-8")
print(gate.sha(carpeta / "evidencias.json"))
'@ | Set-Content -Encoding ascii "$Privado\sellar_evidencias.py"

Set-Location $Infra
$env:PYTHONPATH = $Infra
python -B "$Privado\sellar_evidencias.py" $Backend $Evidencia '<NextUpdate de metadata.json de la base de Trivy>'
```

La salida es el SHA-256 del índice. Se anota: el gate lo pide con `--sha256-revisado`.

### 3.4 Contrato

`contrato.json` es el de Task032, con las lecturas de AWS repetidas ese día y dos campos nuevos:

| Campo | Valor |
| --- | --- |
| `zip_anterior_sha256` | El ZIP desplegado hoy: `9236ed80f82c4010188d728bfa0ca3937321c581e692546ba85453994587e810` |
| `origenes_del_panel` | `[]`. Los orígenes reales llegan con Task034 o Task035 |

Los orígenes solo se admiten como `https://` y sin ruta ni puerto. Lo que declare este campo debe
coincidir con `BLOG_ADMIN_ALLOWED_ORIGINS`.

### 3.5 Revisar un plan con el gate

Los pasos 4 y 5 usan estas dos funciones. La primera une el plan, el state y el contrato con el
ZIP aprobado. La segunda ejecuta el gate en Linux, sin red y con el código montado en solo
lectura.

```powershell
function New-Revision([string]$Fase) {
  $Carpeta = "$Privado\$Fase"
  Copy-Item "$Privado\contrato.json" $Carpeta
  @'
import json, sys
from pathlib import Path
from scripts.lambda_gate import gate
carpeta, evidencias, fase = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
nombres = ["contrato.json", "estado.tfstate", "plan.tfplan"] + (["aplicacion.tfstate"] if fase == "api" else [])
(carpeta / "revision.json").write_text(json.dumps({
    "fase": fase, "zip_sha256": gate.sha(evidencias / gate.ZIP), "archivos": {n: gate.sha(carpeta / n) for n in nombres},
}, indent=1), encoding="utf-8")
'@ | Set-Content -Encoding ascii "$Privado\sellar_revision.py"
  Set-Location $Infra
  $env:PYTHONPATH = $Infra
  python -B "$Privado\sellar_revision.py" $Carpeta $Evidencia $Fase
  Get-FileHash -Algorithm SHA256 "$Carpeta\plan.tfplan", "$Carpeta\revision.json" | Format-List Path, Hash
}

function Invoke-Gate([string]$Fase) {
  $Montajes = foreach ($Carpeta in 'scripts', 'security', 'terraform', 'terraform-datos', 'terraform-api') {
    '--mount'; "type=bind,source=$Infra\$Carpeta,target=/infra/$Carpeta,readonly"
  }
  $HuellaEvidencias = (Get-FileHash -Algorithm SHA256 "$Evidencia\evidencias.json").Hash.ToLower()
  $HuellaRevision = (Get-FileHash -Algorithm SHA256 "$Privado\$Fase\revision.json").Hash.ToLower()
  docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges:true `
    --tmpfs /tmp:rw,exec,nosuid,nodev,size=1300m --workdir /infra @Montajes `
    --mount "type=bind,source=$Backend,target=/backend,readonly" `
    --mount "type=bind,source=$Evidencia,target=/evidencias,readonly" `
    --mount "type=bind,source=$Privado\$Fase,target=/revision,readonly" `
    python:3.12.14-slim python -B -m scripts.lambda_gate.gate /evidencias --backend /backend `
    --sha256-revisado $HuellaEvidencias --fase $Fase --revision /revision --sha256-revision $HuellaRevision
}
```

Resultado esperado de `Invoke-Gate`:

```text
Guardas del plan guardado y estado exactos aprobadas para <fase>.
La autorización de plan real corresponde a una revisión humana separada.
```

Cualquier otra salida es un bloqueo, con su código entre paréntesis. No se corrige el expediente
para que pase: se investiga la causa ([§9](#9-si-algo-falla)). Tarda unos tres minutos.

## 4. Actualizar la Lambda

**Plan.** `lambda.tfvars` es el archivo privado de Task032 con tres cambios:

- `lambda_zip_path` apunta al ZIP nuevo, dentro de `$Evidencia`.
- `variables_de_la_aplicacion` añade `BLOG_TRUSTED_PROXY_HOP_COUNT = "0"`.
- `BLOG_ADMIN_ALLOWED_ORIGINS` no se añade mientras `origenes_del_panel` esté vacío.

```powershell
$env:TF_DATA_DIR = "$Privado\datos-terraform"
$Fase = "$Privado\actualizacion-lambda"
& $Terraform "-chdir=$Infra\terraform" plan -input=false -lock-timeout=30s "-var-file=$Privado\lambda.tfvars" "-out=$Fase\plan.tfplan"
cmd /c "`"$Terraform`" -chdir=`"$Infra\terraform`" state pull > `"$Fase\estado.tfstate`""
```

El plan debe terminar en `0 to add, 1 to change, 0 to destroy`. Se usa `cmd` porque
PowerShell 5.1 guardaría el state en UTF-16.

**Gate.**

```powershell
New-Revision 'actualizacion-lambda'
Invoke-Gate 'actualizacion-lambda'
```

**Autorización.** Se presentan al usuario el SHA-256 del plan, la salida del gate y las tres
diferencias: `filename`, `source_code_hash` y `environment`. La cuarta, `last_modified`, la calcula
AWS. No se continúa sin su respuesta.

**Apply.** Justo antes se vuelve a comprobar el ZIP: Terraform guardó su hash al planificar, pero
sube el archivo que encuentre en ese momento.

```powershell
(Get-FileHash -Algorithm SHA256 "$Evidencia\personal-blog-backend-lambda.zip").Hash.ToLower()
& $Terraform "-chdir=$Infra\terraform" apply -input=false -lock-timeout=30s "$Fase\plan.tfplan"
```

**Comprobación.**

```powershell
aws lambda get-function-configuration --function-name blog-prod-backend --query "{Zip:CodeSha256,Saltos:Environment.Variables.BLOG_TRUSTED_PROXY_HOP_COUNT,Estado:LastUpdateStatus,Memoria:MemorySize,Limite:Timeout}"

foreach ($Ruta in '/health', '/ready') {
  $Evento = @{ version = '2.0'; routeKey = "GET $Ruta"; rawPath = $Ruta; rawQueryString = ''; isBase64Encoded = $false
    headers = @{ host = 'localhost' }
    requestContext = @{ stage = '$default'; requestId = 'task033'; http = @{
      method = 'GET'; path = $Ruta; sourceIp = '127.0.0.1'; protocol = 'HTTP/1.1'; userAgent = 'task033' } } }
  [IO.File]::WriteAllText("$Privado\evento.json", ($Evento | ConvertTo-Json -Depth 5))
  aws lambda invoke --function-name blog-prod-backend --cli-binary-format raw-in-base64-out --payload "file://$Privado\evento.json" "$Privado\respuesta.json"
  Get-Content "$Privado\respuesta.json"
}
```

| Comprobación | Resultado esperado |
| --- | --- |
| `Zip` | El SHA-256 del ZIP aprobado, en base64: el mismo valor que la salida `hash_del_codigo_desplegado` |
| `Saltos`, `Estado`, `Memoria`, `Limite` | `0`, `Successful`, 512 y 30 |
| `/health` y `/ready` | `"statusCode": 200` en los dos |
| Segundo plan | Repetir el plan con `-detailed-exitcode`: código 0 |

Si `/ready` no responde 200, no se sigue con la API.

## 5. Crear la API

**Plan.** `api.tfvars` sale de
[la plantilla](../../terraform-api/entornos/produccion/produccion.tfvars.example), con la cuenta
real. Los otros tres valores llegan de las salidas de la Lambda, en un archivo JSON. No se pasan con
`-var`: Terraform guardaría el tiempo máximo como texto y el gate bloquearía el plan.

```powershell
$env:TF_DATA_DIR = "$Privado\datos-terraform"
$Fase = "$Privado\api"
$Salidas = & $Terraform "-chdir=$Infra\terraform" output -json | ConvertFrom-Json
$Entradas = @{}
foreach ($Nombre in 'nombre_de_la_funcion', 'arn_de_invocacion_de_la_funcion', 'lambda_timeout_s') {
  $Entradas[$Nombre] = $Salidas.$Nombre.value
}
[IO.File]::WriteAllText("$Privado\salidas-de-lambda.tfvars.json", ($Entradas | ConvertTo-Json))
cmd /c "`"$Terraform`" -chdir=`"$Infra\terraform`" state pull > `"$Fase\aplicacion.tfstate`""

$env:TF_DATA_DIR = "$Privado\datos-terraform-api"
cmd /c "`"$Terraform`" -chdir=`"$Infra\terraform-api`" state pull > `"$Fase\estado.tfstate`""
$Variables = "-var-file=$Privado\api.tfvars", "-var-file=$Privado\salidas-de-lambda.tfvars.json"
& $Terraform "-chdir=$Infra\terraform-api" plan -input=false -lock-timeout=30s @Variables "-out=$Fase\plan.tfplan"
```

El plan debe terminar en `11 to add, 0 to change, 0 to destroy`. `estado.tfstate` debe ser un
state de versión 4 sin recursos ni salidas.

**Gate y autorización.** Igual que en §4, con la fase `api`:

```powershell
New-Revision 'api'
Invoke-Gate 'api'
```

**Apply.** Desde este momento la API responde en internet.

```powershell
& $Terraform "-chdir=$Infra\terraform-api" apply -input=false -lock-timeout=30s "$Fase\plan.tfplan"
$Api = & $Terraform "-chdir=$Infra\terraform-api" output -raw endpoint_del_api
$Id  = & $Terraform "-chdir=$Infra\terraform-api" output -raw id_del_api
```

Si el apply falla a medias, primero se cierra la API si llegó a crearse
([§7](#7-cerrar-la-api-comprobarlo-y-reabrirla)). Después se diagnostica. Terraform conserva en el
state lo que alcanzó a crear.

**Segundo plan.**

```powershell
& $Terraform "-chdir=$Infra\terraform-api" plan -input=false -lock-timeout=30s -detailed-exitcode @Variables "-out=$Privado\api-segundo.tfplan"
$LASTEXITCODE
& $Terraform "-chdir=$Infra\terraform-api" show -json "$Privado\api-segundo.tfplan" | Set-Content -Encoding utf8 "$Privado\api-segundo.json"
```

Resultado esperado: código 0. En `resource_drift` se espera que varios atributos pasen de nulo a
vacío. Es la forma en que el provider lee lo que no se declaró, no un cambio en AWS:

| Recurso | Atributos |
| --- | --- |
| API, stage, grupo de registro y alarmas | `tags`, y además `stage_variables` en el stage |
| Integración | `request_parameters`, `request_templates` |
| Las cuatro rutas | `authorization_scopes`, `request_models` |
| Las dos alarmas | `alarm_actions`, `insufficient_data_actions`, `ok_actions` |

Cualquier otra diferencia se investiga antes de seguir. Fijar esa representación en el state es
opcional y exige su propia autorización, porque escribe el state:

```powershell
& $Terraform "-chdir=$Infra\terraform-api" plan -refresh-only -input=false -lock-timeout=30s @Variables "-out=$Privado\api-refresco.tfplan"
```

## 6. Validar en AWS

Con la API abierta el tiempo justo. Un resultado distinto detiene la validación y se cierra la API.

```powershell
# a. Rutas publicadas y cerradas
curl.exe -s -i -w "`n" "$Api/health"
foreach ($Ruta in '/', '/ready', '/docs', '/openapi.json') { curl.exe -s -o NUL -w "$Ruta %{http_code}`n" "$Api$Ruta" }
curl.exe -s -o NUL -w "POST /health %{http_code}`n" -X POST "$Api/health"
curl.exe -s -o NUL -w "panel sin sesion %{http_code}`n" "$Api/api/v1/admin/auth/me"

# b. Ráfaga: 20 peticiones a una ruta que admite 2
curl.exe -s -o NUL -w "%{http_code}`n" --parallel --parallel-immediate --parallel-max 20 "$Api/health?n=[1-20]" | Group-Object -NoElement

# c. Configuración leída de AWS
aws apigatewayv2 get-routes --api-id $Id --query "Items[].RouteKey"
aws apigatewayv2 get-stage --api-id $Id --stage-name '$default' --query "{General:DefaultRouteSettings,PorRuta:RouteSettings}"
aws lambda get-policy --function-name blog-prod-backend --query Policy --output text
aws cloudwatch describe-alarms --alarm-name-prefix blog-prod-api --query "MetricAlarms[].{Nombre:AlarmName,Estado:StateValue,Avisa:ActionsEnabled}"

# d. Registro de acceso, unos minutos después
aws logs tail /aws/apigateway/blog-prod-api --since 30m --format short
```

| Comprobación | Resultado esperado | Por qué solo se sabe en AWS |
| --- | --- | --- |
| a. `/health` | 200 con la cabecera `X-Request-ID`, que añade el backend | Permiso de invocación limitado al stage y TLS |
| a. Cerradas | 404 sin `X-Request-ID` | — |
| a. Panel sin sesión | 401 | — |
| b. Ráfaga | Aparece algún 429 | Floci no aplica los límites. AWS los trata como objetivo: el número exacto varía |
| c. Rutas y límites | Las cuatro aprobadas. General 20 y 10; login 5 y 1; las otras dos 2 y 1 | — |
| c. Permiso | `AWS:SourceArn` termina en `:<id>/$default/*` | Floci no lo comprueba al invocar |
| c. Alarmas | Las dos, con `Avisa` en `false` | Floci no las evalúa |
| d. Registro | Solo los 13 campos aprobados. Ninguna dirección IP, cabecera, cookie ni ruta escrita por el visitante | Floci no genera el registro |

**Para anotar.** Son preguntas que solo se responden aquí, sin criterio de aprobado o rechazado:

1. ¿Qué código da la API cerrada? AWS no lo documenta. Se ve en §7.
2. ¿Por qué ruta entra un login codificado? Enviar
   `curl.exe -s -o NUL -w "%{http_code}" -X POST "$Api/api/v1/admin/auth/%6Cogin"` y buscar el
   campo `ruta` en el registro. Si es `ANY /api/v1/{proxy+}`, esa petición gasta el cupo general y
   no el del login. D-09 la limita igual en el backend.
3. ¿Qué error ve el visitante cuando la Lambda agota sus 20 ejecuciones? Buscar en el registro
   líneas con `integracion_estado` 429 y anotar su `estado`.
4. ¿El límite general cuenta también las rutas con límite propio? Enviar 20 peticiones a la vez a
   cada una y contar los códigos. Si las 20 del panel reciben 401, los cupos son independientes.
   AWS aplica los límites como objetivo, así que se repite tres veces antes de anotar nada:

```powershell
curl.exe -s -w "%{url} %{http_code}`n" --parallel --parallel-immediate --parallel-max 40 -o NUL "$Api/api/v1/admin/auth/me?n=[1-20]" -o NUL "$Api/health?n=[1-20]" |
  ForEach-Object { $_ -replace '^https?://[^/]+|\?n=\d+' } | Group-Object -NoElement | Format-Table -AutoSize
```

La prueba completa de R-46, con once accesos fallidos que rotan una cabecera falsificada, necesita
las tablas de Task036. Hasta entonces el login, el perfil y el sitemap responden 500.

Al activar el registro, AWS crea por su cuenta la política `AWSLogDeliveryWrite20150319` en
CloudWatch Logs. Terraform no la administra. Se anota su existencia:
`aws logs describe-resource-policies --query "resourcePolicies[].policyName"`.

## 7. Cerrar la API, comprobarlo y reabrirla

Tres comandos. No tocan la Lambda ni los datos, y no necesitan Terraform ni el gate. Hace falta la
orden del usuario en ese momento.

Si no se conoce el identificador:

```powershell
$Id = aws apigatewayv2 get-apis --region us-east-2 --query "Items[?Name=='blog-prod-api'].ApiId" --output text
$Api = "https://$Id.execute-api.us-east-2.amazonaws.com"
```

**Cerrar:**

```powershell
aws apigatewayv2 update-api --api-id $Id --disable-execute-api-endpoint --region us-east-2
```

**Comprobar que quedó cerrada.** Hacen falta las dos cosas:

```powershell
aws apigatewayv2 get-api --api-id $Id --query DisableExecuteApiEndpoint --region us-east-2
curl.exe -s -o NUL -w "%{http_code}`n" "$Api/health"
```

- La primera línea debe ser `true`.
- La segunda, cualquier código que no sea 200. En Floci es 404. AWS puede tardar unos segundos en
  aplicarlo: se repite hasta que cambie.

**Reabrir y comprobar:**

```powershell
aws apigatewayv2 update-api --api-id $Id --no-disable-execute-api-endpoint --region us-east-2
aws apigatewayv2 get-api --api-id $Id --query DisableExecuteApiEndpoint --region us-east-2
curl.exe -s -o NUL -w "%{http_code}`n" "$Api/health"
```

Resultado esperado: `false` y 200.

**Mientras esté cerrada, no se aplica `terraform-api`.** Su plan propone reabrirla, porque la
configuración la declara abierta. Esa es la única diferencia que debe mostrar.

**Permiso IAM mínimo** para quien solo deba hacer esto. `PersonalBlogAdministrator` ya lo tiene, y
Task033 no crea ninguna identidad nueva.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CerrarYReabrirLaApi",
      "Effect": "Allow",
      "Action": "apigateway:PATCH",
      "Resource": "arn:aws:apigateway:us-east-2::/apis/<id>",
      "Condition": { "Null": { "apigateway:Request/DisableExecuteApiEndpoint": "false" } }
    },
    {
      "Sid": "ComprobarElCierre",
      "Effect": "Allow",
      "Action": "apigateway:GET",
      "Resource": "arn:aws:apigateway:us-east-2::/apis/<id>"
    }
  ]
}
```

La condición rechaza las peticiones que no toquen el cierre. No impide que una misma petición
cambie además otro dato de la API. Está escrita según la referencia de AWS y sin probar: Floci no
evalúa IAM.

**La API queda cerrada al terminar la validación**, hasta que Task034 la necesite y tenga
comprobado el aviso por correo de las dos alarmas
([diseño §6.1](../architecture/task033-api-gateway-design.md#61-aviso-por-correo-requisito-de-task034)).

## 8. Revertir

| Situación | Qué hacer |
| --- | --- |
| Abuso, gasto o error grave | Cerrar la API (§7). Es la primera acción en todos los casos |
| La Lambda actualizada falla | Cerrar la API y corregir con un ZIP nuevo, con el paso 4 completo. **No se vuelve al ZIP actual**: lleva Pillow 13.0.0. Un ZIP anterior solo sirve si ese día tiene cero hallazgos |
| La API está mal configurada | Cerrarla. Corregir el código, revisar y desplegar. Un cambio posterior a las once altas necesita su propia fase del gate |
| Hay que retirar la API | Exportar el registro y destruir solo `terraform-api`, como se indica debajo. La Lambda queda privada, como hoy |

**Retirar la API. Destructivo: borra la API, su dirección, el registro de acceso y las alarmas.**
Exige autorización con el plan delante. El gate no tiene una fase para esto: la revisión es
humana.

```powershell
aws logs filter-log-events --log-group-name /aws/apigateway/blog-prod-api --output json | Set-Content -Encoding utf8 "$Privado\registro-de-acceso.json"
$env:TF_DATA_DIR = "$Privado\datos-terraform-api"
& $Terraform "-chdir=$Infra\terraform-api" plan -destroy -input=false -lock-timeout=30s @Variables "-out=$Privado\api-retirada.tfplan"
& $Terraform "-chdir=$Infra\terraform-api" apply -input=false -lock-timeout=30s "$Privado\api-retirada.tfplan"
```

El plan debe decir `0 to add, 0 to change, 11 to destroy`. Después,
`aws apigatewayv2 get-apis --query "Items[].Name"` no debe mostrar `blog-prod-api`. La política
`AWSLogDeliveryWrite20150319` puede quedar: no la creó Terraform. Una API nueva tendrá otro
identificador y otra dirección.

## 9. Si algo falla

**El gate bloquea:**

| Código | Significado |
| --- | --- |
| `PIP_AUDIT_INCOMPLETO_O_CON_HALLAZGOS`, `TRIVY_ACCIONABLES` | Hay una vulnerabilidad. No se despliega, aunque S-09 la acepte |
| `TRIVY_DB_VENCIDA` | Los informes son viejos. Actualizar la base y repetir los tres escaneos |
| `FUENTES`, `ZIP_FUENTES` | El código cambió después de sellar las evidencias o de construir el ZIP |
| `ACTUALIZACION_REFRESH` | Alguien cambió la Lambda, su rol o su registro fuera de Terraform |
| `ACTUALIZACION_SOLO_CODIGO_Y_ENTORNO`, `ACTUALIZACION_ACCION_O_DIRECCION` | El plan toca algo más que el ZIP y las variables |
| `STATE_OUTPUTS`, `APLICACION_ZIP` en la fase `api` | La Lambda todavía no ejecuta el ZIP aprobado. Falta el paso 4 |
| `API_VALORES`, `API_INVENTARIO`, `API_REFERENCIA` | El plan no coincide con el diseño. El mensaje nombra el recurso |

**La API no responde como se espera:**

| Síntoma | Causa probable | Comprobación |
| --- | --- | --- |
| 500 en `/health` y `/health` funciona por invocación directa | El permiso de la Lambda no cubre la llamada | Campo `integracion_error` del registro y `aws lambda get-policy`. Cerrar la API; el permiso se corrige en Terraform |
| 429 en todas las rutas | Un límite quedó en 0 | `aws apigatewayv2 get-stage` |
| 500 en login, perfil o sitemap | La base no tiene tablas hasta Task036 | Es lo esperado |
| 5xx con `integracion_estado` 429 | La Lambda agotó sus 20 ejecuciones | Métrica `Throttles` de la función |
| 404 en una ruta publicada | La API está cerrada o la ruta no coincide | `get-api` y `get-routes` |
| El navegador muestra un error de red | Un error del gateway no lleva cabeceras CORS | Repetir la petición con `curl.exe -i` |

## 10. Qué se ha probado y dónde

**2026-12-28, contra Floci 2.3.0.** Se extrajeron los bloques PowerShell de este documento y se
ejecutaron en orden, en Windows, con Terraform 1.17.1 y AWS CLI 2.37.1. Solo cambiaron las rutas,
los nombres, la cuenta (ficticia) y el tamaño de las ráfagas. Los informes de vulnerabilidades eran
simulados: con los reales, el gate bloquea.

| Parte | Resultado en Floci | Qué falta comprobar en AWS |
| --- | --- | --- |
| §3 Preparación | State en S3 con lock nativo. El gate de Linux lee un plan hecho en Windows | Sesión, bucket y evidencias reales |
| §4 Lambda | 0 altas, 1 cambio, 0 bajas. `/health` 200. `/ready` 503, porque el emulador no tiene base de datos | `/ready` 200 y segundo plan con código 0 |
| §5 API | 11 altas. Drift igual al de la tabla. El segundo plan da código 2 por `ip_address_type`, que Floci no devuelve | Segundo plan con código 0 |
| §6 Validación | Rutas publicadas y cerradas, límites, permiso y alarmas como en la tabla | 429, registro de acceso, permiso efectivo, TLS y las cuatro preguntas |
| §7 Cierre | Cerrada: `true` y 404. Reabierta: `false` y 200 | Tiempo que tarda y código exacto. Permiso IAM mínimo |
| §8 Retirada | 0 altas, 0 cambios, 11 bajas. Lambda y su registro intactos | Contenido del registro exportado |

En Floci no se lanzaron las ráfagas completas. No aplica los límites y abre un contenedor por cada
petición simultánea, así que 20 peticiones agotan la memoria del equipo.

El ensayo corrigió dos pasos: las salidas de la Lambda se entregan en un archivo JSON, porque con
`-var` el gate bloqueaba el plan, y la segunda ráfaga de §6 descarta la salida de las dos rutas.
