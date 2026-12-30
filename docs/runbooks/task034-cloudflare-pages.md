# Task034 — Publicar el sitio y activar el aviso por correo

Según el [diseño aprobado](../architecture/task034-cloudflare-pages-design.md). La parte
[A](#a-cloudflare) publica el sitio y la [B](#b-aws) cambia AWS. No dependen una de la otra.

**La parte B no está autorizada.** Cada plan y cada apply necesitan la orden del usuario. Un CI en verde no
autoriza nada.

## A. Cloudflare

### A.1 Condiciones

Las comprueba la herramienta y se detiene si falta una:

| Condición | Orden que la comprueba |
| --- | --- |
| Commit del frontend sin cambios pendientes, publicado y con CI en verde | `preparar` y `subir` |
| `npm audit` sin avisos, en el sitio y en la herramienta | `preparar` |
| Sin secretos, mapas de código ni archivos ajenos en lo construido | `preparar` y `subir` |
| Lo que se sube es lo que se preparó | `subir` |
| Token activo, que caduca en 31 días o menos y no alcanza nada más que Pages | `token`, `crear`, `subir`, `listar` y `volver` |

Un token no puede leer sus propios permisos. La herramienta comprueba que Cloudflare lo rechaza en otras
rutas, y el usuario confirma el resumen que ve al crearlo.

### A.2 Crear el token y guardarlo cifrado

Lo hace el usuario. **El token no se pega en el chat, en un archivo de texto ni en Git.**

1. Entrar en [los tokens de la cuenta](https://dash.cloudflare.com/?to=/:account/settings/api-tokens) y
   pulsar **Create token**.
2. Nombre: `personal-blog-pages`.
3. Empezar desde cero (**Start from scratch**), con una política de cuenta (**Account policy**) limitada a la cuenta propia.
4. Un solo permiso: **Cloudflare Pages**, nivel **Edit**. Ninguno más.
5. **Token expiration**: 30 días.
6. **Continue to summary**. El resumen debe mostrar solo Cloudflare Pages en esa cuenta. Si aparece otra
   cosa, se vuelve atrás.
7. **Create token** y copiarlo. Solo se muestra una vez.
8. El identificador de la cuenta: en el buscador del panel (Ctrl + K), **Copy account ID**.

En PowerShell. Pide los dos datos y no muestra el token:

```powershell
$Cf = "$env:LOCALAPPDATA\PersonalBlog\cloudflare"
New-Item -ItemType Directory -Force $Cf | Out-Null
Read-Host 'Pega el token' -AsSecureString | ConvertFrom-SecureString | Set-Content -Encoding ascii "$Cf\token.cifrado"
(Read-Host 'Pega el Account ID').Trim() | Set-Content -Encoding ascii "$Cf\cuenta.txt"
Set-Clipboard ' '
Get-ChildItem $Cf | Select-Object Name, Length
```

El token queda cifrado con la cuenta de Windows: otro usuario u otro equipo no pueden leerlo. La carpeta
hereda los permisos de `PersonalBlog`, que solo admiten al propietario y a `SYSTEM`.

### A.3 Consola

`$Proyecto` es el único sitio donde se escribe el nombre. `$Api` es la dirección de la API, anotada en la
carpeta privada; no está en Git, aunque será visible en el sitio.

```powershell
$ErrorActionPreference = 'Stop'
$Frontend = 'C:\Users\jeffe\Downloads\Blog_Personal\personal-blog-frontend'
$Cf       = "$env:LOCALAPPDATA\PersonalBlog\cloudflare"
$Proyecto = 'jeffersondavila'
$Api      = (Get-Content "$Cf\api.txt").Trim()
$Carpeta  = "$Cf\publicacion-$(Get-Date -Format yyyyMMdd-HHmm)"
Set-Location $Frontend
npm --prefix herramientas/publicar ci

function Invoke-Publicar([string]$Orden, [string[]]$Mas = @()) {
  $Cifrado = Get-Content "$Cf\token.cifrado" | ConvertTo-SecureString
  try {
    $env:CLOUDFLARE_API_TOKEN = [Net.NetworkCredential]::new('', $Cifrado).Password
    $env:CLOUDFLARE_ACCOUNT_ID = (Get-Content "$Cf\cuenta.txt").Trim()
    node herramientas/publicar/publicar.ts $Orden --proyecto $Proyecto --api $Api --carpeta $Carpeta @Mas
  } finally { Remove-Item Env:CLOUDFLARE_API_TOKEN, Env:CLOUDFLARE_ACCOUNT_ID }
  if ($LASTEXITCODE) { throw "Se detiene en: $Orden" }
}
```

### A.4 Publicar

```powershell
node herramientas/publicar/publicar.ts preparar --proyecto $Proyecto --api $Api --carpeta $Carpeta
if ($LASTEXITCODE) { throw 'No se publica.' }
Invoke-Publicar token
Invoke-Publicar crear
Invoke-Publicar subir
```

- `preparar` no usa el token ni habla con Cloudflare.
- `crear` solo se ejecuta la primera vez. Si responde `OCUPADO`, el nombre es de otra persona: Cloudflare
  había creado el proyecto con una dirección distinta y la herramienta lo ha retirado. Se cambia `$Proyecto`,
  se usa otra `$Carpeta` y se repite desde `preparar`, porque el nombre forma parte de lo construido.
- `preparar` deja en la carpeta `publicacion.json`, con el commit y el SHA-256 de cada archivo.

### A.5 Comprobar desde fuera

```powershell
Invoke-Publicar verificar
```

Compara el sitio publicado con lo construido: las rutas, sus cabeceras, la barra final, el 404, los archivos
y `noindex`. Si acaba de publicarse, puede tardar unos segundos en responder. Además se abre la portada, un listado,
una ruta que no existe y `/admin/acceso` en un navegador.

**Mientras la API esté cerrada o sin contenido**, cada zona de datos muestra «No se pudo cargar…» con el botón
«Reintentar». Es lo previsto.

### A.6 Volver a una publicación anterior

```powershell
Invoke-Publicar listar
Invoke-Publicar volver '--publicacion', '<id>'
```

No construye ni sube nada: Cloudflare vuelve a servir los archivos de esa publicación. Para deshacerlo se usa
la misma orden con el identificador más reciente. Cloudflare conserva las 100 últimas.

| Otra situación | Qué hacer |
| --- | --- |
| El token se expuso o ya no hace falta | Borrarlo en Cloudflare y eliminar `token.cifrado` |
| La primera publicación es defectuosa | Corregir y volver a publicar. Borrar el proyecto pierde el nombre y lo decide el usuario |
| Hay que retirar el sitio | Borrar el proyecto en **Workers & Pages › proyecto › Settings**. Lo decide el usuario |

## B. AWS

### B.1 Condiciones y orden

1. Autorización del usuario para ese plan y ese apply.
2. **Pillow corregido** en `requirements.lock`, con el [procedimiento para adoptar versiones](adoptar-versiones-corregidas.md).
   El gate ya no lo admite como excepción.
3. Las condiciones 2 a 7 del [runbook de la API §1](task033-api-gateway.md#1-condiciones-de-entrada).

La excepción del gate (DH-034-11) cubre **solo** estos dos cambios, con los 12 hallazgos conocidos de Terraform
y del provider, hasta el 2027-01-31 en UTC. No están corregidos. Para la Lambda exige además que el ZIP
sustituido sea el de Task033: después de esa actualización, ya no vale.

| Paso | Root | Plan admitido | Fase del gate |
| --- | --- | --- | --- |
| [B.3](#b3-aviso-por-correo) | `terraform-api` | 2 altas, 2 cambios, 0 bajas | `aviso-api` |
| [B.5](#b5-actualizar-la-lambda) | `terraform` | 0 altas, 1 cambio, 0 bajas | `actualizacion-lambda` |

La API sigue cerrada durante los dos.

### B.2 Preparar la ventana

Se ejecutan los bloques de [§3.1 a §3.3 y §3.5](task033-api-gateway.md#3-preparar-la-ventana) del runbook de la API
con dos cambios:

- `$Privado = "$Custodia\task034"`, en §3.1.
- La última línea de carpetas crea `actualizacion-lambda` y `aviso-api`, en lugar de `api`.

En §3.2, `state list` de `terraform-api` debe mostrar ahora once recursos. En §3.3, `pip-audit` no debe encontrar nada.
En lugar de §3.4 se usa este bloque. `$Sitio` es la dirección publicada en la parte A:

```powershell
$Sitio = 'https://<nombre>.pages.dev'
@'
import json, sys
from pathlib import Path
origen, privado, evidencias = (Path(p) for p in sys.argv[1:4])
sitio = sys.argv[4]
def leer(nombre): return json.loads((origen / nombre).read_text(encoding="utf-8-sig"))
def escribir(nombre, datos): (privado / nombre).write_text(json.dumps(datos, indent=1), encoding="utf-8")
escribir("contrato.json", {**leer("contrato.json"), "origen_del_sitio": sitio, "origenes_del_panel": [sitio],
    "zip_anterior_sha256": "b3f16353c535c147425ded1d5395bc0ece40eadf4a5fe32fb3f5c1636d606b63"})
variables = leer("prod.tfvars.json")
variables["lambda_zip_path"] = (evidencias / "personal-blog-backend-lambda.zip").as_posix()
variables["variables_de_la_aplicacion"].update(BLOG_PUBLIC_SITE_BASE_URL=sitio, BLOG_ADMIN_ALLOWED_ORIGINS=sitio)
escribir("lambda.tfvars.json", variables)
'@ | Set-Content -Encoding ascii "$Privado\preparar_entradas.py"
python -B "$Privado\preparar_entradas.py" $Lambda $Privado $Evidencia $Sitio
if ($LASTEXITCODE) { throw 'Entradas' }

Copy-Item "$Custodia\api\salidas-de-lambda.tfvars.json" $Privado
$Plantilla = [IO.File]::ReadAllText("$Infra\terraform-api\entornos\produccion\produccion.tfvars.example")
[IO.File]::WriteAllText("$Privado\api.tfvars", $Plantilla.Replace('REPLACE_WITH_VERIFIED_ACCOUNT', $Cuenta))
Select-String '^api_cerrada' "$Privado\api.tfvars" | ForEach-Object Line
python -B -m scripts.lambda_gate.cotejo "$Privado\contrato.json"
```

La penúltima línea debe decir `api_cerrada = true`, y la última, `El contrato coincide con AWS`.

### B.3 Aviso por correo

```powershell
Invoke-Gate 'aviso-api' -AntesDelPlan
$env:TF_DATA_DIR = "$Privado\datos-terraform-api"
$Fase = "$Privado\aviso-api"
cmd /c "`"$Terraform`" -chdir=`"$Infra\terraform-api`" state pull > `"$Fase\estado.tfstate`""
$Variables = "-var-file=$Privado\api.tfvars", "-var-file=$Privado\salidas-de-lambda.tfvars.json"
& $Terraform "-chdir=$Infra\terraform-api" plan -input=false -lock-timeout=30s @Variables "-out=$Fase\plan.tfplan"
New-Revision 'aviso-api'
Invoke-Gate 'aviso-api'
```

El plan debe terminar en `2 to add, 2 to change, 0 to destroy`: el tópico, su política y las acciones de las dos
alarmas. Con el plan autorizado:

```powershell
if ((Test-Sesion 30) -and (Test-Revisado 'aviso-api')) {
  & $Terraform "-chdir=$Infra\terraform-api" apply -input=false -lock-timeout=30s "$Fase\plan.tfplan"
} else { throw 'No se aplica: falta sesion, o el plan o el ZIP no son los revisados.' }
& $Terraform "-chdir=$Infra\terraform-api" plan -input=false -lock-timeout=30s -detailed-exitcode @Variables
$LASTEXITCODE
$Id = & $Terraform "-chdir=$Infra\terraform-api" output -raw id_del_api
aws apigatewayv2 get-api --api-id $Id --query DisableExecuteApiEndpoint
```

Deben salir `0`, sin cambios pendientes, y `true`: la API sigue cerrada. En `resource_drift` la política del
tópico pasa de la que AWS pone por omisión a la nuestra. Es lo previsto.

Si el apply falla a medias, no se repite. La API sigue cerrada y las alarmas funcionan igual que antes o avisan al tópico
nuevo; se diagnostica en solo lectura.

### B.4 Suscribir el correo y probarlo

Lo hace el usuario. La dirección no pasa por Terraform, Git ni el chat.

```powershell
$Topico = "arn:aws:sns:us-east-2:${Cuenta}:blog-prod-api-avisos"
aws sns subscribe --topic-arn $Topico --protocol email --notification-endpoint (Read-Host 'Correo') --query SubscriptionArn --output text
```

Llega un mensaje de «AWS Notifications». **No se pulsa el enlace**: se copia su dirección y se confirma por
comando, para que nadie que reciba un correo reenviado pueda cancelar la suscripción.

```powershell
$Enlace = Read-Host 'Direccion del enlace Confirm subscription'
$Clave  = [regex]::Match($Enlace, 'Token=([0-9a-f]+)').Groups[1].Value
aws sns confirm-subscription --topic-arn $Topico --token $Clave --authenticate-on-unsubscribe true --query SubscriptionArn --output text
Remove-Variable Enlace, Clave
```

**Prueba.** Se fuerza cada alarma. CloudWatch la vuelve a evaluar poco después y envía el segundo aviso, el de
vuelta a la normalidad:

```powershell
foreach ($Alarma in 'blog-prod-api-5xx', 'blog-prod-api-peticiones') {
  aws cloudwatch set-alarm-state --alarm-name $Alarma --state-value ALARM --state-reason 'Prueba de Task034'
}
Start-Sleep 300
aws cloudwatch describe-alarms --alarm-name-prefix blog-prod-api --query "MetricAlarms[].{Nombre:AlarmName,Estado:StateValue,Avisa:ActionsEnabled}"
```

El usuario confirma que recibió cuatro correos: dos de cada alarma. Sin esa confirmación, la API no se abre
de forma permanente.

### B.5 Actualizar la Lambda

Se siguen los bloques de [§4 del runbook de la API](task033-api-gateway.md#4-actualizar-la-lambda) sin cambios. El
plan muestra el ZIP y dos variables: `BLOG_PUBLIC_SITE_BASE_URL`, que pasa de `https://blog.invalid` a la
dirección del sitio, y `BLOG_ADMIN_ALLOWED_ORIGINS`, nueva.

Después se guardan `contrato.json` y `lambda.tfvars.json` en `$Lambda`, como `contrato.json` y `prod.tfvars.json`, y
`api.tfvars` en `$Custodia\api`: son los del último despliegue. El ZIP nuevo no se mueve de `$Evidencia`, porque
el state guarda su ruta.

### B.6 Validar con la API abierta y cerrarla

Se [reabre por comando](task033-api-gateway.md#7-cerrar-la-api-comprobarlo-y-reabrirla), se comprueba y se cierra en la
misma ventana:

```powershell
foreach ($Origen in $Sitio, 'https://otro.pages.dev') {
  $Cabeceras = curl.exe -s -D - -o NUL -H "Origin: $Origen" "$Api/api/v1/admin/auth/me"
  "$Origen -> $(($Cabeceras | Select-String 'HTTP/|^access-control-allow-origin') -join ' | ')"
}
```

| Comprobación | Resultado esperado |
| --- | --- |
| Desde el sitio | 401 con `access-control-allow-origin` igual a la dirección del sitio |
| Desde otro origen | 401 sin esa cabecera |
| En el navegador, con la portada publicada | Las peticiones llegan a la API. Hasta Task036 responden 500 y la página muestra el error de datos |

Al terminar se cierra con los comandos de §7 y se exigen diez 404 seguidos.

**Abrirla o cerrarla de forma duradera** exige cambiar además `api_cerrada` en `$Custodia\api\api.tfvars`. Debe decir
siempre lo mismo que el último comando. Si no coinciden, el siguiente plan propone cambiar la API y la fase
`aviso-api` lo bloquea.

### B.7 Revertir

| Situación | Qué hacer |
| --- | --- |
| Abuso, gasto o error grave | [Cerrar la API](task033-api-gateway.md#7-cerrar-la-api-comprobarlo-y-reabrirla), antes que nada |
| Demasiados correos | `aws cloudwatch disable-alarm-actions --alarm-names blog-prod-api-5xx blog-prod-api-peticiones`. El siguiente plan propondrá activarlas |
| Cambiar de correo | Suscribir el nuevo, comprobarlo y borrar el anterior con `aws sns unsubscribe` |
| La Lambda actualizada falla | Cerrar la API y corregir con un ZIP nuevo. No se vuelve al ZIP con Pillow vulnerable |

### B.8 Si el gate bloquea

Los códigos comunes están en el [runbook de la API §9](task033-api-gateway.md#9-si-algo-falla). Los nuevos:

| Código | Significado |
| --- | --- |
| `EXCEPCION_YA_USADA` | La Lambda ya no ejecuta el ZIP de Task033. Hace falta otra decisión del usuario o versiones corregidas |
| `AVISO_API_NO_CERRADA` | La API está abierta. Se cierra por comando y se repite el plan |
| `API_INPUTS` | Falta `api_cerrada = true` u otra entrada no es la del contrato |
| `AVISO_REFRESH`, `AVISO_STATE` | Algo de la API cambió fuera de Terraform, o el state no es el de Task033 |
| `AVISO_ACCION_O_DIRECCION`, `AVISO_INVENTARIO`, `AVISO_SOLO_LAS_ACCIONES` | El plan toca algo más que el aviso |
