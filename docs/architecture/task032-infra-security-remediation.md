# Task032 — Remediación de infraestructura tras la auditoría pública

## Mantenimiento pendiente de PostgreSQL y Traefik locales

**Actualización del 2026-12-27.** El mantenimiento posterior a Task032 corrigió
las dos recetas, y S-09 dio cero accionables en ambas imágenes finales.
PostgreSQL conserva 17.11 con los APK de su
[manifiesto](../../docker/postgres/build-manifest.json) y Traefik pasa a 3.7.23
con los de su [receta](../../docker/traefik/Dockerfile). El resto de la sección
conserva el estado del 6 de diciembre.

Enmienda de alcance aprobada el **2026-12-06 (America/Guatemala)**.
El gate del despliegue de Lambda evalúa el ZIP, las herramientas y la
configuración que intervienen en AWS. S-09 sigue siendo obligatorio para
promover imágenes locales. La ejecución alojada de infraestructura
conserva su resultado fallido.
[Evidencia de CI](https://github.com/jeffersondavila/personal-blog-infra/actions/runs/46805267952).

| Componente | Paquetes afectados y severidad | CVE | Corrección disponible según el informe de CI |
| --- | --- | --- | --- |
| PostgreSQL local y Traefik local | `libcrypto3` y `libssl3` 3.5.9-r0, cuatro HIGH por imagen | CVE-2026-107494 y CVE-2026-124709 | 3.5.10-r0 y 3.5.9-r2, respectivamente |
| PostgreSQL local | `libxml2` 2.13.9-r3, seis HIGH | CVE-2026-11979, CVE-2026-86138, CVE-2026-86139, CVE-2026-86140, CVE-2026-86142 y CVE-2026-86143 | 2.13.9-r5 para CVE-2026-11979 y 2.13.9-r4 para las otras cinco |

**Seguimiento.** Trabajo posterior del responsable de infraestructura
local, de prioridad alta antes de promover imágenes. En Compose,
PostgreSQL atiende a los servicios en la red local y a clientes del
equipo por loopback. Traefik recibe las peticiones del equipo por
loopback. Los hallazgos se detectaron en esas imágenes de CI. El despliegue
usa un ZIP para Lambda y PostgreSQL administrado en RDS. El mantenimiento
verificará la procedencia del parche, el impacto por imagen y S-09 sobre
los digests candidatos antes de promoverlos.

Portainer sigue archivado y detenido. S-09 global conserva su registro y
el vencimiento del 30 de noviembre de 2026 UTC.

## Historia de la evaluación

Propuesta preparada el 2026-11-09 y actualizada el **2026-11-24** hasta I11, America/Guatemala. La evidencia de partida
son los informes Trivy 0.74.0 de la iteración 4 y el resultado del comparador S-09.
Se verificó disponibilidad pública y código fuente de los candidatos. Su contenido
efectivo y la compatibilidad offline de Terraform/provider se evaluaron después
con artefactos autenticados. PostgreSQL se adoptó en el árbol local en I11.
Los candidatos de Traefik y MinIO conservan su condición de propuesta.
[Reporte de Task032](../task-reports/TASK-032-report.md#82-trivy).

La evaluación inicial autorizada del **2026-11-10** se limitó a Terraform 1.17.1 y
AWS Provider 6.72.0 en copias aisladas. Los binarios oficiales Linux y Windows
amd64 tienen firmas y SHA-256 verificados contra la clave HashiCorp registrada.
Con Trivy 0.74.0 y la misma base vigente, ambos candidatos dan cero hallazgos.
Los controles de las versiones anteriores conservan cinco hallazgos en Terraform y dos en el
provider, por plataforma. En esa iteración la promoción y el cambio de identidad
de S-09 quedaron pendientes de autorización. Los resultados de contratos y schemas se registran
en el reporte de Task032.

La pareja **1.17.1 / 6.72.0** completó el 11 de noviembre `fmt`, `init` sin
backend, `validate` y **99 pruebas en los siete roots**, sin fallos ni cambios
de expectativas, en Linux sin red. Los 38 schemas usados mantienen sus versiones
y atributos existentes. Solo se añadieron dos campos optional/computed.
**Lambda conserva cero atributos write-only** y rechaza valores efímeros en
`environment.variables`. El ciclo Floci con estos candidatos quedó pendiente
al cerrar la evaluación inicial.
[Evidencia de compatibilidad](../task-reports/TASK-032-report.md#104-compatibilidad-de-los-siete-roots) ·
[Pruebas de Lambda](../task-reports/TASK-032-report.md#103-schemas-y-configuración-sensible-de-lambda).

**Iteración 7, 11 de noviembre:** el usuario autorizó la actualización coordinada
offline. Ya está aplicada a pins/locks de los siete roots, herramientas, CI y
guardas; otra copia del árbol actualizado aprobó 28 gates y 99 pruebas. El cambio
de identidad de S-09 sigue reservado: propuesta exacta de seis metadatos, sin
alterar riesgos ni aceptaciones, pendiente de aprobación. El gate real permanece
fail-closed. El replay de los informes fechados conserva nueve identidades nuevas
de las otras imágenes. No hubo descargas ni nuevos escaneos de vulnerabilidades en esta iteración;
los resultados de Trivy anteriores conservan su fecha y no son un inventario CVE
actual. [Implementación y límites](../task-reports/TASK-032-report.md#11-iteración-7--actualización-coordinada-autorizada-2026-11-11).

El ciclo Floci con estas herramientas terminó en exit 1 por timeout de Invoke
durante la reconstrucción (30 s frente a health 200 local tras 33 s). La
continuación con el mismo límite completó Lambda/HTTP 200, segundo destroy y
ausencia; el emulador fue retirado sin residuos. Esto no convierte el ciclo
original en aprobado. La estabilidad del transporte queda pendiente, sin
actualizar imágenes ni ampliar el alcance técnico de la pareja autorizada.

**Iteración 8:** se autorizó y aplicó exactamente la actualización de identidad
de Terraform en S-09. Solo seis metadatos cambian; `risk`, aceptaciones, políticas
y vencimientos permanecen intactos. Coherencia exit 0 y **120 pruebas de seguridad
aprobadas** resuelven los cuatro bloqueos de identidad anteriores. El comparador
de los informes históricos sigue en **exit 1**: 24 identidades accionables,
15 coincidentes con el baseline y **9 nuevas** (PostgreSQL 3, Traefik 2, MinIO 3,
Portainer 1). Se conservan las fechas de esos informes y la revisión de Portainer;
no hubo escaneo, consulta pública ni extensión de excepciones en esta iteración.
El diagnóstico del transporte local no aporta una causa nueva que justifique
repetir el ciclo Floci ni cambiar automáticamente el timeout.
[Aplicación de identidad y límites](../task-reports/TASK-032-report.md#12-iteración-8--identidad-s-09-autorizada-y-diagnóstico-local-2026-11-11).

**Iteración 9 — remediación PostgreSQL autorizada en aislamiento.** El candidato
mantiene PostgreSQL 17.11 y actualiza únicamente los tres paquetes autorizados
entre los 45 instalados. musl/musl-utils 1.2.6-r3 siguen en el índice oficial;
zlib 1.3.2-r1 ya no figura en el índice actual, que ofrece 1.4-r0. Su APK r1 sigue
disponible en el CDN oficial y se verificó con las claves de la base fijada.
El candidato usa ese APK con `ADD --checksum` y su firma, más el pin exacto,
sin actualizar a 1.4 ni introducir otras dependencias. Se preservaron los intentos
fallidos de resolución y de URL directa no admitida por `apk add` 3.0.6.

Con la misma DB oficial fresca, el control de la receta vigente tiene **22 HIGH
y 7 MEDIUM**, frente a **19 HIGH y 7 MEDIUM** en el candidato. Los tres HIGH
autorizados desaparecen y no se introduce ninguna CVE; los 19 accionables restantes
son identidades completas ya presentes en el control. **Gate PostgreSQL exit 1**.
Se detectan **16 HIGH en krb5-libs 1.22.2-r1** y **3 HIGH en libxslt 1.1.43-r3**;
Trivy propone 1.22.3-r0 y 1.1.43-r4, respectivamente. Es información del inventario,
no una calificación de compatibilidad ni autorización para actualizar esos paquetes.
Los siete MEDIUM también permanecen registrados, incluido zlib, cuya corrección
indicada es 1.4-r0 y queda fuera de esta autorización de tres HIGH.

Dos builds finales C/D son idénticos byte a byte. Se aisló y corrigió únicamente
la variación de timestamp de `/var/log/apk.log` usando la opción soportada
`apk --no-logfile`; stdout/stderr de construcción se conserva íntegro como evidencia.
**No se promueve la receta:** la condición de promoción del usuario exige superar
las validaciones y la política vigente PostgreSQL es `zero-tolerance`. El diff
de receta se conserva para revisión; el baseline no cambia. Su entrada no fija
un digest derivado, por lo que no corresponde crear un diff de identidad S-09
ni añadir un campo o una aceptación para forzar aprobación.
[Resultados, identidad y pruebas](../task-reports/TASK-032-report.md#13-iteración-9--candidato-aislado-postgresql-y-revisión-de-portainer-2026-11-15).

**Iteración 10, evaluación del 22 y continuación del 24 de noviembre.** El
candidato PostgreSQL con `krb5-libs` 1.22.3-r0 y `libxslt` 1.1.43-r4 eliminó los
19 HIGH de I9. La base del 22 identificó otro HIGH, CVE-2026-86144, que ya
aparecía en el control. Alpine 3.24 entrega el backport `libxml2` **2.13.9-r3**.
Se verificó su APK firmado y se conservó la base OCI I9 para los pins de zlib
y OpenSSL retirados del índice. El paquete portable incluye ese OCI y los tres
APK autenticados para construir sin red y reproducir el artefacto por hash.

La DB del 24 observó **1 HIGH, 7 MEDIUM y 4 LOW** en el control inmediato frente
a **7 MEDIUM y 4 LOW** en el candidato con libxml2. Se conserva el inventario
completo. Las 45 identidades APK difieren únicamente por `libxml2` respecto al
control. **S-09 PostgreSQL exit 0 / cero accionables** con la entrada real y
sin cambiar su política. Las diez pruebas focalizadas, XML/XSLT, bibliotecas,
restauración y reinicio aprobaron. Se preservaron los cinco CHECK con diferencia
textual, la comprobación semántica y los intentos fallidos.

Al cerrar I10, la propuesta de receta y sus insumos quedaron preparados para
adopción. [Detalle y procedencia](../task-reports/TASK-032-report.md#14-iteración-10--evaluación-aislada-de-postgresql-y-portainer-2026-11-24).

**Iteración 11.** La receta exacta y los tres APK de I10 se integraron con
Compose y CI. El ensayo Linux limpio reconstruyó el OCI con el mismo hash y
el entorno de Compose aislado verificó health y SQL con ese digest. El gate
individual, con tolerancia cero y el informe de I10 asociado a ese OCI,
conserva **exit 0 y cero accionables**. Se propone la base I9 en GHCR privada,
con publicación y prueba de lectura remota pendientes. Se preservaron el
baseline y el contenedor PostgreSQL habitual.
[Construcción y custodia](../../docker/postgres/README.md) ·
[Resultado de I11](../task-reports/TASK-032-report.md#15-iteración-11--adopción-postgresql-y-pausa-portainer-2026-11-24).

## Hallazgos bloqueantes y candidatos

En la auditoría inicial S-09 comparó 26 identidades accionables. Once eran nuevas y quince coincidían con el
baseline vigente. El control independiente del provider AWS detectó un accionable
adicional. Las versiones corregidas de bibliotecas son requisitos de los binarios
finales. La declaración en un `go.mod` o en notas de versión orienta la selección y
debe verificarse después con el artefacto publicado.

| Artefacto auditado | Hallazgo nuevo | Candidato mínimo y evidencia pública |
| --- | --- | --- |
| PostgreSQL 17.11 sobre Alpine 3.24 | CVE-2026-107891 en `musl` y `musl-utils` 1.2.6-r2 | Mantener PostgreSQL 17.11 y aplicar el backport Alpine 3.24 `1.2.6-r3` a ambos paquetes de origen musl. [Tracker Alpine](https://security.alpinelinux.org/vuln/CVE-2026-107891) · [Paquete y subpaquetes](https://pkgs.alpinelinux.org/package/v3.24/main/x86_64/musl) |
| PostgreSQL 17.11 sobre Alpine 3.24 | CVE-2026-85091 en `zlib` 1.3.2-r0 | Fijar `zlib` 1.3.2-r1 de la misma rama Alpine. [Tracker Alpine](https://security.alpinelinux.org/vuln/CVE-2026-85091) · [Corrección upstream](https://github.com/madler/zlib/commit/df84af25dc1942490e1d1c899a07619152a46148) |
| Traefik 3.7.16 | CVE-2026-116587 en `go-jose/v4` 4.1.5 y CVE-2026-78661 en `x/net` 0.60.0 | La release oficial estable **3.7.17** declara `go-jose/v4` 4.1.6 y `x/net` 0.62.0. El registro público publica el tag v3.7.17. [Release](https://github.com/traefik/traefik/releases/tag/v3.7.17) · [Tag oficial](https://hub.docker.com/_/traefik/tags?name=v3.7.17) |
| MinIO derivado v3, `usr/bin/minio` | CVE-2026-116587 en `go-jose/v4` 4.1.4 | Nuevo derivado reproducible con 4.1.6 sobre la fuente ya fijada. El candidato de biblioteca existe. Falta resolver y probar el conjunto transitivo. [Aviso de Go JOSE](https://github.com/go-jose/go-jose/security/advisories/GHSA-mgcc-cww5-fp2q) |
| MinIO derivado v3, `usr/bin/minio` y `usr/bin/mc` | CVE-2026-78661 en `x/net` 0.60.0, dos identidades | Reconstruir ambos binarios con `x/net` 0.62.0. El módulo pide Go 1.26 y el constructor actual declara 1.27.3. La comparación permite conservar inicialmente el constructor, sujeta a resolver y verificar todas las dependencias. [Aviso de Go](https://pkg.go.dev/vuln/GO-2026-6860) · [`go.mod` de x/net 0.62.0](https://raw.githubusercontent.com/golang/net/v0.62.0/go.mod) |
| Portainer CE 2.45.3 LTS | CVE-2026-78661 en `x/net` 0.60.0 | No se encontró una release oficial corregida. `releases/latest` sigue en 2.45.3 y `release/2.45` declara 0.60.0. Seleccionar un futuro digest oficial cuyo binario incorpore 0.62.0 o superior corregido y corrija también el residual de containerd descrito abajo. [Release oficial](https://github.com/portainer/portainer/releases/latest) · [`go.mod` de mantenimiento](https://raw.githubusercontent.com/portainer/portainer/release/2.45/go.mod) |
| Terraform CLI 1.16.7 | CVE-2026-116587 en `go-jose/v4` 4.1.4 y CVE-2026-78661 en `x/net` 0.60.0 | **1.17.1** declara las dos correcciones, 4.1.6 y 0.62.0. HashiCorp publica binarios Linux y Windows amd64, sumas y firmas. [Release](https://github.com/hashicorp/terraform/releases/tag/v1.17.1) · [`go.mod`](https://raw.githubusercontent.com/hashicorp/terraform/v1.17.1/go.mod) · [Artefactos oficiales](https://releases.hashicorp.com/terraform/1.17.1/) |
| Provider AWS 6.70.0 | CVE-2026-78661 en `x/net` 0.61.0 | **6.72.0** declara 0.62.0. HashiCorp publica binarios Linux y Windows amd64, sumas y firmas. El gate separado exige cero accionables. [Release](https://github.com/hashicorp/terraform-provider-aws/releases/tag/v6.72.0) · [`go.mod`](https://raw.githubusercontent.com/hashicorp/terraform-provider-aws/v6.72.0/go.mod) · [Artefactos oficiales](https://releases.hashicorp.com/terraform-provider-aws/6.72.0/) |
| Floci 2.3.0 | Cero accionables | Conservar el digest escaneado. Los 23 medios y 10 bajos permanecen en el inventario. |

El metadato público del tag Traefik v3.7.17 declara índice
`sha256:f4bb143d1135a579b630ed491e17ec50f6f7c9c6a30585ff3d385471d2a86f5a` y manifiesto
Linux amd64 `sha256:e15b8921020b4fd81de5746b170dfceec221d2450711449f6427e4692881511a`.
Registrar y contrastar ambos en la validación del candidato, incluido el binario de la
imagen realmente construida. [Metadato del registro](https://hub.docker.com/v2/namespaces/library/repositories/traefik/tags/v3.7.17).

## Perímetro y alcance observado

- PostgreSQL Docker, Traefik, MinIO y Portainer pertenecen al Compose de desarrollo.
  `LOCAL_BIND_ADDRESS` declara `127.0.0.1` en la plantilla. PostgreSQL y MinIO comparten
  red de datos con el backend. Traefik recibe HTTP del navegador y usa el proveedor de
  archivos, con panel deshabilitado. Portainer vive en la red de gestión y tiene
  acceso administrativo al daemon por el socket. El montaje `:ro` protege el archivo
  del socket y deja disponibles las operaciones de la API Docker. La separación
  limita entradas de red y conserva el riesgo local de contenido no confiable y del host.
  En producción, RDS, S3 y API Gateway tienen artefactos y evaluaciones propios.
  [Compose de desarrollo](../../docker-compose.yml) · [Configuración de Traefik](../../docker/traefik/traefik.yml).
- CVE-2026-107891 requiere que una expresión regular controlada por el atacante llegue
  a `regcomp` de libc. CVE-2026-85091 requiere la ruta de escritura gzip no bloqueante.
  El inventario confirma presencia en PostgreSQL Docker. Queda sin demostrar que una
  petición SQL ordinaria o el respaldo local recorran los caminos afectados.
  [Aviso de musl](https://www.openwall.com/lists/musl/2026/10/21/1) · [Tracker Alpine de zlib](https://security.alpinelinux.org/vuln/CVE-2026-85091).
- CVE-2026-116587 causa denegación de servicio al analizar claves RSA JWK no confiables.
  CVE-2026-78661 afecta al parser HTML de `x/net`, con costo cuadrático ante entradas
  preparadas. Trivy confirma las versiones presentes. El alcance desde peticiones
  normales de Traefik, MinIO, Portainer o las herramientas Terraform queda sin verificar.
  Para una conclusión de alcanzabilidad se necesita analizar el binario y sus entradas
  configuradas. La política S-09 sigue aplicando por identidad del hallazgo.
  [Aviso de Go JOSE](https://github.com/go-jose/go-jose/security/advisories/GHSA-mgcc-cww5-fp2q) · [Aviso de Go](https://pkg.go.dev/vuln/GO-2026-6860).
- Terraform CLI y el provider se ejecutan en estaciones de trabajo, laboratorio y CI.
  También preparan operaciones de AWS cuando se autorizan. La auditoría midió los
  binarios Linux amd64 y su inventario tiene un alcance distinto del ZIP de Lambda.
  Floci es un emulador local con acceso al daemon y se conserva el perímetro probado
  de loopback, red de ejecución y credenciales ficticias. [Configuración de Floci](../../laboratorio/docker-compose.laboratorio.yml).
- CI de backend utiliza el espejo de la **base** de MinIO y el PostgreSQL upstream,
  mientras el Compose y el gate de infraestructura prueban el derivado y la receta
  PostgreSQL del proyecto. El cierre propuesto cubre los objetivos medidos. Cualquier
  cambio del fixture de CI de backend requiere revisión de su propio pin y cobertura.
  [Receta y procedencia MinIO](../../docker/minio/README.md).

## Residuales y vencimientos

**Portainer al 2026-11-24.** La última CE/LTS oficial consultada es **2.45.4**.
La comparación aislada del 22 detectó las mismas 29 identidades en 2.45.3 y
2.45.4, con siete accionables. Quedan fuera del baseline CVE-2026-78661 y
CVE-2026-95839. CVE-2026-95837 coincide con la aceptación temporal del pin
anterior. El ensayo sintético de actualización y rollback aprobó. Se propone
pausa temporal del servicio y uso de Docker CLI/Desktop para supervisión,
preservando su volumen. El workflow seguirá evaluando el pin y el vencimiento
del **30 de noviembre UTC inclusive**. La versión 2.45.4 queda bloqueada como
remediación de esos CVE.
[Última release oficial](https://github.com/portainer/portainer/releases/latest) ·
[Resultados y alternativas](../task-reports/TASK-032-report.md#144-portainer).

**Pausa aplicada en I11.** El contenedor habitual 2.45.1 quedó detenido y
conservó su ID, imagen, volumen y configuración. El blog sigue operativo. El
escaneo de CI conserva su pin 2.45.3 y el vencimiento de la aceptación. En I12
se aplicó el perfil optativo ensayado durante I11. Compose deja Portainer fuera
del arranque general y CI valida `admin` y `portainer` en conjunto.
[Operación durante la pausa](../runbooks/local-environment.md#4-arranque).

**Consulta pública actualizada el 2026-11-15 local / 2026-11-16 UTC:** GitHub
`releases/latest` sigue en **2.45.3 LTS**, publicada el 21 de octubre. Los aliases
DockerHub `latest`, `lts`, `sts` y `2.45.3` resuelven al mismo índice fijado
`sha256:3609c307943bca8e5c492f69ddd6965df177208b50678a4cff28391c8dd4e96e`.
El tag y `release/2.45` conservan `x/net` 0.60.0 y `containerd/v2` 2.2.5, junto
con los otros residuales históricos. No se identificó un artefacto oficial nuevo
que demuestre corrección. Esta investigación de metadata/fuente no es un escaneo
nuevo del binario. No se actualiza imagen, aceptación ni fecha; se conservan
ocho respuestas oficiales con hashes en `iteration9/portainer/`.
[Release oficial](https://github.com/portainer/portainer/releases/tag/2.45.3) ·
[Metadata del tag latest](https://hub.docker.com/v2/repositories/portainer/portainer-ce/tags/latest) ·
[`go.mod` del tag](https://raw.githubusercontent.com/portainer/portainer/2.45.3/go.mod).

**Revisión pública de Portainer realizada el 2026-11-10 y reconfirmada el
2026-11-11 en Guatemala.** La última CE/LTS observada entonces fue **2.45.3**. Tanto su tag como
la rama `release/2.45` declaran `x/net` 0.60.0 y `containerd/v2` 2.2.5.
No se identificó una release CE posterior que incorpore las correcciones.
Esta revisión tardía queda documentada sin sustituir `review_on: 2026-11-06`
ni extender `expires_after: 2026-11-30` del baseline. El nuevo hallazgo de
`x/net` mantiene el gate bloqueado. [Release oficial](https://github.com/portainer/portainer/releases/tag/2.45.3) ·
[API pública de releases](https://api.github.com/repos/portainer/portainer/releases/latest) ·
[`go.mod` del tag](https://raw.githubusercontent.com/portainer/portainer/2.45.3/go.mod) ·
[`go.mod` de mantenimiento](https://raw.githubusercontent.com/portainer/portainer/release/2.45/go.mod).

- **Portainer, R-021-1.** Cuatro identidades históricas y una aceptación temporal de
  CVE-2026-95837 en `containerd/v2` 2.2.5 siguen coincidiendo exactamente. El aviso
  exige restauración de un checkpoint por el plugin CRI y declara correcciones 2.2.7
  y 2.3.4 en sus ramas respectivas. La evidencia histórica de Task031 registra ausencia
  de los símbolos y paquetes CRI del digest 2.45.3 y describe el host sin Kubernetes.
  Esa evidencia corresponde al binario revisado. Su revisión fechada del 6 de noviembre
  está vencida. La aceptación conserva vigencia hasta el **30 de noviembre de 2026 UTC**
  inclusive y el validador rechaza la entrada a partir del 1 de diciembre UTC, incluso
  si el hallazgo desapareció del nuevo informe. Tras verificar la corrección, retirar
  la entrada temporal en la revisión autorizada de identidad. El hallazgo nuevo de
  `x/net` ya bloquea el gate, con independencia del vencimiento de containerd.
  [Aviso de containerd](https://github.com/containerd/containerd/security/advisories/GHSA-p7v4-vr35-mj6f) · [Baseline vigente](../../security/vulnerability-baseline.json) · [Regla de caducidad](../../scripts/security/vulnerability_gate.py).
- **MinIO, R-018-3.** Los diez accionables previos coinciden con el baseline del
  derivado v3. La recompilación propuesta apunta a los tres nuevos. Cualquier residual
  del artefacto candidato se compara por identidad completa y queda sujeto a revisión
  de su vínculo con el nuevo digest. El inventario también registra dos críticos
  sin versión corregida consignada por Trivy, CVE-2026-33322 y CVE-2026-33419, y cuatro
  altos en el módulo MinIO con la misma condición. Conservarlos para revisión de
  R-018-3. El cambio de bibliotecas propuesto no acredita remediación del código MinIO.
  [Baseline vigente](../../security/vulnerability-baseline.json) · [Evidencia de auditoría](../task-reports/TASK-032-report.md#82-trivy).
- **Terraform y Floci.** H-025-7 y H-025-6 se cerraron por remediación en Task031.
  Sus listas de aceptación están vacías. Un digest nuevo o un accionable nuevo activa
  revisión. Los inventarios conservan asimismo hallazgos medios y bajos y, en Portainer,
  dos altos de `github.com/docker/docker` sin versión corregida consignada en el informe.
  [Baseline vigente](../../security/vulnerability-baseline.json).

## Orden vigente propuesto — revisión documental 2026-11-15

Esta sección recoge la prioridad histórica del 15. La iteración 10 deja
disponible un candidato PostgreSQL que cumple su gate, pendiente de adopción.
Portainer sigue bloqueado y es prioritaria la decisión sobre su pausa por el
vencimiento de la aceptación temporal. Traefik y MinIO conservan su alcance
de evaluación pendiente y sus informes fechados.

Los **nueve hallazgos de los informes de la iteración 8** corresponden a
imágenes del Compose local/desarrollo. No describen los artefactos RDS, S3 o
API Gateway productivos. Los fixtures upstream del CI backend tienen otros pins;
este orden no autoriza cambiarlos ni demuestra su estado de vulnerabilidades.
La alcanzabilidad de las CVE concretas desde las rutas configuradas sigue sin
demostrarse; la prioridad combina privilegios, exposición observada y alcance del cambio.

| Orden técnico tras autorización | Hallazgos | Cambio mínimo propuesto y razón |
| --- | ---: | --- |
| **1. PostgreSQL local** | 3 | Backports `musl`/`musl-utils` 1.2.6-r3 y `zlib` 1.3.2-r1 dentro de Alpine 3.24, conservando PostgreSQL 17.11. Es el primer candidato por su alcance acotado y las correcciones ya identificadas; no por explotación SQL demostrada. Validar respaldo/restauración sintéticos en un volumen de ensayo. |
| **2. Traefik local** | 2 | Evaluar el parche oficial 3.7.17 ya identificado, revalidar su procedencia y los pins de la receta. Recibe el HTTP del navegador local; eso no prueba que las rutas vulnerables JWK/HTML sean alcanzables. |
| **3. MinIO y mc locales** | 3 | Reconstrucción reproducible con las bibliotecas corregidas propuestas, revisión transitiva y procedencia de ambos binarios. Tiene mayor complejidad y debe conservar las revisiones de los residuales existentes. |
| **Portainer: revisión prioritaria en paralelo** | 1 | Su socket permite administración del daemon y la revisión programada está vencida. Seleccionar una corrección solo tras verificar un candidato oficial: la consulta conservada del 11 de noviembre no prueba su disponibilidad al 15. Si aparece un candidato apto, reevaluar la prioridad técnica por sus privilegios. |

Portainer conserva `review_on: 2026-11-06` y `expires_after: 2026-11-30`:
aceptación temporal hasta el 30 de noviembre UTC inclusive, rechazo desde el
1 de diciembre UTC. El nuevo `x/net` ya bloquea S-09, independientemente de ese
vencimiento. No se extendió la excepción ni se hizo una consulta pública nueva.
La implementación de cualquier fila requería autorización; la continuación
documental de la iteración 8 solo completó el orden recomendado. Terraform/provider y su identidad ya se
resolvieron en las iteraciones 7/8 y no forman parte de este trabajo pendiente.

**Prioridad al cierre de la iteración 9.** En esa evaluación los tres parches
PostgreSQL quedaron aislados por los 19 HIGH persistentes. La iteración 10
autorizó evaluar krb5-libs, libxslt y luego libxml2. El candidato posterior
cumple el gate PostgreSQL y conserva los MEDIUM, incluido el de zlib. Queda
pendiente su adopción. Traefik y MinIO mantienen las evidencias anteriores.
Portainer cuenta con comparación aislada del 22 y consulta pública del 24.

## Orden recomendado tras I11

Completar la custodia de PostgreSQL con publicación privada de la base I9 y
lectura verificada desde CI. Para los siguientes bloqueos locales, priorizar
**Traefik** por ser la entrada HTTP. Evaluar solo el digest candidato 3.7.17
ya identificado, los dos módulos Go corregidos y la compatibilidad de la capa
APK. Comprobar rutas del sitio y API, health, loopback y panel deshabilitado en
Compose aislado. Exigir el inventario y el gate de la imagen final.

Después, reconstruir **MinIO y `mc`** manteniendo la fuente, la base y la capa
RPM fijadas. Limitar el cambio a GO JOSE, `x/net` y las transitivas que el
resolver demuestre necesarias. Comparar dependencias y capas, reproducibilidad,
SBOM, operaciones S3 y recuperación sintéticas. Evaluar el impacto de identidad
sobre el baseline mediante una propuesta independiente. Portainer se mantiene
en pausa y en el gate hasta disponer de una versión oficial corregida. Estas
remediaciones locales dejan pendientes DH-032-2 y el cableado y las guardas
de Lambda, que determinan el cierre de H-032-1.

## Plan inicial de remediación — historia del 2026-11-09

La secuencia siguiente conserva el plan anterior a la actualización autorizada
de Terraform/provider. El orden vigente de los nueve hallazgos es el de arriba.

1. **Revisar Portainer ahora.** Dejar registrada la revisión vencida del residual de
   containerd y seguir las releases oficiales hasta obtener una corrección verificable
   de ambos hallazgos. Si llega un candidato, contrastar su digest y módulos, hacer
   Trivy con inventario completo y probar consola, autenticación y persistencia sobre
   un volumen de ensayo separado. Si llega el vencimiento con la entrada actual, el
   gate debe reflejar el bloqueo. Cualquier nueva aceptación requiere decisión humana.
2. **Preparar Terraform y provider juntos.** Verificar firmas oficiales y SHA-256 de
   los ZIP Linux/Windows amd64 antes de extraerlos. Inspeccionar y escanear los binarios
   exactos. Coordinar los siete `versions.tf` y locks, el lanzador, CI y las guardas OIDC
   y de convergencia de datos que fijan versiones. Crear locks con hashes para ambas
   plataformas y validar con espejo local, init sin backend y lock de solo lectura.
   Ejecutar `fmt`, `validate` y `test` de los siete roots, las suites afectadas y un
   ciclo Floci aislado completo. Comparar schema y comportamiento de `ephemeral` para
   `environment.variables` con la evidencia de DH-032-2. La aceptación requiere cero
   accionables del CLI y provider, mismos contratos, ownership y límites de drift.
3. **Actualizar las recetas PostgreSQL y Traefik.** PostgreSQL añade tres pins en la
   rama Alpine actual y mantiene usuario, permisos y rutas de respaldo. Traefik parte
   del digest oficial 3.7.17 y valida los pins APK existentes contra esa base. Ensayar
   ambos en un Compose separado. Comprobar salud, SQL y respaldo/restauración sintéticos
   de PostgreSQL, rutas frontend/backend, aislamiento del panel y logs redactados de
   Traefik. Escanear imágenes finales y exigir cero accionables. [Guía de migración de Traefik](https://doc.traefik.io/traefik/migrate/v3/).
4. **Recompilar MinIO y `mc` con parches congelados.** Resolver por separado los `go.mod`
   y `go.sum`, inspeccionar las variaciones transitivas y conservar el espejo base,
   capa RPM y contratos actuales. Construir dos OCI candidatos y verificar reproducibilidad,
   `go version -m`, contenido exacto de capas, SBOM, procedencia y atestación del informe
   Trivy. Probar put/get/delete, URLs firmadas y el flujo de respaldo con `mc` en un
   volumen de ensayo. Comparar identidades accionables con las diez existentes antes
   de pedir autorización para publicar bytes y asociar la nueva identidad.
5. **Cerrar S-09 con evidencia de los artefactos finales.** Repetir el comparador y el
   control separado del provider con una base de vulnerabilidades fechada y conservar
   resultados, inventario y hashes. Vincular los candidatos aprobados con las nuevas
   referencias verificadas en el baseline solo mediante la decisión correspondiente.
   Las políticas y el conjunto de riesgos aceptados deben permanecer iguales o reducirse.
   Verificar custodia de estados y backends previos tras los ensayos.
