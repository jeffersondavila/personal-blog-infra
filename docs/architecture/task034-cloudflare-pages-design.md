# Task034 — Diseño de la publicación en Cloudflare Pages

**Aprobado el 2026-12-30 (America/Guatemala)**, con sus 12 decisiones ([§13](#13-decisiones-aprobadas)). Los
cambios en AWS siguen sin autorizar.

## 1. Resumen

- El sitio se construye y se prueba en local, y se sube ya construido a Cloudflare Pages, plan gratuito.
- Hasta Task035 vive en `https://<nombre>.pages.dev`, sin aparecer en buscadores.
- Las cabeceras salen de la misma fuente que usa nginx en local. Las rutas inexistentes responden 404.
- El CORS sigue solo en el backend. La Lambda debe declarar la dirección nueva.
- Las dos alarmas de la API avisan por correo mediante SNS.
- La API termina la tarea cerrada. Se abre de forma permanente cuando haya contenido, en Task036.
- Costo adicional: **USD 0.00 al mes**. El modelo sigue en USD 33.51 brutos, con un máximo de 35.

## 2. Punto de partida

| Hecho | Consecuencia |
| --- | --- |
| La API existe y está cerrada | El sitio cargará, pero sus páginas mostrarán el mensaje de error de datos |
| La base de producción no tiene tablas hasta Task036 | Aun con la API abierta, el contenido responde 500 |
| La Lambda no admite ningún origen y declara `https://blog.invalid` como sitio | El navegador no podrá leer la API hasta actualizarla |
| La cookie del panel es `SameSite=Lax`; `pages.dev` y la dirección de AWS son sitios distintos | No se podrá iniciar sesión en el panel hasta tener dominio (Task035) |
| Terraform declara la API abierta | Aplicar hoy `terraform-api` la reabriría |
| El gate solo admite la primera creación de la API, con alarmas sin acciones | El aviso por correo necesita una fase nueva |

## 3. Producto y herramienta

| | Pages | Workers con archivos estáticos |
| --- | --- | --- |
| Situación | Mantenido, sin fecha de fin publicada | Lo que Cloudflare recomienda para sitios nuevos |
| Costo de los archivos estáticos | Gratis y sin límite de peticiones | Igual |
| `_headers`, `_redirects` y 404 propio | Sí | Sí |
| Dirección provisional | `<nombre>.pages.dev` | `<nombre>.<cuenta>.workers.dev` |
| En este proyecto | Aprobado en ADR-003 | Exige enmendar ADR-003 |

**Recomendación: Pages.** Cubre lo que necesita un sitio estático y ya está aprobado. Los archivos
publicados sirven para los dos productos. El momento barato para cambiar es antes de Task035 y Task037,
que conectan el dominio y automatizan la publicación.

La herramienta es Wrangler, con versión fija. Cloudflare recomienda desde diciembre de 2026 su CLI nueva,
`cf`, pero su documentación no describe cómo publicar en Pages. No hay fecha oficial de retirada de Wrangler.

## 4. Publicación

| Método | Valoración |
| --- | --- |
| **Subida directa con Wrangler** | **Recomendado.** Se publica exactamente lo probado, cuando el usuario lo autoriza. Sirve para GitHub Actions en Task037 |
| Integración con GitHub | Publica en cada merge y exige instalar una aplicación con acceso al repositorio |
| Arrastrar la carpeta en el panel web | Manual y sin registro |

Un proyecto de subida directa no puede pasar después a la integración con GitHub, ni al revés: habría que crear otro.

Antes de publicar: commit limpio con CI en verde, `npm audit` en 0, construcción con las dos variables,
comprobación de los archivos y registro de sus SHA-256. Después se comprueban desde fuera rutas,
cabeceras y 404. Wrangler se instala aparte de las dependencias del sitio, con su propio lock y sin
ejecutar scripts de instalación.

**Excepción EX-034-TF, aprobada el 2026-12-30.** La regla es que Terraform administra Cloudflare. El provider 5.30.0
tiene 6 hallazgos HIGH con corrección disponible, así que usarlo exigiría otra aceptación en S-09. Se
crea **solo el proyecto de Pages** con Wrangler e importarlo a Terraform en Task035, que necesita ese
provider para el DNS. Si entonces sigue sin haber una versión limpia, decide el usuario.

## 5. Dirección provisional

`https://<nombre>.pages.dev`. Nombre elegido: `jeffersondavila` y, si está ocupado, `jeffersondavila-blog`. Es un
parámetro de la publicación, no un valor del código. No se puede cambiar después sin crear otro proyecto.

- Es pública. Lleva `noindex` para que los buscadores no la muestren.
- Cada publicación recibe además una dirección propia, también pública y con `noindex`. No puede leer la API.
- Todo `.dev` funciona solo por HTTPS en los navegadores. HSTS para el dominio propio es de Task035.

## 6. Variables y credenciales

| Dato | Dónde vive |
| --- | --- |
| `VITE_API_BASE_URL` | Se fija al construir. Queda visible en el sitio: no es un secreto |
| `VITE_SITE_BASE_URL` | Igual. Es la dirección provisional |
| Token de Cloudflare | Cifrado para el usuario de Windows, fuera de Git y del chat. Solo `Cloudflare Pages: Edit`, caduca a los 30 días |
| Identificador de la cuenta | Carpeta privada |

No se guarda ninguna variable en Cloudflare, porque allí no se construye nada.

## 7. Cabeceras

`_headers` se genera desde `security.config.ts`, igual que la configuración de nginx, y una prueba exige que
ambas coincidan.

| Ámbito | Cabeceras |
| --- | --- |
| Todo el sitio | CSP, `nosniff`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy` y revalidación de la caché |
| `/admin` y sus rutas | `noindex, nofollow` y `no-store` |
| `/assets/` | Caché de un año, inmutable |
| `*.pages.dev` | `noindex` |

Se retira `Access-Control-Allow-Origin: *`, que Pages añade por defecto.

## 8. 404 real

Cierra **B-016-3** para las rutas que no existen. `_redirects` enumera las rutas de la aplicación y lo demás
recibe `404.html` con código 404. Una prueba compara esa lista con el router.

Se ensayó el 2026-12-30 con el emulador de Wrangler 4.177.0 y un sitio sintético, sin cuenta: 23 rutas y 23
redirecciones para la barra final. Sin esas redirecciones, `/articulos/` daría 404 y hoy funciona.

**Límite:** `/articulos/<algo-que-no-existe>` seguirá respondiendo 200 con `noindex`, porque un servidor
de archivos no sabe qué artículos hay.

## 9. CORS y dirección del sitio

El CORS sigue solo en el backend (DH-033-3). Hay que actualizar dos variables de la Lambda:

| Variable | Hoy | Propuesta |
| --- | --- | --- |
| `BLOG_ADMIN_ALLOWED_ORIGINS` | Sin declarar | `https://<nombre>.pages.dev` |
| `BLOG_PUBLIC_SITE_BASE_URL` | `https://blog.invalid` | `https://<nombre>.pages.dev` |

La fase `actualizacion-lambda` del gate ya admite ambos cambios. Se propone hacerlos en la misma
actualización que lleve Pillow corregido, prevista para la 13.1.0 del 2027-01-02. Task035 los sustituirá por el dominio.

No se cambia `SameSite` para que el panel funcione antes: debilitaría la protección de la sesión.

## 10. Aviso por correo

Se mantiene la [propuesta de Task033](task033-api-gateway-design.md#61-aviso-por-correo-requisito-de-task034):
tópico `blog-prod-api-avisos`, publicación limitada a las dos alarmas y suscripción del usuario fuera de
Terraform. Se añade:

- **Una variable que declara si la API está abierta o cerrada.** Con ella, aplicar `terraform-api` no la reabre.
- **Plan esperado:** 2 altas (tópico y su política), 2 cambios (las alarmas) y 0 bajas.
- **Prueba:** se fuerza cada alarma con `set-alarm-state` y el usuario confirma que recibió los correos.

SNS figura en la lista de servicios del nivel gratuito de AWS. Que esta cuenta lo permita se confirma al crearlo.

## 11. Gate y costo

**Gate.** Fase nueva `aviso-api`, que solo admite el plan de §10, y otro uso de `actualizacion-lambda`. La
excepción de DH-033-14 se aprobó solo para Task033. Terraform y el provider siguen con 12 hallazgos sin
corregir, por lo que cada cambio en AWS necesita ampliar la excepción a Task034 o esperar versiones
corregidas, que no tienen fecha. Se amplía (DH-034-11) con los mismos
hallazgos y el vencimiento del 2027-01-31. Pillow no se incluye: se espera a su versión corregida. Terminada
Task033, la fase `api` vuelve a exigir cero hallazgos.

La excepción sirve para una sola actualización de la Lambda: el gate exige que el ZIP sustituido sea el de Task033.
La fase `api` admite ahora el grafo completo, con el tópico y su política, y la API cerrada.

| Partida nueva | USD al mes |
| --- | ---: |
| Cloudflare Pages, plan gratuito | 0.00 |
| SNS, hasta 1000 correos al mes; después, 2.00 por cada 100 000 | 0.00 |
| **Modelo total de AWS, sin cambios** | **33.51** |

El dominio es de Task035.

## 12. Orden, reversión y límites del laboratorio

1. **Implementación offline** en infra y frontend, con pruebas y Floci.
2. **Cloudflare.** Crear el proyecto y publicar. No depende de AWS y la API sigue cerrada.
3. **AWS**, con Pillow corregido y autorización de cada plan y apply: primero el aviso, después la Lambda.
4. **Validación** con la API abierta unos minutos: el sitio publicado puede leerla y otro origen no.
5. **Cierre.** La API queda cerrada.

| Situación | Acción |
| --- | --- |
| Publicación defectuosa | Volver a una publicación anterior con la orden `volver` del [runbook](../runbooks/task034-cloudflare-pages.md#a6-volver-a-una-publicación-anterior) |
| La primera publicación falla | Borrar el proyecto; se pierde el nombre |
| Token expuesto | Revocarlo en Cloudflare |
| Abuso o gasto | Cerrar la API, como en el [runbook](../runbooks/task033-api-gateway.md#7-cerrar-la-api-comprobarlo-y-reabrirla) |

Floci emula los tópicos y suscripciones de SNS. El correo, la evaluación de las alarmas y todo lo de Cloudflare
solo se demuestran en los servicios reales.

## 13. Decisiones aprobadas

**Aprobadas por el usuario el 2026-12-30.** Ninguna añade costo mensual.

| ID | Decisión | Aprobado | Alternativa descartada |
| --- | --- | --- | --- |
| DH-034-1 | Producto | Cloudflare Pages, plan gratuito | Workers, enmendando ADR-003 |
| DH-034-2 | Publicación | Subida directa con Wrangler | Integración con GitHub |
| DH-034-3 | Creación del proyecto | Wrangler, con EX-034-TF hasta Task035 | Terraform, aceptando 6 HIGH |
| DH-034-4 | Dirección provisional | `<nombre>.pages.dev` con `noindex` y sin panel; el nombre lo elige el usuario | Esperar al dominio |
| DH-034-5 | Variables y token | Las dos variables al construir; token de 30 días cifrado en local | — |
| DH-034-6 | Cabeceras | Las de nginx, desde la misma fuente, más `noindex` | — |
| DH-034-7 | 404 | Real para rutas inexistentes; 200 con `noindex` para contenido inexistente | 200 siempre, como hoy |
| DH-034-8 | CORS | Solo en el backend, junto con Pillow corregido | Esperar al dominio, sin prueba completa en esta tarea |
| DH-034-9 | Aviso por correo | SNS, con la variable de API cerrada | — |
| DH-034-10 | Estado de la API | Cerrada al terminar; permanente desde Task036 | Abrirla ya, con errores 500 y avisos constantes |
| DH-034-11 | Excepción del gate | Ampliarla a los dos cambios de Task034, sin Pillow y sin mover fechas | Esperar versiones corregidas |
| DH-034-12 | Commits | Commits y push normales en las ramas Task034, sin PR ni merge | Solo commits locales |

El usuario autorizó además crear el proyecto de Pages y publicar, solo si el commit está limpio y publicado, el CI
está en verde, `npm audit` da 0, no hay secretos en lo construido y el token solo tiene `Cloudflare Pages: Edit`.
Cada plan o apply en AWS se autoriza aparte.

## 14. Qué hace el usuario

**Ahora:** responder a las decisiones, elegir el nombre y crear la cuenta gratuita de Cloudflare, con el
correo verificado y doble factor. No hace falta añadir dominio ni tarjeta.

**Cuando se le pida:**

1. Crear el token y guardarlo con el comando que se le dará, sin pegarlo en el chat.
2. Renovar la sesión de AWS el día de los cambios.
3. Suscribir su correo, confirmarlo con el [comando del runbook](../runbooks/task034-cloudflare-pages.md#b4-suscribir-el-correo-y-probarlo), sin pulsar
   el enlace del mensaje, y confirmar que llegan las pruebas.

## 15. Fuentes

Consultadas el 2026-12-30.

- Cloudflare: [Pages](https://developers.cloudflare.com/pages/),
  [subida directa](https://developers.cloudflare.com/pages/get-started/direct-upload/),
  [límites](https://developers.cloudflare.com/pages/platform/limits/),
  [cabeceras](https://developers.cloudflare.com/pages/configuration/headers/),
  [redirecciones](https://developers.cloudflare.com/pages/configuration/redirects/),
  [404 y SPA](https://developers.cloudflare.com/pages/configuration/serving-pages/),
  [de Pages a Workers](https://developers.cloudflare.com/workers/static-assets/migration-guides/migrate-from-pages/),
  [CLI `cf`](https://developers.cloudflare.com/cf/wrangler/),
  [plan gratuito sin tarjeta](https://www.cloudflare.com/products/workers/),
  [provider 5.30.0](https://github.com/cloudflare/terraform-provider-cloudflare/releases/tag/v5.30.0).
- AWS: [correo con SNS](https://docs.aws.amazon.com/sns/latest/dg/sns-email-notifications.html),
  [servicios del nivel gratuito](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html)
  y Price List de Amazon SNS para us-east-2.
