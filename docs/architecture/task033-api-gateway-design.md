# Task033 — Diseño de API Gateway

**Aprobado el 2026-12-27 (America/Guatemala)**, con sus 13 decisiones y cuatro
precisiones del usuario ([§15](#15-decisiones-aprobadas)). **Desplegado y validado en AWS el
2026-12-29**, con las [condiciones de §12](#12-condiciones-y-orden-del-despliegue); la API quedó
cerrada ([resultados](../task-reports/TASK-033-report.md#14-despliegue-y-validación-en-aws)). El usuario
aprobó la tarea ese mismo día ([registro](../task-reports/TASK-033-report.md#15-aprobación-de-task033)).

## 1. Resumen

- Internet solo alcanza las rutas del sitio y del panel, y `/health`. `/docs`,
  `/openapi.json` y `/ready` quedan cerrados.
- El gateway admite 10 peticiones por segundo con ráfagas de 20. El login tiene un
  límite propio, más bajo.
- El CORS se queda en el backend. El gateway no lo configura.
- El registro de acceso no guarda direcciones IP, rutas concretas, cabeceras ni cookies.
- R-46 se resuelve con **0 saltos** de confianza, demostrado con pruebas.
- El costo bruto de un mes de 744 h pasa de USD 33.17 a **USD 33.51**. El máximo es 35.
- El gate gana dos fases, `api` y `actualizacion-lambda`. Exigen cero hallazgos fuera de una
  [excepción aprobada](#151-decisiones-del-2026-12-29) para 13 ya conocidos.
- La API no se queda abierta de forma permanente hasta que Task034 tenga un aviso por correo
  que funcione.

Las decisiones aprobadas están juntas en [§15](#15-decisiones-aprobadas).

## 2. Punto de partida

Antes de esta tarea, `terraform-api` creaba cinco recursos con el módulo `api_http`: la API, la integración con
la Lambda, una ruta `$default`, el stage y el permiso de invocación. Solo se había ejecutado
en el laboratorio. No tenía límites de peticiones, registro de acceso ni alarmas, y su
ruta `$default` habría publicado todo el backend.

La Lambda de Task032 está desplegada sin entrada pública: 512 MiB, 30 s, concurrencia
reservada de 20 y un pool SQL de 1 + 1 conexiones.

**La base de datos de producción no tendrá tablas hasta Task036.** La consecuencia se
comprobó con el backend actual y un PostgreSQL sin migraciones: `/health` responde 200 y
el panel sin sesión responde 401, pero el perfil, el sitemap y el login responden 500. Al
terminar Task033, solo `/health` dará una respuesta útil.

## 3. Rutas, stage e integración

| Ruta en API Gateway | Para qué se publica | Operaciones del backend |
| --- | --- | ---: |
| `ANY /api/v1/{proxy+}` | Lecturas del sitio y panel de administración | 48 |
| `POST /api/v1/admin/auth/login` | Inicio de sesión, con su propio límite | 1 |
| `GET /health` | Comprobar que la función responde | 1 |
| `GET /sitemap.xml` | Lo anuncia el `robots.txt` del sitio | 1 |

| Ruta cerrada | Razón | Cómo se consulta después |
| --- | --- | --- |
| `/docs` y `/openapi.json` | Describen toda la API, incluida la administrativa. Ni el sitio ni el panel las usan | En el entorno local |
| `/ready` | Cada llamada abre su propia conexión SQL y consulta S3. Con 20 llamadas a la vez se llegaría a 83 conexiones y RDS admite 79 | Invocación directa con IAM, como en Task032 |
| Cualquier otra | Escáneres y direcciones mal escritas | — |

Sin ruta `$default`, API Gateway responde 404 a lo que no coincide y no ejecuta la Lambda.
Se cruzaron las 58 operaciones del backend con estas rutas: 51 entran y las 7 cerradas son
todas de `/docs`, `/openapi.json` y `/ready`. FastAPI sigue enrutando: una ruta nueva bajo
`/api/v1` no exige tocar Terraform.

- **Stage.** `$default` con despliegue automático. El frontend exige que la dirección de la
  API no lleve ruta, y un stage con nombre añadiría un prefijo.
- **Integración.** `AWS_PROXY` con el formato 2.0 y 30 s como máximo, igual que la Lambda.
  Solo IPv4.
- **Acceso.** HTTPS con TLS 1.2 o 1.3, que administra AWS. Sin autorizador: la sesión la
  comprueba el backend, como hoy. El permiso de invocación se limita al stage `$default` de
  esta API.

## 4. Límites de peticiones (throttling)

| Ruta | Ráfaga | Peticiones por segundo |
| --- | ---: | ---: |
| General, `/api/v1` | 20 | 10 |
| Login | 5 | 1 |
| `/health` y `/sitemap.xml`, cada una | 2 | 1 |

- **Ráfaga de 20.** Coincide con la concurrencia reservada. El panel comprueba la sesión y
  lanza 17 peticiones a la vez; la portada, 5. Una ráfaga menor rompería el panel. Esas
  lecturas no llevan cabeceras propias, así que el navegador no añade peticiones previas de
  CORS.
- **10 por segundo.** Equivale a dos portadas nuevas por segundo de forma sostenida. Con la
  mediana de 88 ms medida en Task032 ocupa cerca de una ejecución simultánea.
- **Login aparte.** Un abuso del login no gasta el cupo de las lecturas. El control principal
  sigue siendo D-09: 10 intentos cada 300 s por dirección, contados en PostgreSQL.

**A RDS la protege la concurrencia reservada, no este límite.** 20 ejecuciones por 2
conexiones son 40. Con las 23 reservadas suman 63 de 79, sea cual sea el tráfico.

Límites conocidos:

- AWS los aplica como objetivo, no como techo exacto.
- No distinguen clientes. Un abuso sostenido puede dejar sin cupo a los demás, también al
  propietario en el login. HTTP API no ofrece límites por cliente ni WAF.
- Con la función fría, que tarda unos 3,9 s en arrancar, una ráfaga puede superar las 20
  ejecuciones. Algunas peticiones recibirán entonces un error 5xx.
- En el provider 6.72.0, omitir uno de los dos valores envía un 0 y la ruta rechaza todo con
  429. El módulo fijará siempre los dos y exigirá que sean mayores que 0.

## 5. CORS

**Solo en el backend**, donde ya está implementado y probado desde Task018.

- La lista de orígenes permitidos (`BLOG_ADMIN_ALLOWED_ORIGINS`) también decide la protección
  contra CSRF. Una segunda lista en el gateway podría dejar de coincidir con ella.
- No se pueden combinar: si API Gateway tiene CORS, descarta las cabeceras CORS del backend.

El inconveniente es que los errores que genera el propio gateway (404, 429 y 5xx) no llevan
cabeceras CORS. El navegador los muestra como un fallo de red, y el sitio ya ofrece
reintentar.

El módulo no definirá `cors_configuration` y una prueba lo comprobará. La Lambda desplegada
no tiene hoy ningún origen permitido. Los reales se añadirán en Task034 o Task035 con la fase
`actualizacion-lambda` del gate. [La arquitectura objetivo
§5](target-production-architecture.md#5-flujo-frontend--api) ya lo refleja. Ningún ADR lo fija.

## 6. Registro, métricas y alarmas

**Registro de acceso.** Grupo `/aws/apigateway/blog-prod-api`, 14 días de retención como el
resto de [D-11](open-decisions.md#d-11--retención-exacta-de-cloudwatch) y una línea JSON por
petición:

- Identificador, fecha, método, `routeKey`, protocolo, estado, tamaño y latencias.
- Estado e identificador de la invocación, para localizarla en el registro de la Lambda.
- Tipo de error del gateway o de la integración.

Quedan fuera la dirección IP, el `User-Agent`, la ruta concreta, los parámetros, las
cabeceras, las cookies y el cuerpo. `routeKey` indica qué ruta de §3 se usó, no lo que
escribió el visitante. La consecuencia es que un abuso se ve, pero no se puede atribuir a una
dirección. Registrar la IP durante un incidente sería una decisión aparte.

**Métricas.** Las que la API publica sin costo: `Count`, `4xx`, `5xx`, `Latency` e
`IntegrationLatency`. Las detalladas por ruta se cobran y quedan desactivadas.

| Alarma | Condición | Qué indica |
| --- | --- | --- |
| `blog-prod-api-5xx` | 5 o más errores en 5 minutos | Fallan la API o la Lambda, también por falta de concurrencia |
| `blog-prod-api-peticiones` | 625 o más por hora durante 3 horas seguidas | Un ritmo que agota el margen mensual de [§10](#10-costo) |

En esta tarea no envían avisos: el correo es un [requisito de
Task034](#61-aviso-por-correo-requisito-de-task034). Con las ocho de Task031 suman 10, el total
gratuito de CloudWatch. La falta de datos no activa ninguna, porque una API sin visitas no está
fallando.

La alarma de conexiones de RDS no ayuda todavía: salta por encima de 100 y el máximo real es 79.
Su calibración también es de Task040.

Al crear la API y activar su registro, AWS crea por su cuenta el rol vinculado al servicio
`AWSServiceRoleForAPIGateway` y una política de escritura en el propio grupo de registro. Terraform
no los administra; el runbook los anota.

### 6.1 Aviso por correo, requisito de Task034

**Requisito del usuario, 2026-12-27.** La API no puede quedar abierta de forma permanente
mientras `blog-prod-api-5xx` y `blog-prod-api-peticiones` no envíen un aviso por correo y no se
haya comprobado que llega. Hasta entonces solo se abre para una validación concreta y se cierra
al terminar.

**Propuesta para Task034, sin implementar:**

| Pieza | Propuesta |
| --- | --- |
| Canal | Un tópico estándar de SNS, `blog-prod-api-avisos`, en `terraform-api`. Task040 creará el suyo para RDS en `terraform-datos`, y así ningún root depende de otro |
| Quién publica | Solo CloudWatch, y solo desde estas dos alarmas de esta cuenta |
| Dirección de correo | La suscribe y la confirma el usuario fuera de Terraform. No entra en Git ni en el state |
| Baja | Se confirma por comando con `--authenticate-on-unsubscribe true`. El enlace de baja de un correo reenviado no podrá cancelarla |
| Alarmas | Acciones activadas, con aviso al saltar y al volver a la normalidad |
| Cifrado | Sin clave propia. CloudWatch no puede publicar con la clave que administra AWS, y el mensaje solo lleva nombres, umbrales y el número de cuenta |
| Prueba | `aws cloudwatch set-alarm-state` fuerza cada alarma y el usuario confirma los correos recibidos |
| Gate | Una fase propia en Task034. La fase `api` solo admite alarmas sin acciones |

**Costo: USD 0.00 al mes.** SNS no cobra los primeros 1000 correos de cada mes y después cobra
USD 2 por cada 100 000. Las dos alarmas ya están en [§10](#10-costo). Cifrar el tópico con una
clave propia costaría USD 1 al mes y dejaría el margen en 0.49.

## 7. R-46 — saltos de proxy de confianza

**0 saltos.** API Gateway entrega la dirección que ve en la conexión
(`requestContext.http.sourceIp`) y el adaptador Mangum la pasa al backend como cliente. No
hace falta leer `X-Forwarded-For`, que cualquiera puede escribir.

STATUS decía que detrás de API Gateway el backend vería la dirección del proxy. Eso ocurre con
Traefik o con un CDN, pero no con API Gateway y Mangum.

Las pruebas recorren el camino real —evento de API Gateway, handler de la Lambda, límite de
accesos y auditoría— con un PostgreSQL 17 efímero. **26 aprobadas**: 7 nuevas y 19 que ya
existían. Aparte, 68 unitarias y de contrato.

| Caso | Saltos | Resultado |
| --- | ---: | --- |
| a. El cliente falsifica `X-Forwarded-For`, `Forwarded`, `X-Real-IP` y `CF-Connecting-IP` | 0 | Diez 401 y después 429. Un solo contador, con la dirección real |
| b. Dos clientes distintos | 0 | Contadores separados. Limitar a uno no afecta al otro |
| c. Cabecera falsificada que llega sin modificar | 1 | El límite se evade |
| d. El gateway añade la dirección a la cabecera | 1 | Correcto, pero AWS no documenta que HTTP API lo haga |
| e. Un CDN delante | 0 | Todos los visitantes comparten contador |
| f. Un CDN delante | 2 | Correcto |
| g. Un CDN delante y la entrada directa abierta | 2 | La dirección se puede falsificar |

`BLOG_TRUSTED_PROXY_HOP_COUNT` vale 0 por defecto. Desde el 2026-12-29 la Lambda desplegada lo fija
de forma explícita. La comprobación en AWS, con 11 accesos fallidos que rotan una cabecera
falsificada, necesita las tablas de Task036.

Las siete pruebas nuevas se conservan en el backend, en
`tests/integration/test_acceso_detras_de_api_gateway.py`.

**Login codificado (precisión B).** Un login escrito con caracteres codificados podría entrar por
la ruta general y esquivar el límite del login en API Gateway. En el backend no gana intentos:
ocho escrituras distintas comparten el contador de D-09 con la literal, y con el contador agotado
ninguna entra, ni siquiera con la contraseña correcta. Otras seis que el backend no reconoce como
login responden 404 sin autenticar.

## 8. Dominio

| Se decide en Task033 | Se deja para Task035 |
| --- | --- |
| Usar solo la dirección que genera AWS: `https://<id>.execute-api.us-east-2.amazonaws.com` | Nombre (**D-07**), certificado y DNS |
| No añadir prefijo a las rutas, para que el dominio propio no cambie ninguna | HSTS |
| | Cerrar la dirección de AWS cuando funcione el dominio propio |
| | Si Cloudflare actúa como proxy de la API |

El proxy de Cloudflare permitiría bloquear por dirección, algo que HTTP API no ofrece. A cambio,
R-46 pasaría a 2 saltos y habría que cerrar la entrada directa (casos e, f y g de §7). Se decide
en Task035. En Task033 no hay ningún proxy delante y valen los 0 saltos.

Hasta que exista el dominio propio no se podrá iniciar sesión en el panel desde el navegador.
La cookie es `SameSite=Lax` y la dirección de AWS pertenece a otro sitio.

## 9. Límite de subida de imágenes

El panel admitía imágenes de hasta 5 MiB. Lambda recibe como máximo 6 MB por petición y API
Gateway envía los archivos en base64, que ocupa un tercio más. Tamaños calculados con un
evento sintético, frente a un máximo de 6 291 456 bytes:

| Imagen | Evento que recibe Lambda | Resultado |
| --- | ---: | --- |
| 4 MiB | 5 593 985 bytes | Cabe |
| 4,5 MiB | 6 293 037 bytes | No cabe, por muy poco |
| 5 MiB | 6 992 089 bytes | No cabe |

Una imagen de entre 4,5 y 5 MiB fallaría con un error de red que el panel no sabe explicar. El
límite baja a **4 MiB** en el backend y en el panel, con un mensaje claro y pruebas en los dos
repositorios, y entra en el ZIP que despliega esta tarea. Actualizar Pillow es un cambio aparte.

## 10. Costo

USD brutos por mes de 744 h, antes de créditos y franquicias.

| Partida | USD |
| --- | ---: |
| Modelo aprobado en Task032, con 100 000 peticiones de la API incluidas | 33.17 |
| Dos alarmas | 0.20 |
| Salida de la API a internet, 1 GiB | 0.09 |
| Registro de acceso, 0.1 GiB | 0.05 |
| **Total** | **33.51** |
| **Margen frente a USD 35** | **1.49** |

**El límite de peticiones frena el gasto por abuso, pero no lo topa.** Cada millón de
peticiones atendidas cuesta entre USD 3.0 y 3.2, contando API, Lambda, registros y salida. El
margen cubre unas 465 000 peticiones extra al mes. Un abuso sostenido de la ruta general, a 10
por segundo, costaría entre USD 2.6 y 2.8 al día. Si alcanza todas las rutas, alrededor de un
30 % más.

Lo que detiene ese gasto es cerrar la API ([§13](#13-reversión)). Hasta que Task034 active el
aviso por correo, la señal más rápida es el correo diario de Cost Anomaly Detection. Por eso la
API no queda abierta sin ese aviso.

## 11. Gate

Las fases anteriores (`red`, `aplicacion` y `reparacion-iam`) solo admiten las altas y la
corrección que ya se aplicaron, y no cambian. Ninguna cubre `terraform-api` ni una
actualización de la Lambda.

**Requisitos comunes:** ZIP reproducible, cero hallazgos de `pip-audit`, cero HIGH o CRITICAL con
corrección en el ZIP, en Terraform y en el provider, y base de Trivy vigente.

**Excepción del 2026-12-29 (DH-033-14).** Solo en las dos fases nuevas pasan los 13 hallazgos
conocidos de Pillow, Terraform y el provider. Están escritos uno a uno en
[`excepcion.py`](../../scripts/lambda_gate/excepcion.py), con el SHA-256 de su artefacto y su último
día. Además, S-09 debe seguir aceptándolos: retirar allí una aceptación la retira también aquí, pero
ampliar S-09 no amplía la excepción. Cualquier otro hallazgo bloquea, y las fases anteriores siguen
exigiendo cero.

**Fase `api`: primera creación de `terraform-api`.**

- El state está vacío.
- El plan contiene exactamente 11 altas: la API, la integración, cuatro rutas, el stage, el
  permiso, el grupo de registro y dos alarmas. Cualquier otra acción, dirección o tipo bloquea.
- Los valores son los aprobados: rutas, límites, campos del registro, 14 días, alarmas sin
  acciones, sin CORS en el gateway y con el permiso limitado al stage.
- La Lambda ya ejecuta el ZIP aprobado. El expediente incluye una copia del state de aplicación
  y el gate compara el hash.
- No hay secretos, drift, importaciones ni cambios diferidos.

**Fase `actualizacion-lambda`: cambio en sitio de la función desplegada.**

- El state contiene los cuatro recursos de Task032 y el ZIP anterior que declara el contrato.
- El plan tiene una sola modificación, la de la función. Rol, política y grupo de logs no
  cambian. No admite reemplazos ni destrucciones.
- Solo pueden cambiar el código, que debe ser el ZIP aprobado, y las variables de entorno, que
  deben coincidir exactamente con las aprobadas.
- Memoria, tiempo máximo, concurrencia, red, rol, runtime y arquitectura quedan igual.
- Se admiten dos variables más: `BLOG_TRUSTED_PROXY_HOP_COUNT` y `BLOG_ADMIN_ALLOWED_ORIGINS`.

También se amplía la base común. Las huellas de fuentes incluyen `terraform-api` y `api_http`,
y la versión y el lock se comprueban en los tres roots. Las pruebas demuestran que un hallazgo
aceptado en S-09, pero fuera de la excepción, sigue bloqueando el gate. Los cambios posteriores de la API, como el dominio o
el aviso por correo, necesitarán su propia fase en la tarea que los haga.

## 12. Condiciones y orden del despliegue

Autorizado y hecho el 2026-12-29 (DH-033-14 y DH-033-15). Las condiciones exactas de cada plan y de cada
apply están en el [runbook §1](../runbooks/task033-api-gateway.md#1-condiciones-de-entrada).

Hasta ese día se exigían versiones oficiales corregidas de Terraform, del provider y de Pillow, y una
autorización para cada plan y cada apply. Las decisiones del usuario sustituyen esas dos reglas **solo
para los dos applies de esta tarea**.

Orden:

1. **Lambda.** Plan, gate `actualizacion-lambda`, apply y comprobación de `/health` y `/ready` por
   invocación directa. Va primero para que la API publique el ZIP revisado y no el anterior.
2. **API.** Plan, gate `api`, apply y un segundo plan sin cambios.
3. **Validación en AWS.** `/health` responde 200; las rutas cerradas responden 404 sin ejecutar
   la Lambda; una ráfaga corta recibe 429; el registro contiene solo los campos aprobados; la API
   se cierra y se reabre.
4. **Cierre.** La API queda cerrada hasta que Task034 la necesite y cumpla el [requisito del
   aviso por correo](#61-aviso-por-correo-requisito-de-task034).

El plan gratuito de la cuenta termina el 2027-03-15 (**R-47**). Si el despliegue se acerca a esa
fecha, antes hay que decidir la continuidad de la cuenta.

## 13. Reversión

| Situación | Acción | Efecto |
| --- | --- | --- |
| Abuso, gasto o error grave | `aws apigatewayv2 update-api --api-id <id> --disable-execute-api-endpoint` | La API deja de responder. No toca la Lambda ni los datos, y no necesita Terraform ni el gate |
| Reabrir | El mismo comando con `--no-disable-execute-api-endpoint` | Vuelve a lo que declara Terraform |
| Retirar la API | `destroy` solo de `terraform-api`, con el plan revisado y el registro exportado antes | La Lambda queda privada, como antes de Task033 |
| Falla la Lambda actualizada | Cerrar la API y corregir con un ZIP nuevo | Se vuelve a un ZIP anterior solo si ese día tiene cero hallazgos. El de Task032 lleva Pillow 13.0.0 y no los tendría: la excepción de §11 no lo cubre |

Cada acción exige la orden del usuario en ese momento. El cierre de emergencia no pasa por el
gate porque solo reduce la exposición, y así no depende de que Terraform esté libre de
hallazgos ese día. Mientras la API esté cerrada, un plan mostrará esa única diferencia.

Cerrar, comprobar y reabrir necesita solo `apigateway:PATCH` y `apigateway:GET` sobre esa API.

## 14. Qué puede demostrar el laboratorio

La columna izquierda se comprobó el 2026-12-28 con Floci 2.3.0
([resultados](../task-reports/TASK-033-report.md#5-floci)). La derecha sale del código fuente de esa
versión, y se comprobó en AWS el 2026-12-29 salvo la dirección del cliente y el costo
([resultados](../task-reports/TASK-033-report.md#143-la-api)).

| Se puede ensayar en Floci | Solo se demuestra en AWS |
| --- | --- |
| Las cuatro rutas y el 404 de las cerradas | Los límites: Floci los guarda, pero no los aplica |
| Cierre y reapertura de la API | El registro de acceso: Floci no lo genera |
| Ciclo completo, propiedad de los recursos, idempotencia, drift y retirada | La dirección del cliente: Floci siempre envía `127.0.0.1` |
| Que la configuración se guarda y se lee igual, salvo `ip_address_type`, que Floci no devuelve | La evaluación de las alarmas, el permiso de invocación, el TLS y el costo |

## 15. Decisiones aprobadas

**Aprobadas por el usuario el 2026-12-27.**

| ID | Decisión | Aprobado |
| --- | --- | --- |
| DH-033-1 | Rutas públicas | Solo `/api/v1/*`, `/health` y `/sitemap.xml`. Cerrar `/docs`, `/openapi.json` y `/ready` |
| DH-033-2 | Límites de peticiones | Los de §4, revisados en Task040 con tráfico real. Con 5 por segundo en lugar de 10, el gasto por abuso baja a la mitad, pero un pico de visitas vería errores antes |
| DH-033-3 | CORS | Solo en el backend |
| DH-033-4 | Registro de acceso | 14 días y sin datos personales, aunque impida atribuir un abuso |
| DH-033-5 | Alarmas | Las dos de §6, sin avisos en esta tarea. Precisión A |
| DH-033-6 | R-46 | 0 saltos, fijado de forma explícita en la próxima actualización de la Lambda. Precisión B |
| DH-033-7 | Dominio | Solo la dirección de AWS. El resto, incluido el proxy de Cloudflare, en Task035 |
| DH-033-8 | Costo | Unos USD 33.51 brutos al mes, sabiendo que el límite de peticiones no topa el gasto. Precisión A |
| DH-033-9 | Gate | Las dos fases de §11, y siempre la Lambda antes que la API |
| DH-033-10 | Reversión | Cierre de emergencia por comando, con orden del usuario y sin pasar por el gate. No volver al ZIP actual. Precisión C |
| DH-033-11 | Estado al terminar | API cerrada desde el fin de la validación hasta Task034 |
| DH-033-12 | Backend y frontend | Abrir la rama Task033 en los dos para bajar el límite de imágenes a 4 MiB y conservar las pruebas de R-46. Precisión D |
| DH-033-13 | Commits | Commits locales durante la fase 2, sin push |

Precisiones del usuario:

- **A.** La API no queda abierta de forma permanente sin al menos un aviso por correo que
  funcione para las alarmas de peticiones y de 5xx. Es un [requisito de
  Task034](#61-aviso-por-correo-requisito-de-task034) y no se implementa ahora.
- **B.** Una prueba offline demuestra que un login escrito con caracteres codificados sigue
  sujeto a D-09 en el backend.
- **C.** El runbook incluye los comandos exactos para cerrar la API, comprobar que quedó cerrada y
  reabrirla, y el permiso IAM mínimo.
- **D.** El cambio a 4 MiB lleva un mensaje claro en el panel y pruebas en ambos repositorios. Esa
  rama no modifica Pillow ni las aceptaciones de S-09.

### 15.1 Decisiones del 2026-12-29

| ID | Decisión | Aprobado |
| --- | --- | --- |
| DH-033-14 | Riesgo de los hallazgos conocidos | Se acepta para desplegar Task033 con Pillow 13.0.0, Terraform 1.17.1 y el provider 6.72.0. Solo los hallazgos que S-09 ya aceptaba, exactos, en las dos fases de esta tarea y sin ampliar sus vencimientos: 2027-01-09 para Pillow y 2027-01-31 para los otros dos. Sustituye la exigencia de versiones corregidas |
| DH-033-15 | Autorización de los dos applies | Leer AWS, generar los dos planes del runbook y aplicarlos sin otra confirmación, solo si se cumplen todas las condiciones de su [§1.2](../runbooks/task033-api-gateway.md#12-autorización). Sustituye, solo para esos dos applies, la autorización de cada uno por separado |
| DH-033-16 | Costo real | Seguimiento a los dos días del despliegue. No bloquea la aprobación de la tarea ni se da por cumplido antes |

S-09 y sus aceptaciones no cambian. Aceptar el riesgo no corrige los hallazgos: quedan como
[deuda](../project-management/STATUS.md#deuda-de-seguridad-de-task033).

## 16. Sin verificar

- **Si AWS cobra las peticiones que rechaza.** Su guía decía que no hasta enero de 2022, cuando
  retiró esa página. No se encontró una declaración vigente. Si las cobrara, un ataque de 100
  peticiones por segundo costaría unos USD 8.6 al día aunque no llegara a la Lambda.
- El código 5xx exacto cuando la Lambda agota su concurrencia. En la validación llegó a 20
  ejecuciones simultáneas y no rechazó ninguna.

**Resuelto en AWS el 2026-12-29:**

- El límite general no cuenta las peticiones de las rutas con límite propio. La API puede atender 13
  por segundo en total: 10 del general y 1 de cada una de las otras tres.
- Una dirección de login escrita con caracteres codificados entra por la ruta del login y gasta su
  límite.

## 17. Fuentes

Consultadas el 2026-12-27.

- API Gateway: [rutas](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-routes.html) ·
  [límites de peticiones](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-throttling.html) ·
  [CORS](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-cors.html) ·
  [variables del registro](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-logging-variables.html) ·
  [métricas](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-metrics.html) ·
  [integración con Lambda](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-lambda.html) ·
  [cierre del endpoint](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-disable-default-endpoint.html) ·
  [diferencias con REST API](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html) ·
  [cuotas](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-quotas.html)
- [Cuotas de Lambda](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)
- Precios de us-east-2, lista publicada el 2026-12-10:
  [API Gateway](https://aws.amazon.com/api-gateway/pricing/) ·
  [CloudWatch](https://aws.amazon.com/cloudwatch/pricing/) ·
  [Lambda](https://aws.amazon.com/lambda/pricing/)
- Aviso por correo: [alarmas y SNS](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Notify_Users_Alarm_Changes.html) ·
  [prueba de una alarma](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_SetAlarmState.html) ·
  [cifrado de tópicos](https://docs.aws.amazon.com/sns/latest/dg/sns-key-management.html) ·
  [suscripción por correo](https://docs.aws.amazon.com/sns/latest/dg/sns-email-notifications.html) ·
  [precios de SNS en us-east-2](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonSNS/current/us-east-2/index.csv),
  lista del 2026-12-15
- Permisos de API Gateway: [acciones y condiciones](https://servicereference.us-east-1.amazonaws.com/v1/apigateway/apigateway.json) ·
  [ejemplos de políticas](https://docs.aws.amazon.com/apigateway/latest/developerguide/security_iam_id-based-policy-examples.html)
- [Guía de AWS retirada, revisión del 2020-06-26](https://github.com/awsdocs/amazon-api-gateway-developer-guide/blob/49337180d9cce82cb3e9489a3d25e1571d7b3a40/doc_source/api-gateway-pricing.md),
  sobre las peticiones rechazadas
- [Código del provider 6.72.0](https://github.com/hashicorp/terraform-provider-aws/blob/v6.72.0/internal/service/apigatewayv2/stage.go),
  sobre los límites omitidos
- Mediciones de Task032 en su [reporte §22](../task-reports/TASK-032-report.md#22-validación-final-de-task032)
  y modelo de costo en su [runbook §3](../runbooks/task032-primer-plan-lambda.md#3-presupuesto-d-13)
