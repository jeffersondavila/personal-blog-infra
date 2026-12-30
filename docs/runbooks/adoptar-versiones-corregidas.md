# Adoptar las versiones corregidas de Pillow, Terraform y el provider de AWS

**Preparado y ensayado el 2026-12-28 (America/Guatemala).** Ese día no había ninguna versión
oficial corregida de las tres. El 2026-12-29 el usuario aprobó desplegar Task033 sin esperarlas, con una
[excepción que vence](task033-api-gateway.md#11-excepción-aprobada). Adoptarlas sigue pendiente: es la
[deuda](../project-management/STATUS.md#deuda-de-seguridad-de-task033) que deja esa decisión, y sin ellas
CI falla cuando venzan las [aceptaciones de S-09](../architecture/s09-aceptaciones-temporales.md).

Los comandos son para Git Bash. Cada sección dice desde qué repositorio se ejecutan. Este documento
y el comando de §1 están en la rama `Task/033-Desplegar-API-Gateway` de infra hasta que se fusione.
Las ramas de mantenimiento nacen de `main` y no los tienen.

## 1. Comprobar si ya salieron

Desde `personal-blog-infra`, en la rama de Task033:

```bash
python -B scripts/security/versiones_corregidas.py
```

Solo lee páginas públicas de PyPI, HashiCorp y GitHub. No usa credenciales, no escribe nada y CI
no lo ejecuta.

| Código de salida | Significado |
| --- | --- |
| 0 | Las tres cumplen |
| 1 | Falta alguna. La salida dice cuál y qué le falta |
| 2 | Alguna no se pudo comprobar. No quiere decir que falte |

| Producto | Fijada | Qué debe traer la nueva | Última oficial el 2026-12-28 |
| --- | --- | --- | --- |
| Pillow | 13.0.0 | Ningún aviso en PyPI y paquete para Lambda. Se espera la 13.1.0 el 2027-01-02 | 13.0.0 |
| Terraform | 1.17.1 | Go 1.26.12 o 1.27.5, `x/net` 0.64.0 y `klauspost/compress` 1.20.2, o posteriores | 1.17.3. Conserva 5 HIGH |
| Provider de AWS | 6.72.0 | Go 1.27.5 y `x/net` 0.64.0, o posteriores | 6.75.0. Conserva 6 HIGH |

`CUMPLE` avisa de que se puede empezar. La decisión es de `pip-audit` y Trivy, que además ven los
hallazgos publicados después. **Si aparece uno nuevo, no se acepta: se detiene la adopción y se
muestra al usuario.**

## 2. Orden

1. Cada versión se adopta cuando sale, sin esperar a las demás.
2. Cada una va en una rama de mantenimiento creada desde `main` actualizado, nunca en la de Task033.
   Pillow, en `personal-blog-backend`. Terraform y el provider, en `personal-blog-infra`, y en la
   misma rama si ya están los dos, porque cambian los mismos archivos.
3. La versión nueva y la retirada de su aceptación van en el mismo commit. Por separado, CI falla.
4. El usuario fusiona el PR. Con el CI de `main` en verde, se normaliza `main` en `dev`. Si Task033 no
   está fusionada todavía, se integra `main` en su rama ([§5](#5-integrar-en-task033)).
5. Con cada versión se retira también su parte de la excepción de despliegue
   ([§4.2](#42-cambiar-los-archivos)). Con las tres, se borra entera.
6. Desplegar en AWS la versión nueva es otra operación, con su autorización
   ([§6](#6-lo-que-queda-después)).

| Vence después del (UTC) | Consecuencia |
| --- | --- |
| 2027-01-09 | Sin Pillow corregido, falla el CI del backend |
| 2027-01-31 | Sin Terraform y provider corregidos, falla el CI de infra. También vencen Floci y MinIO, que no bloquean el despliegue pero sí ese CI, y se corrigen aparte |

Prorrogar una aceptación exige una decisión expresa del propietario.

## 3. Pillow

Desde `personal-blog-backend`. Se cambia:

| Archivo | Cambio |
| --- | --- |
| `pyproject.toml` | `pillow==<versión nueva>` |
| `scripts/generar-locks.sh` | `FECHA_DE_PILLOW`: las 00:00 UTC del día siguiente a su publicación. Actualizar también el comentario |
| `requirements.lock`, `requirements-dev.lock` | Los escribe el script |
| `scripts/auditar_dependencias.py` | `ACEPTACIONES: tuple[AceptacionTemporal, ...] = ()` |
| `tests/unit/test_auditoria_de_dependencias.py` | Quitar `test_la_unica_aceptacion_real` y la importación de `ACEPTACIONES` |
| `README.md` §10.3 | Quitar la nota «Aceptación temporal vigente», con su tabla y los dos párrafos que la siguen |

Antes de cambiar nada, se prepara `uv` y se comprueba que los locks se reproducen:

```bash
HERRAMIENTAS=$(mktemp -d)
python -m venv "$HERRAMIENTAS/uv"
"$HERRAMIENTAS/uv/Scripts/python" -m pip install --quiet uv==0.12.12    # la que fija ci-backend.yml
export PATH="$HERRAMIENTAS/uv/Scripts:$PATH"
sh scripts/generar-locks.sh
git diff --exit-code -- '*.lock' && echo "sin diferencias"
```

Después de cambiar `pyproject.toml` y la fecha:

```bash
sh scripts/generar-locks.sh
git diff -- '*.lock' | grep '^[-+]' | grep -v 'sha256:'                 # solo cambia pillow
for lock in requirements.lock requirements-dev.lock; do
  uv tool run --from pip-audit==2.10.1 pip-audit --strict --disable-pip --requirement "$lock"
done
```

`pip-audit` debe responder dos veces `No known vulnerabilities found`. Con el entorno local
actualizado a la versión nueva, se ejecutan formato, lint, tipos y pruebas. El CI del backend repite
todo eso en Linux, escanea la imagen y construye dos veces el paquete de Lambda.

La 13.1.0 anuncia otro método por defecto para reducir colores. No afecta a las miniaturas: la
aplicación no usa `quantize` ni convierte a paleta.

En `personal-blog-infra`, el documento de aceptaciones y la entrada `lock` de la excepción
([§4.2](#42-cambiar-los-archivos)) se actualizan en su siguiente rama de mantenimiento.

## 4. Terraform y el provider

Desde `personal-blog-infra`. Si solo sale uno, se cambian solo sus datos.

### 4.1 Descargar, verificar y escanear

```bash
TF=<versión>; AWS=<versión>
CLAVE=C874011F0AB405110D02105534365D9472D7468F      # clave primaria de HashiCorp Security
mkdir -p tmp/adopcion/gnupg tmp/adopcion/binarios/terraform tmp/adopcion/binarios/provider
cd tmp/adopcion && export GNUPGHOME="$PWD/gnupg" && chmod 700 gnupg
curl -fsSL https://www.hashicorp.com/.well-known/pgp-key.txt | gpg --quiet --import
for p in terraform/$TF/terraform_$TF terraform-provider-aws/$AWS/terraform-provider-aws_$AWS; do
  for s in SHA256SUMS SHA256SUMS.72D7468F.sig linux_amd64.zip windows_amd64.zip; do
    curl -fsSLO "https://releases.hashicorp.com/${p}_$s"
  done
  n=${p##*/}
  gpg --status-fd 1 --verify "${n}_SHA256SUMS.72D7468F.sig" "${n}_SHA256SUMS" 2>/dev/null | grep "VALIDSIG.*$CLAVE"
  sha256sum --check --strict --ignore-missing "${n}_SHA256SUMS"
done
```

Deben salir dos líneas `VALIDSIG` y cuatro `OK`. Los avisos de `gpg-agent` al importar la clave no
importan.

```bash
unzip -q "terraform_${TF}_linux_amd64.zip" terraform -d binarios/terraform
unzip -q "terraform-provider-aws_${AWS}_linux_amd64.zip" 'terraform-provider-aws*' -d binarios/provider
TRIVY=aquasec/trivy:0.74.0@sha256:62b1e65e8869bc4b4c6aa4fa2b21595256c7c2f6018a9d9ad61caf87187c1969
for b in terraform provider; do
  MSYS_NO_PATHCONV=1 docker run --rm -v "$(pwd -W):/t" $TRIVY --cache-dir /t/trivy rootfs \
    --scanners vuln --severity HIGH,CRITICAL --ignore-unfixed --exit-code 1 --format table "/t/binarios/$b"
  echo "$b: código $?"
done
```

Deben salir dos códigos 0, y cada tabla debe nombrar su binario como `gobinary` con 0
vulnerabilidades. Si no lo nombra, Trivy no lo reconoció y el resultado no vale.

### 4.2 Cambiar los archivos

Las sumas son las de los ZIP oficiales, tal como aparecen en `SHA256SUMS`.

| Archivo | Terraform | Provider |
| --- | --- | --- |
| `.github/workflows/ci-infra.yml` | `VERSION_DE_TERRAFORM` y `SHA256_DE_TERRAFORM` (Linux) | `VERSION_DEL_PROVIDER_AWS` y `SHA256_DEL_PROVIDER_AWS` (Linux) |
| `scripts/laboratorio/herramientas.py` | `VERSION_DE_TERRAFORM`, `CHECKSUMS_DE_TERRAFORM` (Linux y Windows) y su comentario | `VERSION_DEL_PROVIDER`, `CHECKSUMS_DEL_PROVIDER` (Linux y Windows) y su comentario |
| `scripts/oidc/guards.py` | `TERRAFORM_VERSION` | — |
| `scripts/terraform_datos/check_plan_convergencia.py` | `VERSION_DE_TERRAFORM` | — |
| `versions.tf` de los siete roots | `required_version` | `version` |
| `.terraform.lock.hcl` de los siete roots | — | El mismo archivo en todos ([§4.3](#43-generar-el-lock-del-provider)) |
| `security/vulnerability-baseline.json` | Entrada `terraform` | Entrada `provider-aws` |
| `tests/security/test_vulnerability_gate.py` | Quitar `terraform` de `ACEPTADAS_EL_2026_12_27` y del recuento | Quitar `provider-aws` de los dos sitios, y `PROVIDER_FIJADO` |
| `scripts/lambda_gate/excepcion.py` y `tests/lambda_gate/test_excepcion.py`, si están en `main` | Quitar la entrada `terraform` y sus casos | Quitar la entrada `provider` y sus casos |

Si no queda ninguna entrada en la excepción, se borran esos dos archivos. En `gate.py`, las dos llamadas
a `admitir_en_…` se cambian por un `require` con el código que ya usaban: `TRIVY_ACCIONABLES` y
`PIP_AUDIT_INCOMPLETO_O_CON_HALLAZGOS`. Mientras la excepción y S-09 no coincidan, la prueba
`test_la_lista_es_exactamente_la_que_acepta_s09` falla.

En cada entrada del baseline:

- `reference`, `expected_sha256` (ZIP de Linux) e `identity_verified_by`, con la fecha en que se
  comprobó la firma.
- `accepted_findings: []`.
- `risk`, `scope_of_acceptance`, `applicability` y `upstream_remediation`: sin hallazgos aceptados, con
  el resultado y la fecha del escaneo.

Documentos vigentes que nombran las versiones:
[aceptaciones de S-09](../architecture/s09-aceptaciones-temporales.md) (quitar las filas y ajustar los
totales), [paridad §7.1.1](../architecture/aws-local-parity.md),
[bootstrap de OIDC](github-oidc-bootstrap.md),
[bootstrap del state](terraform-state-bootstrap.md) y
[administración de RDS](rds-private-administration.md).

No se tocan los reportes anteriores, las guardas que aceptan un state escrito por versiones viejas
(`VERSIONES_DE_ESTADO`) ni los planes de ejemplo de las pruebas.

### 4.3 Generar el lock del provider

Con `versions.tf` ya cambiado y desde `tmp/adopcion`:

```bash
mkdir -p lock herramientas
unzip -q "terraform_${TF}_windows_amd64.zip" -d herramientas
cp ../../terraform/versions.tf lock/
herramientas/terraform.exe -chdir=lock providers lock -platform=windows_amd64 -platform=linux_amd64
cd ../..
for l in $(git ls-files '*.terraform.lock.hcl'); do cp tmp/adopcion/lock/.terraform.lock.hcl "$l"; done
for so in linux windows; do
  grep -c "zh:$(grep "${so}_amd64.zip" "tmp/adopcion/terraform-provider-aws_${AWS}_SHA256SUMS" | cut -d' ' -f1)" terraform/.terraform.lock.hcl
done
```

Terraform debe decir `signed by HashiCorp` dos veces, y el final debe mostrar dos veces `1`. Descarga
unos 360 MB.

### 4.4 Comprobar

```bash
export PYTHONUTF8=1
python -B scripts/security/vulnerability_gate.py --baseline security/vulnerability-baseline.json --comprobar-coherencia .
python -B scripts/laboratorio/laboratorio.py --modo local herramientas
for s in security lambda_gate oidc terraform_state terraform_datos laboratorio; do
  echo "$s: $(python -B -m unittest discover -s "tests/$s" -p 'test_*.py' 2>&1 >/dev/null | tail -1)"
done
export CHECKPOINT_DISABLE=1 TF_DATA_DIR="$(pwd -W)/tmp/adopcion/datos"  # compartida: el provider se descarga una vez
for r in $(git ls-files '*.terraform.lock.hcl' | xargs -n1 dirname); do
  t() { tmp/adopcion/herramientas/terraform.exe -chdir="$r" "$@" -no-color; }
  t init -backend=false -input=false -lockfile=readonly >/dev/null && t validate >/dev/null && echo "$r: $(t test | tail -1)"
done
```

Todo debe terminar en `OK` o `0 failed`. El CI de infra repite las pruebas y los escaneos en Linux.

## 5. Integrar en Task033

En `personal-blog-infra` y `personal-blog-backend`, después de cada fusión y con `main` y `dev`
normalizados:

```bash
git switch Task/033-Desplegar-API-Gateway
git merge --no-ff origin/main            # merge normal, sin rebase ni force push
```

El frontend no usa estas versiones. Con las tres integradas:

1. Repetir [§4.4](#44-comprobar) en infra y la suite completa en el backend. El comando de §1 debe
   responder con el código 0.
2. Repetir el ciclo completo de Floci, sin otro trabajo pesado a la vez:
   `python scripts/laboratorio/laboratorio.py --modo local ciclo --lambda-zip <ZIP>`.
3. Repetir contra Floci los pasos 4 y 5 del [runbook de Task033](task033-api-gateway.md) y pasar sus
   planes por el gate. Una versión nueva del provider puede añadir atributos, y el gate los bloquea
   hasta analizarlos en un cambio revisado.
4. Publicar las ramas y esperar el CI en verde.

Cuando las tres estén en `main`, el comando de §1 y sus pruebas ya no hacen falta y se pueden borrar.
Tampoco el Terraform, el espejo del provider y la evidencia de las versiones anteriores:
`%LOCALAPPDATA%\personal-blog-infra\LEEME.md` dice qué retirar con cada una.

## 6. Lo que queda después

Terraform y el provider son herramientas del operador: adoptarlos no cambia nada en AWS. Pillow va
dentro de la Lambda, así que la función sigue con la versión anterior hasta que se despliegue un ZIP
nuevo. Es el paso 4 del [runbook de Task033](task033-api-gateway.md#4-actualizar-la-lambda), con sus
evidencias (§3.3), el gate en cero hallazgos y la autorización expresa del usuario.

## 7. Qué se ensayó

El 2026-12-28, en copias desechables de `main` que no se publicaron, con Terraform 1.17.3, el provider
6.75.0 y Pillow 12.3.0. **Esas versiones no sirven para desplegar.** Se usaron para comprobar que la
lista de archivos está completa y que los comandos de §3 y §4 funcionan tal como están escritos.

| Parte | Resultado |
| --- | --- |
| Firmas, sumas y lock | Firma válida. El lock del registro oficial lleva los mismos hashes que los ZIP verificados |
| Escaneo, con la base de Trivy del 2026-12-28 13:15 UTC | Terraform 1.17.3, 5 HIGH. Provider 6.75.0, 6 HIGH. Todos ya conocidos |
| Siete roots con esas versiones | 118 pruebas correctas |
| Pruebas de Python en infra | Correctas, tras retirar las aceptaciones de `test_vulnerability_gate.py`. Sin ese cambio fallan tres |
| Locks de Pillow | Sin cambios, el resultado es idéntico. Con otra versión, solo cambia Pillow, y `pip-audit` muestra sus avisos |
| Backend sin la aceptación | Lint, tipos y 27 pruebas de la auditoría correctos |
| Integración en Task033 | Sin conflictos en infra ni en el backend |

No se ensayaron el ciclo de Floci ni la suite completa del backend con esas versiones: hay que
hacerlo con las definitivas.
