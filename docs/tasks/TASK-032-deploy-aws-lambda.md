# TASK-032 — Desplegar AWS Lambda

| Campo | Valor |
| --- | --- |
| **Identificador / rama** | `Task/032-Desplegar-AWS-Lambda` |
| **Nombre** | Lambda FastAPI privada, integrada con RDS y S3 |
| **Etapa** | ETAPA 10 — Despliegue Cloud |
| **Estado** | Aprobada el 2026-12-27. H-032-1 a H-032-5 completados con la enmienda de alcance del 2026-12-06 |
| **Repositorios involucrados** | personal-blog-infra y personal-blog-backend; frontend sin cambios |
| **Dependencias** | Task/024, Task/025, Task/030 y Task/031 aprobadas |
| **Rama base** | `main` |
| **SHA base** | Infra `435cef7d51ff8afce0cb6eb427a56a347d073756`; backend `9692796a12bd03ae9e5d4994893317f57f136371` |
| **Fecha de inicio / actualización** | Inicio 2026-10-26. Actualización 2026-12-27 (America/Guatemala) |

## 0. Preparación Git

Observado al inicio, tras `fetch --prune origin`: infra ya tenía la rama solicitada,
limpia, HEAD = main = origin/main; dev = origin/dev en `d650f48`, con contenido idéntico
a main. No se recreó la rama ni se restauraron archivos. Task032 no existía en origin.
Backend y frontend estaban limpios en main. Backend requiere incluir y verificar la CA
en su empaquetador: se creó la misma rama desde main actualizado con `pull --ff-only`,
árbol limpio y HEAD = main comprobados. La autorización de ejecución permite
publicar las ramas Task032 para CI tras validar Lambda. El cierre formal y
la apertura de PR siguen el flujo de aprobación humana.

## 1. Objetivo

Desplegar el ZIP de FastAPI mediante los módulos existentes, con Lambda en las subredes
privadas y `sg-lambda`, SQL como `blog_app` con TLS verify-full, S3 privado por el gateway
existente, logs y privilegios mínimos. Medir D-12 antes de fijar capacidad productiva.

## 2. Contexto

[ROADMAP](../project-management/ROADMAP.md) y [STAGE-10](../stages/STAGE-10-cloud-deployment.md)
separan cómputo (032) de entrada HTTP (033). DH-032-1 ya separa sus roots. Son vigentes
ADR-010, D-23 y la enmienda multi-root de [paridad §4.1.1](../architecture/aws-local-parity.md#411-enmienda-de-task030--qué-prohíbe-exactamente-el-principio).
Los checkpoints de Task031 son evidencia histórica. DH-032-2 conserva su custodia y
habilita el arranque de Lambda con una referencia SSM y una URL SQL sin contraseña.

## 3. Dentro del alcance

- [x] Reconstrucción de contratos, inventario y planificación de esta primera iteración.
- [x] **H-032-1 — Diseño e implementación offline.** Ficha, TDD, CA fijada en ZIP, controles
  negativos, validaciones Terraform, diseño de ownership y secretos.
  DH-032-1 y DH-032-2 implementadas. ZIP reproducible y arranque sintético
  verificado, con guardas separadas para red y aplicación y ausencia de secretos
  validada offline. La conexión RDS, la vigencia de evidencia del preplan y el
  readback de IAM requieren la fase real.
- [x] **H-032-2 — Preparación y revisión productiva.** Lecturas AWS y presupuesto
  verificados. Gate Lambda vigente y guardas de los planes de red y aplicación
  aprobadas. [Reporte de ejecución](../task-reports/TASK-032-report.md#21-ejecución-productiva-de-task032).
- [x] **H-032-3 — Despliegue.** Los binarios guardados se aplicaron con
  cuatro altas en cada root. Se corrigió la política de arranque KMS con un
  plan exacto de una modificación. Readback de red, aplicación privada, ZIP
  y state validado. Convergencia AWS exit 0 en ambos roots.
- [x] **H-032-4 — Mediciones funcionales.** Pruebas productivas de SQL,
  TLS, SSM y S3 aprobadas. Sonda retirada, `/health` y `/ready` en
  HTTP 200, D-12 medida y presupuesto comprobado. Task040 recibe las
  mediciones prolongadas según la enmienda aprobada.
- [x] **H-032-5 — Cierre técnico.** Matriz, paridad, decisiones,
  evidencia de CI, limpieza y deuda de mantenimiento registradas.
  [Validación final](../task-reports/TASK-032-report.md#22-validación-final-de-task032).

**Autorización vigente.** H-032-1 cubre pruebas y laboratorio seguro. Las
descargas y consultas públicas oficiales para Trivy y `pip-audit` siguen
autorizadas. I12 e I13 cubrieron la publicación privada del OCI base I9 de
PostgreSQL en el destino y digest fijados, su lectura y reproducción local,
con la credencial existente. I13 autorizó la actualización mínima de Traefik
y la preparación del candidato reproducible de MinIO y `mc`. I14 autorizó su
publicación privada exacta, su identidad de S-09 y el gate offline de Lambda.
I15 cubre DH-032-2 offline, D-23, USD 35 brutos de D-13 con comprobación económica
previa a apply, y retiro operativo de Portainer.
I16 autorizó las lecturas AWS. I18 autorizó los plans y applies
condicionados. El 2026-12-06 se autorizó la sonda temporal, las
mediciones acotadas, su limpieza y la publicación de las ramas
afectadas para el cierre técnico. La aprobación formal sigue el
[WORKFLOW](../project-management/WORKFLOW.md).

## 4. Fuera del alcance

API Gateway/dominios/throttling (033), migraciones/administrador/datos reales (036),
automatización CI de despliegue (038/039), carga destructiva/DR/alertamiento RDS (040).
Quedan fuera NAT, RDS Proxy, Secrets Manager, una segunda Lambda, endpoints
adicionales al autorizado para SSM, keepalive programado y excepciones de seguridad.
No se reabren Task031 ni Task031.1. No se tocan sus backends generados ni states existentes.

## 5. Entregables

| Entregable | Repositorio | Ruta |
| --- | --- | --- |
| Ficha y matriz previa a implementar | infra | Este documento |
| Decisiones aprobadas y contratos de Lambda | infra | [Diseño](../architecture/task032-lambda-design.md) |
| Evidencia y archivos de la iteración | infra | [Reporte](../task-reports/TASK-032-report.md) |
| CA pública regional, integridad y negativos | backend | `app/certificates/`, `scripts/empaquetar_lambda.py`, `tests/unit/test_ca_del_paquete_lambda.py` |
| Validación de contrato del módulo cómputo | infra | `terraform/modulos/computo/variables.tf`, `terraform/tests/computo.tftest.hcl` |

## 6. Criterios de aceptación

**Enmienda de cierre aprobada el 2026-12-06.** Task032 exige los gates
del despliegue de Lambda. La promoción de imágenes locales conserva
S-09 y sus bloqueos. Los 14 HIGH locales quedan asignados a mantenimiento
posterior. La observación prolongada y la capacidad intensiva quedan
en Task040.

| Criterio | Evidencia de aceptación |
| --- | --- |
| Una definición y un state propietario por recurso | `terraform-datos` y `terraform` convergen en cero cambios. `terraform-api` conserva la topología probada en Floci y su alcance de Task033. |
| Lambda privada | Dos subredes, `sg-lambda`, acceso a SSM por interfaz y a S3 por gateway, sin NAT. Lectura real sin Function URL, API ni permiso público. |
| Custodia e IAM | D-06 comprobada, SecureString en versión 1, permisos acotados al contexto del endpoint y contraseña en memoria. Denegaciones efectivas de SSM y S3 fuera del alcance. |
| Identidad y permisos SQL | `blog_app` autenticado, cuatro privilegios DML por omisión en el catálogo, `SELECT` sintético y DDL rechazado con `42501`. Ausencia de la tabla de prueba comprobada después del rollback. |
| TLS y artefacto | `verify-full` con la CA regional fijada. Rechazos de CA y hostname ajenos y de la conexión sin TLS. CI reprodujo byte a byte el ZIP ya desplegado. |
| D-12 y D-13 | 33 muestras frías y 33 calientes. Configuración inicial aprobada, `max_connections = 79`, costo bajo USD 35 brutos y cuenta Free. |
| Aplicación y seguridad del despliegue | Invoke y S3 reales, gates Lambda y CI backend aprobados. El resultado de S-09 para imágenes locales conserva los hallazgos y el fallo publicado. |
| Evidencia, limpieza y regresión | Estados, CA, logs saneados, recursos temporales retirados, 2 000 pruebas de CI y regresiones focalizadas de la sonda. |

[Resultados y evidencia](../task-reports/TASK-032-report.md#22-validación-final-de-task032).

## 7. TDD / Plan test-first

### Iteración 3 — DH-032-1 aprobada para implementación offline

Autorización expresa del usuario al continuar Task032: extraer `api_http` a
`terraform-api`, reutilizando el módulo, con idéntica topología local/AWS. No autoriza
AWS ni inicia Task033. DH-032-2 sigue pendiente; D-23 y el backend SQL no cambian.

Matriz previa a implementar la separación:

| Caso | Resultado exigido |
| --- | --- |
| Plan de aplicación sin API | Ningún recurso/permiso de API ni Function URL; Lambda conserva su módulo |
| Root API | Solo módulo existente `api_http`; cinco recursos; recibe nombre/invoke ARN/timeout por variables |
| Contrato inválido | Rechazar ausencia, nombre/ARN/cuenta/región incoherentes y timeout inválido antes del plan |
| Ownership antiguo o intruso | Rechazar API dentro del state de aplicación y recursos de otros roots dentro de API; no migrar automáticamente |
| Orden y fallo | Medios→datos→aplicación→API; destrucción inversa; un fallo detiene los roots restantes |
| Operaciones de runbook | Crear/validar/rollback/recuperar/destruir conocen el root extra; rollback no aplica API |
| Lambda independiente | Invoke directo `/health` válido antes de crear API; rechazar FunctionError, status/body incorrectos |
| Regresión HTTP | Mismo módulo y camino API→Lambda, sin cambiar stage/rutas/dominios productivos |
| Ciclo local | Estados nuevos aislados; plan/apply, ownership, idempotencia, drift, destroy, reconstrucción y ausencia final |
| Custodia | Estados/backends existentes y evidencias previas intactos; sin `-target` ni remote_state |

Los tests anteriores que exigen exactamente tres roots se actualizan por este cambio de
requisito aprobado; se conservan sus controles negativos, confirmación y semántica de rollback.

La primera iteración modifica el empaquetador; no añade lector SSM ni lógica de dominio.
Se aplica igualmente RED → GREEN a sus controles. [Estrategia](../project-management/BACKEND_TESTING_STRATEGY.md).

### 7.1 Comportamientos a construir

Exigir una CA regional de procedencia conocida y bytes fijados tanto al construir como
al verificar un ZIP. Rechazar ausencia, alteración, clave privada y certificado de otra
región, aunque el checksum externo del ZIP se haya recalculado. Mantener el veto a otros PEM.
Terraform debe rechazar runtime/handler/arquitectura incompatibles y capacidad no entera
o fuera de los límites del servicio, sin fijar el dimensionamiento D-12.

### 7.2 Matriz de casos (previa a implementación)

| Caso | Entrada / precondición | Resultado esperado | Capa |
| --- | --- | --- | --- |
| CA válida | Bundle us-east-2 público, 3 raíces, SHA fijado | Aceptar y empacar | Artefacto |
| Ausente | ZIP sin CA aunque el layout FastAPI sea correcto | Rechazar | Artefacto |
| Alterada | Mismo nombre, bytes cambiados | Rechazar por integridad | Artefacto |
| Sustituida | Otra CA o clave privada bajo el nombre permitido | Rechazar, sin imprimir contenido | Seguridad |
| Verificación independiente | ZIP alterado y checksum/manifiesto recalculados | Rechazar por pin CA | Artefacto |
| PEM inesperado | Archivo adicional fuera de la lista cerrada | Rechazar como antes | Regresión |
| Módulo válido | Python 3.12, handler fijado, x86_64, enteros válidos | Plan simulado válido | Terraform |
| Módulo incompatible | Otro runtime/handler/arquitectura, memoria/timeout fraccional o fuera de rango | Error de variable | Terraform |
| Secreto efímero → environment | Provider fijado, valor sintético ephemeral | Terraform rechaza persistencia | Contrato offline |

### 7.3 Tests RED esperados

Los negativos de CA faltante/alterada fallarán porque hoy el empaquetador no la exige ni
valida bytes. El positivo de la nueva ruta fallará por el veto actual a PEM. Las pruebas
Terraform fallarán porque el módulo no valida estas entradas. Se conservará salida real.

### 7.4 Integración necesaria

Build Linux fijado, ejecución desde ZIP y dependencias binarias. PostgreSQL y MinIO
locales solo en destinos de prueba aislados. AWS es necesario para permisos efectivos,
TLS a RDS, ENI, cuotas y mediciones; Floci no demuestra esos controles.

### 7.5 Casos negativos y de seguridad

Además de CA/ZIP: TLS deshabilitado, CA incorrecta/ausente y hostname incorrecto; sin
credencial o credencial inválida; DDL denegado a blog_app; acceso a objetos fuera de
`medios/*`, a parámetros master/migrate y a EC2 desde código de función denegados.
La primera iteración prepara casos; no ejecuta estos negativos contra AWS.

### 7.6 Regresiones relevantes

Empaquetador Task024, aislamiento sin fuentes ni paquetes del host, handler v2, configuración,
TLS transportado por DSN, guardas del laboratorio y seguridad; S-09 permanece intacto.

## 8. Plan de validación

Validar incrementalmente: tests nuevos RED, implementación mínima GREEN, regresión afectada
y completa, lint/tipos; dos builds iguales, verificación y arranque aislado; Terraform
fmt/init sin backend/validate/test en copia aislada, esquema local y controles negativos;
gates Python existentes, Gitleaks y enlaces, `git diff --check`. Registrar omisiones/fallos.
El ciclo Floci requiere preservar estados/backends existentes: usar copia de trabajo y
estado de ensayo nuevo, o dejarlo pendiente con motivo si no se puede aislar con seguridad.

## 9. Comandos de validación

Desde backend: `python -m pytest tests/unit/test_ca_del_paquete_lambda.py -v -W error`;
`python scripts/empaquetar_lambda.py construir --destino lambda_package/task032/A`;
`python scripts/empaquetar_lambda.py verificar lambda_package/task032/A`.
Desde infra: `terraform fmt -check -recursive terraform`; en copia sin backend generado:
`terraform init -backend=false -input=false -lockfile=readonly`, `terraform validate`,
`terraform test`. El [reporte](../task-reports/TASK-032-report.md) registra los comandos
exactos ejecutados y la separación de las pruebas pendientes.

## 10. Evidencia esperada

Hashes de artefacto y CA; inventario de archivos; resultados RED/GREEN y regresión;
hashes de backends/states conservados. Posteriormente, planes/readback saneados,
percentiles, muestras, ventanas, concurrencia, errores y costos reales sin credenciales.

## 11. Riesgos

| Riesgo | Impacto | Mitigación |
| --- | --- | --- |
| Secreto en environment administrado por Terraform | State/plan contienen contraseña | Gate previo de diseño; no inyectar secretos |
| Grafo crea API prematuramente | Alcance y exposición | Aprobar separación antes de reestructurar |
| Sondas y pools retenidos superan presupuesto | Conexiones agotadas | Acotar concurrencia, pool y reservas según el límite efectivo de 79 conexiones de RDS |
| Costo real o inelegibilidad de PrivateLink | Presupuesto o despliegue inviables | Verificar elegibilidad y total bruto hasta USD 35 antes de apply |
| Laboratorio sobrescribe backend/state existentes | Pérdida de custodia | Copia aislada y hashes; nunca borrar estados |
| Sin tablas de aplicación hasta Task036 | Falsos fallos de pruebas funcionales | `/health`, `/ready` y SQL sin migración |

## 12. Decisiones técnicas

**DH-032-1 y DH-032-2 aprobadas y validadas.** Los roots de Lambda y API
son independientes. D-23 entrega la credencial de `blog_app` directamente
desde SSM y conserva la custodia de Task031. D-13 fija el techo de USD
35 brutos mensuales. D-12 se resolvió para la configuración inicial y
Task040 conserva las mediciones prolongadas. Las lecturas de configuración
y las sondas productivas aportaron la evidencia de tráfico de DH-032-3.
[Diseño](../architecture/task032-lambda-design.md).

## 13. Documentación creada o actualizada

Ficha, diseño, reporte de iteración, STATUS y ROADMAP. Se conserva la historia aprobada.

## 14. Archivos modificados

Inventario exacto en el [reporte](../task-reports/TASK-032-report.md), por repositorio.

## 15. Resultado de pruebas

Iteración de separación: **17 pruebas Terraform** en los dos roots afectados, **355 del
laboratorio** sin omisiones y **120 de seguridad** aprobadas. **Ciclo completo Floci exit 0**:
60 recursos en cuatro states, Lambda directa antes de API, HTTP, SDK, runtime, idempotencia,
drift, dos teardowns con ausencia en 14 categorías y reconstrucción con HTTP 200. Retirada
del emulador exit 0; los 12 archivos protegidos siguen intactos. Resultado final y límites
en [reporte §7](../task-reports/TASK-032-report.md#7-iteración-3--separación-autorizada-de-roots-2026-11-04).

Evidencia conservada de iteraciones previas en el [reporte §3](../task-reports/TASK-032-report.md#3-validaciones):
empaquetado **60 aprobadas/1 omitida**; backend inicial **1096 aprobadas/892 omitidas**;
Terraform **90 aprobadas** en seis roots; Python infra **1255 aprobadas/1 omitida**.
Dos ZIP reproducibles, arranque aislado y tres controles negativos válidos, sin repetir
builds al reanudar. Se conserva el RED anterior. Al reanudar se ejecutaron exclusivamente
los **890 casos omitidos por falta de PostgreSQL/MinIO: todos aprobados**, con servicios
efímeros propios; 1098 casos deseleccionados para no repetir evidencia válida. Persisten
las 2 limitaciones de Windows del backend y la omisión POSIX de infra. Esto no demuestra
TLS hacia RDS, IAM ni conectividad de Lambda en AWS.
Gitleaks infra: sin hallazgos. Backend: **exit 1 por dos fixtures históricas**, diagnóstico
cerrado y resultado fallido conservado, sin excepciones nuevas. No equivale a cierre de H-032-1.

Auditoría histórica de la iteración 4, del 2026-11-09: `pip-audit` 2.10.1 completó 41/41 versiones del lock de
ejecución y 61/61 del de desarrollo. Ambos gates fallaron por los mismos 39 avisos
únicos de Pillow 12.3.0 (5 críticos, 22 altos, 12 medios). Se conservan dependencias,
locks y baseline. Trivy encontró **28 accionables** en la imagen backend, todos
en Pillow, **11 nuevos** en el comparador S-09 de infra y **1 alto** en el gate
separado del provider AWS. El gate de seguridad sigue fallido.
[Resultados y remediación propuesta](../task-reports/TASK-032-report.md#8-iteración-4--auditoría-con-fuentes-públicas-2026-11-09).

Pillow 13.0.0 ya está aplicado al backend real en los cuatro archivos autorizados.
Los locks se generaron reproduciblemente y solo cambió Pillow. La igualdad por
hash de las 344 fuentes permite conservar la regresión completa de **1 987
aprobadas y 1 omitida por UTC**, las **283 específicas**, Ruff y mypy. El
empaquetador oficial verificó A/B desde el árbol real. Los ZIP son idénticos y
conservan el pin de la CA. La remediación y su evidencia se detallan en
[reporte §9.4](../task-reports/TASK-032-report.md#94-aplicación-al-backend-real-y-validación-recuperada-2026-11-10).
S-09 de infraestructura sigue pendiente por 11 hallazgos nuevos y uno del provider.
La revisión pública de Portainer programada para el **2026-11-06** se realizó
tardíamente el **2026-11-10**. Latest CE/LTS sigue en 2.45.3, con bloqueo de
`x/net` pendiente. El baseline conserva su fecha programada y la aceptación
temporal vence después del **2026-11-30 UTC**, sin modificación ni extensión.
La consulta de la API pública se reconfirmó el **2026-11-11**, con el mismo resultado.

Confirmación del backend real del **2026-11-10**: pip-audit exit 0 en los dos
locks. Trivy con base oficial renovada dio gate backend exit 0 y cero altos/críticos
corregibles en el ZIP. El inventario conserva los 187 residuales de imagen y el
medio de Mako del ZIP. Detalle en [reporte §9.6](../task-reports/TASK-032-report.md#96-confirmación-de-seguridad-del-backend-real-2026-11-10).

## 16. Problemas encontrados

Evaluación aislada de la iteración 6 completada el **2026-11-11** con Terraform **1.17.1** y
provider **6.72.0**: 28 gates y **99 pruebas** en los siete roots aprobados,
sin modificar expectativas. Los escaneos fechados del 10 de noviembre
en Linux/Windows dieron cero hallazgos. Los 38 schemas usados conservan
versiones y atributos existentes. Lambda sigue sin write-only y rechaza
valores efímeros en su environment. En esa evaluación los candidatos permanecieron
fuera del árbol principal y el ciclo Floci quedó pendiente.
[Resultados y alcance](../task-reports/TASK-032-report.md#10-iteración-6--evaluación-aislada-de-terraform-y-provider-2026-11-10).

La **iteración 7**, autorizada posteriormente, aplica esa pareja en los siete roots,
locks, lanzador, CI y guardas, sin cambios de módulos ni contratos. El árbol actual
aprobó 28 gates y 99 pruebas Terraform en copia aislada; Python: laboratorio 355,
datos 726 y bootstrap 12 aprobadas, OIDC 62 aprobadas y 1 omitida. En esa iteración
seguridad mantuvo 3 fallos y 1 error por la identidad antigua de Terraform en S-09.
Se preparó el diff exacto de seis metadatos para aprobación separada.
El replay histórico sigue bloqueado por nueve identidades nuevas de las otras
imágenes. Los resultados Trivy reutilizados son fechados y no equivalen a una
medición CVE actual. [Implementación y evidencia](../task-reports/TASK-032-report.md#11-iteración-7--actualización-coordinada-autorizada-2026-11-11).

**Iteración 8:** autorización exclusiva recibida y diff de identidad aplicado sin
alteraciones: solo seis campos de `terraform`. Coherencia S-09 exit 0 y **120/120
pruebas de seguridad aprobadas**, sin omisiones; los cuatro bloqueos de identidad
desaparecieron. Riesgos, aceptaciones, políticas y fechas permanecen intactos.
El replay de informes fechados conserva exit 1 por nueve hallazgos de otras imágenes.
La procedencia está documentada en el reporte y en la matriz de paridad versionada,
con sumas, fingerprints y URLs oficiales; no depende exclusivamente de `tmp/`.
[Resultados de identidad y diagnóstico](../task-reports/TASK-032-report.md#12-iteración-8--identidad-s-09-autorizada-y-diagnóstico-local-2026-11-11).

**Iteración 9:** autorización limitada a los tres hallazgos PostgreSQL local.
El candidato aislado conserva 17.11, los 45 paquetes y todos los pins previos;
solo actualiza musl/musl-utils a 1.2.6-r3 y zlib a 1.3.2-r1. Los tres HIGH se
eliminan y dos construcciones finales son idénticas byte a byte. La base Trivy
nueva también detecta 19 HIGH y 7 MEDIUM persistentes; el gate real PostgreSQL
permanece en exit 1. Al no superar `zero-tolerance`, no se promueve la receta
ni se reemplazan servicios/volúmenes habituales. El diff de receta queda preparado,
sin cambios al baseline ni aceptaciones. La consulta oficial de Portainer del
15 local/16 UTC conserva 2.45.3 y las dependencias afectadas, sin cambio de imagen.
[Candidato y bloqueos](../task-reports/TASK-032-report.md#13-iteración-9--candidato-aislado-postgresql-y-revisión-de-portainer-2026-11-15).
Pruebas funcionales: diez backend sin omisiones, SQL/hardening, dump custom,
restauración y persistencia. Se conservaron cinco diferencias textuales CHECK
y se comprobó su equivalencia semántica; no se declaró igualdad textual.
En la iteración 9 los 19 HIGH adicionales quedaron reservados para otra
autorización. La iteración 10 autorizó su evaluación aislada y la de libxml2.

**Iteración 10:** se recuperaron la restauración y el cierre funcional del
candidato con krb5-libs 1.22.3-r0 y libxslt 1.1.43-r4, conservando sus fallos
auxiliares. El candidato nuevo mantiene PostgreSQL 17.11, cambia únicamente
libxml2 a 2.13.9-r3 frente al control inmediato y obtiene **exit 0 / 0 accionables**
en el gate PostgreSQL con otra DB oficial. Builds reproducibles, 10 pruebas
backend, XML/XSLT, recuperación y persistencia aprobados. Se registran siete
MEDIUM, cuatro LOW y los cinco CHECK con diferencia textual y equivalencia
semántica. La receta portable queda propuesta para adopción con contexto OCI
verificado. El resultado de I9 permanece como evidencia histórica.

La consulta de Portainer del 24 identifica 2.45.4 LTS. La comparación del 22
con 2.45.3 y el ensayo sintético de rollback conservan su fecha. Los tres CVE
pendientes siguen presentes en el inventario y el bloqueo global permanece.
La propuesta de pausa temporal exige autorización. El vencimiento sigue siendo
el 30 de noviembre de 2026 UTC inclusive.
[Resultados y pendientes de la iteración 10](../task-reports/TASK-032-report.md#14-iteración-10--evaluación-aislada-de-postgresql-y-portainer-2026-11-24).

**Iteración 11:** el usuario autorizó adoptar la receta I10 y pausar Portainer
como acciones independientes. Compose consume el digest exacto y CI ejecuta
la construcción verificada compartida. La reconstrucción Ubuntu 24.04 desde
un directorio limpio reprodujo el hash de I10. Docker Desktop arrancó el OCI
en un proyecto sintético con health y SQL correctos. El S-09 de PostgreSQL dio
**exit 0 y cero accionables** utilizando el informe I10 verificado. Queda por
autorizar la publicación privada de la base I9 y comprobar la lectura
autenticada en CI. Portainer 2.45.1 está detenido y conserva su contenedor,
imagen y volumen. Su pin 2.45.3 sigue bajo S-09 con el vencimiento intacto. Se
verificó la salud del blog y la integridad de los archivos protegidos.
[Resultados de I11](../task-reports/TASK-032-report.md#15-iteración-11--adopción-postgresql-y-pausa-portainer-2026-11-24).

**Continuación del 25 de noviembre.** Los tres APK tienen atributos binarios
explícitos y conservan sus SHA-256. Se documentaron el destino, el costo y la
lectura de vuelta con permisos mínimos. La única autorización nueva de esta
integración PostgreSQL es la publicación privada de la base I9. La ejecución
alojada de CI se comprobará cuando el workflow llegue a GitHub por el flujo
habitual autorizado. Se verificó el perfil `admin` y se mantuvo el Compose
vigente. [Cierre de I11](../task-reports/TASK-032-report.md#154-continuación-del-25-de-noviembre).

**Iteración 12.** Se autorizó publicar la versión exacta del OCI base I9 en
GHCR privada y se aplicó el perfil optativo de Portainer. Se verificaron el SHA-256
del tar original, el manifiesto, la configuración y todos sus blobs. Las
credenciales disponibles exceden el alcance mínimo de publicación y falta la
autenticación requerida para transferir, leer y construir desde GHCR. El
perfil `admin` se conserva y CI valida ambos perfiles. Portainer continúa
detenido y su pin y vencimiento permanecen en S-09.
[Continuación de I12](../task-reports/TASK-032-report.md#16-iteración-12--perfil-portainer-y-publicación-postgresql).

Registro documental completado el **15 de noviembre**, reutilizando las evidencias
del 11 local/12 UTC: no se repitieron las 120 pruebas ni Floci. Baseline idéntico
al diff autorizado; solo cinco documentos se completaron en esta continuación.
El orden propuesto de los nueve hallazgos locales comienza por los tres backports
de PostgreSQL; Portainer requiere revisión prioritaria en paralelo, sin extender
su aceptación. [Registro de continuación](../task-reports/TASK-032-report.md#126-continuación-documental-del-15-de-noviembre).

El ciclo Floci nuevo terminó en **exit 1** por timeout de Invoke al reconstruir
Lambda (cliente 30 s; health 200 tardío tras unos 33 s). Creación, contratos,
HTTP, idempotencia, drift y primer destroy con ausencia aprobaron antes del fallo.
La recuperación separada dio **exit 0** con Lambda/HTTP 200 y segundo destroy con
ausencia en 14 categorías. Retirada exit 0, cuatro states vacíos y siete contenedores
habituales intactos. No se alteraron timeouts ni se declaró verde el ciclo original.
La estabilidad local quedó pendiente en ese ensayo. La sonda acotada de I14
registró cinco respuestas antes del límite, con el timeout de Lambda intacto.

La revisión posterior de los logs identifica transporte Invoke 30 s frente a
arranques locales de 27,963 a 33,077 s; el camino HTTP del ciclo tiene 120 s por
intento. Las muestras y la recuperación no demuestran un valor estable ni la causa
interna de la demora. No se alteraron límites ni se repitió el ciclo en la iteración 8.

DH-032-1 separó los roots. Las pruebas de schema rechazaron valores efímeros en
`environment.variables` con AWS Provider 6.70.0 y 6.72.0. DH-032-2 resolvió la
entrega SQL mediante un ARN y lectura en runtime. La CA se fija y verifica
por hash desde el ZIP.
Gitleaks detecta dos falsos positivos preexistentes de redacción (Task017/018, documentados
en Task021); no se cambian controles para obtener exit 0. Cuota vigente y demás controles
AWS aún no consultables bajo esta autorización.

## 17. Referencias de validación

La matriz de esta ficha documenta los criterios aceptados. El reporte
recoge los [resultados de AWS, CI y seguridad](../task-reports/TASK-032-report.md#22-validación-final-de-task032).

## 18. Deuda técnica pendiente

- **Task040.** Observación de 14 días de inactividad, capacidad intensiva
  y calibración de la alarma de conexiones tras medir 79 como límite de
  RDS. [D-12](../architecture/open-decisions.md#d-12--límites-exactos-de-lambda).
- **Infraestructura local.** PostgreSQL y Traefik conservan 10 y 4 HIGH
  respectivamente. S-09 mantiene el bloqueo de promoción y el
  historial de Portainer retirado.
  [Seguimiento de mantenimiento](../architecture/task032-infra-security-remediation.md#mantenimiento-pendiente-de-postgresql-y-traefik-locales).

## 19. Próxima tarea

Task/033 — API Gateway, solo tras aprobar y cerrar Task032. No iniciada.

## 20. Aprobación

El 2026-12-27 (America/Guatemala) el usuario emitió
`approved: Task/032-Desplegar-AWS-Lambda` según [WORKFLOW](../project-management/WORKFLOW.md).
[Registro de aprobación](../task-reports/TASK-032-report.md#23-aprobación-de-task032).
