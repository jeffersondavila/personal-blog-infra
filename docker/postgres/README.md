# PostgreSQL local 17.11 sobre Alpine 3.24

El [manifiesto de construcción](build-manifest.json) fija la base de Task032 I9,
la receta, los APK oficiales, el constructor y el OCI final para Linux amd64. La
base aporta `musl` y `musl-utils` 1.2.6-r3 y `zlib` 1.3.2-r1. La receta añade ocho
APK: `busybox`, `busybox-binsh` y `ssl_client` 1.37.0-r35, `krb5-libs` 1.22.5-r0,
`libxml2` 2.13.9-r5, `libxslt` 1.1.43-r4, y `libcrypto3` y `libssl3` 3.5.10-r0.
Suman 4,3 MB. Sus hashes, firmas y commits de procedencia de Alpine
quedan registrados en el manifiesto. Git los trata explícitamente como binarios
para preservar sus bytes. La receta verifica los hashes y las firmas
de Alpine con las claves del OCI base durante la instalación sin red.

La custodia de la base I9 en un paquete privado sigue el patrón de MinIO.
Contiene los bytes exactos del OCI validado y conserva los APK de I9 cuyas
revisiones fueron retiradas del índice público. El consumidor fija el digest
del manifiesto de plataforma y comprueba además la configuración y cada capa.
La base es un insumo para construir la imagen final de Compose y CI.
La estación de trabajo guarda otra copia de la base, y la imagen final ya construida, en
`%LOCALAPPDATA%\personal-blog-infra\pendientes\postgres`. `%LOCALAPPDATA%\personal-blog-infra\LEEME.md`
dice cómo cargarla y hasta cuándo se guarda.
[Patrón de MinIO](../minio/README.md) ·
[Evidencia I10](../../docs/task-reports/TASK-032-report.md#14-iteración-10--evaluación-aislada-de-postgresql-y-portainer-2026-11-24).

## Construcción local y en CI

La base I9 está publicada en el paquete privado. Usa una identidad con acceso
de lectura a ese paquete.
`docker login` guarda la credencial mediante el mecanismo configurado de Docker.
Requisitos locales para `--load` son Python 3.12+, Buildx y el almacén de imágenes
containerd de Docker Desktop. Desde la raíz del repositorio, elige un directorio
de salida nuevo.

```powershell
docker login ghcr.io
$postgresOutput = Join-Path $env:TEMP ("postgres-oci-" + [guid]::NewGuid().ToString("N"))
python scripts/postgres/artifact.py build --output $postgresOutput --load
```

El directorio padre debe existir. `--load` importa el candidato verificado al
almacén local. Compose exige su ID `sha256:af955c978fa87da2b92a343f2cb63ef59bed7e3d21f565c9dcc303cfb000a576`
y `pull_policy: never`. Aplicar el nuevo Compose a un PostgreSQL existente
reemplaza su contenedor y requiere autorización aparte. Para reanudar los
contenedores existentes usa el [arranque por servicios](../../docs/runbooks/local-environment.md#4-arranque).

CI ejecuta el mismo comando sin `--load`. El secreto de lectura existente de
GHCR se usa mediante `docker login` y debe tener acceso a ambos paquetes privados.
El workflow conserva `contents: read` y la restricción de secretos en forks.
El script verifica el archivo y binario de ORAS 1.4.0 contra hashes fijados de
la distribución oficial. El constructor usa BuildKit por digest con red `none`
y el exporter OCI exige los hashes del archivo, manifiesto y configuración fijados.
Trivy escanea ese layout OCI. Antes de S-09 se comprueban su config digest, DiffIDs
y los 45 paquetes del informe. Si falta la base o difiere alguna identidad, el
paso falla. [Release y checksums de ORAS](https://github.com/oras-project/oras/releases/tag/v1.4.0) ·
[Workflow](../../.github/workflows/ci-infra.yml).

El resultado no depende del día. Al actualizarse, `busybox` crea la cuenta `klogd` y
anota en `/etc/shadow` el día de la construcción. `rewrite-timestamp` solo normaliza
las fechas de los archivos, no su contenido. La receta fija ese campo en 20781, el
día de `SOURCE_DATE_EPOCH`, y falla si falta la línea o cambia cualquier otra cuenta.
Antes de aprobar un hash nuevo, compara construcciones de días UTC distintos: dos del
mismo día coinciden aunque el contenido dependa de la fecha.

Para un ensayo offline con la base ya custodiada se puede proporcionar explícitamente
un `--base-layout` que supere las mismas verificaciones de digests. `extract-base`
comprueba también el SHA-256 del tar original. El camino normal usa GHCR por digest.

## Publicación inicial propuesta

La autorización de Task032 cubre una sola versión del OCI base I9 y su lectura
de vuelta. Se usará `postgres-i9.oci.tar` de la entrega I10, con SHA-256
`03e6f5ec7a4e6903923a0f3bbe4639d93dc8ac74797f461e0c4581b10907609a`.

**Publicación verificada el 25 de noviembre de 2026 en Guatemala.** GHCR registró
la visibilidad privada y el tag fijado. ORAS leyó de vuelta los 14 blobs por
digest y el verificador comprobó manifiesto, configuración y capas. Ubuntu
24.04 reconstruyó el OCI final con el SHA-256 exacto de I10 a partir de esa
lectura. La operación usó la credencial existente del propietario autorizada
para este paquete. La prueba del principal independiente de CI queda para la
ejecución alojada del workflow.

| Identidad | Valor |
| --- | --- |
| Destino privado | `ghcr.io/jeffersondavila/personal-blog-postgres-base:17.11-alpine3.24-task032-i9` |
| Manifiesto base `linux/amd64` | `sha256:8a9fadfc528977e4b6576fbc769c5717de8bd6e35d31a89306087730913e0c31` |
| Configuración base | `sha256:5bcadc1fed40ccd67bc8959147947e3b349279cc80027b818e97770b246c32be` |

### Permisos y costo

El propietario `jeffersondavila` publica con un PAT clásico de alcance
`write:packages`. Ese alcance permite la escritura y la lectura requerida para
el chequeo previo. Mantén desmarcados `repo` y `delete:packages`. La verificación
posterior usa una identidad con `read:packages`, con permiso de lectura sobre el
paquete. CI reutiliza el principal del secreto `GHCR_MINIO_READ_TOKEN`. Verifica
su acceso efectivo y conserva `permissions: contents: read`. El paquete se crea
privado y separado del repositorio público. La base verificada carece de la etiqueta
OCI que vincula al repositorio. Mantén vacío **Manage Actions access** para este
repositorio. [Permisos de GHCR](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#authenticating-to-the-container-registry) ·
[Privacidad y acceso desde forks](https://docs.github.com/en/packages/learn-github-packages/configuring-a-packages-access-control-and-visibility#ensuring-workflow-access-to-your-package).

**Impacto estimado de USD 0 al mes** con la política vigente al 25 de noviembre
de 2026. La base suma
120 258 942 bytes entre manifiesto, configuración y capas, unos 120,3 MB por
descarga sin caché. GitHub publica almacenamiento y transferencia de imágenes
GHCR sin cargo en su política vigente. El CI conserva su runner estándar del
repositorio público y construye en su almacenamiento temporal. La publicación
no consume servicios ni presupuesto de AWS. [Facturación de GitHub Packages](https://docs.github.com/en/billing/concepts/product-billing/github-packages#free-use-of-github-packages) ·
[Facturación de GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions#how-use-of-github-actions-is-measured).

### Comprobación, copia y lectura de vuelta

Usa configuraciones de autenticación aisladas
para el publicador y el lector (`$publishConfig` y `$readConfig`). Deben apuntar
a almacenes seguros con los permisos anteriores. Mantén las credenciales fuera
de los argumentos, logs y artefactos de evidencia. En Windows, desde la raíz del
repo, define `$oras` y `$baseOci` como las rutas de ORAS 1.4.0 y del tar original.
El paso local verifica el SHA-256 de cada insumo antes de transferirlo.

```powershell
$pgLock = Get-Content docker/postgres/build-manifest.json -Raw | ConvertFrom-Json
$pgBase = $pgLock.base_oci
$tagRef = "$($pgBase.repository):$($pgBase.publication_tag)"
$digestRef = "$($pgBase.repository)@$($pgBase.manifest)"
$verifier = (Resolve-Path scripts/postgres/artifact.py).Path
$oras = (Resolve-Path $oras).Path
$baseOci = (Resolve-Path $baseOci).Path
if ((Get-FileHash -LiteralPath $oras -Algorithm SHA256).Hash.ToLowerInvariant() -ne
    $pgLock.oras.platforms.windows_amd64.binary_sha256) { throw 'ORAS difiere del pin' }
$stage = Join-Path $env:TEMP ("task032-ghcr-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $stage | Out-Null
python $verifier extract-base --oci $baseOci --output (Join-Path $stage 'base')
if ($LASTEXITCODE -ne 0) { throw 'Falló la verificación del OCI base' }
```

1. Confirma la identidad autenticada del publicador (`GET /user`). Consulta
   los metadatos del paquete personal mediante
   `GET /user/packages/container/personal-blog-postgres-base` o su página de
   configuración. Si ya existe, exige visibilidad privada y permisos según lo
   descrito. Consulta el tag con `oras manifest fetch --descriptor
   --registry-config $publishConfig $tagRef`. Si tiene el digest fijado, pasa a
   lectura. Si el digest difiere, detén la operación. La publicación requiere
   ausencia confirmada del tag con acceso válido al namespace. Un error de
   permisos, transporte o ausencia ambigua detiene el procedimiento.
2. Solo con el tag ausente, copia el manifiesto y sus blobs sin reempaquetar.

   ```powershell
   Push-Location $stage
   try {
       & $oras cp --from-oci-layout --to-registry-config $publishConfig ./base:frozen $tagRef
       if ($LASTEXITCODE -ne 0) { throw 'Falló la publicación del OCI base' }
   } finally {
       Pop-Location
   }
   ```

3. Confirma `visibility: private` en los metadatos del paquete y comprueba que
   no hereda permisos del repositorio. Con el principal de solo lectura, resuelve
   el tag y descarga a un layout nuevo usando el digest fijado.

   ```powershell
   Push-Location $stage
   try {
       $descriptor = & $oras manifest fetch --descriptor --registry-config $readConfig $tagRef
       if ($LASTEXITCODE -ne 0 -or ($descriptor | ConvertFrom-Json).digest -ne $pgBase.manifest) {
           throw 'El tag no resuelve al manifiesto base aprobado'
       }
       & $oras cp --to-oci-layout --from-registry-config $readConfig $digestRef ./readback:frozen
       if ($LASTEXITCODE -ne 0) { throw 'Falló la lectura por digest' }
       python $verifier verify-base --layout ./readback
       if ($LASTEXITCODE -ne 0) { throw 'El OCI leído difiere del aprobado' }
   } finally {
       Pop-Location
   }
   ```

4. Registra visibilidad, tag, digest y verificación de manifiesto, config y capas.
   Prueba la ruta normal autenticada desde un entorno limpio y exige el manifiesto
   final `sha256:af955c978fa87da2b92a343f2cb63ef59bed7e3d21f565c9dcc303cfb000a576`
   y el hash completo del archivo. La ejecución alojada depende de que el workflow
   llegue a GitHub mediante el flujo Git habitual y autorizado. Se dispara en
   `push` o `pull_request`. La prueba local con Ubuntu y una copia OCI a OCI
   acredita la reconstrucción. La autenticación real del runner queda pendiente.

[Copia de artefactos OCI por ORAS](https://oras.land/docs/commands/oras_cp/) ·
[Metadatos del paquete personal](https://docs.github.com/en/rest/packages/packages#get-a-package-for-the-authenticated-user).
