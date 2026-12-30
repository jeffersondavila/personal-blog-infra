# TASK-033 — Reporte de API Gateway

**2026-12-29 (America/Guatemala). Task033 está Aprobada** ([§15](#15-aprobación-de-task033)). La Lambda quedó
actualizada y la API, creada y validada en AWS. **La API está cerrada** ([§14](#14-despliegue-y-validación-en-aws)). Están
cumplidos 12 de los 13 criterios; el 13, el costo real, queda en seguimiento y no bloquea la aprobación
([§10.2](#102-criterios-de-aceptación)). Se desplegó con 13 hallazgos conocidos y sin corregir, que el
usuario aceptó con vencimiento ([§13](#13-deuda-de-seguridad-aceptada)).

[Ficha](../tasks/TASK-033-deploy-api-gateway.md) ·
[Diseño y decisiones](../architecture/task033-api-gateway-design.md) ·
[Runbook](../runbooks/task033-api-gateway.md)

## 1. Qué cambió

| Repositorio | Cambio |
| --- | --- |
| infra | El módulo `api_http` crea las cuatro rutas, los límites, el registro de acceso y las dos alarmas |
| infra | El laboratorio comprueba qué rutas llegan al backend y ensaya el cierre y la reapertura |
| infra | El gate tiene dos fases nuevas: `actualizacion-lambda` y `api`. En ellas admite 13 hallazgos conocidos y ninguno más ([§12](#12-decisiones-del-2026-12-29-y-excepción-del-gate)) |
| infra | Un comando de solo lectura compara con AWS el contrato en el que confía el gate |
| infra | Runbook de despliegue, validación y reversión |
| infra | Procedimiento para adoptar las versiones corregidas que exige el gate, y un comando local que avisa cuando salen |
| AWS | La Lambda ejecuta el ZIP nuevo y existe la API `blog-prod-api`, cerrada ([§14](#14-despliegue-y-validación-en-aws)) |
| infra | [WORKFLOW §3.1](../project-management/WORKFLOW.md#31-limpieza-de-temporales): cada tarea limpia sus temporales al cerrarse |
| backend | Imágenes de 4 MiB como máximo. Pruebas de R-46 y del login codificado |
| frontend | El panel avisa antes de enviar una imagen mayor de 4 MiB y explica qué hacer |

El backend no cambió para resolver R-46: ya se comportaba bien con 0 saltos. Lo nuevo es que ahora
hay pruebas que lo fijan.

## 2. Evidencia test-first

Las pruebas se escribieron antes que la implementación, se ejecutaron y fallaron por la razón
esperada. Hay tres excepciones, explicadas debajo de la tabla.

| Pieza | Fallo inicial (RED) | Después (GREEN) | ¿Detecta un defecto? |
| --- | --- | --- | --- |
| Módulo y root de la API | Faltan las rutas, los límites y sus variables | 20 pruebas de Terraform | 10 de 10 defectos introducidos |
| Laboratorio | 32 fallos: no existen las comprobaciones de rutas, cierre y restos | 381 pruebas en Windows y 383 en Linux | — |
| Gate | 38 fallos: `--fase` no admite las fases nuevas y las huellas no incluyen la API | 89 pruebas: 73 nuevas y las 16 anteriores, sin cambios | 105 de 105 condiciones, y 49 de 49 de la excepción |
| Backend, 4 MiB | 2 fallos: el límite era de 5 MiB y el evento no cabía en Lambda | 2044 pruebas en la suite completa. Se omiten 2, que no funcionan en Windows | 8 de 8 defectos introducidos |
| Frontend, 4 MiB | 4 fallos: el aviso decía 5 MiB y la imagen se enviaba | 716 pruebas en la suite completa | — |

«¿Detecta un defecto?» significa que se estropeó el código a propósito, en una copia, y se comprobó
que alguna prueba fallaba.

- **Excepción 1, gate.** Las ocho pruebas de los requisitos comunes y del expediente se escribieron
  antes. Las 44 que recorren las desviaciones de cada fase se escribieron después, sobre planes
  reales de Terraform. Su eficacia se demostró anulando cada condición por separado: en la primera
  pasada, 15 no las vigilaba ninguna prueba. Se ampliaron y se repitió hasta detectar las 105. Las 16
  de la excepción se escribieron antes que ella ([§12.1](#121-qué-admite-la-excepción)).
- **Excepción 2, R-46 y login codificado.** Pasaron desde el principio, porque el comportamiento ya
  era correcto. Su valor se demostró introduciendo defectos.
- **Excepción 3, revisión final.** Las dos pruebas de Terraform y del laboratorio añadidas en
  [§10](#10-revisión-final) también vigilan algo que ya era correcto, y fallan con el defecto
  introducido. Los dos comandos nuevos se escribieron a la vez que sus pruebas. Las 20 del de versiones
  detectan los 24 defectos introducidos, y las 5 del que compara el contrato, los 18.

La fase nueva reutiliza las comprobaciones de `scripts/lambda_gate/plan.py`, que se separaron en
dos funciones. Con 5778 entradas alteradas, la versión nueva y la de `main` admiten y bloquean
exactamente lo mismo.

## 3. El gate bloquea

Resultados del 2026-12-28, **antes de la excepción**. Desde el 2026-12-29, los 13 hallazgos conocidos
pasan en estas dos fases y todo lo demás sigue bloqueando ([§12.1](#121-qué-admite-la-excepción)). Se
ejecutó como lo hará el runbook: en Linux, sin red y con el código en solo lectura.

| Entrada | Fase `actualizacion-lambda` | Fase `api` |
| --- | --- | --- |
| Informes reales del 2026-12-27 | Bloquea | Bloquea |
| Solo el hallazgo de Pillow | Bloquea | Bloquea |
| Solo los de Terraform | Bloquea | Bloquea |
| Solo los del provider | Bloquea | Bloquea |
| Informes de diciembre sin hallazgos, con la base vencida | Bloquea | Bloquea |
| Informes **simulados** sin hallazgos y plan real | Admite | Admite |

Los hallazgos de Pillow, Terraform y el provider son justo los que S-09 acepta para CI. Ese día el gate
no leía esas aceptaciones. Los informes simulados solo sirven para comprobar que las fases no bloquean
siempre.

Con informes simulados, la fase `api` también bloquea si la Lambda aún no ejecuta el ZIP aprobado,
si el state de la API no está vacío, si el plan es el de otro root, si el expediente es de otra
fase o si el plan cambió después de revisarlo.

## 4. Ensayo del runbook

Los 28 bloques PowerShell del [runbook](../runbooks/task033-api-gateway.md) se extrajeron del documento
y se ejecutaron. El ensayo del 2026-12-28 usó informes simulados, porque con los reales el gate
bloqueaba. **El del 2026-12-29 usó los informes reales y la excepción**, y llegó hasta el final:

- 25 bloques se ejecutaron en orden contra Floci, en una sola consola, con una cuenta ficticia
  (`111122223333`) y nombres propios. Los otros tres, aparte: los dos que generan las evidencias, de
  verdad y sin AWS, y el del costo, con respuestas simuladas.
- El ZIP se construyó dos veces con el mismo resultado (`b3f16353…`). Los informes trajeron los 13
  hallazgos de la excepción, y el gate los imprimió y pasó antes y después de cada plan.
- La Lambda pasó del ZIP de Task032 al de esta rama: 0 altas, 1 cambio, 0 bajas.
- La API se creó con 11 altas y se retiró con 11 bajas, sin tocar la Lambda.
- Cerrada, la API devuelve `true` al leer su estado y 404 al visitante. Reabierta, `false` y 200.
- Con un byte de más en el plan, o con menos minutos de sesión de los pedidos, las dos comprobaciones
  previas al apply responden `False`.
- El state quedó en S3 con lock nativo, y el gate de Linux leyó un plan hecho en Windows.

El [runbook §10](../runbooks/task033-api-gateway.md#10-qué-se-ha-probado-y-dónde) dice cómo se probó cada
bloque.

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

## 6. Lo que solo se podía comprobar en AWS

Resultado de cada una en [§14.3](#143-la-api).

| Comprobación | Por qué no sirve Floci | ¿Comprobada? |
| --- | --- | --- |
| Los límites de peticiones devuelven 429 | Los guarda y no los aplica | Sí |
| El registro de acceso contiene solo los campos aprobados | No lo genera | Sí |
| Las alarmas cambian de estado | No las evalúa | Sí, la de 5xx |
| El permiso limita la llamada a esta API y a su stage | No comprueba permisos al invocar | Leído de AWS. No se probó con otra API |
| El permiso IAM mínimo para cerrar la API es suficiente y no excesivo | No evalúa IAM | Sí, con el simulador de IAM |
| HTTPS, versión de TLS y latencias | Sirve HTTP local | Sí |
| Código que da la API cerrada | En Floci es 404. AWS no lo documenta | Sí: 404 |
| La dirección del visitante llega a D-09 | Siempre presenta `127.0.0.1` | Pendiente de Task036: necesita sus tablas |
| Costo real | No factura | En seguimiento ([§14.5](#145-qué-queda-por-medir)) |

Los motivos salen del código fuente de Floci 2.3.0, revisado al preparar el
[diseño](../architecture/task033-api-gateway-design.md#14-qué-puede-demostrar-el-laboratorio).

## 7. Pasos de CI reproducidos en local

| Repositorio | Paso | Resultado |
| --- | --- | --- |
| infra | Contratos del gate | 89 pruebas correctas, repetidas el 2026-12-29 con la excepción |
| infra | Siete roots de Terraform: formato, init con el lock en solo lectura, validación y pruebas | 118 pruebas correctas. Los locks no cambian |
| infra | Pruebas de OIDC, state, datos, laboratorio y seguridad | 63, 12, 726, 383 y 164 correctas. Se omite una de OIDC, propia de Windows |
| infra | Versiones fijadas, Compose, sintaxis de PowerShell y Python, y ausencia de scripts de shell | Correcto |
| infra | Secretos en todo el historial | Ninguno |
| infra | Escaneos de Trivy y gate S-09 | Correcto. 49 hallazgos ya aceptados y ninguno nuevo |
| backend | Formato, lint, tipos y locks al día | Correcto |
| backend | Migraciones y suite completa | 13 y 2044 pruebas correctas |
| backend | Auditoría de dependencias y de la imagen | Solo el hallazgo de Pillow, ya aceptado |
| backend | Artefacto de Lambda: dos construcciones, verificación, ejecución aislada y controles | Correcto. Dos ZIP idénticos, `b3f16353…` |
| frontend | Instalación, formato, lint, tipos, compilación y pruebas, con Node 22.23.2 | Correcto. 716 pruebas |
| frontend | `npm audit` | Correcto. 0 avisos, tras la corrección de §8 |

Las pruebas de infra se ejecutaron en Linux y sin red, sobre un clon limpio de la rama. Los escaneos
usaron la base de Trivy publicada ese mismo día. Las imágenes de PostgreSQL, MinIO y Traefik no se
reconstruyeron: la rama no cambia sus recetas y se escanearon las ya aprobadas.

El ZIP de la rama solo difiere del desplegado en los cuatro archivos de `app/` que cambian. Los commits
nuevos de backend y frontend tampoco contienen secretos.

## 8. Problemas encontrados

- **`npm audit` fallaba en el frontend, y no por esta rama. Corregido el 2026-12-28.** Su CI se había
  ejecutado por última vez, con éxito, el 2026-09-09. Desde entonces se publicaron 45 avisos sobre 21
  paquetes que ya estaban en `main` (2 críticos, 6 altos y 13 moderados). Al sitio solo llegaba
  `react-router`; los demás eran herramientas de desarrollo.
  - Se resolvió en un mantenimiento aparte del frontend (PR #13): seis dependencias directas
    actualizadas, con sus transitivas, y cinco errores de lint corregidos. No hubo excepciones.
  - La rama de Task033 del frontend se reaplicó después sobre ese `main`, con el mismo cambio.
  - Un segundo mantenimiento (PR #14) corrigió el icono del sitio y la base de nginx de su imagen
    local. La rama lo integró con un merge normal. Su base es `b97a007`, y los pasos del frontend de
    §7 se repitieron sobre ella.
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

- La fase 2 se hizo con commits locales. Las ramas se publicaron el 2026-12-28, con autorización del
  usuario, sin pull request ni merge.
- Hasta el 2026-12-29, sin plan, apply ni llamadas a la cuenta de AWS. Los planes se hicieron contra
  Floci, con una cuenta ficticia y con el tráfico hacia fuera cortado. Ese día solo se aplicaron los dos
  planes que autorizó el usuario. CloudTrail lo confirma ([§14.1](#141-qué-se-aplicó)).
- S-09, sus aceptaciones y Pillow no cambian. Las exigencias anteriores del gate, tampoco, salvo la
  excepción que decidió el usuario (§12).
- `.env` no se leyó ni se modificó.
- Los contenedores, volúmenes y redes del usuario se conservan. Los contenedores se reiniciaron una
  vez, con el equipo (§8). El del frontend se actualizó el 2026-12-28 por orden del usuario.

## 10. Revisión final

El 2026-12-28 se revisaron otra vez los cambios de las tres ramas, con sus pruebas y documentos. Nada
contradice el diseño aprobado. El backend y el frontend no necesitaron cambios. La tabla de §10.2 es del
2026-12-29, después del despliegue.

### 10.1 Qué se corrigió

| Dónde | Defecto | Corrección |
| --- | --- | --- |
| Pruebas de la API | Ninguna fallaba si se admitía una ráfaga de 0 | Prueba `rafaga_cero` |
| Pruebas del laboratorio | Ninguna fallaba si el stage dejaba de esperar a sus rutas. AWS rechazaría el límite de una ruta que aún no existe, y Floci no lo muestra | Prueba sobre el código de Terraform |
| Runbook §3.1 | La carpeta privada elegida también la podían leer otras cuentas del equipo | Acceso solo del propietario y de `SYSTEM`, y una comprobación. Desde §11 vale para toda la carpeta `PersonalBlog` |
| Runbook §3.2 | No daba el contenido de los archivos de backend ni comprobaba que fueran los correctos | Salen de los de Task032 y se comprueban con `state list` |
| Runbook §3.3 | Nombraba las diez evidencias sin decir cómo se generan | Comandos exactos |
| Runbook §3.4 | No decía de dónde sale el contrato del gate ni cómo saber si sigue siendo cierto | Comandos para generarlo y para compararlo con AWS |
| Runbook §3.5 | El gate solo se ejecutaba después de cada plan, y el criterio 9 lo exige antes | También se ejecuta antes, sin fase, sobre las evidencias |
| Runbook §4 | Trataba las variables de la Lambda como HCL, y las de Task032 están en JSON. El plan habría fallado | Archivo `lambda.tfvars.json` |
| Runbook §4 | No decía qué hacer si falla el apply de la Lambda, que hace dos llamadas y puede quedar a medias | Pasos añadidos |
| Runbook §6 | No decía cómo leer el costo, que exige el criterio 13 | Lectura del presupuesto y de las peticiones |
| Runbook §7 y §8 | En una consola nueva faltaban la sesión y las variables. Tampoco constaba el permiso para buscar la API por su nombre | Añadidos |
| Ficha, reporte y STATUS | Base y pruebas del frontend, publicación de las ramas y decisiones abiertas desactualizadas | Actualizados |

### 10.2 Criterios de aceptación

| # | Criterio | Estado | Evidencia |
| --- | --- | --- | --- |
| 1 | El usuario aprueba el diseño antes de implementar | **Cumplido** | Aprobado el 2026-12-27 ([diseño §15](../architecture/task033-api-gateway-design.md#15-decisiones-aprobadas)) |
| 2 | El módulo crea exactamente lo aprobado y rechaza límites omitidos o iguales a 0 | **Cumplido** | 20 pruebas. Detectan 10 de 10 defectos introducidos (§2) |
| 3 | El laboratorio completa el ciclo sin restos | **Cumplido** | Ciclo desde cero con código 0 y 70 recursos retirados (§5) |
| 4 | El gate bloquea cada desviación y los hallazgos que no estén en la excepción, aunque S-09 los acepte | **Cumplido** | 89 pruebas. Detectan 105 de 105 condiciones anuladas y 49 de 49 defectos en la excepción (§2, §12.1) |
| 5 | El runbook cubre despliegue, validación y reversión con comandos exactos | **Cumplido** | Sus 28 bloques se ejecutaron sin AWS (§4) y 26, también en AWS ([runbook §10](../runbooks/task033-api-gateway.md#10-qué-se-ha-probado-y-dónde)) |
| 6 | La matriz de paridad separa lo ensayado en Floci de lo que solo demuestra AWS | **Cumplido** | [Paridad §7](../architecture/aws-local-parity.md#72-evidencia-de-task033--frontera-de-la-api) |
| 7 | Un login codificado sigue sujeto a D-09 | **Cumplido** | `test_acceso_detras_de_api_gateway.py`, en el backend |
| 8 | Se admiten 4 MiB exactos y un byte más se rechaza con un mensaje claro | **Cumplido** | `test_api_admin_medios.py` en el backend y `formularios.test.tsx` en el panel. En AWS, 4 MiB exactos llegan al backend (§14.3) |
| 9 | El gate termina con cero hallazgos fuera de la excepción aprobada antes de cada plan | **Cumplido** | Pasó antes y después de los dos planes, con los 13 hallazgos de la excepción y ninguno más (§14.1) |
| 10 | `/health` responde por HTTPS y las rutas cerradas no ejecutan la Lambda | **Cumplido** | 200 con TLS 1.2 y 1.3. Las cinco cerradas dan 404 sin llegar al backend (§14.3) |
| 11 | El límite actúa y el registro contiene solo los campos aprobados | **Cumplido** | 15 de 20 peticiones simultáneas recibieron 429. 163 líneas de registro, con los 13 campos y ninguna dirección IP (§14.3) |
| 12 | El cierre y la reapertura se demuestran en AWS | **Cumplido** | Cerrada, reabierta y cerrada otra vez. Al final, 72 de 72 peticiones recibieron 404 (§14.3) |
| 13 | El costo observado se compara con el estimado | **Seguimiento** | El 2026-12-31 (§14.5). No bloquea la aprobación ni se da por cumplido |

El 13 solo puede cerrarse cuando AWS facture.

### 10.3 Versiones corregidas que faltaban el 2026-12-28

Consulta del 2026-12-28 en PyPI, HashiCorp y GitHub:

| Producto | Fijada | Última oficial | Qué le falta |
| --- | --- | --- | --- |
| Pillow | 13.0.0 | 13.0.0 | La 13.1.0, prevista para el 2027-01-02 |
| Terraform | 1.17.1 | 1.17.3, con 5 HIGH | Go 1.26.12 o 1.27.5 y `x/net` 0.64.0 |
| Provider de AWS | 6.72.0 | 6.75.0, con 6 HIGH | Go 1.27.5 y `x/net` 0.64.0 |

`python -B scripts/security/versiones_corregidas.py` repite la consulta. Los pasos para adoptar cada
una están en el [procedimiento](../runbooks/adoptar-versiones-corregidas.md).

El 2026-12-29 el usuario decidió desplegar sin esperarlas
([§12](#12-decisiones-del-2026-12-29-y-excepción-del-gate)). Siguen pendientes, como
[deuda](#13-deuda-de-seguridad-aceptada).

## 11. Limpieza de temporales

El 2026-12-28 se borraron los temporales de las tareas cerradas y se movió lo que aún hace falta. El
usuario aprobó antes la lista exacta. La regla es la de
[WORKFLOW §3.1](../project-management/WORKFLOW.md#31-limpieza-de-temporales).

| Qué se conserva | Dónde está |
| --- | --- |
| Backend, variables y contrato con los que se desplegó la Lambda | `%LOCALAPPDATA%\PersonalBlog\application\lambda` |
| Evidencia privada de Task028, Task030, Task031 y Task032 | `%LOCALAPPDATA%\PersonalBlog\evidencia`, en un ZIP con su lista y sus hashes |
| Terraform 1.17.1 y el espejo del provider | `%LOCALAPPDATA%\personal-blog-infra\herramientas` |
| Imagen de PostgreSQL que exige Compose, y su base | `%LOCALAPPDATA%\personal-blog-infra\pendientes\postgres` |
| Evidencia de S-09 y propuesta de MinIO con sus parches | `%LOCALAPPDATA%\personal-blog-infra\pendientes\s09` |

El `LEEME.md` de cada carpeta dice para qué se guarda cada cosa y cuándo se retira. `PersonalBlog`
quedó accesible solo para el usuario y `SYSTEM`.

Antes de borrar se apartaron las carpetas antiguas y se repitieron las pruebas de infra, los ensayos de
§4 y el gate con los informes reales. Los reportes anteriores no se reescriben: lo que citan en
`tmp/task032`, `tmp/post-task032-s09` y `Task032-entrega` ya no está ahí.

## 12. Decisiones del 2026-12-29 y excepción del gate

El usuario decidió ese día ([diseño §15.1](../architecture/task033-api-gateway-design.md#151-decisiones-del-2026-12-29)):

| Decisión | Qué sustituye |
| --- | --- |
| Aceptar el riesgo de los hallazgos conocidos de Pillow, Terraform y el provider para desplegar Task033 | Esperar versiones oficiales corregidas |
| Autorizar los dos planes y sus applies si se cumplen todas las condiciones del [runbook §1.2](../runbooks/task033-api-gateway.md#12-autorización) | La autorización de cada uno por separado, solo para esos dos |
| Pasar el costo real a seguimiento, a los dos días del despliegue | El criterio 13 como condición para aprobar |

### 12.1 Qué admite la excepción

[`excepcion.py`](../../scripts/lambda_gate/excepcion.py) enumera 13 hallazgos. Uno pasa solo si se cumple
todo: la fase es `actualizacion-lambda` o `api`; coincide campo por campo; su artefacto tiene el SHA-256
anotado; no ha pasado su último día; y S-09 lo sigue aceptando. El gate los imprime siempre como
`ACEPTADO TEMPORALMENTE, NO CORREGIDO`.

| Cambio | Resultado |
| --- | --- |
| Hallazgo nuevo, en cualquiera de los tres artefactos | Bloquea |
| Un dato distinto: CVE, paquete, gravedad, versión instalada, versión corregida, binario o ruta | Bloquea |
| El mismo hallazgo en otro artefacto, o cualquiera en el paquete de la Lambda | Bloquea |
| Otra fase, o el gate sin fase | Bloquea |
| Un día después del vencimiento. El último día aún vale | Bloquea |
| Otro SHA-256 de Terraform, del provider o de `requirements.lock` | Bloquea |
| S-09 retira la aceptación, la deja vencer o cambia de artefacto | Bloquea |
| S-09 se amplía con otro hallazgo o con otra fecha | Bloquea igual: la lista y las fechas son propias |

S-09 y sus aceptaciones no han cambiado. Las pruebas del gate pasan de 73 a **89**. Se escribieron antes
que la excepción y fallaron en 49 comprobaciones con ella sin conectar. Después se estropeó cada
condición, cada identidad y cada fecha por separado: **49 de 49 defectos detectados**.

### 12.2 Pillow e ImageMath

El hallazgo de Pillow solo se alcanza a través de `ImageMath`. El usuario pidió detener el despliegue si el
backend o sus dependencias lo usaran con datos de un visitante. **No lo usan:**

- `app/` no lo nombra. Abre, verifica, orienta, reduce y guarda en WebP, y solo admite JPEG, PNG y WebP.
- En el ZIP, solo lo nombra el propio `PIL/ImageMath.py`. Ninguna otra dependencia lo importa.
- Con el ZIP definitivo (`b3f16353…`), en Linux y sin red, se cargó la aplicación completa y se procesaron
  15 imágenes: 10 admitidas y 5 rechazadas, entre ellas TIFF y GIF. Ni `PIL.ImageMath` ni su módulo en C se
  cargaron. Un control que sí lo usa los carga.

## 13. Deuda de seguridad aceptada

Responsable de los 13: el propietario del proyecto. Las fechas son UTC y no se amplían.

| Artefacto | CVE | Riesgo | Vence después del | Corrección |
| --- | --- | --- | --- | --- |
| Pillow 13.0.0, en la Lambda | CVE-2026-137940, MEDIUM | Termina el proceso al dividir en `ImageMath`. No se alcanza (§12.2) | 2027-01-09 | Pillow 13.1.0, prevista para el 2027-01-02, y desplegar un ZIP nuevo |
| Terraform 1.17.1 | CVE-2026-97044 (dos paquetes), 97048, 97049, 97053 y 116591, HIGH | Consumo excesivo o cierre del programa con entradas manipuladas. 97053 exige un proxy `https://`, que no se usa | 2027-01-31 | Versión oficial con Go 1.26.12 o 1.27.5, `x/net` 0.64.0 y `klauspost/compress` 1.20.2 |
| Provider de AWS 6.72.0 | CVE-2026-97044 (dos paquetes), 97048, 97049, 97050 y 97053, HIGH | El mismo | 2027-01-31 | Versión oficial con Go 1.27.5 y `x/net` 0.64.0 |

El gate exige cero HIGH y CRITICAL con corrección. Por debajo, los informes de Trivy muestran hallazgos
MEDIUM que no bloquean: 25 en Terraform, 3 en el provider y 2 en el ZIP. Los del ZIP son el mismo de Pillow
y Mako 1.4.1 (CVE-2026-102991). Este último solo afecta a Windows, la aplicación no carga Mako y
[Task032](TASK-032-report.md) ya lo había documentado.

Terraform y el provider son herramientas del operador y de CI: no se despliegan ni atienden conexiones. Al
vencer, el gate bloquea cualquier despliegue nuevo, pero la Lambda desplegada sigue con Pillow 13.0.0 hasta
que se sustituya.

## 14. Despliegue y validación en AWS

**2026-12-29 (America/Guatemala), 2026-12-30 en UTC.** Se actualizó la Lambda y después se creó la API, con
las condiciones del [runbook §1](../runbooks/task033-api-gateway.md#1-condiciones-de-entrada). La API estuvo
abierta cinco minutos, se validó y **quedó cerrada**.

### 14.1 Qué se aplicó

| | Lambda | API |
| --- | --- | --- |
| Plan | 0 altas, 1 cambio, 0 bajas | 11 altas, 0 cambios, 0 bajas |
| Contenido | El ZIP y `BLOG_TRUSTED_PROXY_HOP_COUNT = "0"`. Las otras 14 variables no cambian | 1 API, 1 integración, 4 rutas, 1 stage, 1 permiso, 1 grupo de registro y 2 alarmas |
| Gate sobre ese plan | Aprobado | Aprobado |
| SHA-256 del plan | `8119334b21d214669d2ac01d1575e3b983b9d4b716c462fcc3839750819e7e23` | `b33b810489f81ed9b2aefd396337a3d4cae81cb8cec0c636737cb1c198ceeb2c` |
| SHA-256 de `revision.json` | `63a1ba0e4ecda64932fe2cd41f4ea003ce14c24138446b1a848a8c2289287d4b` | `478cde93d74744f27258e0f389ee08527eff3913e5afa534c949178ed51eb99c` |
| Terminado (UTC) | 05:03:15 | 05:08:20 |
| Segundo plan | Sin cambios | Sin cambios |

- **ZIP:** `b3f16353c535c147425ded1d5395bc0ece40eadf4a5fe32fb3f5c1636d606b63`, del commit `d8946c2` del
  backend. Sustituye al de Task032 (`9236ed80…`).
- **Infra:** commit `6edeb7e`, con su CI en verde antes de empezar.
- **Evidencias:** índice `fafa28af8409a695bb8f1bad83e01a46248fa1315829cf81c22dd2cebcd88a63`. La base de Trivy
  era del día y valía hasta el 2026-12-31 a las 01:16 UTC.
- **Gate:** pasó antes y después de cada plan. Imprimió los 13 hallazgos de la excepción y ninguno más.
- **Antes de cada apply** se comprobó que el plan y el ZIP eran los revisados y que quedaba sesión: 43
  minutos para la Lambda y 37 para la API, con mínimos de 40 y 30.
- **Nada más cambió.** CloudTrail solo registra las dos llamadas que actualizan la Lambda, las once altas,
  los tres cambios de cierre y reapertura, y lo que AWS creó por su cuenta (§14.4). No hay escrituras en RDS,
  red ni secretos. Las de los dos states en S3 no aparecen: CloudTrail no registra objetos.

### 14.2 La Lambda

| Comprobación | Resultado |
| --- | --- |
| Código y configuración | El ZIP aprobado, 512 MB, 30 s y 0 saltos |
| `/health` y `/ready`, por invocación directa | 200 en los dos. `/ready` dio 503 la primera vez (§14.4) |
| Toda la ventana | 106 invocaciones, 0 errores y 0 rechazos. Máximo de 20 simultáneas |

### 14.3 La API

| Comprobación | Resultado |
| --- | --- |
| `/health` por HTTPS | 200, con el `X-Request-ID` que añade el backend |
| `/`, `/ready`, `/docs`, `/openapi.json` y `POST /health` | 404. No ejecutan la Lambda: no cuentan en la métrica de peticiones ni aparecen en el registro. En las cuatro primeras se comprobó además que no llevan `X-Request-ID` |
| Panel sin sesión | 401 |
| Perfil y sitemap | 500, como estaba previsto hasta que Task036 cree las tablas |
| TLS | 1.3 y 1.2. Rechaza 1.1 y 1.0, y no atiende HTTP sin cifrar |
| Límite por ruta | De 20 peticiones simultáneas a `/health`, 5 con 200 y 15 con 429 |
| Límite general | Independiente del de cada ruta: tres veces de tres |
| Rutas, límites y permiso leídos de AWS | Los aprobados. El permiso solo admite esta API y su stage |
| Registro de acceso | 163 líneas, una por petición contada. Solo los 13 campos aprobados y ninguna dirección IP |
| Alarmas | `blog-prod-api-5xx` saltó un minuto después de siete 500 provocados. Ninguna envía avisos |
| Subidas | 4 MiB exactos llegan al backend. Con 4,2 MiB responde 413 el backend. Con 5 MiB, el límite anterior, responde 413 AWS sin llegar a él |
| CORS | Un origen desconocido no recibe ninguna cabecera CORS, ni del backend ni del gateway |
| Login codificado (`%6Cogin`) | Entra por la ruta del login y gasta su cupo |
| Latencia | Mediana de unos 20 ms. Hasta 5,5 s cuando arranca una función nueva |
| Permiso mínimo para cerrarla | El simulador de IAM permite cerrar, reabrir y leer esta API, y deniega las otras cinco acciones probadas |
| Cierre | 404 sin ejecutar la Lambda, en menos de 15 segundos. Al final, 72 de 72 peticiones en 54 segundos |
| Reapertura | 200 en unos segundos |

Con la API cerrada, el plan de `terraform-api` propone un solo cambio: reabrirla. Es lo previsto, y por eso
no se aplica ese root mientras siga cerrada.

### 14.4 Lo que no salió como se esperaba

Nada de esto detuvo el despliegue: cada punto se aclaró con lecturas antes de seguir.

| Qué se vio | Causa | Qué se hizo |
| --- | --- | --- |
| El plan de la Lambda traía un refresco del rol: su copia de la política pasaba de 10 a 12 sentencias | El state guardaba una copia antigua. El recurso que administra esa política ya tenía las 12, iguales a las de AWS: nadie la cambió por fuera | El gate solo lo admite en ese caso, y pasó. Explicado en el runbook §4 |
| La primera lectura de `/ready` dio 503 | PostgreSQL respondió, pero la comprobación de S3 agotó los 2,5 s mientras la función recién arrancada creaba sus clientes de AWS. Task032 vio lo mismo | Se repitió una vez y dio 200. Es la regla que ahora fija el runbook §4 |
| El segundo plan de la API mostró un `deployment_id` nuevo en el stage | AWS lo asigna al desplegar automáticamente, un segundo después de crear el stage | Añadido a la tabla del runbook §5 |
| Al cerrar por segunda vez, un 200 llegó después del primer 404 | El cambio no alcanza a la vez a todos los servidores de AWS | El runbook §7 pide ahora diez 404 seguidos |
| AWS creó el rol `AWSServiceRoleForAPIGateway` y una política en el grupo de registro. El diseño anunciaba otra | Lo hace al crear la API y activar su registro. Terraform no los administra | Corregidos el diseño y el runbook |
| `Test-Sesion` esperaba cinco minutos si la sesión había caducado | Seguía buscando en CloudTrail sin tener una clave | Ahora responde al momento. Probado con y sin sesión |

`blog-prod-rds-memoria` sigue en `ALARM` desde el 2026-12-13. Es anterior a esta tarea y la memoria libre no
varió durante el despliegue. Task031 ya la documentó y Task040 la calibrará.

### 14.5 Qué queda por medir

- **Costo real (criterio 13).** El **2026-12-31, antes de las 18:00** de Guatemala: a esa hora empieza enero
  en UTC y el presupuesto, que es mensual, vuelve a cero. Punto de partida: USD 26.46 gastados y 28.34
  previstos, frente a un máximo de 32.51. Los comandos están en el
  [runbook §6](../runbooks/task033-api-gateway.md#6-validar-en-aws).
- **R-46 en AWS**, con once accesos fallidos que rotan una cabecera falsificada: Task036.
- **Qué ve el visitante si la Lambda agota sus 20 ejecuciones.** No se llegó a dar.

## 15. Aprobación de Task033

El 2026-12-29 (America/Guatemala) el usuario escribió `approved: Task/033-Desplegar-API-Gateway`, como pide el
[flujo de cierre](../project-management/WORKFLOW.md#3-aprobación-y-cierre). Quedan aprobados los hitos H-033-1
a H-033-9. El avance pasa a **33/41 (≈ 80 %)** y la ETAPA 10, a **4/7 (≈ 57 %)**.

La aprobación no autoriza ningún otro plan ni apply, y no cierra estos seguimientos:

| Qué | Cuándo | Cómo |
| --- | --- | --- |
| Costo real, el criterio 13 | El 2026-12-31, antes de las 18:00 de Guatemala | [Runbook §6](../runbooks/task033-api-gateway.md#6-validar-en-aws) |
| Los 13 hallazgos sin corregir | Vencen después del 2027-01-09 (Pillow) y del 2027-01-31 (Terraform y el provider) | [Procedimiento](../runbooks/adoptar-versiones-corregidas.md) |
| Aviso por correo | En Task034, antes de dejar la API abierta | [Diseño §6.1](../architecture/task033-api-gateway-design.md#61-aviso-por-correo-requisito-de-task034) |
| R-46 en AWS, con accesos fallidos reales | En Task036, cuando existan las tablas | [Diseño §7](../architecture/task033-api-gateway-design.md#7-r-46--saltos-de-proxy-de-confianza) |

**Documentos corregidos al cerrar**, porque la aprobación los dejaba desfasados o ya lo estaban:

- El [procedimiento para adoptar versiones corregidas](../runbooks/adoptar-versiones-corregidas.md) mandaba
  integrarlas en la rama de Task033. Ahora solo parte de `main`.
- El runbook explica en su [§1.3](../runbooks/task033-api-gateway.md#13-volver-a-desplegar-la-lambda) cómo se
  despliega un ZIP posterior. Se comprobó con un plan sintético que el gate admite cambiar solo el ZIP, y que
  bloquea si el contrato declara un ZIP anterior que no es el desplegado.
- La tabla «Resumen de etapas» de [ROADMAP](../project-management/ROADMAP.md#resumen-de-etapas) seguía en 2/7
  y 31/41 desde Task031.

**Qué se conserva fuera de Git.** El resto de los temporales se retira, como pide
[WORKFLOW §3.1](../project-management/WORKFLOW.md#31-limpieza-de-temporales).

| Qué | Dónde |
| --- | --- |
| Variables, contrato y backend vigentes de la Lambda y de la API | `%LOCALAPPDATA%\PersonalBlog\application`, en `lambda` y `api` |
| El ZIP desplegado | `%LOCALAPPDATA%\PersonalBlog\application\task033\evidencias`, la ruta que guarda el state |
| Planes aplicados, revisiones y salidas completas | `%LOCALAPPDATA%\PersonalBlog\evidencia`, en un ZIP con su lista y sus hashes |
| Guiones que ensayan y ejecutan el runbook | `%LOCALAPPDATA%\personal-blog-infra\pendientes\ensayo-task033` |
