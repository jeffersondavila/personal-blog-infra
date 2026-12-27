# Task032 — Diseño de Lambda

**Aprobado el 2026-12-27 (America/Guatemala).** Lambda opera en un root
independiente de API Gateway (DH-032-1), lee la credencial en SSM desde
dos AZ privadas (DH-032-2) y cuenta con evidencia productiva de conexiones
y permisos (DH-032-3). D-12 fija la configuración inicial y D-13 el techo
de USD 35 brutos mensuales.
[Evidencia y aprobación](../task-reports/TASK-032-report.md#23-aprobación-de-task032).

## 1. Diagnóstico y autoridad

Fuentes: PROJECT_INSTRUCTIONS, WORKFLOW, ROADMAP, STATUS, STAGE-10, arquitectura objetivo,
paridad, canónico RDS y su paquete de decisiones, open-decisions, security-boundaries,
ADR-003/006/010, fichas Task024/025/030/031, traspaso Task031 y runbooks de recuperación,
estado y administración privada. Las enmiendas de Task030/031 prevalecen sobre el diseño
de root único de Task025 y §12.2 original de Task029. D-24 modificada permite ejecutora
sin RC con exclusión SQL; **eso no elimina la necesidad de acotar la aplicación**.

La tabla documenta el diagnóstico previo al primer plan en AWS.
Los resultados de producción están en el [reporte](../task-reports/TASK-032-report.md#22-validación-final-de-task032).

| Pieza verificada en código | Situación al preparar el despliegue |
| --- | --- |
| `terraform/main.tf` | Tras DH-032-1 instancia parametros, registro, identidad y computo; API/stage/permiso son exclusivamente de `terraform-api` |
| `computo` | ZIP, hash, Python 3.12/x86_64 y VPC explícita. RC configurable, pendiente de aprobar y medir (D-12) |
| `identidad` | S3 y logs acotados, ENI para el servicio Lambda y denegación de esas APIs al runtime. IAM de SSM y KMS limitado por DH-032-2 |
| `parametros` | Usa `value`, no write-only; `ignore_changes` no evita almacenar el valor inicial; **no reutilizar para contraseñas** |
| `registro` | Grupo previo a Lambda con retención; producción candidata 14 días conforme a D-11; no alertamiento demostrado |
| `terraform-datos` | Owner exclusivo de red, RDS, credenciales, ejecutora y endpoint privado SSM. Publica referencias de red y SQL para consumo por variables |
| `terraform-medios` | Owner exclusivo del bucket; contrato nombre/ARN, medios privados y presigned según D-08 |
| Plantilla productiva de aplicación | Ohio. Requiere identidad, red, bucket y contrato SQL verificados. Arranque sintético demostrado y readback AWS pendiente |
| Backend SQL | SQLAlchemy y psycopg. Pool inicial 1+1, pre_ping y reciclado por versión de credencial. El driver recibe TLS verify-full y CA regional |
| `/health` y `/ready` | Health no usa dependencias; ready usa SQL con **NullPool separado**, timeout y ListObjectsV2 en S3. No necesita tablas del dominio |
| `S3Storage` | Credenciales del rol, firma SigV4 local; Put/Get/Head/Delete y sonda requieren S3. No retirar ListBucket: ready lo utiliza |
| Secretos runtime | SSM entrega solo la credencial de `blog_app` con TTL de 60 s y renovación cerrada ante error. La autenticación web conserva sesiones opacas |
| ZIP | CA regional fijada por SHA-256, 41 distribuciones, builds A/B idénticos y arranque aislado. TLS a RDS sigue pendiente de demostración en AWS |
| Logging | JSON, redacción y errores controlados existentes; falta inspección del resultado real en CloudWatch de la función desplegada |

**Diferencia de estado respecto de la documentación histórica:** el traspaso registra 39
recursos de datos y cuota Lambda 1000 al cierre. Las lecturas de Task032
quedaron documentadas tras la autorización correspondiente.
Task031 y Task031.1 siguen cerradas.

## 2. DH-032-1 — Separar cómputo y entrada HTTP

| Alternativa | Ventajas | Inconvenientes / consecuencia |
| --- | --- | --- |
| **Extraer solo `api_http` a `terraform-api`**, misma topología local/AWS | Ownership y permisos separados; Lambda se despliega sin entrada pública; patrón ya aceptado en medios/datos | Cuarto state y contrato de nombre/ARN de invocación de Lambda; adaptar orquestador, inventarios y recuperación |
| Un root con bandera de capacidad `habilitar_api=false`, igual en ambos destinos | Menos roots; activación futura en Task033 | Mismo lifecycle, riesgo de destroy al desactivar; cambio de direcciones a módulo indexado; fácil convertirlo en divergencia por entorno |
| Desplegar API con endpoint deshabilitado | Pocos cambios | Adelanta recursos de Task033 y mantiene acoplamiento; no satisface el alcance |
| `-target`, copia de módulos o dos states dueños de Lambda | Ninguna ventaja que justifique el contrato roto | Prohibidos |

**Se aprobó separar el root de API.** `terraform/` conserva cómputo, rol, logs y
configuración no secreta; `terraform-api/` llama al **mismo** módulo `api_http` y posee sus
cinco recursos, incluido `aws_lambda_permission`. Recibe nombre y ARN de invocación por
variables. No se extrae otro módulo de Lambda ni se usa `terraform_remote_state`.
Costo AWS por separar states: almacenamiento/solicitudes marginales; no servicio adicional.

Secuencia definida al aprobar (aplicada solo al ensayo local nuevo): inventariar states
local/productivo en su fase permitida; comprobar
que no existe Lambda/API productiva administrada. No asumirlo por una plantilla. Separar
llamadas/outputs; agregar topología de cuatro roots al laboratorio (medios → datos → aplicación
→ API; destrucción local inversa); revisar planes e identidad/ownership. Si hay API en un
state local operativo, conservarlo y preparar migración explícita, sin `state rm` ni recreación
automática. El ensayo aislado puede empezar con un state vacío. En AWS Task032
opera los roots de datos y aplicación. El despliegue del root API y sus
decisiones de stage, dominio y throttling pertenecen a Task033.

**Estado al 2026-11-04:** autorizado expresamente e implementado offline. El root nuevo
reutiliza el módulo original sin modificarlo; aplicación publica nombre, invoke ARN y
timeout. API valida coherencia de nombre/región/cuenta y limita su espera a 30 s o al
timeout de Lambda si es menor. Stage/rutas productivos continúan bajo Task033.

El laboratorio crea medios → datos → aplicación → API y destruye en orden inverso.
La invocación directa de Lambda precede a la creación de API. Un state antiguo que aún
contenga API en aplicación se rechaza y conserva para revisión; no se migra ni se elimina
automáticamente. El rollback de artefacto aplica solo aplicación; API se lee. Si API ya
se destruyó antes de una interrupción, el teardown puede continuar tras contrastar su
ausencia contra el destino y exigir state/outputs vacíos. El ensayo usa estados nuevos.

## 3. DH-032-2 — Entrega de `blog_app` preservando ausencia de secretos

**Aprobada el 2026-11-26 y validada en AWS.** El endpoint de interfaz
SSM pertenece al root de datos y usa DNS privado en dos AZ. El endpoint
admite solo al rol Lambda para el parámetro de `blog_app`. El rol usa el
ARN exacto a través de `aws:SourceVpce` y limita KMS por clave administrada,
servicio y contexto. El valor permanece en el runtime y llega directamente
al driver. El pool y la sonda reutilizan el mismo lector con TTL de 60 s y
reciclado por versión. PostgreSQL exige `verify-full` con la CA del ZIP.
El control `PRODUCTION_SECRET_ABSENT` conserva el alcance acordado.

Task031 custodia `blog_app`, `blog_migrate` y `blogadmin` en canales
separados. Su mecanismo write-only se conserva. El provider 6.72.0 carece
de un environment de Lambda write-only, por lo que Terraform recibe la
URL sin contraseña y la referencia al parámetro.

El endpoint agrega USD 14.60/mes a 730 h. El modelo de Task032 estima
USD 32.62 brutos en el escenario base con techo USD 35 y verificación
económica obligatoria antes de apply. [Modelo y operación](../runbooks/task032-primer-plan-lambda.md)
· [Comparación histórica](task032-sql-credentials-options.md).

## 4. Red, IAM y configuración

- Lambda: dos subredes privadas de datos y **solo sg-lambda**, sin IPv6/egress público;
  SQL:5432 a sg-rds, S3:443 a prefix list del gateway existente. Contratos transportados
  por el orquestador, verificando cuenta/región/VPC antes del plan autorizado.
- S3: mantener Get/Put/Delete en `medios/*` y ListBucket condicionado a `_readiness/*`;
  HeadObject usa GetObject. Presigned del navegador no pasa por el gateway: no añadir
  Deny global SourceVpce al bucket. Probar rechazo fuera del prefijo y firma real.
- ENI: permisos necesarios documentados por AWS, con denegación desde código usando
  `lambda:SourceFunctionArn` donde corresponda, sin impedir al servicio crear/reclamar ENI.
  Reutilizar patrón del ejecutor privado; comprobar alcance y seis acciones actuales.
- SSM sale por TCP/443 al SG del endpoint. `GetParameter` exige parámetro y
  endpoint exactos. Las denegaciones explícitas de KMS cierran otros usos de
  `Decrypt` con la clave administrada.
- Logs: CreateLogStream/PutLogEvents al grupo propio, creado previamente con 14 días.
  No SDK de CloudWatch desde runtime ni nuevo endpoint para stdout/stderr.
- Variables: APP_ENV=production, debug/echo false, JSON/INFO, proveedor s3, región us-east-2,
  bucket por contrato, sin endpoints SDK ni access keys, pool candidato 1+1. Origen público
  requerido por Settings aún necesita valor del entorno aprobado; no seleccionar dominio
  ni CORS de Task033/035 por inercia.

## 5. D-12 — Protocolo de medición y configuración inicial

La configuración inicial aprobada usa Python 3.12/x86_64, 512 MiB, 30 s,
concurrencia reservada de 20 y pool de 1 + 1. El límite efectivo de RDS
resultó de 79 conexiones y `blog_app` conserva su límite de rol de 89.
Task040 recibe la observación de 14 días de inactividad, la capacidad
intensiva y la calibración de la alarma de conexiones.
[D-12](open-decisions.md#d-12--límites-exactos-de-lambda).

En el protocolo de prueba, `RC × (pool_size + overflow) = 40` acota el pool.
`/ready` usa NullPool, pueden quedar entornos calientes sin invocación y coexistir versiones.
Como envolvente de ensayo inicial, contar hasta 20 conexiones de sondas además de las 40,
reservas administrativas y churn; medir sesiones activas/idle por usuario y proceso con
un observador autorizado, no conceder diagnóstico amplio al runtime. No justificar overflow
como si ready utilizara ese pool. Medir también pool1+0 antes de decidir.

| Ensayo | Datos a conservar | Salida / criterio |
| --- | --- | --- |
| Arranque frío y caliente | Init Duration, Duration, Billed Duration, Max Memory Used, errores; mínimo 30 muestras por condición con método de frío documentado | p50/p95/p99, sin mezclar poblaciones; memoria elegida por costo/latencia medidos |
| SQL | Tiempo de apertura TLS y SELECT 1 separado, sesiones activas/idle, max_connections/rol | Sin exceso del presupuesto ni agotamiento; distinguir latencia de consulta de RTT de red |
| S3 | Put/Head/Get/Delete de objeto sintético y firma presigned, tiempos/errores | Ruta real e IAM correctos; limpieza exacta de objetos autorizados |
| Concurrencia | Escalones 1/5/10/20, ventana acotada, métricas Lambda y RDS correlacionadas; ready con y sin carga | Sin too-many-connections; throttles explicados; stop ante presión de memoria/conexiones |
| Inactividad | Pool caliente, recycle1800 s, desconexión/reconexión; ventana real de 14 días para ENI | Registrar estado y primer fallo/reintento; no fingir evidencia con mock ni programar keepalive |
| Costo | Invocaciones, GB-s facturados incluido init aplicable, logs, solicitudes S3/KMS y endpoints | Bruto, crédito y desembolso separados; reevaluar al superar presupuesto |

Cuota: AWS requiere conservar 100 unidades sin reservar; verificar cuota disponible y reservas
de otras funciones. El antecedente de cuota1000 haría viable RC20 si no hay otras reservas
que lo impidan; no se afirma como hecho actual. Sin solicitud de aumento automática.
Stop inicial de ensayo si aparecen rechazos SQL, errores repetidos o conexiones ≥62
(criterio de reevaluación Proxy de Task029); no instalar Proxy por alcanzar un umbral.

Modelo reproducible de costo Lambda: solicitudes/1e6 × tarifa + GB-s × tarifa + logs/S3/red.
Con tarifa ilustrativa x86 de 0.0000166667 USD/GB-s y 0.20 USD/millón de solicitudes:
100 000 invocaciones × 0.5 GB × 0.2 s = 10 000 GB-s → **≈0.187 USD** bruto de cómputo y
solicitudes, antes de créditos/franquicias, logs y red. Son supuestos, no una medición.

## 6. DH-032-3 — Evidencia de tráfico real

| Alternativa | Qué demuestra | Límites / costo |
| --- | --- | --- |
| Readback de rutas/SG + probes SQL/S3 + logs de app | Configuración y éxito funcional | No observa cada flujo ni prueba por sí sola paso por gateway; costo marginal |
| Reachability Analyzer | Ruta posible según configuración | No genera tráfico de datos ni prueba TLS; tarifa por análisis, no elegir como evidencia única |
| **Flow Logs temporales acotados a ENI/subredes**, más probes/readback | Origen/destino/puerto/ACCEPT-REJECT y correlación temporal | No contenido ni prueba TLS; registros pueden faltar. Cargo por logs/ingesta, rol/destino/retención/limpieza propios |
| CloudTrail data events S3 | Operación y principal/endpoint cuando esté disponible | No cubre SQL ni todo el tráfico; requiere habilitación y costo extra |

**Evidencia aceptada para Task032.** Las lecturas de configuración y las
sondas productivas confirmaron el acceso a SSM, RDS y S3. Los controles
positivos y negativos de TLS se verificaron en el cliente y RDS. Una
captura de flujos de red requeriría un ensayo con autorización y
presupuesto propios.
[Resultados de producción](../task-reports/TASK-032-report.md#22-validación-final-de-task032).

## 7. Fuentes públicas consultadas

Consultadas el 2026-10-26 local; no APIs de la cuenta ni Price List autenticada. Código y
provider local siguen siendo autoridad para la versión fijada. Fuentes primarias:

- [Lambda en VPC: ENI, permisos e inactividad](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html).
- [Concurrencia reservada y reserva de 100](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html).
- [TLS y certificados de RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.SSL.html).
- [Endpoints de Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/setup-create-vpc.html).
- [Precios PrivateLink](https://aws.amazon.com/privatelink/pricing/).
- [Precios Lambda](https://aws.amazon.com/lambda/pricing/).
- [Alcance de VPC Flow Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html).

La evidencia de ejecución, sus límites y el inventario de cambios viven en el
[reporte de Task032](../task-reports/TASK-032-report.md).

## 8. Gates y primera autorización de plan

| Control | Operación que protege | Evidencia |
| --- | --- | --- |
| S-09 global | Auditoría y promoción de imágenes locales. Mantiene a Portainer con su vencimiento y resultado histórico. | Comparación global por defecto, con informes de todos los artefactos y el baseline íntegro. |
| S-09 del alcance soportado | CI del stack local que continúa en soporte. | `--alcance soportado` conserva los controles de los componentes activos. Portainer se retiró del soporte y su aceptación venció el 30 de noviembre de 2026 UTC. |
| Lambda offline contract en CI | Cambios al contrato de Lambda y sus guardas con fixtures. | Job independiente que conserva la cobertura de Infra quality. |
| Gate Lambda del expediente | Admisión de insumos de Lambda antes del plan, y revisión offline del plan guardado antes de considerar su apply. | ZIP reproducible y CA, dependencias y locks, Terraform y provider fijados, informes de vulnerabilidades ligados a cada artefacto, VPC, IAM, estado y plan. |

La [ejecución productiva](../task-reports/TASK-032-report.md#21-ejecución-productiva-de-task032)
registra los planes y autorizaciones de cada root.

El verificador se ejecuta desde la raíz con
`python -B -m scripts.lambda_gate.gate <expediente> --backend <árbol revisado> --sha256-revisado <huella>`.
El expediente contiene el ZIP, manifiesto, sidecar SHA-256, un ZIP reproducido, las dos
distribuciones Linux amd64 firmadas de HashiCorp, tres JSON Trivy y el JSON del runtime
de `pip-audit`. `evidencias.json` vincula los nombres exactos de `PAQUETE`, sus hashes,
las huellas de `huellas_fuente` y el sujeto y `NextUpdate` de DB de cada informe.
La huella revisada del manifiesto se entrega fuera del expediente. El modo
`--preplan` exige vigencia de las bases de escaneo. La comprobación de identidad
histórica no habilita un plan.

Para examinar un plan guardado, `--revision <carpeta> --sha256-revision <huella>`
exige `revision.json` con el hash del ZIP y las huellas de `plan.tfplan`,
`estado.tfstate` y `contrato.json`. En Linux amd64, el verificador extrae el CLI
oficial y carga el provider del espejo local con lock de solo lectura. Usa
`terraform show -json` en un directorio aislado. La salida se inspecciona en
memoria. El contrato registra la cuenta, Ohio, origen del sitio, medios, VPC,
dos AZ privadas, SG, rutas y reglas, RDS y el sobre provisional D-12. Debe provenir
de lecturas autorizadas de los roots propietarios y cotejarse con AWS.
El expediente fija la fase. `--fase red` admite solo las cuatro altas de SSM
con el estado administrado previo intacto. `--fase aplicacion` exige el readback
del endpoint y admite las cuatro altas de Lambda en estado inicial vacío.

La primera autorización real cubrió las lecturas del [runbook de Task032](../runbooks/task032-primer-plan-lambda.md#1-autoridades-y-lecturas-previas).
Con los contratos cotejados y escaneos vigentes, se revisan por separado el plan
de red y luego el de aplicación. Cada apply requiere autorización del binario
exacto y la estimación completa bajo USD 35.
[Formato JSON de Terraform](https://developer.hashicorp.com/terraform/internals/json-format).
