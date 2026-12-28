# TASK-033 — Reporte de API Gateway, fases 1 y 2

**2026-12-28 (America/Guatemala). Task033 sigue En progreso.** El diseño está aprobado y la
implementación offline, terminada. **Nada se ha desplegado:** no hubo plan ni apply contra AWS y la
Lambda publicada no ha cambiado. La fase 3 sigue bloqueada por las
[condiciones del runbook](../runbooks/task033-api-gateway.md#1-condiciones-de-entrada).

[Ficha](../tasks/TASK-033-deploy-api-gateway.md) ·
[Diseño y decisiones](../architecture/task033-api-gateway-design.md) ·
[Runbook](../runbooks/task033-api-gateway.md)

## 1. Qué cambió

| Repositorio | Cambio |
| --- | --- |
| infra | El módulo `api_http` crea las cuatro rutas, los límites, el registro de acceso y las dos alarmas |
| infra | El laboratorio comprueba qué rutas llegan al backend y ensaya el cierre y la reapertura |
| infra | El gate tiene dos fases nuevas: `actualizacion-lambda` y `api` |
| infra | Runbook de despliegue, validación y reversión |
| backend | Imágenes de 4 MiB como máximo. Pruebas de R-46 y del login codificado |
| frontend | El panel avisa antes de enviar una imagen mayor de 4 MiB y explica qué hacer |

El backend no cambió para resolver R-46: ya se comportaba bien con 0 saltos. Lo nuevo es que ahora
hay pruebas que lo fijan.

## 2. Evidencia test-first

Las pruebas se escribieron antes que la implementación, se ejecutaron y fallaron por la razón
esperada. Hay dos excepciones, explicadas debajo de la tabla.

| Pieza | Fallo inicial (RED) | Después (GREEN) | ¿Detecta un defecto? |
| --- | --- | --- | --- |
| Módulo y root de la API | Faltan las rutas, los límites y sus variables | 19 pruebas de Terraform | 9 de 9 defectos introducidos |
| Laboratorio | 32 fallos: no existen las comprobaciones de rutas, cierre y restos | 380 pruebas en Windows y 382 en Linux | — |
| Gate | 38 fallos: `--fase` no admite las fases nuevas y las huellas no incluyen la API | 68 pruebas: 52 nuevas y las 16 anteriores, sin cambios | 105 de 105 condiciones |
| Backend, 4 MiB | 2 fallos: el límite era de 5 MiB y el evento no cabía en Lambda | 2044 pruebas en la suite completa. Se omiten 2, que no funcionan en Windows | 8 de 8 defectos introducidos |
| Frontend, 4 MiB | 4 fallos: el aviso decía 5 MiB y la imagen se enviaba | 709 pruebas en la suite completa | — |

«¿Detecta un defecto?» significa que se estropeó el código a propósito, en una copia, y se comprobó
que alguna prueba fallaba.

- **Excepción 1, gate.** Las ocho pruebas de los requisitos comunes y del expediente se escribieron
  antes. Las 44 que recorren las desviaciones de cada fase se escribieron después, sobre planes
  reales de Terraform. Su eficacia se demostró anulando cada condición por separado: en la primera
  pasada, 15 no las vigilaba ninguna prueba. Se ampliaron y se repitió hasta detectar las 105.
- **Excepción 2, R-46 y login codificado.** Pasaron desde el principio, porque el comportamiento ya
  era correcto. Su valor se demostró introduciendo defectos.

La fase nueva reutiliza las comprobaciones de `scripts/lambda_gate/plan.py`, que se separaron en
dos funciones. Con 5778 entradas alteradas, la versión nueva y la de `main` admiten y bloquean
exactamente lo mismo.

## 3. El gate bloquea

Ejecutado como lo hará el runbook: en Linux, sin red y con el código en solo lectura.

| Entrada | Fase `actualizacion-lambda` | Fase `api` |
| --- | --- | --- |
| Informes reales del 2026-12-27 | Bloquea | Bloquea |
| Solo el hallazgo de Pillow | Bloquea | Bloquea |
| Solo los de Terraform | Bloquea | Bloquea |
| Solo los del provider | Bloquea | Bloquea |
| Informes de diciembre sin hallazgos, con la base vencida | Bloquea | Bloquea |
| Informes **simulados** sin hallazgos y plan real | Admite | Admite |

Los hallazgos de Pillow, Terraform y el provider son justo los que S-09 acepta para CI. El gate no
lee esas aceptaciones. Los informes simulados solo sirven para comprobar que las fases no bloquean
siempre.

Con informes simulados, la fase `api` también bloquea si la Lambda aún no ejecuta el ZIP aprobado,
si el state de la API no está vacío, si el plan es el de otro root, si el expediente es de otra
fase o si el plan cambió después de revisarlo.

## 4. Ensayo del runbook

Los 20 bloques PowerShell del [runbook](../runbooks/task033-api-gateway.md) se extrajeron del documento
y se ejecutaron en orden contra Floci, con una cuenta ficticia (`111122223333`) y nombres propios.
Terminaron bien. El resultado de cada sección está en el
[runbook §10](../runbooks/task033-api-gateway.md#10-qué-se-ha-probado-y-dónde).

- La Lambda se actualizó en el sitio: 0 altas, 1 cambio, 0 bajas.
- La API se creó con 11 altas y se retiró con 11 bajas, sin tocar la Lambda.
- Cerrada, la API devuelve `true` al leer su estado y 404 al visitante. Reabierta, `false` y 200.
- El state quedó en S3 con lock nativo, y el gate de Linux leyó un plan hecho en Windows.

Los informes de vulnerabilidades del ensayo eran simulados, porque con los reales el gate bloquea.

## 5. Floci

**Ciclo completo desde cero, con la versión final de la rama: terminó con código 0 y sin
interrupciones.** Se usaron Floci 2.3.0, una cuenta ficticia (`000000000000`) y el ZIP que Task032
desplegó en producción (`9236ed80…`).

| Comprobación | Resultado |
| --- | --- |
| Creación | 8 recursos de medios, 43 de datos, 8 de aplicación y 11 de la API. Ninguno está en dos states |
| Lambda sola, antes de crear la API | `/health` 200 |
| Rutas publicadas | Llegan al backend: `/health` 200, `/api/v1/admin/auth/me` 401 y login 422. `/sitemap.xml` da 500 porque no hay base de datos |
| Rutas cerradas | `/`, `/ready`, `/docs`, `/openapi.json` y `POST /health` reciben 404 del gateway |
| Segundo plan de la API | Sin cambios, salvo `ip_address_type`, que Floci no devuelve |
| Cierre y reapertura | Cerrada, 404. Reabierta, `/health` 200 |
| Drift provocado | Detectado y corregido |
| Primera retirada, reconstrucción y segunda retirada | 70 recursos retirados y ausencia comprobada en 15 categorías. Reconstrucción con `/health` 200 y segunda retirada completa |

Aparte, en otra sesión:

- **Actualizar la Lambda con la API ya creada.** Se pasó del ZIP `5cda3c91…` al `9236ed80…` y
  `/health` siguió en 200.
- **Retirada con `destruir`,** el comando de los runbooks. Falló, se corrigió y terminó con los
  cuatro roots vacíos (§8).

## 6. Lo que solo se podrá comprobar en AWS

| Comprobación | Por qué no sirve Floci |
| --- | --- |
| Los límites de peticiones devuelven 429 | Los guarda y no los aplica |
| El registro de acceso contiene solo los campos aprobados | No lo genera |
| Las alarmas cambian de estado | No las evalúa |
| El permiso limita la llamada a esta API y a su stage | No comprueba permisos al invocar |
| El permiso IAM mínimo para cerrar la API es suficiente y no excesivo | No evalúa IAM |
| La dirección del visitante llega a D-09 | Siempre presenta `127.0.0.1` |
| HTTPS, versión de TLS y latencias | Sirve HTTP local |
| Código que da la API cerrada | En Floci es 404. AWS no lo documenta |
| Costo real | No factura |

Los motivos salen del código fuente de Floci 2.3.0, revisado al preparar el
[diseño](../architecture/task033-api-gateway-design.md#14-qué-puede-demostrar-el-laboratorio).

Con la base de producción aún sin tablas, el login, el perfil y el sitemap responderán 500 hasta
Task036. La prueba de R-46 en AWS también espera a esas tablas.

## 7. Pasos de CI reproducidos en local

| Repositorio | Paso | Resultado |
| --- | --- | --- |
| infra | Contratos del gate | 68 pruebas correctas |
| infra | Siete roots de Terraform: formato, init con el lock en solo lectura, validación y pruebas | 117 pruebas correctas. Los locks no cambian |
| infra | Pruebas de OIDC, state, datos, laboratorio y seguridad | 63, 12, 726, 382 y 144 correctas. Se omite una de OIDC, propia de Windows |
| infra | Versiones fijadas, Compose, sintaxis de PowerShell y Python, y ausencia de scripts de shell | Correcto |
| infra | Secretos en todo el historial | Ninguno |
| infra | Escaneos de Trivy y gate S-09 | Correcto. 49 hallazgos ya aceptados y ninguno nuevo |
| backend | Formato, lint, tipos y locks al día | Correcto |
| backend | Migraciones y suite completa | 13 y 2044 pruebas correctas |
| backend | Auditoría de dependencias y de la imagen | Solo el hallazgo de Pillow, ya aceptado |
| backend | Artefacto de Lambda: dos construcciones, verificación, ejecución aislada y controles | Correcto. Dos ZIP idénticos, `b3f16353…` |
| frontend | Instalación, formato, lint, tipos, compilación y pruebas, con Node 22.23.2 | Correcto. 709 pruebas |
| frontend | `npm audit` | **Falla** por avisos que también afectan a `main` (§8) |

Las pruebas de infra se ejecutaron en Linux y sin red, sobre un clon limpio de la rama. Los escaneos
usaron la base de Trivy publicada ese mismo día. Las imágenes de PostgreSQL, MinIO y Traefik no se
reconstruyeron: la rama no cambia sus recetas y se escanearon las ya aprobadas.

El ZIP de la rama solo difiere del desplegado en los cuatro archivos de `app/` que cambian. Los commits
nuevos de backend y frontend tampoco contienen secretos.

## 8. Problemas encontrados

- **El CI del frontend falla en `npm audit`, y no por esta rama.** Se ejecutó por última vez, con
  éxito, el 2026-09-09. Desde entonces se han publicado 45 avisos sobre 21 paquetes que ya estaban en `main`
  (2 críticos, 6 altos y 13 moderados).
  - Al sitio solo llega `react-router` 8.3.0, con 6 avisos. Cinco afectan al modo con servidor o a
    `redirect()`, que el proyecto no usa. El sexto solo puede ralentizar el navegador de quien abre una
    dirección manipulada. El sitio todavía no está publicado.
  - Los demás son herramientas de desarrollo, incluidos los dos críticos. El de Vite exige abrir su
    servidor a la red, y el proyecto no lo hace. El de `cross-spawn`, que llega con ESLint, exige que un
    atacante controle los argumentos de un comando en Windows.
  - **No se han aceptado ni corregido:** corresponde a un mantenimiento aparte. En una copia, actualizar
    seis dependencias directas y ejecutar `npm audit fix` deja la auditoría en 0 y pasan las 709 pruebas.
    Quedan cinco avisos de estilo que corregir en tres archivos.
- **El laboratorio no podía completar un ciclo desde Task032.** Esa tarea no volvió a ejecutarlo después
  de crear el endpoint privado de SSM, y su grupo de seguridad faltaba en dos listas. `destruir` lo
  tomaba por un residuo y se detenía con la base de datos en pie. `ciclo` rechazaba la diferencia que
  Floci muestra en ese grupo. Se corrigieron las dos sin relajar la comprobación. Una prueba las
  contrasta con Terraform, para que un grupo nuevo no se olvide.
- **El ciclo falló dos veces en la primera llamada a la Lambda.** La función respondió 200, pero en 45,9
  y 47,5 s, y el laboratorio esperaba 45. Floci copia el código la primera vez y en este equipo tarda
  31 s. La espera es ahora de 120 s, la misma que ya usaba la llamada por HTTP. No cambia lo que se
  comprueba ni el límite de 30 s de la Lambda.
- **El gate rechazaba un plan correcto.** `-var` guarda el tiempo de espera de la Lambda como texto y
  el gate exige un número. El runbook entrega ahora esos valores en un archivo JSON. El gate no cambió.
- **Floci abre un contenedor por cada petición simultánea.** Una ráfaga de 20 dejó el equipo casi sin
  memoria. El ensayo usa como máximo dos a la vez, así que las ráfagas del runbook §6 no están
  probadas completas.
- **El equipo, de 8 GB, se reinició por un error de Windows** el 2026-12-27, con Floci y las pruebas
  del backend en marcha a la vez. No está demostrado que la carga lo causara. Desde entonces los
  trabajos pesados se ejecutaron de uno en uno y se repitió lo que quedó a medias.

## 9. Límites respetados

- La fase 2 se hizo sin push, pull request ni merge, solo con commits locales.
- Sin plan, apply ni llamadas a la cuenta de AWS. Los planes se hicieron contra Floci, con una
  cuenta ficticia y con el tráfico hacia fuera cortado.
- S-09, sus aceptaciones, Pillow y las exigencias anteriores del gate no cambian.
- `.env` no se leyó ni se modificó.
- Los contenedores, volúmenes y redes del usuario se conservan. Los contenedores se reiniciaron una
  vez, con el equipo (§8).
