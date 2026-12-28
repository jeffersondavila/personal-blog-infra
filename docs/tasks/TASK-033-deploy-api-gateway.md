# TASK-033 — Desplegar API Gateway

| Campo | Valor |
| --- | --- |
| **Identificador / rama** | `Task/033-Desplegar-API-Gateway` |
| **Nombre** | Entrada HTTP pública del backend con API Gateway |
| **Etapa** | ETAPA 10 — Despliegue Cloud |
| **Estado** | En progreso. Autorizada solo la fase offline. H-033-1 entregado como propuesta, pendiente de aprobación |
| **Repositorios involucrados** | personal-blog-infra. Backend y frontend solo si se aprueba DH-033-12 |
| **Dependencias** | Task/032 aprobada |
| **Rama base** | `main` |
| **SHA base** | Infra `8dfe81b7ad57651544691c99376d491b74463dd0` |
| **Fecha de inicio / actualización** | 2026-12-27 (America/Guatemala) |

## 0. Preparación Git

| # | Comprobación | Resultado |
| --- | --- | --- |
| 1 | `main == origin/main` | Sí, tras `fetch --prune` y `pull --ff-only` |
| 2 | Árbol limpio antes de crear la rama | Sí, en los tres repositorios |
| 3 | Rama creada desde `main` | Sí, solo en infra |
| 4 | `HEAD == main` justo después de crearla | Sí, `8dfe81b` |

La rama no existía en `origin`. Backend y frontend siguen en `main`, sin rama ni cambios.

## 1. Objetivo

Publicar el backend por HTTPS mediante API Gateway, con las rutas mínimas, límites de
peticiones, registro sin datos personales, alarmas y una reversión probada, dentro del máximo
de USD 35 brutos al mes.

## 2. Contexto

Task032 dejó la Lambda desplegada sin entrada pública y separó la API en su propio root,
`terraform-api`. Esta tarea completa ese root. Task034 publicará el frontend contra la API y
Task035 le dará dominio.

El usuario autorizó el 2026-12-27 **solo la fase offline**. El despliegue queda bloqueado hasta
que existan versiones oficiales corregidas de Terraform, del provider de AWS y de Pillow, y hasta
una autorización expresa.

## 3. Dentro del alcance

**Fase 1, diseño.**

- [ ] **H-033-1 — Propuesta y decisiones.** [Diseño](../architecture/task033-api-gateway-design.md)
  entregado con 13 decisiones. Pendiente de aprobación.

**Fase 2, implementación offline.** Solo después de aprobar H-033-1.

- [ ] **H-033-2 — Módulo de Terraform** con pruebas simuladas.
- [ ] **H-033-3 — Laboratorio Floci**: ciclo completo con el grafo nuevo.
- [ ] **H-033-4 — Gate**: fases `api` y `actualizacion-lambda`, con sus pruebas.
- [ ] **H-033-5 — Runbook** de despliegue y reversión.

**Fase 3, despliegue.** Bloqueada y sin autorizar.

- [ ] **H-033-6 — Despliegue** de la Lambda actualizada y después de la API.
- [ ] **H-033-7 — Validación en AWS y cierre técnico.**

## 4. Fuera del alcance

- Cualquier plan o apply contra AWS y cualquier cambio en la Lambda desplegada durante las fases
  1 y 2.
- Modificar las aceptaciones temporales de S-09 o usarlas para justificar un despliegue.
- Dominio, certificado, DNS, HSTS y proxy de Cloudflare: Task035.
- Frontend publicado: Task034. Migraciones y contenido: Task036.
- Avisos de alarmas, calibración y pruebas de carga: Task040.
- Los contenedores habituales del usuario, sus volúmenes y `.env`.

## 5. Entregables

| Entregable | Repositorio | Ruta |
| --- | --- | --- |
| Diseño y decisiones | infra | [docs/architecture/task033-api-gateway-design.md](../architecture/task033-api-gateway-design.md) |
| Módulo y root de la API | infra | `terraform/modulos/api_http`, `terraform-api` |
| Laboratorio adaptado | infra | `scripts/laboratorio` |
| Fases nuevas del gate | infra | `scripts/lambda_gate`, `tests/lambda_gate` |
| Runbook de despliegue y reversión | infra | `docs/runbooks` |
| Reporte | infra | `docs/task-reports/TASK-033-report.md` |
| Límite de imágenes y pruebas de R-46, si se aprueba DH-033-12 | backend y frontend | Por definir en la fase 2 |

## 6. Criterios de aceptación

Fases 1 y 2, offline:

1. El usuario aprueba el diseño y las decisiones antes de que se implemente nada.
2. El módulo crea exactamente los recursos y valores aprobados, y rechaza límites omitidos o
   iguales a 0.
3. El laboratorio completa creación, idempotencia, drift, cierre y reapertura, retirada y
   reconstrucción, sin restos.
4. El gate bloquea cada desviación de las fases `api` y `actualizacion-lambda`, y también un
   hallazgo aceptado en S-09.
5. El runbook cubre despliegue, validación y reversión con comandos exactos.
6. La matriz de paridad distingue lo ensayado en Floci de lo que solo demuestra AWS.

Fase 3, cuando se autorice:

7. El gate termina con cero hallazgos antes de cada plan.
8. `/health` responde por HTTPS y las rutas cerradas no ejecutan la Lambda.
9. El límite de peticiones actúa y el registro contiene solo los campos aprobados.
10. El cierre y la reapertura se demuestran en AWS.
11. El costo observado se compara con el estimado.

## 7. TDD / Plan test-first

La fase 1 no escribe código. La matriz siguiente es previa a la implementación y se aplica en la
fase 2. Si se aprueba DH-033-12, los dos últimos casos siguen la
[estrategia de pruebas del backend](../project-management/BACKEND_TESTING_STRATEGY.md).

### 7.1 Comportamientos a construir

- La API publica cuatro rutas y rechaza el resto sin ejecutar la Lambda.
- El gate admite solo el plan exacto de cada fase nueva.
- El backend y el panel rechazan imágenes mayores de 4 MiB, si se aprueba.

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
| Hallazgo aceptado en S-09 | Informe con un HIGH que el baseline acepta | Bloqueo | Gate, requisitos comunes |
| R-46 | Los siete casos del [diseño §7](../architecture/task033-api-gateway-design.md#7-r-46--saltos-de-proxy-de-confianza) | Los de esa tabla | Backend, integración |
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
| 3 | Gate con cero hallazgos, planes guardados, lectura posterior y validación por HTTPS |

## 9. Comandos de validación

Los de la fase 2 se fijarán con la implementación. Los de despliegue irán en el runbook. En la
fase 1 el usuario puede revisar los cambios con:

```powershell
git -C personal-blog-infra status --short
git -C personal-blog-infra diff
```

## 10. Evidencia esperada

Fase 1: este documento, el diseño y los resultados de §15. Los scripts y salidas están en la
carpeta ignorada `tmp/task033/fase1/`.

## 11. Riesgos

| # | Riesgo | Impacto | Mitigación |
| --- | --- | --- | --- |
| 1 | Abuso de la API que consume el presupuesto | Alto | Límites de peticiones, alarma de ritmo y cierre por comando. La API queda cerrada entre la validación y Task034 |
| 2 | Las versiones oficiales corregidas tardan | La tarea queda bloqueada | Fase 2 completa sin AWS. Revisión el 2027-01-02 para Pillow y el 2027-01-15 para el resto |
| 3 | El plan gratuito termina el 2027-03-15 (**R-47**) | Cierre de la cuenta | Decidir la continuidad antes de desplegar cerca de esa fecha |
| 4 | Producción sin tablas hasta Task036 | Solo `/health` responde 200. Task034 verá errores 500 | Validar con `/health` y con `/ready` por invocación directa |
| 5 | El laboratorio no aplica límites ni genera el registro | Falsa confianza | Marcarlo como evidencia solo de AWS en la matriz de paridad |
| 6 | Un atacante agota el cupo del login | El propietario no puede entrar mientras dure | Límite separado del de las lecturas. Riesgo ya existente con el bloqueo de cuenta (**R-43**) |

## 12. Decisiones técnicas

DH-033-1 a DH-033-13, en el [diseño §15](../architecture/task033-api-gateway-design.md#15-decisiones-pendientes).
Todas están en **Propuesta — pendiente de aprobación**. Ninguna cambia un ADR.

## 13. Documentación creada o actualizada

- Esta ficha y el [diseño](../architecture/task033-api-gateway-design.md): nuevos.
- [STATUS](../project-management/STATUS.md), [ROADMAP](../project-management/ROADMAP.md) y
  [STAGE-10](../stages/STAGE-10-cloud-deployment.md): inicio de la tarea. STATUS añade además la
  propuesta para R-46.

## 14. Archivos modificados

| Repositorio | Archivo | Acción |
| --- | --- | --- |
| infra | `docs/tasks/TASK-033-deploy-api-gateway.md` | Creado |
| infra | `docs/architecture/task033-api-gateway-design.md` | Creado |
| infra | `docs/project-management/STATUS.md` | Modificado |
| infra | `docs/project-management/ROADMAP.md` | Modificado |
| infra | `docs/stages/STAGE-10-cloud-deployment.md` | Modificado |

## 15. Resultado de pruebas

Fase 1, 2026-12-27. Todo se ejecutó en local, sobre una copia exportada de `main` del backend y con
PostgreSQL efímeros propios. No hubo llamadas a la cuenta de AWS.

| Prueba | Resultado |
| --- | --- |
| R-46 de extremo a extremo, con las regresiones del límite de accesos y del handler | **26 aprobadas**: 7 nuevas y 19 existentes |
| R-46, pruebas unitarias y de contrato existentes | **68 aprobadas** |
| Rutas del backend frente a las propuestas | 58 operaciones: 51 publicadas y 7 cerradas |
| Backend con una base sin migraciones | `/health` 200, panel sin sesión 401, perfil, sitemap y login 500 |
| Tamaño del evento de una subida | 4 MiB cabe. El máximo exacto es 4,499 MiB |
| Limpieza | Contenedores y volúmenes idénticos antes y después |

## 16. Problemas encontrados

- **STATUS describía mal R-46.** Decía que detrás de API Gateway el backend vería la dirección del
  proxy. No ocurre con Mangum, que entrega la dirección del cliente. Se añadió la precisión.
- **La comprobación de R-46 en AWS pasa a Task036.** El login necesita tablas que producción aún no
  tiene.
- **El módulo `registro` no sirve para la API.** Su nombre está fijado a `/aws/lambda/`. El grupo
  de acceso irá en `api_http`.
- **La alarma de conexiones de RDS no puede activarse.** Su umbral es 100 y el máximo real es 79.
  Ya está asignada a Task040.
- **STATUS cuenta 5 decisiones abiertas e incluye D-12**, que se resolvió con Task032. El registro
  de [decisiones](../architecture/open-decisions.md) indica 4. No se corrigió en esta fase.

## 17. Pasos de validación para el usuario

1. Leer el [diseño](../architecture/task033-api-gateway-design.md), sobre todo §4, §10, §13 y §15.
2. Responder a las 13 decisiones, todas a la vez o indicando cuáles cambian.

La aprobación del diseño autoriza la fase 2. No autoriza el despliegue ni equivale a aprobar la
tarea.

## 18. Deuda técnica pendiente

Ninguna nueva en la fase 1. Las actualizaciones de Terraform, del provider y de Pillow siguen en su
[mantenimiento](../architecture/s09-aceptaciones-temporales.md).

## 19. Próxima tarea

`Task/034-Desplegar-Cloudflare-Pages` — publicar el frontend. No iniciada.

## 20. Aprobación

| Campo | Valor |
| --- | --- |
| **Fecha de aprobación** | *(pendiente)* |
| **Aprobado por** | *(pendiente — solo el usuario)* |
| **Expresión de aprobación** | `approved: Task/033-Desplegar-API-Gateway` |
