# TASK-034 — Desplegar Cloudflare Pages

| Campo | Valor |
| --- | --- |
| **Identificador / rama** | `Task/034-Desplegar-Cloudflare-Pages` |
| **Nombre** | Publicación del frontend y aviso por correo de la API |
| **Etapa** | ETAPA 10 — Despliegue Cloud |
| **Estado** | En progreso. Implementación offline terminada. Falta publicar en Cloudflare, autorizado con condiciones; AWS sin autorizar |
| **Repositorios involucrados** | personal-blog-infra y personal-blog-frontend |
| **Dependencias** | Task/033 aprobada |
| **Rama base** | `main` |
| **SHA base** | Infra `856eb93b53acad4b62a0b59c66daccbe74c4bda6`. Frontend `f166ab7` |
| **Fecha de inicio / actualización** | 2026-12-30 (America/Guatemala) |

## 0. Preparación Git

| # | Comprobación | Resultado |
| --- | --- | --- |
| 1 | `main == origin/main` | Sí, tras `fetch --prune` y `pull --ff-only` |
| 2 | Árbol limpio antes de crear la rama | Sí |
| 3 | Rama creada desde `main` | Sí, en infra y, al empezar la fase 2, en frontend |
| 4 | `HEAD == main` justo después de crearla | Sí, `856eb93` y `f166ab7` |

## 1. Objetivo

Publicar el sitio en Cloudflare Pages en una dirección provisional y activar el aviso por correo de las
alarmas de la API, sin costo mensual adicional.

## 2. Contexto

Task033 dejó la API creada y cerrada. El usuario exige un aviso por correo que funcione antes de
abrirla de forma permanente. Task035 pondrá el dominio y Task036, las tablas y el contenido.

El usuario aprobó el diseño el 2026-12-30 y autorizó implementarlo offline y publicar en Cloudflare con las
[condiciones del diseño §13](../architecture/task034-cloudflare-pages-design.md#13-decisiones-aprobadas). No autorizó
ningún plan ni apply en AWS.

## 3. Dentro del alcance

**Fase 1, diseño.**

- [x] **H-034-1 — Propuesta y decisiones.** [Diseño](../architecture/task034-cloudflare-pages-design.md)
  con 12 decisiones, aprobado el 2026-12-30.

**Fase 2, implementación offline.** Autorizada el 2026-12-30.

- [x] **H-034-2 — Frontend:** cabeceras, redirecciones, 404 y comando de publicación.
- [x] **H-034-3 — Terraform y laboratorio:** aviso por correo y API declarada cerrada.
- [x] **H-034-4 — Gate:** fase `aviso-api` y excepción acotada a Task034.
- [x] **H-034-5 — Runbook** de publicación, aviso y reversión.

**Fase 3, despliegue.** Cloudflare, autorizado con condiciones. AWS, sin autorizar.

- [ ] **H-034-6 — Publicación en Cloudflare.**
- [ ] **H-034-7 — Cambios en AWS**, validación y cierre técnico.

## 4. Fuera del alcance

- Dominio, DNS, WAF, HSTS y acceso al panel desde el sitio publicado: Task035.
- Migraciones y contenido: Task036. Publicación automática: Task037.
- Avisos de RDS y calibración de alarmas: Task040.
- Vistas previas sociales por página (D-21).
- Modificar S-09 o sus aceptaciones.
- Los contenedores habituales del usuario, sus volúmenes, `.env`, secretos y respaldos.

## 5. Entregables

| Entregable | Repositorio | Ruta |
| --- | --- | --- |
| Diseño y decisiones | infra | [docs/architecture/task034-cloudflare-pages-design.md](../architecture/task034-cloudflare-pages-design.md) |
| Aviso por correo | infra | `terraform-api`, `terraform/modulos/api_http`, `scripts/laboratorio` |
| Fase nueva del gate | infra | `scripts/lambda_gate`, `tests/lambda_gate` |
| Runbook y reporte | infra | [Runbook](../runbooks/task034-cloudflare-pages.md) y [reporte](../task-reports/TASK-034-report.md) |
| Cabeceras, rutas y publicación | frontend | `pages.config.ts`, `security.config.ts`, `herramientas/publicar` |

## 6. Criterios de aceptación

1. El usuario aprueba las decisiones antes de que se implemente nada.
2. Las cabeceras de Pages y de nginx salen de la misma fuente y coinciden.
3. Las rutas de la aplicación responden 200 y las inexistentes, 404.
4. El gate bloquea cualquier plan distinto del aprobado para el aviso.
5. Aplicar `terraform-api` con la API declarada cerrada no la reabre.
6. El sitio responde en la dirección provisional con sus cabeceras y sin indexarse.
7. El sitio publicado puede leer la API y otro origen no.
8. El usuario recibe un correo de cada una de las dos alarmas.
9. La vuelta a una publicación anterior queda probada.
10. La API queda cerrada al terminar.

## 7. TDD / Plan test-first

La fase 1 no escribe código. La matriz es previa a la implementación.

| Caso | Entrada | Resultado esperado | Capa |
| --- | --- | --- | --- |
| Cabeceras equivalentes | Construcción con direcciones de prueba | Mismos valores en `_headers` y en nginx | Frontend |
| Direcciones no válidas | Variable ausente, HTTP o con ruta | La construcción falla | Frontend |
| Lista de rutas | Router y `_redirects` | Coinciden exactamente | Frontend |
| Barra final | `/articulos/` | Redirección a `/articulos` | Emulador de Pages |
| Ruta inexistente | `/no-existe`, `/articulos/a/b`, `/admin/no-existe` | 404 | Emulador de Pages |
| Aviso | Plan simulado | Un tópico, su política limitada y dos alarmas con acciones | Terraform |
| API cerrada | Variable en cerrada y API cerrada por comando | Ningún cambio en la API | Terraform y laboratorio |
| Plan desviado | Otro recurso, política amplia, reapertura o baja | Bloqueo con código identificable | Gate |
| Excepción | Hallazgo nuevo, distinto o vencido | Bloqueo | Gate |
| Regresión | Suites actuales de infra y frontend | Sin cambios de resultado | Ambos |

## 8. Plan de validación

| Fase | Comprobación |
| --- | --- |
| 1 | Enlaces, formato y secretos. Ensayo de rutas con el emulador |
| 2 | Pruebas de los dos repositorios, `npm audit`, ciclo en Floci y CI |
| 3 | Gate, planes guardados, comprobación desde fuera y correos recibidos |

## 9. Comandos de validación

```powershell
git -C personal-blog-infra status --short
git -C personal-blog-infra diff
```

## 10. Evidencia esperada

Fase 1: esta ficha, el diseño y los resultados de §15. Fase 2: [reporte](../task-reports/TASK-034-report.md).

## 11. Riesgos

| # | Riesgo | Impacto | Mitigación |
| --- | --- | --- | --- |
| 1 | Cloudflare orienta los sitios nuevos a Workers | Migración futura | Los archivos publicados sirven para ambos. Revisar antes de Task035 |
| 2 | Pillow 13.1.0 se retrasa más allá del 2027-01-09 | Los cambios en AWS esperan | La publicación en Cloudflare no depende de ellos |
| 3 | Terraform y el provider siguen sin corregir | El gate bloquea el aviso | DH-034-11 |
| 4 | Se filtra el token | Alguien publica en el sitio | Permiso mínimo, 30 días, cifrado y revocable |
| 5 | El sitio muestra errores hasta Task036 | Confusión de quien lo visite | `noindex` y dirección sin difundir |
| 6 | El plan gratuito de AWS termina el 2027-03-15 (**R-47**) | Cierre de la cuenta | Decidir su continuidad antes |

## 12. Decisiones técnicas

DH-034-1 a DH-034-12, en el [diseño §13](../architecture/task034-cloudflare-pages-design.md#13-decisiones-aprobadas),
**aprobadas el 2026-12-30**. DH-034-3 incluye la excepción temporal EX-034-TF.

## 13. Documentación creada o actualizada

Esta ficha, el diseño, el runbook y el reporte, nuevos. Actualizados: el runbook de la API, el procedimiento para adoptar
versiones, las aceptaciones de S-09 (solo una nota) y la paridad con AWS. [STATUS](../project-management/STATUS.md),
[ROADMAP](../project-management/ROADMAP.md) y [STAGE-10](../stages/STAGE-10-cloud-deployment.md), por el inicio.

## 14. Archivos modificados

| Repositorio | Archivo | Acción |
| --- | --- | --- |
| infra | `docs/tasks/TASK-034-deploy-cloudflare-pages.md` | Creado |
| infra | `docs/architecture/task034-cloudflare-pages-design.md` | Creado |
| infra | `docs/project-management/STATUS.md` | Modificado |
| infra | `docs/project-management/ROADMAP.md` | Modificado |
| infra | `docs/stages/STAGE-10-cloud-deployment.md` | Modificado |
| infra | `terraform/modulos/api_http`, `terraform-api` y sus pruebas | Modificado |
| infra | `scripts/laboratorio`, `tests/laboratorio` | Modificado |
| infra | `scripts/lambda_gate`, `tests/lambda_gate` | Modificado; `aviso.py` y sus pruebas, creados |
| infra | `docs/runbooks/task034-cloudflare-pages.md`, `docs/task-reports/TASK-034-report.md` | Creado |
| infra | `docs/runbooks`, `docs/architecture` (documentos de §13) | Modificado |
| frontend | `pages.config.ts` y pruebas, `herramientas/publicar` | Creado |
| frontend | `security.config.ts`, `vite.config.ts`, `Dockerfile`, `README.md`, configuración de TypeScript y ESLint | Modificado |

## 15. Resultado de pruebas

2026-12-30, en local y sin cuentas. Los de la fase 2 están en el [reporte §2 y §3](../task-reports/TASK-034-report.md#2-evidencia-test-first).

| Prueba | Resultado |
| --- | --- |
| Rutas en el emulador de Pages, con un sitio sintético | Conocidas 200, inexistentes 404, barra final 301 |
| Reglas necesarias | 46, de ellas 14 con parámetros. Los límites son 2000 y 100 |
| Provider de Cloudflare 5.30.0 con Trivy | 6 HIGH con corrección disponible |
| Wrangler 4.177.0 con `npm audit` | 0 avisos |

## 16. Problemas encontrados

- **La Lambda declara `https://blog.invalid` como dirección del sitio.** Se corrige con el CORS (DH-034-8).
- **La lista exacta de rutas rompía la barra final.** Se resuelve con redirecciones.
- **STAGE-10 asignaba el dominio a esta tarea.** ROADMAP lo asigna a Task035; se corrigió la fila.

## 17. Pasos de validación para el usuario

Se completan al terminar la fase 3.

## 18. Deuda técnica pendiente

EX-034-TF: el proyecto de Pages queda por importar a Terraform en Task035.

## 19. Próxima tarea

`Task/035-Configurar-DNS`. No iniciada.

## 20. Aprobación

| Campo | Valor |
| --- | --- |
| **Fecha de aprobación** | *(pendiente)* |
| **Aprobado por** | *(pendiente — solo el usuario)* |
| **Expresión de aprobación** | `approved: Task/034-Desplegar-Cloudflare-Pages` |
