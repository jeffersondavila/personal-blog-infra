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
| 4 | Las tres versiones nuevas ya están en `main`, las ramas de Task033 integran ese `main` y el CI pasó | [Procedimiento de adopción](adoptar-versiones-corregidas.md) completo |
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
`aws login --profile personal-blog --region us-east-2`. La carpeta privada está fuera de Git y hereda los
permisos de `PersonalBlog`: solo tienen acceso su propietario y `SYSTEM`. `$Lambda` es la carpeta con el
backend, las variables y el contrato con los que Task032 desplegó la función.

```powershell
$ErrorActionPreference = 'Stop'
$Infra     = 'C:\Users\jeffe\Downloads\Blog_Personal\personal-blog-infra'
$Backend   = 'C:\Users\jeffe\Downloads\Blog_Personal\personal-blog-backend'
$Custodia  = Join-Path $env:LOCALAPPDATA 'PersonalBlog\application'
$Lambda    = "$Custodia\lambda"
$Privado   = "$Custodia\task033"
$Evidencia = "$Privado\evidencias"
$env:TF_WORKSPACE = 'default'
$env:TF_IN_AUTOMATION = '1'
$env:CHECKPOINT_DISABLE = '1'
$env:AWS_PROFILE = 'personal-blog'
$env:AWS_REGION = 'us-east-2'
$env:AWS_EC2_METADATA_DISABLED = 'true'
$env:AWS_IGNORE_CONFIGURED_ENDPOINT_URLS = 'true'
$env:PYTHONUTF8 = '1'
$env:PYTHONPATH = $Infra
New-Item -ItemType Directory -Force $Evidencia, "$Privado\actualizacion-lambda", "$Privado\api" | Out-Null
Set-Location $Infra

$Terraform = [string]((python -B scripts/laboratorio/laboratorio.py --modo local herramientas) -match '^binario: ') -replace '^binario: '
& $Terraform version
(Get-Acl $Privado).Access.IdentityReference.Value
aws sts get-caller-identity
```

Resultado esperado: la versión adoptada de Terraform, cuyo SHA-256 comprueba el laboratorio; `SYSTEM` y
el usuario, nadie más; y la cuenta del proyecto con una sesión de `PersonalBlogAdministrator`.

### 3.2 Backends

Cada root usa su propia carpeta de datos y su propio archivo privado de backend. El de la Lambda es el
de Task032. El de la API es igual, con otra clave: `application/api/terraform.tfstate`. A los dos se les
añade la cuenta esperada.

```powershell
$Cuenta = (Get-Content -Raw "$Lambda\prod.tfvars.json" | ConvertFrom-Json).cuenta_esperada
$Lineas = @(Get-Content "$Lambda\remote.tfbackend") + "allowed_account_ids = [`"$Cuenta`"]"
[IO.File]::WriteAllLines("$Privado\terraform.tfbackend", $Lineas)
[IO.File]::WriteAllLines("$Privado\terraform-api.tfbackend", $Lineas.Replace('application/lambda/', 'application/api/'))
Select-String '^key' "$Privado\terraform*.tfbackend" | ForEach-Object Line

foreach ($Root in 'terraform', 'terraform-api') {
  [IO.File]::WriteAllText("$Infra\$Root\backend.generado.tf", "terraform {`n  backend `"s3`" {}`n}`n")
  $env:TF_DATA_DIR = "$Privado\datos-$Root"
  & $Terraform "-chdir=$Infra\$Root" init -reconfigure -input=false -lockfile=readonly "-backend-config=$Privado\$Root.tfbackend"
  & $Terraform "-chdir=$Infra\$Root" state list
}
```

Resultado esperado de `state list`: en `terraform`, una lectura `data.` y los cuatro recursos de la
Lambda; en `terraform-api`, `No state file was found!`. **Si `terraform` sale vacío, el backend no es el
correcto y no se sigue.**

`-reconfigure` no migra nada: el state del laboratorio pertenece a otro destino. Antes de operar
con un root hay que volver a fijar `TF_DATA_DIR`.

### 3.3 Evidencias

El gate lee 10 archivos de `$Evidencia`, con estos nombres exactos:

| Archivo | Qué es |
| --- | --- |
| `personal-blog-backend-lambda.zip`, `personal-blog-backend-lambda.zip.sha256`, `manifiesto.json` | El paquete que se va a desplegar |
| `reproducido.zip` | El mismo paquete, construido por segunda vez desde cero |
| `pip-audit.json` | Auditoría de `requirements.lock` |
| `terraform_<versión>_linux_amd64.zip`, `terraform-provider-aws_<versión>_linux_amd64.zip` | Descargas oficiales. El gate exige el SHA-256 fijado al adoptarlas |
| `trivy-zip.json`, `trivy-terraform.json`, `trivy-provider.json` | Informes de Trivy del paquete extraído y de los dos binarios |

Se generan con los dos repositorios limpios y en el commit que se despliega:

```powershell
# Paquete, construido dos veces
Set-Location $Backend
foreach ($Copia in 'A', 'B') { python scripts/empaquetar_lambda.py construir --destino "$Privado\paquete\$Copia" }
python scripts/empaquetar_lambda.py comparar "$Privado\paquete\A" "$Privado\paquete\B"
$Zip = 'personal-blog-backend-lambda.zip'
Copy-Item "$Privado\paquete\A\$Zip", "$Privado\paquete\A\$Zip.sha256", "$Privado\paquete\A\manifiesto.json" $Evidencia
Copy-Item "$Privado\paquete\B\$Zip" "$Evidencia\reproducido.zip"

# Dependencias
python -m venv "$Privado\auditor"
& "$Privado\auditor\Scripts\python.exe" -m pip install --quiet pip-audit==2.10.1
& "$Privado\auditor\Scripts\pip-audit.exe" --strict --disable-pip --requirement requirements.lock --format json --output "$Evidencia\pip-audit.json"

# Binarios oficiales
Set-Location $Infra
$TfZip, $AwsZip, $Tf, $Aws = python -B -c "from scripts.lambda_gate import gate; print(gate.TF_ZIP, gate.AWS_ZIP, gate.TF, gate.AWS, sep='\n')"
curl.exe -fsSL -o "$Evidencia\$TfZip" "https://releases.hashicorp.com/terraform/$Tf/$TfZip"
curl.exe -fsSL -o "$Evidencia\$AwsZip" "https://releases.hashicorp.com/terraform-provider-aws/$Aws/$AwsZip"
```

`comparar` debe decir que los dos paquetes son idénticos y `pip-audit`,
`No known vulnerabilities found`. Después, los tres escaneos con la base de Trivy de ese día:

```powershell
$Escaneo = "$Privado\escaneo"
$Sujetos = [ordered]@{ zip = $Zip; terraform = $TfZip; provider = $AwsZip }
foreach ($Sujeto in $Sujetos.Keys) {
  if (Test-Path "$Escaneo\$Sujeto") { Remove-Item -Recurse -Force "$Escaneo\$Sujeto" }
  New-Item -ItemType Directory -Force "$Escaneo\$Sujeto" | Out-Null
  & "$env:SystemRoot\System32\tar.exe" -xf "$Evidencia\$($Sujetos[$Sujeto])" -C "$Escaneo\$Sujeto"
  docker run --rm --mount "type=bind,source=$Escaneo,target=/escaneo" --mount "type=bind,source=$Evidencia,target=/evidencias" `
    aquasec/trivy:0.74.0@sha256:62b1e65e8869bc4b4c6aa4fa2b21595256c7c2f6018a9d9ad61caf87187c1969 --cache-dir /escaneo/trivy --quiet rootfs `
    --scanners vuln --severity LOW,MEDIUM,HIGH,CRITICAL --format json --output "/evidencias/trivy-$Sujeto.json" "/escaneo/$Sujeto"
}
$Vence = (Get-Content -Raw "$Escaneo\trivy\db\metadata.json" | ConvertFrom-Json).NextUpdate
$Vence
```

El índice `evidencias.json` une esos archivos con las fuentes exactas de los dos repositorios:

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

python -B "$Privado\sellar_evidencias.py" $Backend $Evidencia $Vence
```

La salida es el SHA-256 del índice. Se anota: el gate lo pide con `--sha256-revisado`.

### 3.4 Contrato y variables

El contrato y las variables de la Lambda salen de los de Task032. Las variables de la API, de
[la plantilla](../../terraform-api/entornos/produccion/produccion.tfvars.example), con la cuenta real.

```powershell
@'
import json, sys
from pathlib import Path
origen, privado, evidencias = (Path(p) for p in sys.argv[1:])
def leer(nombre): return json.loads((origen / nombre).read_text(encoding="utf-8-sig"))
def escribir(nombre, datos): (privado / nombre).write_text(json.dumps(datos, indent=1), encoding="utf-8")
escribir("contrato.json", {**leer("contrato.json"), "origenes_del_panel": [],
    "zip_anterior_sha256": "9236ed80f82c4010188d728bfa0ca3937321c581e692546ba85453994587e810"})
variables = leer("prod.tfvars.json")
variables["lambda_zip_path"] = (evidencias / "personal-blog-backend-lambda.zip").as_posix()
variables["variables_de_la_aplicacion"]["BLOG_TRUSTED_PROXY_HOP_COUNT"] = "0"
escribir("lambda.tfvars.json", variables)
'@ | Set-Content -Encoding ascii "$Privado\preparar_entradas.py"

python -B "$Privado\preparar_entradas.py" $Lambda $Privado $Evidencia
$Plantilla = [IO.File]::ReadAllText("$Infra\terraform-api\entornos\produccion\produccion.tfvars.example")
[IO.File]::WriteAllText("$Privado\api.tfvars", $Plantilla.Replace('REPLACE_WITH_VERIFIED_ACCOUNT', $Cuenta))
```

Los dos campos nuevos del contrato son el ZIP desplegado hoy y los orígenes del panel. Esa lista queda
vacía hasta Task034 o Task035. Solo admite `https://`, sin ruta ni puerto, y debe coincidir con
`BLOG_ADMIN_ALLOWED_ORIGINS`.

El contrato describe la red, la base de datos y las claves como estaban en Task032. Este comando de
solo lectura comprueba que siguen igual:

```powershell
python -B -m scripts.lambda_gate.cotejo "$Privado\contrato.json"
```

Resultado esperado: `El contrato coincide con AWS`. Si nombra un campo distinto, no se corrige el
contrato para que coincida: antes se averigua quién lo cambió y por qué. `Sin cotejar` significa que no
pudo leer AWS, y tampoco se sigue.

### 3.5 Pasar el gate, antes y después de cada plan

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
  python -B "$Privado\sellar_revision.py" $Carpeta $Evidencia $Fase
  Get-FileHash -Algorithm SHA256 "$Carpeta\plan.tfplan", "$Carpeta\revision.json" | Format-List Path, Hash
}

function Invoke-Gate([string]$Fase) {
  $Montajes = foreach ($Carpeta in 'scripts', 'security', 'terraform', 'terraform-datos', 'terraform-api') {
    '--mount'; "type=bind,source=$Infra\$Carpeta,target=/infra/$Carpeta,readonly"
  }
  $HuellaEvidencias = (Get-FileHash -Algorithm SHA256 "$Evidencia\evidencias.json").Hash.ToLower()
  $Alcance = @('--preplan')
  if ($Fase) {
    $HuellaRevision = (Get-FileHash -Algorithm SHA256 "$Privado\$Fase\revision.json").Hash.ToLower()
    $Montajes += '--mount', "type=bind,source=$Privado\$Fase,target=/revision,readonly"
    $Alcance = '--fase', $Fase, '--revision', '/revision', '--sha256-revision', $HuellaRevision
  }
  docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges:true `
    --tmpfs /tmp:rw,exec,nosuid,nodev,size=1300m --workdir /infra @Montajes `
    --mount "type=bind,source=$Backend,target=/backend,readonly" `
    --mount "type=bind,source=$Evidencia,target=/evidencias,readonly" `
    python:3.12.14-slim python -B -m scripts.lambda_gate.gate /evidencias --backend /backend `
    --sha256-revisado $HuellaEvidencias @Alcance
}
```

**Antes de cada plan, sin fase.** Revisa solo las evidencias: exige cero hallazgos y una base de
Trivy vigente. Se hace en §4 y otra vez en §5, porque la base vence cada día.

```powershell
Invoke-Gate
```

**Después de cada plan, con su fase.** Revisa además el plan guardado y el state.

La primera línea de la salida depende del modo. Tarda hasta tres minutos.

| Modo | Resultado esperado |
| --- | --- |
| Sin fase | `Identidades y auditorías del expediente offline aprobadas en las fechas registradas.` |
| Con fase | `Guardas del plan guardado y estado exactos aprobadas para <fase>.` |

Cualquier otra salida es un bloqueo, con su código entre paréntesis. No se corrige el expediente
para que pase: se investiga la causa ([§9](#9-si-algo-falla)).

## 4. Actualizar la Lambda

**Evidencias.** `Invoke-Gate`, sin fase. Si bloquea, no se prepara el plan.

**Plan.** `lambda.tfvars.json`, que preparó §3.4, tiene dos cambios respecto a Task032: apunta al ZIP
nuevo y añade `BLOG_TRUSTED_PROXY_HOP_COUNT = "0"`.

```powershell
$env:TF_DATA_DIR = "$Privado\datos-terraform"
$Fase = "$Privado\actualizacion-lambda"
& $Terraform "-chdir=$Infra\terraform" plan -input=false -lock-timeout=30s "-var-file=$Privado\lambda.tfvars.json" "-out=$Fase\plan.tfplan"
cmd /c "`"$Terraform`" -chdir=`"$Infra\terraform`" state pull > `"$Fase\estado.tfstate`""
```

El plan debe terminar en `0 to add, 1 to change, 0 to destroy`. Se usa `cmd` porque
PowerShell 5.1 guardaría el state en UTF-16.

**Gate del plan.**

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

Si el apply falla, no se repite ni se sigue con la API. Terraform cambia primero las variables y
después el código, en dos llamadas, así que la función puede quedar con las variables nuevas y el
código anterior. Se lee con el primer comando de la comprobación. Corregirlo exige otro plan, con su
gate y su autorización.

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

**Evidencias.** Otra vez `Invoke-Gate`, sin fase.

**Plan.** Además de `api.tfvars`, hacen falta tres salidas de la Lambda, en un archivo JSON. No se
pasan con `-var`: Terraform guardaría el tiempo máximo como texto y el gate bloquearía el plan.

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

**Costo.** Uno o dos días después, porque AWS tarda en facturar. Se leen el presupuesto, que no
descuenta los créditos, y las peticiones de los últimos siete días. No se usa la API de Cost
Explorer, que se cobra.

```powershell
$Cuenta = aws sts get-caller-identity --query Account --output text
aws budgets describe-budgets --account-id $Cuenta --query "Budgets[].{Nombre:BudgetName,Gastado:CalculatedSpend.ActualSpend.Amount,Previsto:CalculatedSpend.ForecastedSpend.Amount}"
$Desde = (Get-Date).ToUniversalTime().AddDays(-7).ToString('yyyy-MM-ddT00:00:00Z')
$Hasta = (Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ')
aws cloudwatch get-metric-statistics --namespace AWS/ApiGateway --metric-name Count --dimensions "Name=ApiId,Value=$Id" --start-time $Desde --end-time $Hasta --period 86400 --statistics Sum --query "Datapoints[].{Dia:Timestamp,Peticiones:Sum}"
```

`Previsto` se compara con **USD 32.51**: los 33.51 del
[diseño §10](../architecture/task033-api-gateway-design.md#10-costo) menos 1.00 del dominio, que no
se paga en AWS. Si lo supera, la causa se explica antes de volver a abrir la API.

Al activar el registro, AWS crea por su cuenta la política `AWSLogDeliveryWrite20150319` en
CloudWatch Logs. Terraform no la administra. Se anota su existencia:
`aws logs describe-resource-policies --query "resourcePolicies[].policyName"`.

## 7. Cerrar la API, comprobarlo y reabrirla

Tres comandos. No tocan la Lambda ni los datos, y no necesitan Terraform ni el gate. Hace falta la
orden del usuario en ese momento.

En una consola nueva, o si no se conoce el identificador:

```powershell
$env:AWS_PROFILE = 'personal-blog'
aws sts get-caller-identity --query Arn --output text
$Id = aws apigatewayv2 get-apis --region us-east-2 --query "Items[?Name=='blog-prod-api'].ApiId" --output text
$Api = "https://$Id.execute-api.us-east-2.amazonaws.com"
```

Si la segunda línea da un error de credenciales, se renueva la sesión con
`aws login --profile personal-blog --region us-east-2` y se repite el bloque.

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

Buscar el identificador por su nombre exige además `apigateway:GET` sobre
`arn:aws:apigateway:us-east-2::/apis`, que permite ver la lista de todas las API de la región. Es
más simple dejar anotado el identificador al crear la API.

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
humana. En una consola nueva se repiten antes §3.1, §3.2 y la línea de `$Variables` de §5.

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
| `TRIVY_DB_VENCIDA` | Los informes son viejos. Repetir los dos últimos bloques de §3.3 |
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

**2026-12-28, en Windows, con Terraform 1.17.1, AWS CLI 2.37.1 y Floci 2.3.0.** Los 26 bloques
PowerShell se extrajeron de este documento y se ejecutaron. Solo cambiaron las rutas, los nombres, la
cuenta (ficticia) y el tamaño de las ráfagas.

| Bloques | Cómo se probaron |
| --- | --- |
| Los dos primeros de §3.3: paquete, auditoría, descargas y escaneos | De verdad, sin AWS. Los dos paquetes son idénticos. Con esos informes, el gate bloquea |
| Otros 22 | En orden, contra Floci y desde la Lambda desplegada hoy. Los informes se cambiaron por otros sin hallazgos: con los reales no se puede seguir |
| §3.4: comparar el contrato con AWS | Con las respuestas de AWS que guardó Task032: ninguna diferencia. Con dos cambios introducidos, nombra esos dos campos. Contra Floci, que no tiene esa red, no da el contrato por bueno |
| §6: costo | Contra un servidor local con respuestas simuladas |

| Parte | Resultado en Floci | Qué falta comprobar en AWS |
| --- | --- | --- |
| §3 Preparación | State en S3 con lock nativo. El gate de Linux lee un plan hecho en Windows | Sesión, bucket, contrato y evidencias sin hallazgos |
| §4 Lambda | 0 altas, 1 cambio, 0 bajas. `/health` 200. `/ready` 503, porque el emulador no tiene base de datos | `/ready` 200 y segundo plan con código 0 |
| §5 API | 11 altas. Drift igual al de la tabla. El segundo plan da código 2 por `ip_address_type`, que Floci no devuelve | Segundo plan con código 0 |
| §6 Validación | Rutas publicadas y cerradas, límites, permiso y alarmas como en la tabla | 429, registro de acceso, permiso efectivo, TLS, costo y las cuatro preguntas |
| §7 Cierre | Cerrada: `true` y 404. Reabierta: `false` y 200 | Tiempo que tarda y código exacto. Permiso IAM mínimo |
| §8 Retirada | 0 altas, 0 cambios, 11 bajas. Lambda y su registro intactos | Contenido del registro exportado |

En Floci no se lanzaron las ráfagas completas. No aplica los límites y abre un contenedor por cada
petición simultánea, así que 20 peticiones agotan la memoria del equipo.
