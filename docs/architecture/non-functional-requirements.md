# Requisitos no funcionales

| Campo | Valor |
| --- | --- |
| **Estado** | **Vigente** — aprobado en `Task/002-Definir-MVP-y-Arquitectura` (2026-07-26) |
| **Fecha** | 2026-07-26 · §5 ampliada y **aprobada** el 2026-08-23 (`Task/006.2`) con **O-09** y **O-10** · §2 ampliada y **aprobada** el 2026-09-06 (`Task/016`) con los umbrales **U-1** a **U-9** |

Criterios mínimos que toda implementación posterior debe respetar. Se verifican
principalmente en las Etapas 05 (`Task/016`–`Task/018`), 07 (`Task/022`) y 12
(`Task/040`).

**Total: 59 requisitos** en 7 categorías.

| Categoría | Nº | Prefijo |
| --- | ---: | --- |
| Seguridad | 12 | `S-` |
| Rendimiento | 8 | `P-` |
| Accesibilidad | 8 | `A-` |
| SEO | 8 | `E-` |
| Observabilidad | 10 | `O-` |
| Portabilidad | 7 | `T-` |
| Mantenibilidad | 6 | `M-` |
| **Total** | **59** | |

Relacionados: [security-boundaries.md](security-boundaries.md) ·
[software-architecture.md](software-architecture.md) ·
[DEFINITION_OF_DONE.md](../project-management/DEFINITION_OF_DONE.md)

---

## 1. Seguridad

| # | Requisito | Se verifica en |
| --- | --- | --- |
| S-01 | **Principio de mínimo privilegio** en usuarios de base de datos, roles IAM, permisos de bucket y tokens de CI. | `Task/018`, `Task/028`, `Task/030` |
| S-02 | **Validación de entrada** en todos los endpoints: tipo, longitud, rango y formato. Lo no válido se rechaza con `422`. | `Task/009`, `Task/012` |
| S-03 | **Sanitización de contenido**: el Markdown se sanitiza antes de renderizarse, también en la vista previa. | `Task/014`, `Task/015`, `Task/018` |
| S-04 | **CORS por ambiente**: orígenes permitidos explícitos. Nunca `*` en producción. | `Task/018`, `Task/033` |
| S-05 | **Headers de seguridad** en las respuestas del sitio y del API. | `Task/018` |
| S-06 | **Protección de rutas administrativas**: todo `/api/v1/admin/*` exige autenticación salvo `login`. | `Task/011`, `Task/012` |
| S-07 | **No exponer trazas internas**: ningún error devuelve trazas, SQL, rutas ni nombres de clase. | `Task/009`, `Task/018` |
| S-08 | **No registrar contraseñas, tokens ni secretos** en logs, auditoría ni mensajes de error. | `Task/017`, `Task/018` |
| S-09 | **Dependencias auditables**: versiones fijadas y escaneo de vulnerabilidades en CI. | `Task/019`–`Task/021` |
| S-10 | **Secretos fuera de Git**: `.env` ignorado, SSM en producción, `.env.example` con valores ficticios. | Todas |
| S-11 | **Validación de archivos subidos**: tipo MIME y tamaño comprobados en el servidor. | `Task/010`, `Task/018` |
| S-12 | **Enlaces externos seguros**: `rel="noopener noreferrer"` en todo enlace a terceros. | `Task/014` |

> **Alcance local de S-01, S-03, S-04, S-05, S-07, S-08 y S-11 tras `Task/018`**
> (**Aprobada** el 2026-09-08 mediante
> `approved: Task/018-Endurecimiento-de-Seguridad`; controles locales vigentes).
>
> - **S-01** — dos planos de identidad reales en PostgreSQL y MinIO, comprobados en
>   ejecución con controles positivos y negativos. Lo que falta es **IAM y S3
>   productivos**: `Task/028` y `Task/030`.
> - **S-04 y S-05** — política por superficie, comprobada por **HTTP real** contra el
>   entorno local. El borde con TLS de verdad —y por tanto **HSTS**— es `Task/033` a
>   `Task/035`; en HTTP local su ausencia es lo correcto.
> - **S-09 sigue siendo de `Task/019`–`Task/021`.** `Task/018` hizo auditorías
>   **puntuales y fechadas**, no automatización: una auditoría puntual caduca.

**S-09 — aceptaciones temporales desde el 2026-12-27.** El usuario aceptó hallazgos
exactos y con fecha de vencimiento, también en el backend. No están corregidos.
Prevalecen sobre las descripciones fechadas de esta sección.
[Lista, riesgo y reglas](s09-aceptaciones-temporales.md).

**S-09 frontend — Vigente desde el 2026-09-08 (`Task/019`).**
La CI usa `npm ci` con versiones exactas y lockfile v3; `npm audit` examina el árbol
completo, incluidas herramientas de desarrollo, y conserva su fallo predeterminado
ante cualquier vulnerabilidad. No se introduce un umbral de tolerancia ni una lista
de exclusiones. Esto automatiza la comprobación de Task018 y cubre el mínimo de
críticas/altas de STAGE-05. *Observado el 2026-09-08 (Guatemala) / 2026-09-09
UTC:* la ejecución **34305529115** ejecutó el gate `npm audit` con resultado
`found 0 vulnerabilities`. La evidencia completa está en el
[reporte de Task019](../task-reports/TASK-019-report.md). *En esa fecha,* S-09
**global** conservaba como propietarios pendientes Task020 (backend) y Task021
(infra); ambas quedaron aprobadas después. El escaneo histórico de secretos es
un criterio separado de STAGE-06, asignado a Task021 y al cierre global.

**S-09 infraestructura — satisfecho técnicamente el 2026-09-12 con MinIO
desde Quay; `Task/021` Aprobada el 2026-09-12.**
El run `34663425054` sobre `94c5e67` terminó en failure en dos intentos
(2026-09-12 UTC): el acceso **anónimo** a ese manifiesto de MinIO devolvió
**HTTP 401 / `UNAUTHORIZED`**; el scan falló y S-09 quedó skipped. Ese hecho
se conserva acotado a lo observado y no se reescribe. Con autorización
explícita, la infraestructura pasa a tomar la misma imagen desde **Quay**:
**mismo release**, **mismo digest** `sha256:14cea…`, contenido OCI verificado
idéntico y las **mismas 100** identidades aceptadas, sin regenerar el
baseline. El residual **no se resolvió** y **R-018-3** sigue **ABIERTO**.
El comparador heredado incumplía la identidad aprobada al excluir severidad
y `FixedVersion`. Se corrigió y se verificó en el nuevo run
[34636624843](https://github.com/jeffersondavila/personal-blog-infra/actions/runs/34636624843),
`push` sobre `43c1bf20f3a75bca7d4cde294bae771c4f92acf3`, `completed/success`: 19 pasos
verdes, 13 regresiones y 116 coincidencias exactas sin findings fuera del baseline.

*Observado el 2026-09-12 UTC:* la CI de ese cambio, run `34669960835` por
`push` sobre `a6bd1ec`, concluyó **`completed/success`** en **44 s** con
**19/19** pasos, y el HEAD que quedó aprobado, run `34670245277` sobre
`a3434eb`, concluyó igualmente **`success`** en **42 s**. **S-09
infraestructura queda satisfecho técnicamente** por el gate real: postgres
**0**, traefik **0**, MinIO **100** exactas y **0** nuevas, Portainer **16**
exactas y **0** nuevas, **116** identidades comparadas y residual visible.
`Task/021` quedó **Aprobada** el 2026-09-12, así que esas decisiones están
**vigentes**.

**S-09 global — sus propietarios declarados quedan cubiertos el 2026-09-12.**
La fila de S-09 asigna el requisito a `Task/019`–`Task/021`: frontend en
`Task/019`, backend en `Task/020` e infraestructura en `Task/021`, las tres
**aprobadas**, cada una con su escaneo de vulnerabilidades automatizado en CI y
sus versiones fijadas. Con eso, los propietarios que el requisito nombra están
satisfechos.

Lo que **no** cambia con esa cobertura: el residual aceptado de MinIO y
Portainer sigue vivo bajo **R-018-3** y **R-021-1**, ambos **abiertos**, así
que S-09 no equivale a «sin vulnerabilidades»; y el cierre de la ETAPA 06 es un
asunto distinto, con sus propios criterios de salida y seguimiento en
[Task020.3](../task-reports/TASK-020.3-report.md). No se
añaden a S-09 criterios ni propietarios que su definición no declare.

**Estado actual de MinIO en CI Backend — resultado final de Task/030.** CI Backend ya
no obtiene MinIO de Quay: usa el **espejo privado de GHCR**
`ghcr.io/jeffersondavila/personal-blog-minio-base`, fijado por digest y autenticado mediante
**`GHCR_MINIO_READ_TOKEN`**. El runner **`ubuntu-24.04`, `linux/amd64`** ejecuta el
**manifiesto amd64 preservado del índice original**: misma release
`RELEASE.2025-09-07T16-13-09Z` y **mismos bytes ejecutados**. El espejo no contiene el índice
multi-arquitectura completo; cambiar de arquitectura exige disponer de su manifiesto.
La historia de **Task/020.3** y **H-028-1** se conserva; las observaciones de Quay que
siguen corresponden a sus checkpoints anteriores. Detalle en
[STAGE-06](../stages/STAGE-06-continuous-integration.md#estado-actual-de-minio-en-ci-backend).
Este cambio de origen no redefine S-09 ni su política.

**Mantenimiento de reproducibilidad de CI Infra — 2026-10-01.** Las imágenes propias de
PostgreSQL y Traefik aplican, sobre su base fijada por tag y digest —Alpine 3.24.1—,
parches `apk` de **versión exacta** del repositorio oficial de la misma rama.
`libcrypto3`/`libssl3` **3.5.8-r0** fue correcto en su checkpoint: `Task/018` lo fijó como
parche de seguridad sobre 3.5.7-r0. El 2026-09-30 Alpine publicó en v3.24 el *security
upgrade* a **3.5.9-r0** —OpenSSL 3.5.9, trece CVE— y su índice móvil dejó de seleccionar
3.5.8-r0, que además ya no está en los espejos sin caché. El pin exacto falló cerrado:
`apk` se negó a construir en lugar de instalar otra versión en silencio, y CI Infra reveló
esa deriva externa al construir PostgreSQL durante `Task/030.2`, cuyo cambio documental no
la causó. Bajo **H-030.2-CI-Alpine-repair**, 3.5.9-r0 se adoptó en ambas imágenes
—`libcrypto3` y `libssl3` juntas; `libuuid` sigue en 2.42.3-r1— solo después de validar los
builds reales, el arranque endurecido y S-09 con tolerancia cero. No se usaron URL
directas a `.apk`, `--allow-untrusted` ni repositorios ajenos, y no cambiaron baseline,
workflow ni gates. Detalle en el
[reporte de Task/030.2](../task-reports/TASK-030.2-report.md#7-enmienda-h-0302-ci-alpine-repair).

*Regla de mantenimiento resultante:* un pin `apk` exacto vale mientras el índice firmado de
su rama lo ofrezca, y el índice de una rama estable solo expone la versión vigente de cada
paquete. Cuando avance, el pin se actualiza al sucesor de la **misma rama** tras repetir
build y S-09; nunca retrocede, nunca se relaja a una versión libre y nunca se resuelve con
un paquete fuera del índice.

**Mantenimiento de reproducibilidad de CI Backend — 2026-09-12.** Task020
permanece aprobada. El run `34491446991` **attempt 1** fue success el
2026-09-10; **attempt 2**, mismo SHA `5fedcb3`, falló el 2026-09-12 por acceso
denegado al manifiesto de MinIO en Docker Hub. Task020.3 repara solo el registro
de origen a Quay, con idéntico release y digest. Su resultado se registra en
el reporte del mantenimiento: *observado el 2026-09-12 UTC*, run
`34713222925`, push, `e8693eb`, attempt 1, **completed/failure**. La descarga
Quay y ambos locks pasaron; el gate Trivy de la imagen backend falló con
**12 accionables (9 HIGH, 3 CRITICAL)**, y **B-020.3-C** quedó abierto al cierre
de esa ejecución.

Tras autorización explícita del usuario, el mantenimiento aplicó las
actualizaciones de seguridad de Debian en la etapa `runtime` del Dockerfile
backend: *observado el 2026-09-12 UTC*, run `34719123905`, push, `32c3992`,
attempt 1, **completed/success**, con inventario **149** en Debian 13.7,
**CRITICAL 0** y gate accionable **0**. **B-020.3-C resuelto:** CI Backend
completa conforme; cierre técnico de STAGE-06 demostrado y pendiente de aprobar
el mantenimiento.

**S-09 no se relajó para conseguirlo.** El gate conserva
`--severity HIGH,CRITICAL --ignore-unfixed --exit-code 1` y pasa porque la
imagen dejó de tener vulnerabilidades accionables, no porque se haya ocultado:
no se añadió `.trivyignore`, ni `|| true`, ni `continue-on-error`, ni se bajó
ninguna severidad, ni se creó baseline de vulnerabilidades del backend. Nada de
esto cambia la política de auditoría, el baseline de terceros ni la definición
de S-09.

**Cierre de la ETAPA 06 — 2026-09-12.** Con la aprobación de `Task/020.3` la
etapa queda **Completada**. S-09 queda satisfecho **técnicamente por capas**:

| Capa | Satisfecho por | Gate |
| --- | --- | --- |
| Frontend | `Task/019` | `npm audit` sin umbral inventado |
| Backend | `Task/020` más el mantenimiento `Task/020.3` | `pip-audit` sobre ambos *locks* y Trivy `HIGH,CRITICAL --ignore-unfixed --exit-code 1` sobre la imagen |
| Infraestructura | `Task/021` | Trivy con tolerancia cero en las imágenes propias y baseline exacto de riesgo aceptado en las de terceros |

**Completar la ETAPA 06 no elimina ninguna verificación futura del NFR.** Las que
esta especificación asigna a las ETAPAS 07 y 12 siguen pendientes y no quedan
sustituidas por los gates de CI. **R-018-3** y **R-021-1** siguen **ABIERTOS**:
**100** hallazgos de MinIO y **16** de Portainer permanecen aceptados
temporalmente, enumerados y ligados a su digest. *(Cifra de MinIO vigente hasta
`Task/027.1`. Esa tarea —**Aprobada** el 2026-09-20—
reconstruye `/usr/bin/minio` desde el commit exacto del mismo release con
`amqp091-go v1.13.0` y deja el conjunto en **99**: el baseline de su rama ya lo
declara así. La imagen derivada quedó **publicada y verificada** en GHCR el
2026-09-19, en paquete **privado**, y el gate S-09 se repitió contra la
**referencia remota** con el mismo resultado. **R-018-3 no se cierra:** quedan **99**
identidades aceptadas. Las decisiones de la tarea están **Aceptadas y
Vigentes** desde su aprobación.)* **No se afirma que MinIO ni
Portainer hayan quedado libres de vulnerabilidades**; se afirma únicamente que no
hay hallazgos accionables nuevos fuera del baseline declarado.

*Consecuencia registrada:* el `FROM` de la imagen backend conserva tag y digest,
pero la capa de APT aplica las correcciones publicadas en el momento del build,
de modo que su sistema de archivos final deja de estar determinado únicamente
por ese digest. Queda aceptado para esa imagen local/CI —cuyo destino productivo
es un artefacto ZIP de Lambda— y **no se generaliza al resto de imágenes**, que
siguen fijadas por tag y digest sin capa de actualización. Completar STAGE-06 no cierra las verificaciones
futuras del NFR en ETAPAS 07 y 12; R-018-3 y R-021-1 siguen abiertos, con
100 hallazgos de MinIO y 16 de Portainer aceptados temporalmente. *(Los de MinIO
pasan a **99** con `Task/027.1`, **Aprobada** el 2026-09-20.)*

*Versiones fijadas:* las cuatro
imágenes del Compose llevan **tag y digest `sha256`**, y no hay ninguna
coincidencia de `:latest` ni `:nightly` en el árbol versionado. *Escaneo en CI:*
el workflow `CI Infra` construye las dos imágenes que el proyecto arma sobre sus
bases fijadas, escanea las cuatro con **Trivy 0.74.0** —versión y SHA256
verificados—, publica el **inventario completo sin filtrar** y aplica un gate
*fail-closed*.

La política **separa dos clases y no oculta hallazgos**: las imágenes
construidas por el proyecto mantienen **tolerancia cero** y su baseline está
**vacío**; las de terceros fijadas por digest se comparan por **identidad
exacta** contra
[`security/vulnerability-baseline.json`](../../security/vulnerability-baseline.json),
que enumera el residual aceptado. La CI falla ante un hallazgo accionable nuevo,
un nombre/digest distinto del revisado o cualquier diferencia en
`VulnerabilityID`, paquete, `Severity`, `InstalledVersion` o `FixedVersion`
de un hallazgo accionable. Una identidad aprobada que desaparece genera
un aviso `baseline_stale`; una identidad distinta no queda aceptada. **No se emplea** `.trivyignore`, umbral
por cantidad, `|| true`, `continue-on-error` ni exclusión de ninguna imagen.

**Esto no significa «sin vulnerabilidades».** MinIO y Portainer conservan
residual real y aceptado de forma explícita, con propietarios **R-018-3** y
**R-021-1**. *Observado el 2026-09-11 UTC:* la ejecución **34604423915**, por
`push`, terminó en **`success`** en **51 s**, con **116** hallazgos accionables
comparados según la regla heredada. Ese run **no acredita** la corrección
del comparador; la evidencia conforme es el nuevo run citado arriba. Las
tres reclasificaciones CRITICAL→HIGH de CVE-2026-56854 se aceptaron después
de revisión humana explícita, cambiando solo esas tres severidades. El residual
permanece aceptado temporalmente; cualquier nueva identidad requiere revisión.

---

## 2. Rendimiento

| # | Requisito | Se verifica en |
| --- | --- | --- |
| P-01 | **Carga inicial razonable** en las páginas públicas, medida en una conexión típica. | `Task/016` |
| P-02 | **Paginación obligatoria**: ningún endpoint devuelve colecciones sin acotar. | `Task/009` |
| P-03 | **Lazy loading de imágenes** fuera del área visible inicial. | `Task/016` |
| P-04 | **Imágenes optimizadas**: formatos y dimensiones adecuados; miniaturas para listados. | `Task/010`, `Task/016` — la miniatura se **expone** en el contrato público desde `Task/016` |
| P-05 | **Sin descargar contenido administrativo en páginas públicas**: el código del panel se carga solo en el panel. | `Task/015`, `Task/016` |
| P-06 | **Backend stateless**: sin estado en memoria entre peticiones. | `Task/005`, `Task/023` |
| P-07 | **Compatible con cold starts de Lambda**: artefacto ligero y arranque acotado. | `Task/024`, `Task/032` |
| P-08 | **Consultas acotadas**: los listados usan índices y evitan consultas N+1. | `Task/008`, `Task/009` |

### Umbrales numéricos — fijados en `Task/016`

> **Vigentes** desde el 2026-09-06, al aprobarse `Task/016-SEO-Accesibilidad-y-Rendimiento`.

Cada umbral se ancla a un *baseline* **medido**, no elegido. Los de **peso** se expresan
sobre el *gzip* del informe de `vite build`, que es independiente del entorno; los de
**tiempo**, sobre un laboratorio declarado: Chrome *headless* por CDP, red emulada
**10 Mbps / 40 ms RTT**, CPU **4×**, caché deshabilitada.

| # | Métrica | Umbral | Baseline medido | Qué lo haría fallar |
| --- | --- | ---: | ---: | --- |
| U-1 | JS del grafo inicial público, *gzip* | **≤ 120 kB** | 100,33 kB | Que el panel o el Markdown entren en el grafo inicial |
| U-2 | CSS del grafo inicial público, *gzip* | **≤ 6 kB** | 3,15 kB | Un CSS de página sin `import` diferido |
| U-3 | *Chunk* Markdown, *gzip* | **≤ 45 kB y fuera del grafo inicial** | 37,11 kB | Importar el render de Markdown de forma estática |
| U-4 | *Chunk* administrativo, *gzip* | **≤ 15 kB y fuera del grafo inicial** | 11,25 kB | Un `import` estático del panel (**P-05**) |
| U-5 | Recursos del grafo inicial | **≤ 12** | 4–8 | Añadir peticiones en serie |
| U-6 | LCP, laboratorio | **≤ 2000 ms** | 820–980 ms | Una portada grande sin dimensiones |
| U-7 | CLS, laboratorio | **≤ 0,10** | 0,0000–0,0359 | Imágenes sin `width`/`height` |
| U-8 | Imágenes fuera del *viewport* con `loading="lazy"` | **100 %** | 100 % | Un `<img>` que no pase por el componente de medios |
| U-9 | Imágenes con `width` y `height` | **100 %** de las que el DTO los trae | 100 % | Renderizar sin dimensiones |

**Dos métricas deliberadamente sin umbral:**

- **INP** es una métrica **de campo**. No se afirma desde laboratorio, y el MVP no tiene
  tráfico real que medir.
- **TBT** sería un *proxy* de laboratorio legítimo, pero **no se ha medido**. Fijar un
  número sin *baseline* es exactamente lo que estos umbrales evitan: se mide primero.

> **Los umbrales de tiempo no son Core Web Vitals de campo** y no deben presentarse como
> tales. Y el servidor estático local **no comprime**, así que los bytes transferidos en
> local no representan producción: por eso los umbrales de peso van sobre el *gzip* del
> *build*.

---

## 3. Accesibilidad

Objetivo de referencia: **WCAG 2.1 nivel AA**.

| # | Requisito | Se verifica en |
| --- | --- | --- |
| A-01 | **Navegación con teclado** completa en sitio público y panel. | `Task/013`–`Task/016` |
| A-02 | **HTML semántico**: encabezados jerárquicos, listas, `nav`, `main`, `article`. | `Task/014` |
| A-03 | **Labels en formularios**, asociadas correctamente a sus campos. | `Task/015` |
| A-04 | **Texto alternativo** en imágenes; `alt_text` es parte de `MediaAsset`. | `Task/010`, `Task/014` |
| A-05 | **Contraste adecuado** entre texto y fondo. | `Task/013` |
| A-06 | **Estados de foco visibles**, nunca suprimidos sin reemplazo. | `Task/013` |
| A-07 | **Sin dependencia exclusiva del color** para transmitir información. | `Task/013` |
| A-08 | **Errores de formulario anunciados** de forma accesible. | `Task/015` |

---

## 4. SEO

| # | Requisito | Se verifica en |
| --- | --- | --- |
| E-01 | **Slugs legibles** y estables en todo el contenido público. | `Task/008`, `Task/014` |
| E-02 | **`title` y `description`** propios por página. | `Task/016` |
| E-03 | **Open Graph** para compartir en redes. | `Task/016` — **NO cerrado**: por URL exige que el *crawler* ejecute JavaScript, y los de redes sociales no lo hacen. Ver **D-21** / [ADR-009](../adr/ADR-009-rendering-strategy-for-crawlers.md) |
| E-04 | **Canonical URL** en cada página pública. | `Task/016` |
| E-05 | **Sitemap** generado a partir del contenido publicado. | `Task/016` |
| E-06 | **`robots.txt`** coherente: el panel administrativo no se indexa. | `Task/016` (`robots.txt` y `meta noindex`) + `Task/018`, que añade **`X-Robots-Tag: noindex, nofollow`** en `/admin` y `/admin/*`. Con eso la garantía **ya no depende de JavaScript**: la cabecera viaja en la respuesta del servidor. Comprobado por HTTP real, incluido el control negativo `/administer`, que **no** debe recibirla. Verificado el 2026-09-07; **vigente** desde la aprobación de `Task/018` el 2026-09-08 |
| E-07 | **Datos estructurados** cuando corresponda (artículo, review de libro, persona). | `Task/016` |
| E-08 | El contenido no publicado **nunca** aparece en sitemap ni es indexable. | `Task/016` |

---

## 5. Observabilidad

| # | Requisito | Se verifica en |
| --- | --- | --- |
| O-01 | **Logs en JSON**, estructurados y parseables. | `Task/017` |
| O-02 | **Correlation ID** en cada petición, propagado a todos sus logs y a la respuesta. | `Task/017` |
| O-03 | **Healthcheck** (`/health`) que refleja la vivacidad del proceso. | `Task/005`, `Task/017` |
| O-04 | **Readiness** (`/ready`) que comprueba base de datos y almacenamiento. | `Task/017` |
| O-05 | **Auditoría administrativa** de toda acción que modifica datos. | `Task/011`, `Task/012` |
| O-06 | **CloudWatch mínimo con retención limitada y explícita** en producción, para contener el costo. Nunca retención infinita. | `Task/031`, `Task/041` |
| O-07 | **Logs locales visibles mediante Docker y Portainer**. | `Task/003`, `Task/017` |
| O-08 | Los logs **no contienen** contraseñas, tokens, secretos ni datos personales innecesarios. | `Task/017`, `Task/018` |
| O-09 | **La telemetría enviada fuera del proyecto** —logs, métricas y trazas hacia un destino de terceros— **no contiene secretos ni datos personales innecesarios**. Enviar a un tercero es **exportar**: qué se recolecta es parte del diseño, no configuración. *(Desde `Task/028.2`: sin agente de host, lo exportado sale por **D-20**.)* | `Task/029`, `Task/018`, `Task/040` · *desde `Task/028.2`: `Task/031` en lugar de `Task/029`* |
| O-10 | **La observabilidad del VPS de producción sale del host.** Un plano de observabilidad alojado en la máquina que vigila cae con ella; el *baseline* —uptime, CPU, RAM, disco, PostgreSQL, PgBouncer, fallo de backup y caducidad del certificado— se envía a un destino externo. *(Desde `Task/028.2`: sin VPS, el requisito de fondo se mantiene —la observabilidad de la capa de datos **no depende de la propia base de datos**—; se cumple con las métricas nativas y eventos de RDS en CloudWatch y Grafana vía **D-20**, sin agente de host.)* | `Task/029`, `Task/040` · *desde `Task/028.2`: `Task/031`–`Task/033`, `Task/040`* |

### 5.1 Estado tras `Task/017` — **plano local**

`Task/017` implementa la observabilidad **del entorno local**. Lo que sigue clasifica lo
verificado y, con el mismo cuidado, lo que **no** queda cubierto. El alcance es local en
sentido estricto: **nada de esto afirma nada sobre la observabilidad en la nube.**

| # | Estado tras `Task/017` | Qué lo demuestra |
| --- | --- | --- |
| **O-01** | **Cubierto en local.** Logs en JSON por `stdout`, una línea por evento, con `timestamp`, `level`, `logger`, `module`, `line` y `context`. El formato `text` sigue disponible para desarrollo, y también redacta y también lleva el correlation ID | Suite de logging y lectura del contenedor real |
| **O-02** | **Cubierto en local.** `X-Request-ID` en petición y respuesta (api-contracts §9.1–§9.3), presente en **todas** las líneas de log de la petición, en `error.request_id` y en `audit_events.request_id` | Correlación extremo a extremo verificada contra el stack real |
| **O-03** | **Verificado.** `/health` responde a la vivacidad del proceso **sin** consultar dependencias. `Task/017` no lo reimplementa: lo verifica y corrige su justificación escrita | Suite de `/health` y `HEALTHCHECK` del contenedor |
| **O-04** | **Cubierto en local.** `GET /ready` comprueba PostgreSQL (`SELECT 1`) y almacenamiento (`ListObjectsV2` acotado) con **presupuesto total** por debajo del `timeout` de su consumidor, y responde `503` sin nombrar el componente | Cinco escenarios de almacenamiento y de dependencias, medidos |
| **O-05** | **Participación, no cierre.** El requisito lo cumplen `Task/011` y `Task/012`; `Task/017` aporta que el evento de auditoría lleve el **mismo** `request_id` que la respuesta y que los logs | Cadena `respuesta → log → AuditEvent` verificada |
| **O-07** | **Cubierto en local.** Los logs del backend son legibles por `docker logs` / `docker compose logs` y por la interfaz de Portainer, que lee ese mismo flujo | Ver el reporte de la tarea |
| **O-08** | **Cubierto en local.** Redacción automática e idempotente de credenciales, cookies, cabeceras de autorización, DSN y datos personales innecesarios, aplicada al mensaje, al contexto y a la **cadena de excepciones**. Cierra el plano local de **R-36** | Pruebas de señuelo: un valor sensible sembrado no aparece en la salida |

**Lo que `Task/017` NO cubre, y no debe interpretarse que cubra:**

| # | Por qué queda fuera | Propietario |
| --- | --- | --- |
| **O-06** | CloudWatch y su retención son de producción. `Task/017` no crea ningún recurso cloud | `Task/031`, `Task/041` |
| **O-08** *(endurecimiento)* | La redacción local existe y está probada; **ampliar la política** —más patrones, cabeceras y superficies— sigue siendo endurecimiento de seguridad | `Task/018` |
| **O-09** | **Exportar** telemetría a un tercero es un problema distinto del de redactar el log propio. Que el log local no filtre **no** demuestra que lo enviado fuera tampoco lo haga | `Task/029`, `Task/018`, `Task/040` · *desde `Task/028.2`: `Task/031`* |
| **O-10** | Observabilidad del VPS, que aún no existe | `Task/029`, `Task/040` · *desde `Task/028.2`: RDS en `Task/031`–`Task/033`, `Task/040`* |

> **Estado:** **Vigente** desde el 2026-09-06, con la aprobación de `Task/017`.

---

## 6. Portabilidad

| # | Requisito | Se verifica en |
| --- | --- | --- |
| T-01 | **Configuración mediante variables de entorno**, validada al arrancar. | `Task/005`, `Task/006` |
| T-02 | **PostgreSQL estándar**: sin extensiones ni funciones propietarias que aten a un proveedor. | `Task/008`, `Task/029` |
| T-03 | **Interfaz `ObjectStorage`**: el dominio no conoce MinIO ni S3. | `Task/010` |
| T-04 | **Backend independiente de Lambda**: el adaptador es una capa fina y removible. | `Task/023` |
| T-05 | **Frontend independiente de Cloudflare Pages**: build estático estándar. | `Task/006`, `Task/034` |
| T-06 | **Infraestructura cloud mediante Terraform**, reproducible y destruible. | `Task/025`, `Task/039` |
| T-07 | El entorno local **se reconstruye desde cero** siguiendo un runbook escrito. | `Task/004`, `Task/022` — **Satisfecho y Vigente** desde el 2026-09-12 (ver §6.1) |

### 6.1 Estado de T-07 tras `Task/022`

> **Satisfecho y Vigente** desde el **2026-09-12**, con la aprobación de `Task/022`
> (`approved: Task/022-Validacion-Local-Production-Like`). La reconstrucción y la
> recuperación se ejecutaron de verdad, no se dieron por supuestas.

Lo que hace verificable este requisito es la palabra **«siguiendo»**: no basta con que el
entorno pueda reconstruirse, tiene que reconstruirse **con lo que el runbook dice**. La
primera ejecución literal demostró que no era así, y por eso T-07 **no podía darse por
cumplido antes**:

| Hallazgo | Qué impedía |
| --- | --- |
| **H-1** y **H-6** | El procedimiento no construía las imágenes, y confundía cuáles son de terceros |
| **H-2** | Sin el bucket de medios, la provisión de identidades terminaba en **exit 1** |
| **H-4** | `down -v` destruye la base de pruebas, y sin ella la suite **se omite entera** |
| **H-5** | La recuperación total devolvía los datos y dejaba la aplicación **sin permisos**, en silencio |
| **H-7** | La recuperación manual copiaba a `/tmp`, imposible desde el endurecimiento de `Task/018` |

Corregidos los siete, el procedimiento se ejecutó **dos veces de principio a fin**: una
reconstrucción desde cero y una recuperación total desde respaldo, esta última verificada
punto por punto —incluido que el backend arranca con el plano runtime y que `/ready`
responde—. Detalle en [TASK-022-report](../task-reports/TASK-022-report.md) §5 y §6.

**Lo que T-07 no afirma:** nada sobre la nube. La reconstrucción de un entorno local no
dice nada de AWS, y esa validación sigue siendo de la ETAPA 10.

---

## 7. Mantenibilidad

| # | Requisito | Se verifica en |
| --- | --- | --- |
| M-01 | **Lint y formato** automatizados en los tres repositorios. | `Task/019`–`Task/021` |
| M-02 | **Tipado estático** en backend (MyPy) y frontend (TypeScript estricto). | `Task/019`, `Task/020` |
| M-03 | **Pruebas** en la lógica de dominio y los endpoints críticos. | `Task/008`–`Task/012` |
| M-04 | **Migraciones reversibles**: toda migración aplica y revierte. | `Task/005`, `Task/008` |
| M-05 | **Documentación actualizada** como parte de la Definition of Done. | Todas |
| M-06 | **Sin capas ni abstracciones vacías** (ver [ADR-004](../adr/ADR-004-modular-monolith.md)). | Todas |

### 7.1 Deuda viva DT-030-URLLIB3

**Estado: abierta. Propietario: mantenimiento de dependencias del backend.** El resultado
final de Task/030 usa urllib3 **2.8.0** en ambos locks. La **`FECHA_DEL_INDICE` global
permanece congelada en `2026-09-10T00:00:00Z`**; únicamente urllib3 tiene una excepción
temporal, `FECHA_DE_URLLIB3='2026-09-16T00:00:00Z'`. El generador combina
`--exclude-newer-package "urllib3=$FECHA_DE_URLLIB3"` con `--upgrade-package urllib3`:
la primera opción admite esa versión fuera de la fecha global y la segunda evita
conservar por preferencia una versión antigua de un lock previo. El resto del índice
continúa limitado por `--exclude-newer "$FECHA_DEL_INDICE"`.

**Criterio de retiro:** en un mantenimiento autorizado de dependencias, avanzar la fecha
global lo suficiente para que incluya naturalmente urllib3 **2.8.0 o una versión superior
compatible**. Retirar entonces `FECHA_DE_URLLIB3` y las dos opciones específicas de
urllib3 de ambas invocaciones del generador. La deuda solo se cierra cuando:

1. Ambos locks resuelven urllib3 **≥ 2.8.0 compatible** usando únicamente la fecha global,
   sin excepción por paquete ni actualización forzada específica de urllib3.
2. La regeneración con los locks existentes y desde cero produce el mismo resultado;
   el gate existente de desfase de locks pasa y se revisa el diff de dependencias.
3. Los gates existentes del backend, incluidas regresión y auditoría de ambos locks,
   terminan en verde.

Mover solo la fecha o borrar solo una opción no cumple el criterio. **Task/030.2 documenta
esta deuda; no modifica el generador, las fechas ni los locks**, y no inicia Task/031.

---

## 8. Cómo se usan estos requisitos

1. Toda tarea consulta los requisitos que le aplican antes de declararse lista.
2. `DEFINITION_OF_DONE.md` incorpora los que son verificables por tipo de tarea.
3. `Task/016`, `Task/017` y `Task/018` los verifican de forma sistemática.
4. `Task/022` y `Task/040` los comprueban de extremo a extremo.
5. Un requisito que no pueda cumplirse se registra como **deuda técnica explícita**, con
   su justificación — nunca se ignora en silencio.

## Aplicación a RDS — Task/028.2

Los requisitos existentes de seguridad, disponibilidad, rendimiento y recuperación
siguen vigentes; cambian sus controles de infraestructura bajo ADR-010, Aceptada.
TLS/SG/KMS/SQL mínimo se prueban en Task/031/032/040; conexiones/cold start/carga
en 032/040. D-10 fija RPO/RTO/retención en 029, restore sintético/PITR en 031 y
restore reciente con esquema de app en 040. D-13 conserva límites sobre costo bruto;
créditos, vencimiento y continuidad se evalúan en 029/041. No se declara cumplido
ningún requisito AWS por la evidencia local ni por este mantenimiento documental.
