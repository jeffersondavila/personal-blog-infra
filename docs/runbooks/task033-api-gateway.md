# Task033 — Desplegar, validar y revertir API Gateway

**Ejecutado el 2026-12-29 (America/Guatemala).** La Lambda quedó actualizada y la API, creada, validada
y **cerrada**. [§10](#10-qué-se-ha-probado-y-dónde) resume qué se probó y dónde; el detalle está en el
[reporte §14](../task-reports/TASK-033-report.md#14-despliegue-y-validación-en-aws).

Publica la Lambda de Task032 mediante API Gateway, según el
[diseño aprobado](../architecture/task033-api-gateway-design.md). Para una urgencia con la API
abierta, ve directamente a [§7](#7-cerrar-la-api-comprobarlo-y-reabrirla).

## 1. Condiciones de entrada

Si falta una, no se prepara ni siquiera el plan.

| # | Condición | Cómo se comprueba |
| --- | --- | --- |
| 1 | Cero hallazgos fuera de la [excepción aprobada](#11-excepción-aprobada) | Lo exige el gate, sobre `pip-audit` y los tres escaneos de Trivy |
| 2 | La excepción no ha vencido | Lo exige el gate |
| 3 | Un ZIP construido dos veces con el mismo resultado | `comparar` y la verificación del paquete (§3.3) |
| 4 | Infra y backend están publicados y su CI pasó en el commit que se despliega | GitHub Actions |
| 5 | Base de vulnerabilidades de Trivy vigente ese día | Lo exige el gate |
| 6 | La cuenta sigue activa. El plan gratuito termina el 2027-03-15 (**R-47**) | `aws freetier get-account-plan-state --region us-east-1` |
| 7 | La sesión de AWS dura lo que falta por hacer | `Test-Sesion` (§3.1), al empezar y antes de cada apply |
| 8 | Autorización del usuario | [§1.2](#12-autorización) |

Un CI en verde no autoriza nada.

### 1.1 Excepción aprobada

El 2026-12-29 el usuario aceptó desplegar Task033 con 13 hallazgos conocidos y **sin corregir**. Son los
que S-09 ya aceptaba en CI:

| Dónde | Hallazgos | Último día (UTC) |
| --- | --- | --- |
| `requirements.lock` del backend: Pillow 13.0.0 | CVE-2026-137940 | 2027-01-09 |
| Terraform 1.17.1 | 6 HIGH | 2027-01-31 |
| Provider de AWS 6.72.0 | 6 HIGH | 2027-01-31 |

La lista exacta está en [`excepcion.py`](../../scripts/lambda_gate/excepcion.py) y el riesgo de cada uno,
en [las aceptaciones de S-09](../architecture/s09-aceptaciones-temporales.md). Solo vale en las fases
`actualizacion-lambda` y `api`. El gate bloquea si aparece otro hallazgo, si cambia cualquier dato de uno
de estos, si cambia el SHA-256 del artefacto, si vence o si S-09 deja de aceptarlo. El paquete de la
Lambda no tiene excepción en su escaneo.

### 1.2 Autorización

El 2026-12-29 el usuario autorizó generar los dos planes y aplicarlos sin otra confirmación, **solo si se
cumple todo**:

| Plan | Cambios admitidos |
| --- | --- |
| Lambda | 0 altas, 1 cambio, 0 bajas. Solo cambian el ZIP y las variables previstas |
| API | 11 altas, 0 cambios, 0 bajas. Son los recursos del diseño |

- El gate pasa sobre ese plan exacto, sin omitir nada.
- Se aplica el mismo archivo revisado, con su SHA-256 registrado (`Test-Revisado`, §3.5).
- La API se crea solo con la Lambda ya comprobada.

Si algo no coincide, se detiene y se informa. Si un apply falla o la sesión caduca, no se repite: se
diagnostica en solo lectura.

Los dos planes se aplicaron ese día, así que **esta autorización ya se usó**. Cualquier otro plan o apply
necesita la suya.

**Al cambiar de versión del provider**, el plan puede traer atributos nuevos y el gate se
bloqueará. Es lo previsto: se analiza el atributo y se ajusta el gate en un cambio revisado.
Nunca se omite.

### 1.3 Volver a desplegar la Lambda

Un ZIP posterior, por ejemplo con Pillow corregido, repite los pasos [3](#3-preparar-la-ventana) y
[4](#4-actualizar-la-lambda) con estas diferencias:

| Dónde | Qué cambia |
| --- | --- |
| §1.1 y §1.2 | Hace falta otra autorización. La excepción se aprobó para Task033: si el gate todavía la necesita, usarla en otro despliegue lo decide el usuario |
| §3.1 | `$Privado` es una carpeta nueva. `$Lambda` ya tiene las variables y el contrato de Task033 |
| §3.4 | `zip_anterior_sha256` es el ZIP desplegado: `b3f16353c535c147425ded1d5395bc0ece40eadf4a5fe32fb3f5c1636d606b63` |
| §4 | El plan ya no cambia `environment`, solo el ZIP |

El paso [5](#5-crear-la-api) no se repite: la API ya existe y sigue llamando a la misma función.

**Para Task034, estas diferencias están ya resueltas en su [runbook, parte B](task034-cloudflare-pages.md#b-aws).** La
excepción de §1.1 dejó de valer: el gate solo admite la de Task034, sin Pillow.

Hasta ese despliegue no se borra ni se mueve el ZIP actual,
`%LOCALAPPDATA%\PersonalBlog\application\task033\evidencias\personal-blog-backend-lambda.zip`. El state guarda
esa ruta, y cualquier plan de `terraform` lee el archivo.

## 2. Orden

| Paso | Root | Cambio | Fase del gate |
| --- | --- | --- | --- |
| [4](#4-actualizar-la-lambda) | `terraform` | Una modificación: el ZIP nuevo y las variables aprobadas | `actualizacion-lambda` |
| [5](#5-crear-la-api) | `terraform-api` | Once altas | `api` |
| [6](#6-validar-en-aws) | — | Comprobaciones con la API abierta | — |
| [7](#7-cerrar-la-api-comprobarlo-y-reabrirla) | — | Cierre de la API | — |

La Lambda va primero para que la API publique el ZIP revisado y no el anterior. La fase `api` lo exige:
lee el state de la aplicación y comprueba que la función ya lo ejecuta.

**Desde Task034**, crear la API desde cero son trece altas, con el tópico del aviso y su política, y nace cerrada. La
fase `api` exige ese plan y cero hallazgos. Los números de este documento son los del 2026-12-29.

## 3. Preparar la ventana

### 3.1 Consola

La sesión de `PersonalBlogAdministrator` dura una hora desde el último cambio de rol en la consola, no
desde `aws login`. Para renovarla se espera a que caduque la anterior, se cambia de rol en la consola y,
como último paso, se ejecuta `aws login --profile personal-blog --region us-east-2`.

La carpeta privada está fuera de Git y hereda los permisos de `PersonalBlog`: solo tienen acceso su
propietario y `SYSTEM`. `$Lambda` es la carpeta con el backend, las variables y el contrato del último
despliegue de la función. Durante Task033 eran los de Task032.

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

Resultado esperado: la versión fijada de Terraform, cuyo SHA-256 comprueba el laboratorio; `SYSTEM` y
el usuario, nadie más; y la cuenta del proyecto con una sesión de `PersonalBlogAdministrator`.

`Test-Sesion` mide lo que le queda a la sesión. Busca en CloudTrail un evento firmado por la clave en uso,
que dice cuándo empezó. CloudTrail tarda un minuto en publicarlo. No muestra credenciales.

```powershell
function Test-Sesion([int]$Minutos) {
  aws sts get-caller-identity --query Arn --output text | Out-Null
  if ($LASTEXITCODE) { Write-Host 'No hay una sesion valida de AWS.'; return $false }
  $Clave = (aws configure export-credentials --format process | ConvertFrom-Json).AccessKeyId
  foreach ($Intento in 1..20) {
    $Evento = aws cloudtrail lookup-events --lookup-attributes "AttributeKey=AccessKeyId,AttributeValue=$Clave" --max-results 1 --query 'Events[0].CloudTrailEvent' --output text
    if ($Evento -match 'creationDate') { break }
    Start-Sleep 15
  }
  $Inicio = [datetimeoffset]($Evento | ConvertFrom-Json).userIdentity.sessionContext.attributes.creationDate
  $Quedan = ($Inicio.AddHours(1) - [datetimeoffset]::UtcNow).TotalMinutes
  Write-Host ('Sesion iniciada a las {0:HH:mm:ss} UTC. Acaba a las {1:HH:mm:ss} UTC. Quedan {2:N0} minutos.' -f $Inicio.UtcDateTime, $Inicio.UtcDateTime.AddHours(1), $Quedan)
  $Quedan -ge $Minutos
}

Test-Sesion 50
```

Debe responder `True`. Los mínimos son 50 minutos para empezar, 40 para el apply de la Lambda y 30 para el
de la API: después hay que validarla y cerrarla con la misma sesión.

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
`Found 1 known vulnerability in 1 package`: la de Pillow, de §1.1. Después, los tres escaneos con la base
de Trivy de ese día:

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

Los dos campos nuevos del contrato son el ZIP que se sustituye, el de Task032, y los orígenes del panel. Esa lista queda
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

Los pasos 4 y 5 usan estas tres funciones. `New-Revision` une el plan, el state y el contrato con el
ZIP aprobado. `Invoke-Gate` ejecuta el gate en Linux, sin red y con el código montado en solo lectura.
`Test-Revisado` comprueba, justo antes del apply, que el plan y el ZIP son los que revisó el gate:
Terraform guardó el hash del ZIP al planificar, pero sube el archivo que encuentre en ese momento.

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

function Invoke-Gate([string]$Fase, [switch]$AntesDelPlan) {
  $Montajes = foreach ($Carpeta in 'scripts', 'security', 'terraform', 'terraform-datos', 'terraform-api') {
    '--mount'; "type=bind,source=$Infra\$Carpeta,target=/infra/$Carpeta,readonly"
  }
  $HuellaEvidencias = (Get-FileHash -Algorithm SHA256 "$Evidencia\evidencias.json").Hash.ToLower()
  $Alcance = '--fase', $Fase, '--preplan'
  if (-not $AntesDelPlan) {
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

function Test-Revisado([string]$Fase) {
  $Revision = Get-Content -Raw "$Privado\$Fase\revision.json" | ConvertFrom-Json
  $Plan = (Get-FileHash -Algorithm SHA256 "$Privado\$Fase\plan.tfplan").Hash.ToLower()
  $Paquete = (Get-FileHash -Algorithm SHA256 "$Evidencia\personal-blog-backend-lambda.zip").Hash.ToLower()
  Write-Host "plan $Plan`nzip  $Paquete"
  $Plan -eq $Revision.archivos.'plan.tfplan' -and $Paquete -eq $Revision.zip_sha256
}
```

El gate se pasa dos veces por plan. **Antes**, revisa las evidencias: ningún hallazgo fuera de la excepción
y una base de Trivy vigente. **Después**, revisa además el plan guardado y el state. Tarda hasta tres
minutos.

La salida enumera los 13 hallazgos aceptados, como `ACEPTADO TEMPORALMENTE, NO CORREGIDO`, y después dice:

| Cuándo | Resultado esperado |
| --- | --- |
| Antes del plan | `Identidades y auditorías del expediente offline aprobadas en las fechas registradas.` |
| Después del plan | `Guardas del plan guardado y estado exactos aprobadas para <fase>.` |

Cualquier otra salida es un bloqueo, con su código entre paréntesis. No se corrige el expediente
para que pase: se investiga la causa ([§9](#9-si-algo-falla)).

## 4. Actualizar la Lambda

**Evidencias.** Si el gate bloquea, no se prepara el plan.

```powershell
Invoke-Gate 'actualizacion-lambda' -AntesDelPlan
```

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

**Revisión.** Se anotan el SHA-256 del plan y la salida del gate, y se comprueban las condiciones de
[§1.2](#12-autorización). El plan muestra cuatro diferencias: `filename`, `source_code_hash`,
`environment` y `last_modified`, que calcula AWS.

`resource_drift` puede traer además `inline_policy` del rol. Es la copia de lectura de la política que
Terraform administra en otro recurso, y el state guardaba una versión anterior. El gate solo la admite si
coincide con esa política; si no, bloquea con `ACTUALIZACION_REFRESH`.

**Apply.** Solo se ejecuta si a la sesión le queda tiempo y el plan y el ZIP son los revisados.

```powershell
if ((Test-Sesion 40) -and (Test-Revisado 'actualizacion-lambda')) {
  & $Terraform "-chdir=$Infra\terraform" apply -input=false -lock-timeout=30s "$Fase\plan.tfplan"
} else { throw 'No se aplica: falta sesion, o el plan o el ZIP no son los revisados.' }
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

**La primera lectura de `/ready` tras un despliegue puede dar 503.** La función acaba de arrancar y la
comprobación de S3 agota su presupuesto de 2,5 segundos. Ocurrió en Task032 y en Task033. Se repite una
vez; si tampoco responde 200, no se sigue con la API.

## 5. Crear la API

**Evidencias.**

```powershell
Invoke-Gate 'api' -AntesDelPlan
```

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

**Gate del plan y revisión.** Igual que en §4, con la fase `api`:

```powershell
New-Revision 'api'
Invoke-Gate 'api'
```

**Apply.** Desde este momento la API responde en internet.

```powershell
if ((Test-Sesion 30) -and (Test-Revisado 'api')) {
  & $Terraform "-chdir=$Infra\terraform-api" apply -input=false -lock-timeout=30s "$Fase\plan.tfplan"
} else { throw 'No se aplica: falta sesion, o el plan o el ZIP no son los revisados.' }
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
vacío. Es la forma en que el provider lee lo que no se declaró, no un cambio hecho por alguien:

| Recurso | Atributos |
| --- | --- |
| API, stage, grupo de registro y alarmas | `tags`, y además `stage_variables` en el stage |
| Stage | `deployment_id`, de vacío a un identificador: AWS despliega solo un segundo después de crearlo |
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

**Cuatro preguntas que solo respondía AWS**, contestadas el 2026-12-29:

1. **¿Qué código da la API cerrada?** 404 con `{"message":"Not Found"}`, sin ejecutar la Lambda (§7).
2. **¿Por qué ruta entra un login codificado?** Por la del login, así que gasta su cupo. Se envió
   `curl.exe -s -o NUL -w "%{http_code}" -X POST "$Api/api/v1/admin/auth/%6Cogin"`, y el campo `ruta` del
   registro fue `POST /api/v1/admin/auth/login`. D-09 lo limita además en el backend.
3. **¿Qué error ve el visitante cuando la Lambda agota sus 20 ejecuciones?** Sin respuesta: llegó a 20
   simultáneas y no rechazó ninguna. Si ocurre, el registro tendrá líneas con `integracion_estado` 429.
4. **¿El límite general cuenta también las rutas con límite propio?** No, los cupos son independientes. Tres
   veces de tres, las 20 peticiones al panel recibieron 401 mientras `/health` devolvía 429. Se midió con:

```powershell
curl.exe -s -w "%{url} %{http_code}`n" --parallel --parallel-immediate --parallel-max 40 -o NUL "$Api/api/v1/admin/auth/me?n=[1-20]" -o NUL "$Api/health?n=[1-20]" |
  ForEach-Object { $_ -replace '^https?://[^/]+|\?n=\d+' } | Group-Object -NoElement | Format-Table -AutoSize
```

La prueba completa de R-46, con once accesos fallidos que rotan una cabecera falsificada, necesita
las tablas de Task036. Hasta entonces el login, el perfil y el sitemap responden 500.

**Costo: seguimiento a los dos días del despliegue.** AWS tarda en facturar, así que el costo real no
bloquea la aprobación de la tarea ni se da por cumplido antes. Se leen el presupuesto, que no descuenta los
créditos, y las peticiones de los últimos siete días. No se usa la API de Cost Explorer, que se cobra.

```powershell
$Cuenta = aws sts get-caller-identity --query Account --output text
aws budgets describe-budgets --account-id $Cuenta --query "Budgets[].{Nombre:BudgetName,Gastado:CalculatedSpend.ActualSpend.Amount,Previsto:CalculatedSpend.ForecastedSpend.Amount}"
$Desde = (Get-Date).ToUniversalTime().AddDays(-7).ToString('yyyy-MM-ddT00:00:00Z')
$Hasta = (Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ')
aws cloudwatch get-metric-statistics --namespace AWS/ApiGateway --metric-name Count --dimensions "Name=ApiId,Value=$Id" --start-time $Desde --end-time $Hasta --period 86400 --statistics Sum --query "Datapoints[].{Dia:Timestamp,Peticiones:Sum}"
```

`Previsto` se compara con **USD 32.51**: los 33.51 del
[diseño §10](../architecture/task033-api-gateway-design.md#10-costo) menos 1.00 del dominio, que no
se paga en AWS. Si lo supera, la causa se explica antes de volver a abrir la API. Punto de partida, el
2026-12-29 y antes de que la API facture: 26.46 gastados y 28.34 previstos. El presupuesto es mensual y
vuelve a cero el último día del mes a las 18:00 de Guatemala, cuando cambia el mes en UTC.

**Lo que AWS creó por su cuenta** al crear la API, y Terraform no administra:

- El rol vinculado al servicio `AWSServiceRoleForAPIGateway`.
- Una política en el propio grupo de registro, que solo permite escribir en él al servicio de entrega. Se ve
  con `aws logs describe-resource-policies --policy-scope RESOURCE --resource-arn <arn del grupo>`. La
  política de cuenta `AWSLogDeliveryWrite20150319`, que describe la documentación de AWS, no apareció.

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
foreach ($N in 1..15) { curl.exe -s -o NUL -w '%{http_code} ' "$Api/health"; Start-Sleep 2 }
```

- La primera línea debe ser `true`.
- En la segunda, los últimos diez códigos deben ser 404. Si no, se repite.

**Un solo 404 no basta.** El cambio no llega a la vez a todos los servidores de AWS: el 2026-12-29, un
404 fue seguido de un 200 tres segundos después. Las dos veces el cierre terminó en menos de 15 segundos.
`000` es un fallo de la red local y 429 es el límite de peticiones; ninguno de los dos demuestra el cierre.

**Reabrir y comprobar:**

```powershell
aws apigatewayv2 update-api --api-id $Id --no-disable-execute-api-endpoint --region us-east-2
aws apigatewayv2 get-api --api-id $Id --query DisableExecuteApiEndpoint --region us-east-2
curl.exe -s -o NUL -w "%{http_code}`n" "$Api/health"
```

Resultado esperado: `false` y 200. Durante unos segundos puede alternar 200 y 404.

**`api_cerrada` debe decir lo mismo que el último comando.** Es una variable obligatoria desde Task034
([`api.tfvars`](../../terraform-api/entornos/produccion/produccion.tfvars.example)). Con la API cerrada y
`api_cerrada = true`, aplicar `terraform-api` no la reabre. Si no coinciden, el plan propone cambiarla.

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
cambie además otro dato de la API. El 2026-12-29 se evaluó con el simulador de IAM de AWS: permite cerrar,
reabrir y leer esta API, y deniega cambiarle otro dato, borrarla, cambiar una ruta, cerrar otra API y ver la
lista de todas. No se creó ninguna identidad para probarla.

**La API queda cerrada al terminar la validación**, hasta que Task034 la necesite y tenga
comprobado el aviso por correo de las dos alarmas
([diseño §6.1](../architecture/task033-api-gateway-design.md#61-aviso-por-correo-requisito-de-task034)).

## 8. Revertir

| Situación | Qué hacer |
| --- | --- |
| Abuso, gasto o error grave | Cerrar la API (§7). Es la primera acción en todos los casos |
| La Lambda actualizada falla | Cerrar la API y corregir con un ZIP nuevo: §3.3 y el paso 4 completos, con su autorización. **No se vuelve al ZIP de Task032** (`9236ed80…`, DH-033-10) |
| La API está mal configurada | Cerrarla. Corregir el código, revisar y desplegar. Un cambio posterior a las once altas necesita su propia fase del gate |
| Hay que retirar la API | Exportar el registro y destruir solo `terraform-api`, como se indica debajo. La Lambda queda privada, como antes de Task033 |

**Retirar la API. Destructivo: borra la API, su dirección, el registro de acceso y las alarmas.**
Exige autorización con el plan delante. El gate no tiene una fase para esto: la revisión es
humana. En una consola nueva se repiten antes §3.1, §3.2 y la línea de `$Variables` de §5, con los dos
archivos que quedaron en `$Custodia\api`: `api.tfvars` y `salidas-de-lambda.tfvars.json`.

```powershell
aws logs filter-log-events --log-group-name /aws/apigateway/blog-prod-api --output json | Set-Content -Encoding utf8 "$Privado\registro-de-acceso.json"
$env:TF_DATA_DIR = "$Privado\datos-terraform-api"
& $Terraform "-chdir=$Infra\terraform-api" plan -destroy -input=false -lock-timeout=30s @Variables "-out=$Privado\api-retirada.tfplan"
& $Terraform "-chdir=$Infra\terraform-api" apply -input=false -lock-timeout=30s "$Privado\api-retirada.tfplan"
```

El plan debe decir `0 to add, 0 to change, 11 to destroy`. Después,
`aws apigatewayv2 get-apis --query "Items[].Name"` no debe mostrar `blog-prod-api`. El rol
`AWSServiceRoleForAPIGateway` puede quedar: no lo creó Terraform. Una API nueva tendrá otro identificador y
otra dirección.

## 9. Si algo falla

**El gate bloquea:**

| Código | Significado |
| --- | --- |
| `PIP_AUDIT_INCOMPLETO_O_CON_HALLAZGOS`, `TRIVY_ACCIONABLES` | Hay un hallazgo fuera de la excepción aprobada, o la fase no la tiene. No se despliega, aunque S-09 lo acepte |
| `EXCEPCION_VENCIDA`, `EXCEPCION_SIN_S09`, `EXCEPCION_OTRO_ARTEFACTO` | La excepción ya no vale: pasó su último día, S-09 retiró la aceptación o el artefacto es otro. Hace falta una versión corregida o una decisión nueva del usuario |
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

**2026-12-29, en Windows, con Terraform 1.17.1 y AWS CLI 2.37.1.** Los 28 bloques PowerShell se extrajeron
de este documento y se ejecutaron primero sin AWS, contra Floci 2.3.0 y con los informes reales. Solo
cambiaron las rutas, los nombres, la cuenta (ficticia) y el tamaño de las ráfagas. Ese mismo día se
ejecutaron en AWS todos menos dos: el refresco del state (§5) y la retirada (§8).

Dos bloques se corrigieron después del despliegue y se volvieron a probar contra AWS: `Test-Sesion`, que
esperaba cinco minutos si no había sesión, y la comprobación del cierre (§7).

| Parte | Resultado en Floci | Resultado en AWS |
| --- | --- | --- |
| §3 Preparación | State en S3 con lock nativo. El gate de Linux lee un plan hecho en Windows. `Test-Sesion` y `Test-Revisado` responden `False` con poco tiempo o con el plan alterado | Sesión, states y contrato correctos |
| §4 Lambda | El gate pasa antes y después del plan. 0 altas, 1 cambio, 0 bajas. `/health` 200. `/ready` 503, porque el emulador no tiene base de datos | Igual. `/ready` dio 503 la primera vez y 200 la segunda. Segundo plan con código 0 |
| §5 API | El gate pasa antes y después del plan. 11 altas. El segundo plan da código 2 por `ip_address_type`, que Floci no devuelve | 11 altas. Segundo plan con código 0 |
| §6 Validación | Rutas publicadas y cerradas, límites, permiso y alarmas como en la tabla | Todo como en la tabla. Costo pendiente, a los dos días |
| §7 Cierre | Cerrada: `true` y 404. Reabierta: `false` y 200 | Igual. Permiso mínimo evaluado con el simulador de IAM |
| §8 Retirada | 0 altas, 0 cambios, 11 bajas. Lambda y su registro intactos | No se ejecutó |

En Floci no se lanzaron las ráfagas completas. No aplica los límites y abre un contenedor por cada
petición simultánea, así que 20 peticiones agotan la memoria del equipo.
