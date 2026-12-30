# TASK-033 — Desplegar API Gateway

| Campo | Valor |
| --- | --- |
| **Identificador / rama** | `Task/033-Desplegar-API-Gateway` |
| **Nombre** | Entrada HTTP pública del backend con API Gateway |
| **Etapa** | ETAPA 10 — Despliegue Cloud |
| **Estado** | **Aprobada** el 2026-12-29. Las tres fases están terminadas. La API existe en AWS, validada y **cerrada** |
| **Repositorios involucrados** | personal-blog-infra, personal-blog-backend y personal-blog-frontend |
| **Dependencias** | Task/032 aprobada |
| **Rama base** | `main` |
| **SHA base** | Infra `8dfe81b7ad57651544691c99376d491b74463dd0`<br>Backend `1e4796345215724c42716d7933443fb5b6b1dfbb`<br>Frontend `b97a007577afef97d603431a94e01822c01d5699`. Se creó sobre `7dce98aff239d61ae3ae15213d9a3f5ebf0fb8ce`; el 2026-12-28 se reaplicó sobre `72f73b5dab777d70732e31f9b0b5b09474157f8b` e integró `main` tras dos mantenimientos |
| **Fecha de inicio / actualización** | 2026-12-27 / 2026-12-29 (America/Guatemala) |

## 0. Preparación Git

| # | Comprobación | Resultado |
| --- | --- | --- |
| 1 | `main == origin/main` | Sí, tras `fetch --prune` y `pull --ff-only` |
| 2 | Árbol limpio antes de crear la rama | Sí, en los tres repositorios |
| 3 | Rama creada desde `main` | Sí. Infra en la fase 1; backend y frontend en la fase 2 |
| 4 | `HEAD == main` justo después de crearla | Sí, en los tres repositorios |

La rama no existía en `origin` en ninguno de los tres repositorios. Se publicó en los tres el
2026-12-28, con autorización del usuario y sin pull request.

## 1. Objetivo

Publicar el backend por HTTPS mediante API Gateway, con las rutas mínimas, límites de
peticiones, registro sin datos personales, alarmas y una reversión probada, dentro del máximo
de USD 35 brutos al mes.

## 2. Contexto

Task032 dejó la Lambda desplegada sin entrada pública y separó la API en su propio root,
`terraform-api`. Esta tarea completa ese root. Task034 publicará el frontend contra la API y
Task035 le dará dominio.

El usuario autorizó el 2026-12-27 **solo la fase offline**: primero el diseño y, tras aprobarlo
ese mismo día, la implementación con commits locales. El despliegue exigía versiones oficiales
corregidas de Terraform, del provider de AWS y de Pillow, y una autorización expresa.

El **2026-12-29** el usuario aceptó desplegar con los hallazgos conocidos de esas tres versiones y
autorizó los dos planes y sus applies, si se cumplen unas condiciones exactas
([diseño §15.1](../architecture/task033-api-gateway-design.md#151-decisiones-del-2026-12-29)). Se
cumplieron y se aplicaron ese día.

## 3. Dentro del alcance

**Fase 1, diseño.**

- [x] **H-033-1 — Propuesta y decisiones.** [Diseño](../architecture/task033-api-gateway-design.md)
  con 13 decisiones, aprobado el 2026-12-27 con cuatro precisiones.

**Fase 2, implementación offline.** Autorizada el 2026-12-27.

- [x] **H-033-2 — Módulo de Terraform** con pruebas simuladas.
- [x] **H-033-3 — Laboratorio Floci**: ciclo completo con el grafo nuevo.
- [x] **H-033-4 — Gate**: fases `api` y `actualizacion-lambda`, con sus pruebas.
- [x] **H-033-5 — [Runbook](../runbooks/task033-api-gateway.md)** de despliegue, validación y reversión.
- [x] **H-033-8 — Backend y frontend**: límite de imágenes de 4 MiB, pruebas de R-46 y prueba del
  login codificado.

**Fase 3, despliegue.** Autorizada el 2026-12-29, con las
[condiciones del runbook](../runbooks/task033-api-gateway.md#1-condiciones-de-entrada).

- [x] **H-033-9 — Excepción del gate** para 13 hallazgos conocidos, con sus pruebas y su registro como
  deuda.
- [x] **H-033-6 — Despliegue** de la Lambda actualizada y después de la API.
- [x] **H-033-7 — Validación en AWS y cierre técnico.** La API quedó cerrada
  ([reporte §14](../task-reports/TASK-033-report.md#14-despliegue-y-validación-en-aws)).

## 4. Fuera del alcance

- Cualquier plan o apply contra AWS y cualquier cambio en la Lambda desplegada durante las fases
  1 y 2.
- Modificar las aceptaciones temporales de S-09. La excepción para desplegar es otra decisión
  (DH-033-14).
- Dominio, certificado, DNS, HSTS y proxy de Cloudflare: Task035.
- Frontend publicado: Task034. Migraciones y contenido: Task036.
- El aviso por correo de las alarmas de la API: Task034. Aquí solo se registra el requisito y se
  propone cómo hacerlo.
- Avisos de RDS, calibración y pruebas de carga: Task040.
- Pillow: su actualización es un cambio aparte en el backend.
- Los contenedores habituales del usuario, sus volúmenes y `.env`.

## 5. Entregables

| Entregable | Repositorio | Ruta |
| --- | --- | --- |
| Diseño y decisiones | infra | [docs/architecture/task033-api-gateway-design.md](../architecture/task033-api-gateway-design.md) |
| Módulo y root de la API | infra | `terraform/modulos/api_http`, `terraform-api` |
| Laboratorio adaptado | infra | `scripts/laboratorio` |
| Fases nuevas del gate y excepción aprobada | infra | `scripts/lambda_gate`, `tests/lambda_gate` |
| Runbook de despliegue y reversión | infra | [docs/runbooks/task033-api-gateway.md](../runbooks/task033-api-gateway.md) |
| Reporte | infra | [docs/task-reports/TASK-033-report.md](../task-reports/TASK-033-report.md) |
| Consulta de versiones corregidas y cómo adoptarlas | infra | `scripts/security/versiones_corregidas.py`, [docs/runbooks/adoptar-versiones-corregidas.md](../runbooks/adoptar-versiones-corregidas.md) |
| Límite de imágenes, pruebas de R-46 y del login codificado | backend | `app/modules/media`, `tests` |
| Límite de imágenes con mensaje claro | frontend | `src/services/admin`, `src/features/admin`, `src/pages/admin` |

## 6. Criterios de aceptación

Fases 1 y 2, offline:

1. El usuario aprueba el diseño y las decisiones antes de que se implemente nada.
2. El módulo crea exactamente los recursos y valores aprobados, y rechaza límites omitidos o
   iguales a 0.
3. El laboratorio completa creación, idempotencia, drift, cierre y reapertura, retirada y
   reconstrucción, sin restos.
4. El gate bloquea cada desviación de las fases `api` y `actualizacion-lambda`, y también un
   hallazgo aceptado en S-09 que no esté en la excepción aprobada.
5. El runbook cubre despliegue, validación y reversión con comandos exactos.
6. La matriz de paridad distingue lo ensayado en Floci de lo que solo demuestra AWS.
7. Un login escrito con caracteres codificados sigue sujeto a D-09 en el backend.
8. El backend y el panel admiten una imagen de 4 MiB exactos y rechazan un byte más con un mensaje
   claro.

Fase 3, autorizada el 2026-12-29:

9. El gate termina con cero hallazgos fuera de la excepción aprobada antes de cada plan.
10. `/health` responde por HTTPS y las rutas cerradas no ejecutan la Lambda.
11. El límite de peticiones actúa y el registro contiene solo los campos aprobados.
12. El cierre y la reapertura se demuestran en AWS.
13. El costo observado se compara con el estimado. **Seguimiento** a los dos días del despliegue: no
    bloquea la aprobación ni se da por cumplido antes.

El 2026-12-29 el usuario cambió los criterios 9 y 13. El 4 se precisó en consecuencia: antes decía «un
hallazgo aceptado en S-09», sin excepción.

El [reporte §10](../task-reports/TASK-033-report.md#10-revisión-final) clasifica cada criterio con su
evidencia.

## 7. TDD / Plan test-first

La fase 1 no escribió código. La matriz siguiente es previa a la implementación y se aplica en la
fase 2. Los tres últimos casos siguen la
[estrategia de pruebas del backend](../project-management/BACKEND_TESTING_STRATEGY.md).

### 7.1 Comportamientos a construir

- La API publica cuatro rutas y rechaza el resto sin ejecutar la Lambda.
- El gate admite solo el plan exacto de cada fase nueva.
- El backend y el panel rechazan imágenes mayores de 4 MiB.

### 7.2 Matriz de casos

| Caso | Entrada | Resultado esperado | Capa |
| --- | --- | --- | --- |
| Rutas exactas | Plan simulado | Cuatro rutas y ninguna `$default` | Terraform |
| Límite omitido, 0 o negativo | Variables del root | Rechazo antes del plan | Terraform |
| CORS en el gateway | Plan simulado | Ningún `cors_configuration` | Terraform |
| Registro | Plan simulado | Solo los campos aprobados, sin IP, ruta concreta ni cabeceras | Terraform |
| Alarmas | Plan simulado | Dos, sin acciones y con los umbrales aprobados | Terraform |
| Ruta cerrada | `GET /ready`, `/docs`, `/openapi.json` y `/` | 404 sin ejecutar la Lambda | Laboratorio |
| Cierre y reapertura | Endpoint deshabilitado y habilitado | Deja de responder y después `/health` da 200 | Laboratorio |
| Propiedad de los recursos | Grupo de registro y alarmas de la API | Admitidos en `terraform-api` y rechazados en los demás roots | Laboratorio |
| Creación de la API | State con recursos, un alta de más, un límite distinto, IP en el registro, permiso amplio o Lambda con otro ZIP | Bloqueo con código identificable | Gate, fase `api` |
| Actualización de la Lambda | Reemplazo, cambio de memoria, red o rol, variable no aprobada o ZIP distinto | Bloqueo con código identificable | Gate, fase `actualizacion-lambda` |
| Hallazgo aceptado en S-09 | Informe con un HIGH que el baseline acepta y la excepción no | Bloqueo | Gate, requisitos comunes |
| Excepción del 2026-12-29 | Los 13 hallazgos exactos, en las dos fases y antes de su vencimiento | Admite y los imprime | Gate, excepción |
| Fuera de la excepción | Hallazgo nuevo, un dato distinto, otra fase, otro artefacto, vencida o retirada de S-09 | Bloqueo con código identificable | Gate, excepción |
| R-46 | Los siete casos del [diseño §7](../architecture/task033-api-gateway-design.md#7-r-46--saltos-de-proxy-de-confianza) | Los de esa tabla | Backend, integración |
| Login codificado | La ruta del login con caracteres codificados, en eventos de API Gateway | Comparte el contador de D-09 o responde 404 sin autenticar | Backend, integración |
| Imagen mayor de 4 MiB | 4 MiB y 4 MiB más 1 byte | La primera se admite y la segunda se rechaza con un mensaje claro | Backend y frontend |

### 7.3 Tests RED esperados

Cada caso de la matriz se escribe antes que su implementación. Con el código actual fallan las
rutas, porque existe `$default`; los límites, el registro y las alarmas, porque no existen; y las
dos fases, porque el gate no las conoce. R-46 ya se cumple: sus pruebas fijan el comportamiento.

### 7.4 Integración necesaria

Floci para el ciclo de Terraform y PostgreSQL real para R-46, siempre con contenedores propios y
efímeros.

### 7.5 Casos negativos y de seguridad

Los de la matriz marcados con rechazo o bloqueo.

### 7.6 Regresiones relevantes

Las pruebas actuales de `terraform-api`, del laboratorio, del gate y de seguridad. Las fases
`red`, `aplicacion` y `reparacion-iam` conservan su comportamiento.

## 8. Plan de validación

| Fase | Comprobación |
| --- | --- |
| 1 | Pruebas de R-46, cruce de rutas, tamaño de los eventos, respuesta sin tablas, enlaces y secretos |
| 2 | Formato, validación y pruebas de Terraform; pruebas del laboratorio y del gate; ciclo completo en Floci; regresión de seguridad |
| 3 | Gate con cero hallazgos fuera de la excepción, planes guardados, lectura posterior y validación por HTTPS |

## 9. Comandos de validación

Desde `C:\Users\jeffe\Downloads\Blog_Personal`, en PowerShell. Ninguno llama a AWS ni lee `.env`.

```powershell
$env:PYTHONUTF8 = '1'
$Terraform = '<ruta del terraform.exe 1.17.1 verificado>'

# infra: gate, laboratorio y root de la API
Push-Location personal-blog-infra
python -B -m unittest discover -s tests/lambda_gate
python -B -m unittest discover -s tests/laboratorio -p 'test_*.py'
& $Terraform -chdir=terraform-api init -backend=false -lockfile=readonly
& $Terraform -chdir=terraform-api validate
& $Terraform -chdir=terraform-api test
Pop-Location

# frontend
Push-Location personal-blog-frontend
npm run lint
npm run typecheck
npm run test:run
Pop-Location
```

El backend necesita PostgreSQL y MinIO de prueba, como explica la sección 10 de su `README.md`. Los
comandos de despliegue, validación y reversión están en el
[runbook](../runbooks/task033-api-gateway.md), que dice cuáles exigen autorización.

## 10. Evidencia esperada

- Fase 1: el diseño y los resultados de §15.
- Fase 2: el [reporte](../task-reports/TASK-033-report.md). Los guiones y las salidas completas se
  generaron en la carpeta ignorada `tmp/task033/`, que se retira al cerrar la tarea.
- Fase 3: planes, hashes y comprobaciones en AWS, en el
  [reporte §14](../task-reports/TASK-033-report.md#14-despliegue-y-validación-en-aws). Los planes, el
  state y las salidas completas quedan fuera de Git
  ([reporte §15](../task-reports/TASK-033-report.md#15-aprobación-de-task033)).

## 11. Riesgos

| # | Riesgo | Impacto | Mitigación |
| --- | --- | --- | --- |
| 1 | Abuso de la API que consume el presupuesto | Alto | Límites de peticiones, alarma de ritmo y cierre por comando. La API queda cerrada desde la validación hasta que Task034 tenga el aviso por correo |
| 2 | Se despliega con 13 hallazgos conocidos sin corregir | Medio. Ninguno se alcanza desde la API ([reporte §13](../task-reports/TASK-033-report.md#13-deuda-de-seguridad-aceptada)) | Excepción exacta y con vencimiento. Revisión el 2027-01-02 para Pillow y el 2027-01-15 para el resto |
| 3 | El plan gratuito termina el 2027-03-15 (**R-47**) | Cierre de la cuenta | Decidir la continuidad antes de desplegar cerca de esa fecha |
| 4 | Producción sin tablas hasta Task036 | Solo `/health` responde 200. Task034 verá errores 500 | Comprobado en AWS con `/health` y con `/ready` por invocación directa |
| 5 | El laboratorio no aplica límites ni genera el registro | Falsa confianza | Marcarlo como evidencia solo de AWS en la matriz de paridad |
| 6 | Un atacante agota el cupo del login | El propietario no puede entrar mientras dure | Límite separado del de las lecturas. Riesgo ya existente con el bloqueo de cuenta (**R-43**) |

## 12. Decisiones técnicas

DH-033-1 a DH-033-13, en el [diseño §15](../architecture/task033-api-gateway-design.md#15-decisiones-aprobadas).
**Aprobadas por el usuario el 2026-12-27**, con las precisiones A a D. DH-033-14 a DH-033-16, en el
[diseño §15.1](../architecture/task033-api-gateway-design.md#151-decisiones-del-2026-12-29), son del
2026-12-29. Ninguna cambia un ADR.

## 13. Documentación creada o actualizada

- Nuevos: esta ficha, el [diseño](../architecture/task033-api-gateway-design.md), el
  [runbook](../runbooks/task033-api-gateway.md), el
  [procedimiento para adoptar versiones corregidas](../runbooks/adoptar-versiones-corregidas.md) y el
  [reporte](../task-reports/TASK-033-report.md).
- Estado: [STATUS](../project-management/STATUS.md), [ROADMAP](../project-management/ROADMAP.md) y
  [STAGE-10](../stages/STAGE-10-cloud-deployment.md).
- Límite de 4 MiB: [contratos de API](../architecture/api-contracts.md),
  [fronteras de seguridad](../architecture/security-boundaries.md) y
  [modelo de contenido](../product/CONTENT_MODEL.md).
- CORS solo en el backend: [mapa local a nube](../architecture/local-to-cloud-mapping.md) y
  [entorno local](../runbooks/local-environment.md).
- Decisiones y arquitectura: [decisiones abiertas](../architecture/open-decisions.md),
  [arquitectura de producción](../architecture/target-production-architecture.md) y
  [paridad local](../architecture/aws-local-parity.md).
- Runbooks: el [índice](../runbooks/README.md) y la
  [retirada del laboratorio](../runbooks/deployment-destroy.md).

## 14. Archivos modificados

Además de los documentos de §13:

| Repositorio | Archivos | Acción |
| --- | --- | --- |
| infra | `terraform/modulos/api_http/*.tf`, `terraform-api/*.tf`, sus archivos de entorno y sus dos archivos de pruebas | Modificados. `grafo.tftest.hcl` es nuevo |
| infra | `terraform/entornos/`: valores de local y de producción | Modificados |
| infra | `scripts/laboratorio/{inventario,laboratorio,verificacion}.py` | Modificados |
| infra | `scripts/lambda_gate/{gate,plan}.py` | Modificados |
| infra | `scripts/lambda_gate/{actualizacion,api,excepcion}.py` | Creados |
| infra | `scripts/lambda_gate/cotejo.py` | Creado. Solo lee AWS, y se ejecuta al preparar el despliegue. CI ejecuta sus pruebas, no el comando |
| infra | `tests/laboratorio/test_frontera_de_la_api.py`, cinco archivos de pruebas en `tests/lambda_gate/` y un plan de ejemplo | Creados |
| infra | `tests/laboratorio/{drift_observado,test_drift_del_destino,test_separacion_api,test_topologia_de_roots}.py` | Modificados |
| infra | `scripts/security/versiones_corregidas.py` y sus pruebas en `tests/security/` | Creados. CI ejecuta las pruebas, que no usan la red, pero no el comando |
| backend | `app/modules/media/domain/validacion.py`, `app/shared/security/http.py` | Modificados: 4 MiB |
| backend | `app/lambda_handler.py`, `app/modules/media/application/administracion.py`, `tests/eventos_lambda.py` | Modificados: solo comentarios |
| backend | `tests/integration/test_acceso_detras_de_api_gateway.py` | Creado |
| backend | Tres archivos de pruebas de imágenes | Modificados |
| frontend | `src/pages/admin/MediaAdminPage.tsx`, `src/features/admin/errores.ts`, `src/services/admin/{media,index}.ts` | Modificados |
| frontend | `src/pages/admin/formularios.test.tsx` | Modificado |

## 15. Resultado de pruebas

**Fase 3, 2026-12-29, en AWS.** Detalle en el
[reporte §14](../task-reports/TASK-033-report.md#14-despliegue-y-validación-en-aws).

| Prueba | Resultado |
| --- | --- |
| Actualización de la Lambda | 0 altas, 1 cambio, 0 bajas. Segundo plan sin cambios |
| Creación de la API | 11 altas, 0 cambios, 0 bajas. Segundo plan sin cambios |
| Gate | Aprobado antes y después de cada plan, sin hallazgos fuera de la excepción |
| Rutas, TLS, límites, permiso, registro y alarma de 5xx | Como en el diseño |
| Cierre y reapertura | 404 cerrada y 200 abierta. **Quedó cerrada** |
| Costo real | En seguimiento, el 2026-12-31 |

**Fase 2, 2026-12-28, y excepción del gate, 2026-12-29.** Pasan todas las pruebas. Las cifras, los fallos iniciales y las
comprobaciones con defectos introducidos están en el
[reporte](../task-reports/TASK-033-report.md).

| Prueba | Resultado |
| --- | --- |
| Terraform de la API, con provider simulado | **20 aprobadas** |
| Gate | **89 aprobadas**. Con los informes reales, las dos fases admiten los 13 hallazgos de la excepción y ninguno más |
| Laboratorio | **383 aprobadas** en Linux |
| Ciclo completo en Floci | **Terminado con código 0** |
| Runbook | **28 de 28 bloques** ejecutados: 25 contra Floci y 3 aparte ([runbook §10](../runbooks/task033-api-gateway.md#10-qué-se-ha-probado-y-dónde)) |
| Backend, suite completa | **2044 aprobadas** |
| Frontend, suite completa | **716 aprobadas** |
| Pasos de CI reproducidos en local | **Pasan todos** en los tres repositorios |

**Fase 1, 2026-12-27.** En local, sobre una copia de `main` del backend y con PostgreSQL efímeros
propios. No hubo llamadas a la cuenta de AWS.

| Prueba | Resultado |
| --- | --- |
| R-46 de extremo a extremo, con las regresiones del límite de accesos y del handler | **26 aprobadas**: 7 nuevas y 19 existentes |
| R-46, pruebas unitarias y de contrato existentes | **68 aprobadas** |
| Rutas del backend frente a las propuestas | 58 operaciones: 51 publicadas y 7 cerradas |
| Backend con una base sin migraciones | `/health` 200, panel sin sesión 401, perfil, sitemap y login 500 |
| Tamaño del evento de una subida | 4 MiB cabe. El máximo exacto es 4,499 MiB |
| Limpieza | Contenedores y volúmenes idénticos antes y después |

## 16. Problemas encontrados

Los de la fase 2 están en el
[reporte §8](../task-reports/TASK-033-report.md#8-problemas-encontrados). Los de la fase 1:

- **STATUS describía mal R-46.** Decía que detrás de API Gateway el backend vería la dirección del
  proxy. No ocurre con Mangum, que entrega la dirección del cliente. Se añadió la precisión.
- **La comprobación de R-46 en AWS pasa a Task036.** El login necesita tablas que producción aún no
  tiene.
- **El módulo `registro` no sirve para la API.** Su nombre está fijado a `/aws/lambda/`. El grupo
  de acceso está en `api_http`.
- **La alarma de conexiones de RDS no puede activarse.** Su umbral es 100 y el máximo real es 79.
  Ya está asignada a Task040.
- **STATUS contaba 5 decisiones abiertas e incluía D-12**, que se resolvió con Task032. Desde el
  2026-12-28 indica 4, como el registro de [decisiones](../architecture/open-decisions.md).

## 17. Pasos de validación para el usuario

1. Leer el [reporte §14](../task-reports/TASK-033-report.md#14-despliegue-y-validación-en-aws) y la
   tabla de criterios de su [§10.2](../task-reports/TASK-033-report.md#102-criterios-de-aceptación).
2. Comprobar que la API sigue cerrada, con el
   [runbook §7](../runbooks/task033-api-gateway.md#7-cerrar-la-api-comprobarlo-y-reabrirla): el bloque
   de consola nueva y el de «Comprobar que quedó cerrada». Los dos solo leen.
3. Revisar los commits de la rama en los tres repositorios. Repetir, si se quiere, los comandos de §9.
4. En el entorno local, con las imágenes del backend y del frontend construidas desde estas ramas,
   subir una imagen de más de 4 MiB desde el panel y comprobar el aviso. Los contenedores se
   actualizan con `docker compose up -d --no-deps backend frontend`: sin `--no-deps`, Compose intenta
   recrear también PostgreSQL.

## 18. Deuda técnica pendiente

- **Los 13 hallazgos con los que se despliega**: Pillow vence el 2027-01-09; Terraform y el provider,
  el 2027-01-31. Riesgo, responsable y corrección en
  [STATUS](../project-management/STATUS.md#deuda-de-seguridad-de-task033). Se corrigen en ramas de
  mantenimiento, con este [procedimiento](../runbooks/adoptar-versiones-corregidas.md).
- **El costo real (criterio 13)**: el 2026-12-31, antes de las 18:00 de Guatemala
  ([reporte §14.5](../task-reports/TASK-033-report.md#145-qué-queda-por-medir)).
- La prueba de R-46 en AWS con accesos fallidos reales: Task036, cuando existan las tablas.
- Mientras la API esté cerrada, `terraform-api` no se aplica: su plan propone reabrirla.
- El aviso por correo que exige Task034, con su propuesta y su costo en el
  [diseño §6.1](../architecture/task033-api-gateway-design.md#61-aviso-por-correo-requisito-de-task034).
- El [runbook de retirada](../runbooks/deployment-destroy.md) conserva instrucciones de cuando el
  laboratorio tenía dos roots. Una nota indica qué cambia con cuatro.

## 19. Próxima tarea

`Task/034-Desplegar-Cloudflare-Pages` — publicar el frontend. No iniciada. Recibe un requisito del
usuario: un [aviso por correo](../architecture/task033-api-gateway-design.md#61-aviso-por-correo-requisito-de-task034)
que funcione antes de dejar la API abierta de forma permanente.

## 20. Aprobación

| Campo | Valor |
| --- | --- |
| **Fecha de aprobación** | 2026-12-29 (America/Guatemala) |
| **Aprobado por** | El usuario, con la expresión exacta |
| **Expresión de aprobación** | `approved: Task/033-Desplegar-API-Gateway` |

El [reporte §15](../task-reports/TASK-033-report.md#15-aprobación-de-task033) dice qué queda en seguimiento.
