# TASK-032 — Despliegue de Lambda

**2026-12-27 (America/Guatemala). Task032 Aprobada.** Las secciones 21 y
22 reúnen el despliegue en AWS, la validación productiva y sus límites.
Las secciones 1 a 20 conservan las evidencias previas.
[Aprobación](#23-aprobación-de-task032) ·
[Ficha y fases](../tasks/TASK-032-deploy-aws-lambda.md) ·
[Primera revisión en AWS](../runbooks/task032-primer-plan-lambda.md).

## 1. Estado verificado y alcance

Infra: rama existente `Task/032-Desplegar-AWS-Lambda`, limpia en
`435cef7d51ff8afce0cb6eb427a56a347d073756`, igual a main/origin/main después de fetch.
Dev/origin/dev: `d650f48379c8a19f99dee99b377f2f3f587727b8`; diff main/dev vacío.
Sin rama Task032 remota. No se recreó rama de infra ni se restauró trabajo.

Backend comenzó limpio en main `9692796a12bd03ae9e5d4994893317f57f136371`; tras confirmar
la necesidad del bundle en su empaquetador se creó la misma rama Task desde main actualizado
y limpio, verificando HEAD = main. Frontend permanece limpio en main `7dce98a`.
Estos son hechos observados al inicio, no afirmaciones de estado remoto perpetuo.

La sesión inicial comenzó el 2026-10-26 local; las entradas históricas de Task031.1 usan
2026-10-27 UTC. Al reanudar se comprobó `git status`, ramas y diffs: ningún cambio ajeno
a Task032 en los entregables. No se restauraron ni eliminaron archivos preexistentes.
STATUS conserva esas entradas como historia y sus filas vigentes reflejan Task032 en progreso.

No hubo consultas a APIs de la cuenta AWS, plan productivo, apply/destroy/refresh productivo,
lectura o cambio de secretos reales, PITR, publicaciones, commits, push, merge ni PR.
Solo se consultó documentación pública de proveedores, código, esquema local y pruebas.

## 2. Implementación y evidencia test-first

### 2.1 CA del ZIP (backend)

Matriz escrita antes de implementar en la ficha §7. Se reutiliza el empaquetador de Task024.
El bundle público de us-east-2 proviene byte a byte del ya versionado en infra Task031;
SHA-256 `d46e1bdfda05c8e7644e50930806a19b139a222542bf0348082fb59ece2b5fa5`.
Tiene tres raíces regionales y ninguna clave privada. README documenta origen oficial,
procedencia local, ruta Lambda y procedimiento de actualización.

Se exige presencia y hash en construcción **y leyendo el ZIP**. Una CA falsa, truncada,
de otra región o una clave privada bajo ese nombre falla incluso recalculando checksum
y manifiesto. El veto general a PEM/material de clave permanece; solo se identifica el
asset público exacto requerido por D-23 y fijado por hash. No es una excepción de riesgo.

- **RED:** 8 fallos esperados y 4 controles existentes aprobados: ausencia no rechazada,
  ruta pública aún prohibida y bytes sin verificación. Evidencia local `tmp/task032/backend-ca-red.log`.
  Se definió una interfaz vacía para la comprobación de bytes antes de GREEN, evitando
  usar un ImportError como evidencia. No se modificaron expectativas para acomodar un defecto.
- **GREEN:** suite nueva y empaquetado existente: 60 aprobadas, 1 omitida por privilegio
  Windows para symlinks. La fixture de layout existente añade la CA porque D-23 amplía
  legítimamente el contrato; no se relaja ningún negativo.
- **Refactor:** la comprobación de bytes se extrajo a `verificar_ca_rds`, llamada en ambos
  caminos, independiente del chequeo de binarios. Sin cambios de negocio o de acceso SQL/S3.

### 2.2 Terraform

El módulo `computo` valida handler, Python3.12/x86_64 y memoria/timeout enteros dentro de
los límites del servicio. No fija valores definitivos D-12 ni introduce VPC, RC o secretos
todavía. CI ejecuta sus planes con proveedor simulado.

- **RED:** el plan de control pasó y `runtime_incompatible` falló con `Missing expected
  failure`: el módulo aceptaba python3.13. Terraform detuvo los otros 6 runs.
- Schema local fijado **AWS 6.70.0**: `environment.variables` es `optional map(string)`,
  **sin write_only**. Se conserva resumen local en `tmp/task032/lambda-schema.json`.
- Prueba de contrato adicional: configuración sintética sensible ordinaria valida;
  convertirla en ephemeral debe ser rechazado por Terraform. No usa valores reales.

## 3. Validaciones

Los logs de ensayo están en `tmp/task032/` (ignorados); los artefactos en
`personal-blog-backend/lambda_package/task032/`. No se publican. Se recuperó el exit 0
del runner interrumpido, incluidos operador-datos, las cinco suites Python y Compose.
No se repitieron builds ni suites que ya tenían evidencia válida.

### 3.1 Evidencia conservada y contrastada al reanudar

| Validación efectivamente ejecutada | Resultado | Evidencia local |
| --- | --- | --- |
| Empaquetado, suite nueva y existente, `pytest -W error` | **60 passed, 1 skipped** (symlink sin privilegio en Windows) | `backend-ca-green.log` |
| Backend completo, `pytest -q -W error` | **1096 passed, 892 skipped**, 303.72 s | `backend-full.log` |
| Ruff lint y formato; mypy | Sin errores; 327 archivos de formato y 320 fuentes de tipos | Salida de la sesión inicial; no se conservó log separado |
| Builds Linux A/B; `comparar A B`; `verificar A` | ZIP y manifiesto reproducibles; verificación aprobada | `build-A.log`, `build-B.log`, artefactos A/B; comparar/verificar en salida inicial |
| `ejecutar-aislado A` | Handler `/health` 200; Argon2, Pillow y psycopg binario; `-I -S -W error` | `isolated.log` |
| `control-negativo A` | **3 controles**: el modo permeable toma la dependencia externa, el aislado la rechaza | `isolation-negative.log` |
| Seis roots: fmt, init sin backend y lock readonly, validate, test | **24 comandos con exit 0; 90 pruebas**: aplicación 8, medios 7, datos 54, state 5, OIDC 9, operador 7 | `gates-*-{fmt,init,validate,test}.log` |
| Python infra: OIDC, estado, datos, laboratorio, seguridad | **1256 casos: 1255 aprobados, 1 omitido**; desglose 62/12/725/337/120, OIDC omite permisos POSIX en Windows | `python-*.log` |
| Contratos nuevos de secretos Lambda | **2 aprobados**, incluidos en las 337 del laboratorio; schema sin write-only y rechazo de ephemeral | `python-laboratorio.log`, `lambda-schema.json` |
| Compose laboratorio, `config --quiet` | Exit 0, recuperado del runner | `compose-lab.log` |

ZIP A = B: SHA-256
`073f19031eee83a374d402c3b51fe508c4192883b3311b2fd39d9514d82d25b3`;
**3977 archivos, 41 distribuciones, 43 297 550 bytes comprimidos y 114 112 232 descomprimidos**.
Construido con Linux x86_64, Python 3.12.14 y glibc 2.34 del runtime fijado.

`evidence_integrity.py` cotejó los **344 archivos** del backend contra el export usado por
seguridad y los **108 archivos** de Terraform/bootstrap contra las copias de los ensayos:
ninguna diferencia. También comprobó los hashes actuales de A/B y la igualdad byte a byte
de la CA con su fuente de infra. Resultado en `evidence-integrity.json`, con hashes de
empaquetador, locks y tests. Así se conserva la validez de esas evidencias sin reconstruir.

### 3.2 Gitleaks: causa del código 1 y resolución del diagnóstico

El runner inicial se detuvo en `personal-blog-backend-gitleaks-dir` porque esperaba exit 0.
Su salida real decía **`leaks found: 2`**. Se repitió solo ese escaneo fallido con
`--redact=100 --report-format json`, sin imprimir valores, para identificar los hallazgos:

| Regla | Archivo backend | Línea | Origen histórico |
| --- | --- | --- | --- |
| `generic-api-key` | `tests/test_endurecimiento_redaccion.py` | 14 | `deb4977` (Task018) |
| `generic-api-key` | `tests/test_logging_redaccion.py` | 319 | `0210d1e` (Task017) |

Coinciden exactamente con los **dos falsos positivos demostrados** en
[Task021 §K](TASK-021-report.md#k-auditoría-histórica-de-backend-y-frontend--solo-lectura):
literales sintéticos de pruebas de redacción. Ambos archivos son idénticos a HEAD.
No son secretos introducidos por Task032 ni un fallo de descarga/configuración del scanner.
El escaneo histórico pendiente (`gitleaks git . --log-opts=--all`) analizó **28 commits**
y devolvió los mismos dos hallazgos, **exit 1**. No apareció ningún hallazgo adicional.

**Resolución:** diagnóstico cerrado; resultado no cero conservado y documentado.
No se rotó ningún secreto, se alteraron fixtures, se añadieron allowlists/ignores ni se
cambió el baseline S-09. La recomendación histórica de añadir allowlist no se ejecuta:
esta sesión prohíbe nuevas excepciones. **Gitleaks backend no está verde.**
Los reportes JSON saneados y logs permanecen en `tmp/task032/`; los valores no se reproducen
en la documentación. `resume_security.py` continúa los gates independientes y registra
los códigos reales, sin convertir el hallazgo en una conformidad global.

| Gate de seguridad | Resultado real |
| --- | --- |
| Gitleaks 8.30.1, export infra e historial completo | 0 hallazgos, exit 0; historial: **117 commits** |
| Gitleaks backend, export e historial | **2 falsos positivos preexistentes, exit 1** en ambos |
| Credencial AWS sintética en directorios temporales, configuración infra y default backend | Detectada en los dos; **exit 7 esperado**, sin excepciones nuevas |
| Coherencia S-09, `vulnerability_gate.py --baseline security/vulnerability-baseline.json --comprobar-coherencia .` | `RESULTADO: CORRECTO`; baseline y configuración Gitleaks idénticos a HEAD |

El binario Gitleaks coincide con el archivo fijado 8.30.1, cuyo SHA-256 es
`d29144deff3a68aa93ced33dddf84b7fdc26070add4aa0f4513094c8332afc4e`.
Los 120 tests de seguridad comprueban el comparador; **no sustituyen** un escaneo Trivy.
No se ejecutó `pip-audit` ni una actualización/medición Trivy en esta iteración: sus gates
con bases de vulnerabilidades actuales y la ejecución remota completa de CI siguen
pendientes. Los locks, imágenes fijadas, recetas y baseline no cambian; los resultados
históricos de Task024/Task031 no se presentan como un escaneo nuevo de Task032.

### 3.3 Integración local pendiente en la sesión inicial

La ejecución inicial omitió **890 casos por falta de destinos PostgreSQL/MinIO** y **2 por
Windows** (`time.tzset` y symlinks). Las omisiones no se contabilizan como integración.
Al reanudar se preparó un ensayo con PostgreSQL 17.11 y el derivado MinIO v3 fijado de infra,
ambos ya disponibles localmente: `--pull=never`, puertos solo en loopback, red propia,
datos en tmpfs, identidades sintéticas y sin heredar credenciales AWS/BLOG.
El harness existente exige sufijo `_test`, marca SQL dentro de la base y endpoints de
almacenamiento locales. No se reutilizan datos ni servicios de desarrollo.

`task032_pending_plugin.py` selecciona por archivo/línea los **890 casos omitidos** del log
original y deja fuera los 1096 ya aprobados y los dos casos incompatibles con Windows.
**Resultado: 890 passed, 1098 deselected, 191.25 s, exit 0**, sin omisiones ni fallos en
esa selección. Evidencia: `backend-pending-integration.log`, lista exacta en
`backend-pending-nodeids.json` y resumen de imágenes/limpieza en
`backend-pending-integration-results.json`. Los 1098 deseleccionados son los 1096 ya
aprobados y los 2 específicos de Windows. Las dos ejecuciones son complementarias;
no se afirma que una única ejecución nueva de toda la suite haya ocurrido.
PostgreSQL y MinIO locales quedaron probados con las guardas y migraciones de la suite;
**no prueban TLS a RDS, IAM de S3/SSM ni tráfico desde Lambda en VPC**. Las dos imágenes
usadas son las fijadas en `.env.example` de infra; MinIO es el derivado v3 de Task031,
no se atribuye al ensayo una ejecución idéntica del workflow remoto del backend.
El primer intento de preparación falló antes de pytest porque la red Docker `--internal`
no publicó los puertos en este host. Se retiraron sus recursos propios y se utilizó una
red bridge dedicada con publicación loopback; no cambió código ni expectativas de pruebas.
Los dos contenedores y su red del intento exitoso también quedaron retirados; ningún
volumen persistente fue creado ni eliminado y los servicios anteriores quedaron intactos.

### 3.4 Revisión documental y gates finales

STATUS/ROADMAP: Task032 En progreso, **31/41 aprobadas, 1 en progreso, 9 pendientes**;
Task031/.1 se conserva como historia. Enlaces previos: **2399 infra** y **28 backend**, sin
rotos. Revisión final de los **6 documentos modificados: 596 enlaces/anclas, 0 rotos**.
`git diff --check` del árbol y del índice: sin errores en ambos repositorios. El export
infra de seguridad se actualiza por el cambio documental; no se repite el historial ni el
escaneo backend sin cambios. No se crea tarea ni PR administrativo.

## 4. Laboratorio y custodia

Floci no estaba levantado al inicio; el entorno de aplicación local estaba sano.
Las validaciones Terraform usan copias de archivos versionados y nuevos, sin copiar
`backend.generado.tf`, estados, tfvars privados ni `.terraform` productivo. Credenciales
AWS/TF se eliminan del entorno del runner; configuración AWS vacía y metadata deshabilitada.
El provider se obtiene del cache local y se exige `.terraform.lock.hcl` de solo lectura.

Se registraron hashes de 12 archivos protegidos: backends generados, estados en roots y
estados locales operativos. `terraform-datos/backend.generado.tf` coincide con
`169992e5832b6b538950232f2a3b418363ed1038b59fa1cf4b0cc23c37e223b6`.
No se borran estados. Verificación final `python tmp/task032/offline.py verify-protected`:
**`PROTECTED_FILES_UNCHANGED 12`**. El backend generado de datos sigue ignorado por Git;
el frontend continúa limpio en el mismo HEAD. Baseline S-09, locks, estados y backends
generados no tienen cambios.

**Historia de las iteraciones del 26/27: sin ciclo Floci nuevo de Task032.** Los módulos solo recibieron validaciones de entradas,
probadas con proveedor simulado. El laboratorio del despliegue Lambda requiere el grafo
que depende de DH-032-1/2; ejecutar otra vez el grafo histórico con API no demostraría esa
integración. Los 337 tests del laboratorio y Compose sí se ejecutaron; no se equiparan a
un apply/idempotencia/destroy completo. Ningún estado existente se migró ni se reinicializó.

## 5. Inventario de cambios

Inventario de las iteraciones iniciales. El inventario acumulado vigente está en §7.6.

Infra:
- ficha `docs/tasks/TASK-032-deploy-aws-lambda.md`;
- diseño `docs/architecture/task032-lambda-design.md` y este reporte;
- STATUS/ROADMAP: inicio de Task032; paridad: alcance de evidencia offline;
- `terraform/modulos/computo/variables.tf`: validaciones del contrato;
- `terraform/tests/computo.tftest.hcl` y `artefacto-simulado.txt`: planes simulados;
- `tests/laboratorio/test_secretos_lambda.py`: contrato schema/ephemeral;
- `.github/workflows/ci-infra.yml`: ejecutar `terraform test` del root de aplicación.

Backend:
- `app/certificates/rds-us-east-2-bundle.pem` y README: CA pública fijada;
- `.gitignore`: admisión exacta del asset público, sin tocar veto general;
- `scripts/empaquetar_lambda.py`: presencia e integridad de CA;
- `tests/unit/test_ca_del_paquete_lambda.py`: 12 casos de contrato;
- `tests/unit/test_empaquetado_lambda.py`: fixture de layout conforme al contrato nuevo.

Frontend: ningún archivo. Los temporales de evidencia y ZIP no son entregables versionados.

## 6. Decisiones pendientes y siguiente paso

**Punto de control histórico del 2026-10-27.** DH-032-1 recibió autorización posterior:
estado vigente y resultados en §7. DH-032-2 continúa pendiente.

Detalle, alternativas, consecuencias y costos en el [diseño](../architecture/task032-lambda-design.md).

1. **DH-032-1:** recomendar extraer únicamente `api_http` a root `terraform-api`, reutilizando
   módulo, misma topología local/AWS y ownership exclusivo. Requiere aprobación del usuario
   antes de editar roots/laboratorio. No hay reestructuración implementada.
2. **DH-032-2:** recomendar SSM runtime para preservar `PRODUCTION_SECRET_ABSENT`; endpoint
   privado y cambio D-23 requieren aprobación y resolver presupuesto global. Estimación
   histórica +14.60/mes en 2 AZ → total ≈31.08, incompatible con 20. No se propone
   excepcionar ausencia de secretos ni se entrega contraseña por environment.
3. **DH-032-3:** Flow Logs temporales con probes/readback para evidencia de tráfico; exige
   plan, ventana, límite de gasto, retención y autorización propios. Sin recursos creados.

Después de resolver 1 y 2: wiring VPC/RC/IAM, lector si aprobado, guardas productivas con
fixtures/negativos, laboratorio aislado completo y ensayos TLS locales. Faltan todos los
readbacks, cuotas y mediciones AWS de H-032-2 a H-032-4; requieren autorización posterior.
La parte offline independiente entregada comprende CA/pin/ZIP, validaciones de módulo,
contratos del provider, negativos y revisión documental. El cableado de despliegue,
laboratorio completo y prueba TLS del cliente configurado siguen dependiendo de decisiones.
Tampoco se han demostrado Lambda→RDS/S3/SSM, permisos efectivos, ENI, CloudWatch o capacidad
en AWS. No marcar H-032-1 completo ni Task032 Lista para validación con esta entrega parcial.

## 7. Iteración 3 — separación autorizada de roots (2026-11-04)

**Continuación del 2026-11-08:** la sesión y el ciclo local se reanudan desde sus logs y
estados de ensayo conservados. No se repiten los 355 tests ni los gates ya válidos; los
precios de DH-032-2 conservan su fecha explícita de consulta pública, 2026-11-04.

### 7.1 Alcance y estado recuperado

La aprobación expresa de DH-032-1 permite separar `api_http` en `terraform-api` y adaptar
contratos, CI y laboratorio. No aprueba DH-032-2, D-23 ni operaciones AWS. Ambas ramas
siguen siendo `Task/032-Desplegar-AWS-Lambda`, sin commits nuevos. Los HEAD conservan las
bases de §1. Git y los diffs recuperados contienen únicamente cambios de Task032.

La ejecución de topología cuya terminación faltaba en la transcripción sí había terminado:
**67 casos, 9 fallos y 25 errores**. El log `topology-before-adaptation.log` se conservó.
La mayoría de errores eran la fixture `HerramentalDeRoots` sin el nuevo escritor de API;
las expectativas de tres roots y la semántica de rechazar una destrucción requerían
adaptación por DH-032-1. No se omitieron ni retiraron sus controles.

### 7.2 Implementación y TDD

- `terraform-api` llama al **módulo original e intacto** `../terraform/modulos/api_http`.
  Administra exclusivamente API, integración, ruta, stage y permiso Lambda de API Gateway.
- Aplicación retira esa llamada, sus outputs, endpoint y stage; publica nombre, invoke ARN
  y timeout de Lambda. API los recibe por variables; valida cuenta/región/nombre coherentes.
  No hay recursos duplicados, `-target`, remote_state ni condiciones de recursos por entorno.
- Cada root tiene lock, backend, variables y plan propios. La plantilla remota de API usa
  key dedicada y permanece no operativa; ninguna configuración productiva generada cambia.
- Creación/reconciliación: **medios → datos → aplicación → API**. Destrucción inversa.
  Validar lee los cuatro; rollback modifica solo aplicación; recuperar reconcilia API después
  de Lambda. La agregación de outputs para probes comprueba que no haya nombres solapados.
- State antiguo con API dentro de aplicación: rechazo previo al plan de aplicación, sin
  migración, restauración o borrado automático. API rechaza recursos de otro lifecycle.
- El ciclo añade `/health` por **Lambda Invoke directo antes de crear API** y conserva la
  regresión HTTP, SDK, runtime, idempotencia, drift y reconstrucción anteriores.

Evidencia RED inicial: `roots-red.log`, **11 tests, 24 fallos de assertions/subcasos**,
incluyendo API todavía en aplicación y ownership no restringido. GREEN inicial: 11/11.
Al continuar se amplió la cobertura y se conservó la matriz de §7 de la ficha.

La revisión detectó dos defectos adicionales y los corrigió con evidencia:

1. El adaptador Docker consultaba el registro aun teniendo el digest local. RED
   `iteration3/image-cache-red.log`: **1 fallo de 13**. Se reutiliza exclusivamente la
   referencia inmutable ya inspeccionada; si falta, se conserva el camino de preparación.
   El driver de este ensayo verifica previamente ambas imágenes y aborta si falta alguna.
   GREEN: **13/13**. No se descarga ni consulta ECR durante el ciclo.
2. El teardown no se podía retomar si API ya se había eliminado y se rechazaba aplicación.
   RED `iteration3/teardown-resume-red.log`: **1 error de 70**, falta del contrato de API.
   La corrección exige API ausente por consulta real local, state y outputs vacíos antes
   de omitir su plan vacío; conserva confirmación y guardas de los roots restantes.
   Nuevos negativos rechazan API viva con state vacío y detienen el resto si API falla.

Refactor: operaciones de API y agregación de salidas se concentran en helpers; se mantiene
una autoridad del orden. Las actualizaciones de expectativas tres→cuatro responden a la
decisión aprobada; no se cambian resultados de negocio ni negativos de Task031.

### 7.3 Validaciones afectadas

| Validación | Resultado real | Evidencia local en `tmp/task032/` |
| --- | --- | --- |
| Terraform aplicación: fmt/init aislado/validate/test | **4 gates exit 0, 10 pruebas** (8 previas + 2 del root completo) | `iteration3/terraform/escalated-*.log` |
| Terraform API: mismos gates | **4 gates exit 0, 7 pruebas** | `iteration3/terraform/escalated-results.json` |
| Locks fuente y copias | Idénticos; SHA-256 `458bce6542af8021f1583499ec52d4237da0b5d74c5d0ea23f3425be72224e55` | `iteration3/terraform/locks-escalated.json` |
| Suite completa del laboratorio | **355 aprobadas, 0 omitidas**, 48.271 s; incluye topología/separación y schema/ephemeral | `iteration3/lab-unit-final.log` |
| Seguridad infra | **120/120 aprobadas**, 31.959 s; coherencia S-09 exit 0 | `iteration3/security/evidence.md` |

Los primeros validate dentro del sandbox fallaron al arrancar el provider/RPC; las mismas
copias pasaron en ejecución escalada, con credenciales eliminadas y sin backend productivo.
Un primer intento de seguridad tuvo 103 PermissionError por TEMP del sandbox; se conservó
el log y se corrigió únicamente TEMP/TMP hacia un directorio de ensayo.

No se repitieron los builds, las 1096 pruebas backend ya aprobadas ni las 890 integraciones
locales que se completaron en la iteración anterior: sus fuentes/locks no cambiaron.
Las suites de datos, bootstrap y OIDC previamente válidas tampoco fueron sustituidas por
afirmaciones nuevas; los cambios de orquestación se cubren con la regresión de laboratorio.

### 7.4 Floci y custodia

Ensayo en **copia de fuentes** `iteration3/floci/source` y cache/estados nuevos en TEMP,
fuera de Git y del emulador. No copia estados, backends generados ni tfvars privados.
Se usan Terraform 1.16.7, AWS provider 6.70.0 desde mirror local exclusivo sin `direct`,
Floci 2.3.0 fijado y el ZIP A existente con SHA-256 de §3.1. Docker conserva los siete
servicios previos de desarrollo; el ensayo tiene proyecto Compose nuevo.

**Levantar: exit 0.** Loopback exclusivo `127.0.0.1:4566`, cuenta ficticia `000000000000`,
sin salida TCP externa ni acceso a metadata desde la red de ejecución; DNS confinado.
**Ciclo completo finalizado con exit 0 el 2026-11-08**, conservando el intento iniciado
el 2026-11-04. Se comprobaron **60 recursos distribuidos en 8 medios / 39 datos / 8 aplicación /
5 API**, contrato y ownership disjunto. `/health` dio 200 por Invoke directo antes de
crear API y por HTTP después; el runtime efectivo y la inspección SDK también pasaron.
Medios, aplicación y API convergieron con exit 0. Datos dio exit 2 únicamente por las
**6 clases y 16 entradas de drift ya declaradas**; no se amplió ninguna tolerancia.
Se detectó y reconcilió la eliminación del parámetro sintético de drift. El primer
destroy retiró los cuatro roots en orden inverso, dejó sus states/outputs vacíos y
demostró ausencia en **14 categorías** con Floci todavía activo. La reconstrucción desde
cero con las mismas fuentes y ZIP volvió a dar **HTTP 200**. El segundo destroy repitió
el orden inverso y la ausencia en las mismas 14 categorías: **cuatro states activos con
0 recursos y 0 outputs**. Solo después se retiró Floci: **bajar exit 0**, sin contenedores,
redes ni volúmenes residuales del laboratorio. Los siete servicios de desarrollo siguen activos.
El primer intento terminó en **exit 1**, tras crear los ocho recursos de medios y antes
de datos: el runner no había recibido `PERSONAL_BLOG_EJECUTOR_ZIP`. Se conservó `ciclo.log`,
se aportó el ZIP H-031-6 preexistente —la guarda exige su pin— y se continuó sobre el mismo
estado de medios, sin reconstruir el artefacto ni retirar la evidencia del fallo.
Resultado exacto en `iteration3/floci/run.json`: levantar 0, primer intento ciclo 1,
ciclo retomado 0 y bajar 0. `verified-summary.json` contrasta el resumen del ciclo y los
cuatro states vacíos; SHA-256 del log completo `ciclo_2.log`:
`80126b9bb88fb6290a0365dd02bbf91bac382fc358e689aac80a5a05697c78e4`.
Los logs y el ledger se conservan en `iteration3/floci/`; el driver no eliminó la evidencia
del ciclo fallido antes de investigar. Los 12 hashes protegidos permanecen iguales al
snapshot inicial, verificados también después de bajar. No se migró ningún state previo.
El ciclo valida el grafo y su lifecycle local; no se usa su duración, incluida la pausa
de sesión, como medición de rendimiento o dimensionamiento de D-12.

### 7.5 Seguridad, límites y decisiones restantes

Punto de control del 2026-11-08. La autorización posterior y los resultados vigentes
de las auditorías y la comparación económica se registran en §8.

Gitleaks backend conserva sus dos falsos positivos de §3.2. No se añade ninguna excepción
ni se ocultan hallazgos nuevos. El export actualizado de infra dio **exit 0, sin hallazgos**
(`iteration3/gitleaks-final-infra.log`); los 344 archivos del backend conservan los bytes
del export auditado anterior. Enlaces finales de los ocho documentos modificados: **623, 0 rotos**.
La comprobación final también cotejó **145 archivos de fuente** del entregable con la
copia que ejecutó Floci: todos idénticos. `git diff --check` del árbol y del índice de
ambos repositorios pasó; frontend limpio y módulo `api_http` original sin cambios.
Trivy 0.74.0 está disponible, pero su intento estrictamente offline terminó en **exit 1**:
`The first run cannot skip downloading DB`; no analizó paquetes. **La revisión automática
rechazó descargar su DB pública** por contradecir H-032-1 exclusivamente offline. No se
intentó otra vía. `pip-audit` tampoco está instalado ni disponible en el cache local.
Ambas auditorías con datos actuales siguen pendientes; no se presentan como aprobadas.
S-09, sus aceptaciones y todos los locks existentes permanecen intactos.
CI incorpora el séptimo root y sus pruebas; el workflow remoto no se ejecutó porque no
hubo commit, push ni PR. Las validaciones locales no se presentan como ejecución remota.

**H-032-1 continúa parcial.** DH-032-1 está implementada offline; su ciclo local no demuestra
VPC/ENI, TLS hacia RDS, IAM efectivo, secretos, cuotas ni rendimiento en AWS. Falta resolver
DH-032-2 y completar el cableado VPC/RC/IAM/configuración productiva, lector si se aprueba,
guardas de planes/ausencia de secretos y ensayos correspondientes antes de H-032-2.

Recomendación de DH-032-2 al 2026-11-08: **SSM SecureString en runtime solo para `blog_app`,
endpoint privado en dos AZ**, con caché/rotación controladas. Requiere enmendar únicamente
la entrega de D-23 y decidir presupuesto: **+USD 14.60/mes a 730 h** (noviembre 720 h:
14.40), más datos/KMS; total sobre la **base histórica** 16.48: **31.08 + uso**, superior a
20. La variante una AZ también excede ese techo: **23.78 + uso**. Se conservan custodia,
roles y verify-full de Task031. [Comparación final y fuentes regionales](../architecture/task032-sql-credentials-options.md).
No se implementa ninguna alternativa mientras siga pendiente esa decisión.

### 7.6 Inventario acumulado por repositorio

Archivos de trabajo frente a HEAD; no hay commits ni archivos ajenos a Task032.

**personal-blog-infra: 34 archivos.**

| Archivo | Estado |
| --- | --- |
| `.github/workflows/ci-infra.yml` | Modificado |
| `.gitignore` | Modificado |
| `docs/architecture/aws-local-parity.md` | Modificado |
| `docs/project-management/ROADMAP.md` | Modificado |
| `docs/project-management/STATUS.md` | Modificado |
| `docs/runbooks/deployment-recovery.md` | Modificado |
| `scripts/laboratorio/laboratorio.py` | Modificado |
| `terraform/entornos/local/local.tfvars` | Modificado |
| `terraform/entornos/produccion/produccion.tfvars.example` | Modificado |
| `terraform/main.tf` | Modificado |
| `terraform/modulos/computo/variables.tf` | Modificado |
| `terraform/outputs.tf` | Modificado |
| `terraform/providers.tf` | Modificado |
| `terraform/variables.tf` | Modificado |
| `tests/laboratorio/test_topologia_de_roots.py` | Modificado |
| `docs/architecture/task032-lambda-design.md` | Nuevo |
| `docs/architecture/task032-sql-credentials-options.md` | Nuevo |
| `docs/task-reports/TASK-032-report.md` | Nuevo |
| `docs/tasks/TASK-032-deploy-aws-lambda.md` | Nuevo |
| `terraform-api/.terraform.lock.hcl` | Nuevo |
| `terraform-api/backend-s3.tfbackend.example` | Nuevo |
| `terraform-api/entornos/local/local.tfvars` | Nuevo |
| `terraform-api/entornos/produccion/produccion.tfvars.example` | Nuevo |
| `terraform-api/main.tf` | Nuevo |
| `terraform-api/outputs.tf` | Nuevo |
| `terraform-api/providers.tf` | Nuevo |
| `terraform-api/tests/api.tftest.hcl` | Nuevo |
| `terraform-api/variables.tf` | Nuevo |
| `terraform-api/versions.tf` | Nuevo |
| `terraform/tests/aplicacion.tftest.hcl` | Nuevo |
| `terraform/tests/artefacto-simulado.txt` | Nuevo |
| `terraform/tests/computo.tftest.hcl` | Nuevo |
| `tests/laboratorio/test_secretos_lambda.py` | Nuevo |
| `tests/laboratorio/test_separacion_api.py` | Nuevo |

**personal-blog-backend: 6 archivos.**

| Archivo | Estado |
| --- | --- |
| `.gitignore` | Modificado |
| `scripts/empaquetar_lambda.py` | Modificado |
| `tests/unit/test_empaquetado_lambda.py` | Modificado |
| `app/certificates/README.md` | Nuevo |
| `app/certificates/rds-us-east-2-bundle.pem` | Nuevo |
| `tests/unit/test_ca_del_paquete_lambda.py` | Nuevo |

Frontend limpio, sin cambios. Los ZIP, copias de ensayo, logs y estados locales nuevos permanecen fuera del entregable versionado.

## 8. Iteración 4 — auditoría con fuentes públicas (2026-11-09)

El usuario autorizó descargas y consultas públicas oficiales para Trivy y `pip-audit`.
Se conservaron el artefacto y la evidencia de DH-032-1. Esta iteración no usa la cuenta
AWS, no instala herramientas globales y no modifica dependencias, locks ni el baseline S-09.
Los resultados, incluidos los fallos, quedan en `tmp/task032/iteration4/security/`.

### 8.1 pip-audit en los dos locks

La versión **2.10.1**, fijada en CI, se instaló en un venv aislado. Se verificaron **29
wheels** (herramienta y dependencias) contra los SHA-256 de PyPI antes de instalarlos
sin red desde el directorio verificado. SHA-256 de la herramienta:
`99ef3f600a317c1945f1e89e227ef26e1c2d618429b8bd3fa6f4f7c440c4611a`.
[Publicación oficial y procedencia](https://pypi.org/project/pip-audit/2.10.1/#files).

Se consultó el servicio PyPI con `--strict --require-hashes --disable-pip` sobre copias
idénticas a los locks. `--disable-pip` audita las versiones exactas declaradas sin resolver
ni instalar paquetes del proyecto. Se cotejaron las versiones de salida con el conjunto
completo de entradas. Las dos ejecuciones tuvieron **0 omisiones y exit 1**.

| Entrada | Versiones auditadas | Hallazgos | Resultado |
| --- | ---: | ---: | --- |
| `requirements.lock` (también fija el inventario Python del ZIP) | 41/41 | 39 | Falló |
| `requirements-dev.lock` | 61/61 | 39 | Falló |

Son los mismos **39 avisos únicos de Pillow 12.3.0** en los dos locks, con **5 críticos,
22 altos y 12 medios**, según el registro GitHub Advisory Database. Los críticos son
CVE-2026-112393, CVE-2026-112398, CVE-2026-112403, CVE-2026-96639 y CVE-2026-112900.
El registro GHSA indica **13.0.0 como primera versión corregida para los 39**. En
PYSEC-2026-4340 el resultado de PyPI no especificó corrección. Su aviso GHSA equivalente
sí indica 13.0.0. Ambas observaciones se preservan.
[GHSA-4rm8-3hmm-39fg](https://github.com/advisories/GHSA-4rm8-3hmm-39fg).

Acción recomendada tras autorización: actualizar el pin directo de Pillow y regenerar
ambos locks conforme a la política de versiones. El wheel se publicó el 2026-10-16,
después del corte general del generador (2026-09-10). Usar un corte acotado a Pillow
permitiría conservar el resto del índice congelado. La versión 13.0.0 publica un wheel
CPython 3.12 manylinux x86_64. Hay que comprobar la compatibilidad real con Lambda y la
regresión de validación, carga y miniaturas, volver a construir/verificar el ZIP y repetir
los gates afectados. La consulta de metadatos de 13.0.0 no sustituye esa validación.
[Publicación de Pillow](https://pypi.org/project/pillow/13.0.0/#files).

Evidencia local: `pip-audit/results.json` conserva comandos, hashes y códigos de salida.
Los dos JSON de escaneo y `pip-audit/findings-enriched.json` registran cada ID, severidad,
versión afectada, rango, fuente y primera versión corregida. Las respuestas de cada
aviso se guardaron en `pip-audit/advisories/`.

### 8.2 Trivy

Se usó Trivy **0.74.0**, fijado en CI, y una copia aislada de la base oficial
`ghcr.io/aquasecurity/trivy-db:2` actualizada el 2026-11-10 01:02 UTC
(2026-11-09, America/Guatemala). Los inventarios conservan los hallazgos de severidad
baja a crítica, como en la receta de CI, incluidos los que carecen de corrección.
Se distingue la ejecución del scanner del resultado de la política S-09.

En los binarios Linux/amd64 oficiales fijados, los hallazgos accionables son:

| Artefacto | Aviso | Severidad | Dependencia detectada | Corrección publicada |
| --- | --- | --- | --- | --- |
| Terraform 1.16.7 | CVE-2026-116587 | Alta | `go-jose/v4` 4.1.4 | 4.1.6 |
| Terraform 1.16.7 | CVE-2026-78661 | Alta | `golang.org/x/net` 0.60.0 | 0.62.0 |
| Provider AWS 6.70.0 | CVE-2026-78661 | Alta | `golang.org/x/net` 0.61.0 | 0.62.0 |

Las versiones de la última columna son de las bibliotecas incorporadas. El
`go.mod` de Terraform **1.17.1** declara las dos correcciones y el del provider
AWS **6.72.0** declara `x/net` 0.62.0. Son candidatos a validar, con verificación
de binarios, escaneo y compatibilidad de los roots antes de actualizar pins.
[Aviso de Go JOSE](https://github.com/go-jose/go-jose/security/advisories/GHSA-mgcc-cww5-fp2q) ·
[Aviso de Go](https://pkg.go.dev/vuln/GO-2026-6860) ·
[Terraform 1.17.1](https://github.com/hashicorp/terraform/blob/v1.17.1/go.mod) ·
[Provider AWS 6.72.0](https://github.com/hashicorp/terraform-provider-aws/blob/v6.72.0/go.mod).

El primer intento con los metadatos del ZIP en su ruta plana produjo cero paquetes,
así que ese informe se conserva como intento sin cobertura. Se volvieron a escanear
los mismos archivos `METADATA` del ZIP verificado en un árbol temporal
`site-packages`. Trivy detectó las **41 distribuciones** y **42 hallazgos** (5 críticos,
23 altos, 14 medios). Son 41 avisos en Pillow 12.3.0 y uno en Mako 1.4.1.
Los avisos adicionales de Pillow frente a PyPI son CVE-2026-112902 (alto)
y CVE-2026-112898 (medio), ambos corregidos en 13.0.0. El aviso de Mako
CVE-2026-102991 (medio) describe una ruta explotable en Windows y se corrige
en 1.4.2. Conservarlo en el inventario y evaluar esa actualización transitiva
para desarrollo. El escaneo del ZIP cubre dependencias Python empaquetadas.
[Pillow CVE-2026-112902](https://github.com/python-pillow/Pillow/security/advisories/GHSA-xvh5-g6gv-559v) ·
[Pillow CVE-2026-112898](https://github.com/python-pillow/Pillow/security/advisories/GHSA-rfgq-q3w2-pmv2) ·
[Mako CVE-2026-102991](https://nvd.nist.gov/vuln/detail/cve-2026-102991).

El comparador S-09 de infraestructura dio **exit 1** con **11 hallazgos accionables
nuevos** de 26 comparados. Las otras 15 identidades coinciden con el baseline vigente.
El control separado del provider AWS también dio **exit 1** por su hallazgo alto
accionable, sin entrada de baseline. Se ejecutaron ambos controles localmente para conservar
sus resultados aunque el workflow de CI pueda detenerse antes.

| Artefacto | Nuevos accionables | Acción recomendada |
| --- | ---: | --- |
| PostgreSQL | 3 altos | Validar imagen con `musl` y `musl-utils` 1.2.6-r3 y `zlib` 1.3.2-r1 |
| Traefik | 2 altos | Validar binario con `go-jose/v4` 4.1.6 y `x/net` 0.62.0 |
| MinIO derivado | 3 altos | Validar `go-jose/v4` 4.1.6 en `minio` y `x/net` 0.62.0 en `minio` y `mc`. Repetir verificación y atestación del nuevo digest |
| Portainer 2.45.3 | 1 alto | Validar digest oficial con `x/net` 0.62.0. El residual de containerd sigue registrado con revisión vencida y aceptación temporal hasta el 2026-11-30 |
| Floci 2.3.0 | 0 | Conservar su pin y el inventario de severidades medias y bajas |
| Terraform 1.16.7 | 2 altos | Validar el candidato indicado arriba |

Para MinIO, el primer `verify` rechazó el índice de `docker save` sin plataforma.
Un envoltorio OCI temporal incorporó `linux/amd64` comprobado en la configuración
y conservó el manifiesto y sus blobs byte a byte. El verificador y la atestación
originales pasaron con el digest fijado. Se guardaron ambos intentos.

PostgreSQL y Traefik se auditaron con las imágenes locales de la receta vigente.
Se cotejaron las capas de las bases por digest y la capa de parche, los comandos
y los usuarios con los Dockerfiles. Es evidencia sobre esas imágenes locales,
no una ejecución remota de CI.

La imagen de backend se construyó desde una copia de las fuentes y lock vigentes.
El primer build sin red falló al resolver sus dependencias. El segundo completó
el mismo Dockerfile con la base por digest, PyPI con hashes obligatorios y los
repositorios públicos Debian de la receta. El escaneo registró **228 hallazgos**
(5 críticos, 70 altos, 88 medios, 65 bajos). La regla bloqueante de CI dio
**exit 1** por 28 accionables, los 5 críticos y 23 altos de Pillow 12.3.0
corregidos en 13.0.0.
Los hallazgos sin corrección publicada permanecen en el inventario.

Los informes originales, verificaciones, logs y el inventario por artefacto con
paquete, severidad y versión corregida están en `trivy/reports/` y
`trivy/vulnerabilities.csv`. El baseline no se editó.

### 8.3 DH-032-2 con el presupuesto vigente

Recomendación de la iteración 4. La revisión operativa solicitada posteriormente
figura en §9.3.

Se mantiene la decisión pendiente. El lector SSM directo preservaría la invocación
directa, pero sobre la base histórica de USD 16.48/mes el endpoint daría USD 23.78/mes
en una AZ o USD 31.08/mes en dos, antes de uso. La alternativa S3 tiene costo marginal,
pero añade custodia persistente y exige cambiar la política del gateway de Task031.

Se recomienda evaluar una Lambda intermediaria que lea exclusivamente `blog_app` de
SSM y lo entregue en una invocación síncrona a la Lambda privada. Conserva SSM como
única custodia persistente, el SQL de mínimo privilegio, `verify-full` y las rutas
privadas existentes. El modelo de 100 000 solicitudes a 128 MiB y 0.5 s estima
**USD 0.15–0.42/mes adicionales**, con 10 000–100 000 descifrados. La base histórica
más ese incremento sería **USD 16.63–16.90/mes**, antes de telemetría, transferencia
y diferencias de consumo del proyecto. El escenario de un millón de invocaciones
a 1 s y sin caché alcanza USD 21.76 sobre esa base. El límite requiere medición.

El candidato exige enmendar la entrega D-23, aprobar una nueva frontera de confianza
con egress y revisar el destino de invocación de la futura Task033. Antes de adoptarlo
hay que demostrar que el secreto no queda en planes, state, logs, trazas ni eventos
persistidos, y probar mínimo privilegio, rotación, límites de payload y costo total.
Sin aprobar ese cambio, la comparación no deja una opción lista que cumpla a la
vez las garantías y el techo. [Comparación completa](../architecture/task032-sql-credentials-options.md).

### 8.4 Condiciones para cerrar H-032-1

Punto de control de la iteración 4. La autorización posterior de Pillow y su aplicación
al backend real se documentan en §9.4.

1. Resolver los hallazgos que bloquean los gates vigentes. La remediación propuesta
   de Pillow exige autorización para tocar dependencias y locks. Validar medios, ZIP
   reproducible y gates afectados después de cualquier cambio.
2. Aprobar DH-032-2 y su enmienda de D-23. Implementar la entrega elegida con TDD,
   custodia, ausencia de persistencia, acceso exclusivo a `blog_app`, rotación y
   recuperación verificables. Configurar el DSN en memoria con `verify-full`.
3. Completar el contrato de las dos subredes privadas y `sg-lambda`, el IAM de ENI,
   S3 y logs, la configuración no secreta y los límites provisionales de concurrencia
   y pool. Verificar con entradas sintéticas el guard de planes de aplicación:
   identidad, contratos, hash del ZIP, recursos permitidos, drift y ausencia de API,
   Function URL y secretos en plan/state/salidas/logs. Validar el grafo final.

Las comprobaciones reales de red, IAM, TLS, cuota, plan y costo empiezan en H-032-2
con autorizaciones separadas para lecturas y plan. El apply del plan exacto y los
ensayos reales corresponden a H-032-3/H-032-4. D-12 requiere mediciones y DH-032-3
requiere una aprobación propia si se añaden Flow Logs.

### 8.5 Conservación de evidencias

Cambios del entregable en esta iteración: ficha, diseño, comparación de credenciales
y este reporte. El cotejo byte a byte conserva 344 archivos de backend, 165 hashes
de fuentes y 7 locks Terraform, los 2 locks Python, S-09 y los 12 archivos protegidos.
También conservan su hash los ZIP A/B y el log del ciclo Floci aprobado. Las pruebas
y el laboratorio de DH-032-1 se reutilizan. Los registros de auditoría y el entorno
aislado quedan en el directorio ignorado de la iteración.

## 9. Iteración 5 — Pillow y revisión de decisiones (2026-11-09)

El usuario autorizó exclusivamente el cambio de Pillow 12.3.0 a 13.0.0, sujeto a
compatibilidad, y la validación de los artefactos afectados. Infraestructura se
revisó para preparar una propuesta. DH-032-2 y la enmienda de D-23 siguen pendientes.

### 9.1 Dependencia, locks y artefacto

Pillow 13.0.0 exige Python 3.11 o superior y ofrece un wheel oficial CPython 3.12,
Linux x86-64, SHA-256 `42d63be3af4f9b951b199b0a9d23365d37ab14687e6d77b74940432c8515c4ca`.
Sus requisitos declarados pertenecen a extras que el proyecto no solicita. Se
revisaron las APIs retiradas en 13.0.0 y se comprobaron JPEG, PNG y WebP con
Python **3.12.14** en la imagen fijada de Lambda. `pip check` pasó sobre el lock
de desarrollo completo. [Release](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html) ·
[Wheels oficiales](https://pypi.org/project/pillow/13.0.0/#files).

El pin en `pyproject.toml` y el corte específico de Pillow en
`scripts/generar-locks.sh` dejan el índice general y el corte de urllib3 intactos.
Se usó **uv 0.12.12**, con el SHA-256 Linux fijado en CI, y el generador del
proyecto. Los locks generados con los previos como entrada y desde cero son
idénticos por bytes. La comparación de todos los bloques de dependencias mostró
cambios exclusivamente en Pillow, además de la cabecera con el argumento nuevo.

| Lock | Paquetes | SHA-256 |
| --- | ---: | --- |
| `requirements.lock` | 41 | `0ade5176f705c424633c514cc868cd383fef18e8f260fce1b18ac8a32b6d78f3` |
| `requirements-dev.lock` | 61 | `1777ed79e7f82bda51a286edc2cf68d21ee1335060e5f71cf2493c23733829ba` |

Los builds A/B usaron el runtime oficial fijado por digest, ruedas oficiales
comprobadas contra el lock y red deshabilitada. Se verificaron los dos ZIP
y se compararon ZIP y manifiestos por bytes, **exit 0**. Ambos ZIP contienen
**3 976 entradas y 41 distribuciones**, con **43 505 756 bytes comprimidos**
y **114 854 196 descomprimidos**. SHA-256 del ZIP:
`5cda3c9143c14ace1f95183b43a8a9b47cffc1c9c6bfd3c5bdd8c369066b86e8`.
El empaquetador mantiene el pin de la CA regional y los ZIP anteriores permanecen
en sus rutas originales.

### 9.2 Seguridad y plan de infraestructura

`pip-audit` **2.10.1** dio **exit 0 en ambos locks**, 41/41 y 61/61 versiones
auditadas, sin hallazgos ni omisiones. Trivy **0.74.0** repitió con la misma
base oficial verificada. La imagen backend tuvo **gate bloqueante exit 0**:
se retiraron los 41 hallazgos de Pillow, incluidos los 28 accionables, y los
187 restantes coinciden con el inventario anterior (65 bajos, 75 medios y
47 altos sin corrección publicada).

El estado de infraestructura conserva la última evidencia de §8.2, con S-09
fallido por 11 identidades nuevas y el gate del provider fallido por una más.
Se verificaron fuentes oficiales y se preparó el orden de remediación por
perímetro y riesgo. La revisión de la aceptación temporal de containerd en
Portainer venció el 2026-11-06. La aceptación sigue vigente hasta el
2026-11-30 UTC inclusive. No se identificó una release oficial de Portainer
que corrija el `x/net` medido. [Plan de infraestructura](../architecture/task032-infra-security-remediation.md).

### 9.3 DH-032-2 — decisión recomendada

Posponer el cableado productivo. El lector SSM privado directo tiene el camino
operativo más corto y mantiene la credencial fuera de eventos HTTP o Lambda,
pero la base histórica más el costo fijo ya supera USD 20 en una AZ. La
intermediaria evita el fijo de red y puede caber en el escenario de 100 000
solicitudes. Introduce otra función que lee el secreto, transporte por Invoke,
dos runtimes, cambios en Task033 y recuperación coordinada. El ahorro por sí
solo no justifica adoptarla. Su evaluación requiere canarios de telemetría,
pruebas de timeouts y escrituras ambiguas, rotación y costo total medido.
La copia en S3 cambia la custodia de Task031. [Comparación y condiciones](../architecture/task032-sql-credentials-options.md).

H-032-1 continúa abierto por los gates de infraestructura, la decisión de
credenciales y el cableado y validación offline del grafo final de aplicación.

### 9.4 Aplicación al backend real y validación recuperada (2026-11-10)

Se recuperó el resultado final del proceso, sus logs y el ledger de limpieza.
La suite Linux completa terminó con **1 987 aprobadas y 1 omitida en 274.88 s**.
La omisión corresponde a `test_logging_utc.py`, porque el host ya opera en UTC.
Las **283 pruebas específicas** pasaron con PostgreSQL y MinIO efímeros,
en red interna, sin puertos publicados. Ruff pasó en formato y reglas, y
**mypy pasó sobre 324 fuentes**. El runner terminó con exit 0. No se infiere el
éxito a partir del inicio del proceso. Se verificó la salida final de cada log.

Se comprobó el snapshot de los 344 archivos del backend antes de aplicar cambios.
Únicamente los cuatro archivos autorizados diferían de la copia candidata.
Se copiaron sus bytes y se verificó que los **344 archivos entregables del backend
real** coinciden con la copia probada. `pillow/promotion.json` registra el inventario
y todos los hashes. Las otras 340 entradas conservaron sus bytes. Esta identidad
permite reutilizar la suite, Ruff, mypy, builds y controles negativos ya completados.

Desde el árbol real se ejecutaron de nuevo los comandos oficiales del empaquetador
`verificar` para A y B y `comparar`, todos con exit 0. Ambos ZIP y sus manifiestos
coinciden por bytes con el SHA-256 de §9.1. La CA conserva
`d46e1bdfda05c8e7644e50930806a19b139a222542bf0348082fb59ece2b5fa5`.
El arranque aislado dio `/health` 200 y pasaron los tres controles negativos con
red deshabilitada. Su código y las fuentes del ZIP coinciden con el árbol real.

Los servicios de prueba de `task032-i5-56b97b98e` ya habían sido retirados por el
runner tras completar la regresión. Al retomar se verificó que no existe proceso
de pruebas de esa ejecución ni contenedor, red o volumen efímero con su identidad.
Los siete servicios habituales del workspace siguen activos.

Floci y DH-032-1 conservan su evidencia de §7. El ciclo se ejecutó con el ZIP
anterior. El nuevo ZIP tiene validación de empaquetado y arranque Linux independiente;
esta continuación no atribuye al nuevo ZIP una ejecución adicional de Floci.

### 9.5 Inventario de esta continuación

Los cambios aplicados al backend real son exclusivamente:

| Archivo | Cambio |
| --- | --- |
| `pyproject.toml` | Pin Pillow 13.0.0 |
| `scripts/generar-locks.sh` | Corte por paquete del 2026-10-17 y actualización dirigida a Pillow |
| `requirements.lock` | Bloque de Pillow y cabecera reproducible |
| `requirements-dev.lock` | Bloque de Pillow y cabecera reproducible |

Los seis archivos previos de empaquetado y CA de Task032 permanecen como en §7.6.
El total acumulado del backend es **10 archivos** frente a HEAD. En infra se conserva
el inventario de §7.6 y el plan técnico `task032-infra-security-remediation.md`,
**35 archivos** acumulados. Esta continuación actualiza las referencias de Task032
en la ficha, este reporte, STATUS y ROADMAP. El plan de infraestructura, las
propuestas de credenciales y el baseline mantienen sus bytes.

### 9.6 Confirmación de seguridad del backend real (2026-11-10)

Se conservaron los escaneos del 9 de noviembre y se repitió la confirmación de
seguridad porque la base anterior había superado su `NextUpdate`. Las consultas
se limitaron a las fuentes públicas oficiales autorizadas. La base nueva procede
de `ghcr.io/aquasecurity/trivy-db:2`, con `UpdatedAt`
`2026-11-10T19:01:23Z`, `NextUpdate` `2026-11-11T19:01:23Z` y SHA-256
`cf7fa3086682e8f77298ca8178419a530f97d7c4bd3ac203a64f2977f82e94a6`.
Después de descargarla, los escaneos se ejecutaron sin red y con la base en
solo lectura. Las herramientas conservaron sus versiones y hashes verificados.

| Control final | Cobertura | Resultado |
| --- | --- | --- |
| pip-audit 2.10.1, lock ejecución | 41/41, cero omisiones | Exit 0, cero avisos |
| pip-audit 2.10.1, lock desarrollo | 61/61, cero omisiones | Exit 0, cero avisos |
| Trivy 0.74.0, imagen backend | 128 paquetes | Gate exit 0, cero avisos de Pillow y cero altos/críticos corregibles |
| Trivy 0.74.0, ZIP verificado | 41 distribuciones | Inventario exit 0, cero avisos de Pillow y cero altos/críticos corregibles |

La imagen se identificó por ID inmutable y se cotejaron sus 209 archivos de
contexto con el backend real. Sus **187 residuales** siguen siendo 65 bajos,
75 medios y 47 altos sin versión corregida en la base. El ZIP mantiene
**un medio**, CVE-2026-102991 en Mako 1.4.1, con 1.4.2 indicada como corrección.
El alcance de esta autorización mantuvo ese paquete. Los inventarios conservan
los residuales y el gate usa los criterios vigentes de CI.

Los JSON, logs, procedencia y hashes finales quedan en
`tmp/task032/iteration5/final-security-20261110/`. La verificación de fuentes,
ZIP y manifiestos desde el árbol real queda en `final-backend-20261110/`.
Gitleaks incremental sobre los cuatro archivos de Pillow dio exit 0. Un primer
intento con una ruta de configuración inexistente se conservó como fallo de
invocación antes de ejecutar el escaneo con la configuración habitual. Los dos
falsos positivos históricos del backend siguen documentados en §3.2.

El cotejo final conservó los **12 archivos protegidos**, los **7 locks Terraform**,
los **165 hashes de fuentes de infraestructura** y los artefactos anteriores.
S-09 de infraestructura conserva los resultados fallidos de la iteración 4,
11 identidades nuevas en su comparador y una adicional en el provider. El plan
de infraestructura sigue como propuesta técnica. La revisión de Portainer del
6 de noviembre está pendiente y su aceptación temporal conserva el vencimiento
del 30 de noviembre UTC inclusive.

## 10. Iteración 6 — evaluación aislada de Terraform y provider (2026-11-10)

El usuario autorizó descargar y evaluar los candidatos del plan existente,
**Terraform 1.17.1 y AWS Provider 6.72.0**, sin promoverlos al árbol principal.
Pillow permanece cerrado. Se tomaron snapshots de los 453 archivos entregables
de infra y los 344 de backend antes del ensayo. La copia de los siete roots
conserva los módulos y contratos existentes, con sus constraints candidatas.

### 10.1 Procedencia y vulnerabilidades

Se descargaron los cuatro ZIP Linux/Windows amd64 desde
`releases.hashicorp.com`. Sus sumas coinciden con los manifiestos firmados
por la primaria preexistente `C874011F0AB405110D02105534365D9472D7468F`
y la subclave firmante vigente
`374EC75B485913604A831CC7C820C6D5CD27AB87`. Se validaron las firmas y la
vigencia de ambas claves antes de extraer o ejecutar candidatos. GPG conserva
una advertencia de otra subclave histórica vencida en 2022. El verificador
comprueba la primaria y la subclave firmante exactas. La preparación y sus
fallos de invocación quedan conservados en `tools/PROVENANCE.md`.

Trivy **0.74.0**, de hash verificado, usó la base oficial vigente actualizada
el `2026-11-10T19:01:23Z`, con red deshabilitada durante los ocho escaneos.
Se revalidó la procedencia de los controles Windows contra el ZIP oficial
fijado o el hash de carpeta del lock. Los inventarios son completos.

| Componente | Actual, por plataforma | Candidato, por plataforma | Delta |
| --- | --- | --- | --- |
| Terraform | 1.16.7, 252 paquetes, 2 altos corregibles y 3 medios | 1.17.1, 260 paquetes, cero hallazgos | Cinco eliminados, ninguno añadido |
| AWS Provider | 6.70.0, 384 paquetes, 1 alto corregible y 1 medio | 6.72.0, 388 paquetes, cero hallazgos | Dos eliminados, ninguno añadido |

Los resultados coinciden entre Linux y Windows. Los altos eliminados son
CVE-2026-116587 (`go-jose/v4`) en Terraform y CVE-2026-78661 (`x/net`)
en ambos componentes. Evidencia en `tmp/task032/iteration6/tools/` y
`iteration6/security/trivy/`, con firmas, hashes, JSON, CSV y comparaciones.
Los pins y el baseline del árbol principal conservan sus valores vigentes.

### 10.2 Revisión de Portainer

Se completó la revisión pública tardía del 6 de noviembre el **2026-11-10**
y se reconfirmó el **2026-11-11 America/Guatemala**. CE/LTS Latest sigue en **2.45.3**, publicada el
2026-10-21 23:20:29 UTC. Su tag y la rama de mantenimiento conservan
`x/net` 0.60.0 y `containerd/v2` 2.2.5. No se identificó una release CE
corregida. El baseline mantiene `review_on: 2026-11-06` y
`expires_after: 2026-11-30`. La aceptación dura hasta el 30 de noviembre
UTC inclusive y el gate rechaza la entrada desde el 1 de diciembre UTC.
El nuevo hallazgo de `x/net` ya bloquea S-09. [Revisión y fuentes](../architecture/task032-infra-security-remediation.md#residuales-y-vencimientos).

La reconfirmación consultó únicamente la API pública oficial de releases;
`iteration6/portainer-review-20261111.json` conserva fecha, tag y publicación.

### 10.3 Schemas y configuración sensible de Lambda

Se compararon los schemas reales de 6.70.0 y 6.72.0 con Terraform 1.17.1,
mediante contenedores sin red y proyectos mínimos sin backend. Los **38 tipos
utilizados por los siete roots** (35 recursos y 3 data sources) permanecen
presentes. No cambió ninguna versión de schema, tipo ni flag de atributo
existente. Los únicos añadidos semánticos son
`aws_db_instance.multi_tenant` y
`aws_lambda_function.durable_config.kms_key_arn`, ambos optional y computed.
Las descripciones se excluyen de la comparación semántica.

**AWS Provider 6.72.0 no tiene atributos write-only en
`aws_lambda_function`.** `environment.variables` sigue siendo un
`map(string)` ordinario. El detector sí identifica `value_wo` de SSM,
como control de que la inspección conserva ese flag. El catálogo de once
recursos efímeros es el mismo en ambos providers.

Los cuatro controles con canario público confirmaron el comportamiento.
El valor ordinario marcado `sensitive` produjo plan válido y persistió en
`planned_values` con los dos providers. El valor `ephemeral` produjo
**exit 1 esperado**, sin plan, en ambos. El diagnóstico indica que
`environment` no es un atributo asignable a un valor efímero. Esta
actualización no resuelve la entrega sensible de Lambda ni modifica DH-032-2.

Se conservaron los schemas íntegros, planes sintéticos, diagnósticos,
manifiesto de 96 archivos y resumen en `iteration6/schema/`. Un reconocedor
inicial esperaba otra redacción del diagnóstico y falló. Se corrigió su
interpretación sobre las mismas salidas guardadas, reutilizando siete
invocaciones ya completadas. Los dos rechazos efímeros son resultados
esperados. Las otras catorce invocaciones únicas terminaron en exit 0.
No se ensayó migración de state real.

### 10.4 Compatibilidad de los siete roots

El ensayo comenzó el 10 de noviembre y terminó el **2026-11-11**, después de
reanudar el mismo proceso tras la suspensión de la sesión. Se conservaron las
salidas ya completas. El tiempo transcurrido incluye esa pausa y no representa
una medición de rendimiento.

En Linux amd64, **los 28 gates** de `fmt -check -recursive`,
`init -backend=false -lockfile=readonly`, `validate` y `test` dieron exit 0.
Los tests existentes pasaron sin modificar sus expectativas, **99 aprobados,
cero fallidos y cero omitidos**.

| Root | Pruebas aprobadas |
| --- | ---: |
| `terraform` | 10 |
| `terraform-api` | 7 |
| `terraform-medios` | 7 |
| `terraform-datos` | 54 |
| `bootstrap/terraform-state` | 5 |
| `bootstrap/github-oidc` | 9 |
| `bootstrap/operador-datos` | 7 |

Se utilizó un espejo local de los ZIP autenticados y un contenedor observado
con `NetworkMode=none`, sin credenciales ni estados de la cuenta. El lock
candidato contiene hashes `h1` y `zh` para Linux/Windows y conservó los
mismos bytes en los siete roots, SHA-256
`6c59789f69e954990bb965e52598f4dd10640861f112e3e370f4f596d1d4e89a`.
El mensaje `unauthenticated` del espejo local describe la instalación offline;
las firmas y sumas oficiales se comprobaron previamente de forma independiente.
También se ejecutó `version -json` de la CLI Windows autenticada, exit 0.
Los tests de los roots y probes de provider se ejecutaron en Linux.

El primer intento de preparar el lock en un root con módulos sin inicializar
terminó en exit 1 antes de ejecutar sus pruebas. Se conservó en
`compat/attempt1/` y se preparó el lock en un proyecto mínimo de versiones,
sin modificar contratos. La ejecución final y todos los gates están en
`iteration6/compat/results.json`, `summary.json` y sus logs.

Los escaneos de §10.1 conservan su fecha del 10 de noviembre, cuando la base
estaba vigente. La calificación fechada de los candidatos se reutiliza durante
esta evaluación sin promoción. Antes de promoverlos corresponde repetir el
gate con la base entonces vigente.

### 10.5 Cambio mínimo propuesto para una autorización posterior

El cambio debe ser coherente en los siete roots y en sus verificadores de identidad.
El conjunto técnico mínimo identificado comprende **19 archivos**:

- Los siete `versions.tf` y siete `.terraform.lock.hcl`, con constraints exactas
  y hashes Linux/Windows de los candidatos verificados.
- `scripts/laboratorio/herramientas.py` y `.github/workflows/ci-infra.yml`,
  con versiones y SHA-256 oficiales.
- `scripts/oidc/guards.py` y `scripts/terraform_datos/check_plan_convergencia.py`,
  para exigir las mismas versiones en los planes operativos.
- La identidad y evidencia del CLI en `security/vulnerability-baseline.json`.
  Ese cambio de metadata requiere autorización expresa. Su
  `accepted_findings: []` se mantendría vacío y el provider seguiría sin entrada
  de aceptación.

El fixture de drift que observó Terraform 1.16.7 debe conservar su carácter histórico
hasta contrastarlo con un ciclo nuevo. Después de autorizar el bloque, corresponde
validar las guardas y el laboratorio en otra copia con los candidatos, conservando
la evidencia anterior y sin ampliar tolerancias de drift. Los cuatro artefactos
candidatos no sustituyen los pins vigentes por haber pasado un escaneo.

Esta evaluación no ejecuta un nuevo ciclo completo de Floci ni prueba lectura o
migración de estados reales. La conectividad, permisos efectivos, readback y
convergencia en AWS siguen sujetos a las fases y autorizaciones de Task032.
Pillow permanece cerrado y DH-032-2 continúa pendiente.

### 10.6 Custodia y alcance final

Solo se actualizó documentación de Task032 en el plan técnico, reporte, ficha
y entrada vigente de STATUS. Las versiones, locks, checksums, workflows,
guardas y baseline del árbol principal conservan sus bytes. Los candidatos
permanecen en `tmp/task032/iteration6/`. La copia de los siete roots difiere
de sus fuentes solo en los siete constraints y siete locks candidatos.
El backend conserva sus 344 archivos, incluidos los cuatro archivos de Pillow
cerrados previamente. La evidencia de Floci y los doce archivos protegidos
permanecen conservados. No se ejecutaron operaciones AWS, commits ni publicación.

H-032-1 continúa parcial. Los resultados favorables corresponden al candidato
aislado. Los bloqueos S-09 del árbol principal y de las otras imágenes siguen
pendientes de la autorización y remediación correspondientes.

## 11. Iteración 7 — actualización coordinada autorizada (2026-11-11)

El usuario autorizó implementar offline Terraform **1.17.1** y AWS Provider
**6.72.0**, reutilizando la evaluación de §10. Esta autorización excluye cambios
en S-09: su identidad se propone por separado. Los resultados de §10 describen
la evaluación anterior; los pins operativos del árbol principal ahora son los
nuevos. Pillow permanece cerrado y el backend conserva sus archivos.

### 11.1 Procedencia, implementación y TDD

Se reutilizaron los cuatro ZIP oficiales de `iteration6/tools/`, con firmas
HashiCorp verificadas contra la clave primaria
`C874011F0AB405110D02105534365D9472D7468F` y subclave firmante
`374EC75B485913604A831CC7C820C6D5CD27AB87`. La comprobación de SHA-256 y del
contenido instalado vuelve a vincular los binarios con esos artefactos, sin
nuevas descargas ni cambios de confianza.

El registro de identidad también está en la
[matriz de paridad versionada](../architecture/aws-local-parity.md#711-identidad-de-terraform-conservada-en-documentación-versionada),
con hashes del ZIP, sumas y firma, fingerprints y fuentes oficiales. La
aplicación posterior del diff S-09 se registra en §12.

| ZIP oficial amd64 | SHA-256 |
| --- | --- |
| Terraform 1.17.1 Linux | `4638628058e71a55212b1c563712eac03b902128f40740f3dc8174df12135061` |
| Terraform 1.17.1 Windows | `a3b71365cff94c0f978cf75d86addb075ea1bb6409055ea0ab359bf057d7898a` |
| Provider 6.72.0 Linux | `2ffb6b2caaf320b61b406cff192d6e4303b64e32990b69384a056fe5af3d015b` |
| Provider 6.72.0 Windows | `81da89c4557a9fb2943f10e229b4e289852df94255b7186dc7e1dcbd36641a9f` |

Sumas y firmas de Terraform: [SHA256SUMS oficiales](https://releases.hashicorp.com/terraform/1.17.1/terraform_1.17.1_SHA256SUMS)
y [firma oficial](https://releases.hashicorp.com/terraform/1.17.1/terraform_1.17.1_SHA256SUMS.72D7468F.sig).
Provider: [SHA256SUMS oficiales](https://releases.hashicorp.com/terraform-provider-aws/6.72.0/terraform-provider-aws_6.72.0_SHA256SUMS)
y [firma oficial](https://releases.hashicorp.com/terraform-provider-aws/6.72.0/terraform-provider-aws_6.72.0_SHA256SUMS.72D7468F.sig).

Se actualizaron los siete `versions.tf` y siete locks; los hashes `zh` oficiales
y los dos `h1` calculados de los paquetes Linux/Windows coinciden. Los siete
locks tienen SHA-256
`6c59789f69e954990bb965e52598f4dd10640861f112e3e370f4f596d1d4e89a`.
También se actualizaron el lanzador y CI con los SHA correspondientes, las
guardas operativas OIDC/convergencia y tres archivos de pruebas. No cambiaron
módulos, contratos, configuración de backends ni la topología de cuatro roots.

Dos casos nuevos rechazando explícitamente 1.16.7 dieron **RED** antes de
actualizar las guardas; después, los **22 casos** del conjunto focalizado
dieron **GREEN**. Se amplió la comprobación de pins a los siete roots y se
conservó el rechazo del provider anterior. Los fixtures y controles que prueban
observaciones históricas mantienen sus versiones originales.
Evidencia: `iteration7/version-guards-{red,green}.log`,
`root-toolchain/promotion.json` y copias previas de cada archivo promovido.

### 11.2 Siete roots del árbol actualizado

Otra copia aislada de los **119 archivos actuales**, sin sustituciones de
expectativas, completó **28/28 gates**, **99 pruebas aprobadas y cero fallos**.
Para cada root se ejecutaron `fmt -check`, `init -backend=false` con lock
readonly y espejo exclusivo, `validate` y `test`:

| Root | Pruebas aprobadas |
| --- | ---: |
| `terraform` | 10 |
| `terraform-api` | 7 |
| `terraform-medios` | 7 |
| `terraform-datos` | 54 |
| `bootstrap/terraform-state` | 5 |
| `bootstrap/github-oidc` | 9 |
| `bootstrap/operador-datos` | 7 |

Se observó `NetworkMode=none`, entradas y espejo readonly y ausencia de
credenciales. Los binarios Linux usados conservan SHA-256
`1eaecd79a92a0114d70017b5d5e274c12e5b4561d971ff0b5e24073cddd287dc`
(CLI) y `77989705e92f773564b7451004f04bfc918ee92d9182a8d0209c052568167a0e`
(provider). Los 119 archivos y siete locks permanecieron intactos; el contenedor
de pruebas se retiró. Evidencia completa: `iteration7/root-gates/out/summary.json`,
`results.json`, logs individuales y manifiestos de integridad y aislamiento.

### 11.3 Suites Python y controles negativos

| Suite | Resultado efectivo |
| --- | --- |
| Laboratorio | 355 aprobadas |
| Datos | 726 aprobadas, incluidas las pruebas estructurales de valores efímeros con los binarios nuevos |
| State bootstrap | 12 aprobadas |
| OIDC | 62 aprobadas y 1 omitida por permisos POSIX en Windows |
| Seguridad | 116 aprobadas; 3 fallos y 1 error de coherencia con la identidad antigua del baseline |

El primer intento OIDC utilizó un TEMP del runner dentro de Git y falló
correctamente con `PATH_IN_GIT`. Se conservó el log; se corrigió únicamente el
entorno temporal del runner, usando un directorio externo nuevo. La repetición
dio el resultado indicado. No cambió código de aplicación por ese fallo.
`python-results.json`, `python-*.log`, `oidc-retry.json` y
`python-oidc-external-temp.log` conservan ambos intentos.

Los cuatro controles bloqueados de seguridad no se reescribieron. Para
comprobar causalmente las guardas de identidad se utilizó una **copia hipotética
con la propuesta S-09 aún no autorizada**: control positivo exit 0 y cinco
mutaciones de versión/SHA rechazadas con exit 2 y el diagnóstico esperado.
Esto prueba el rechazo de identidades alteradas; no convierte el gate del árbol
real en aprobado. Evidencia: `security/causal-negatives.json`, logs y copias
individuales. La ejecución operativa local conserva las guardas de loopback,
cuenta sintética, aislamiento de red y metadatos.

### 11.4 S-09: estado real y propuesta pendiente

El baseline versionado conserva SHA-256
`37e03d2001273ea6208e0a0c865ccc4225577d65d07c216acc06b2581c7dfe7d`.
La comprobación real de coherencia da **exit 2** porque su identidad sigue siendo
Terraform 1.16.7 mientras CI y lanzador ya fijan 1.17.1. Permanece fail-closed.

El diff exacto está separado en
`iteration7/security/terraform-cli-1.17.1-baseline.proposed.diff`, con JSON
propuesto y `proposal-validation.json`. Modifica exclusivamente seis campos
de la entrada `terraform`: `reference`, `expected_sha256`, `identity_verified_by`,
`scope_of_acceptance`, `applicability` y `upstream_remediation`. Todos los campos
`risk`, todas las listas de aceptaciones y las otras entradas permanecen
idénticos. Terraform conserva `accepted_findings: []`; el provider no adquiere
una aceptación. **La propuesta no está aplicada y requiere autorización expresa.**
Su revisión documental conserva la propuesta anterior y explica qué controles
causales se reutilizan porque identidad y SHA no variaron.

Los informes autenticados de §10.1 conservan sus fechas: Trivy observó cero
hallazgos en los binarios nuevos Linux/Windows, frente a cinco del CLI anterior
y dos del provider anterior por plataforma. Se verificaron sus hashes antes
de reutilizarlos. La base corresponde a `UpdatedAt=2026-11-10T19:01:23Z` y ya
superó su siguiente actualización; esta iteración no descarga otra base ni
presenta esos resultados como un escaneo CVE actual.

La repetición del comparador con informes históricos identificados dio
**exit 1**, 24 identidades accionables y **9 fuera del baseline**: PostgreSQL 3,
Traefik 2, MinIO 3 y Portainer 1. Terraform nuevo aporta cero en ese inventario.
El comparador de informes no autentica por sí solo los artefactos: se conserva
el bloqueo independiente de coherencia y la evidencia previa de identidad.
La aprobación de los seis metadatos no resuelve esos nueve hallazgos.
No se ejecutaron scanners de vulnerabilidades ni se añadieron excepciones en esta iteración.

Portainer conserva la revisión programada para el **6 de noviembre** y su
comprobación pública tardía, reconfirmada el **11 de noviembre** (§10.2).
La aceptación vence después del **30 de noviembre de 2026 UTC**; continúa el
bloqueo de `x/net`. No se extendió el plazo ni se cambió su digest.

### 11.5 Laboratorio e integridad final

La ejecución utiliza otra copia de los cuatro roots, HOME/APPDATA/TEMP nuevos,
estados locales efímeros y los binarios verificados. El ZIP de Pillow ya cerrado
se reutiliza con SHA-256
`5cda3c9143c14ace1f95183b43a8a9b47cffc1c9c6bfd3c5bdd8c369066b86e8`.
La imagen Floci 2.3.0 y el runtime conservan sus digests. `levantar` terminó en
exit 0: cuenta `000000000000`, publicación exclusiva en loopback, DNS/TCP
externos y metadatos bloqueados. Los resultados finales del ciclo y la retirada
se conservan en `iteration7/floci/`.

**El ciclo nuevo terminó en exit 1.** Antes del fallo aprobó creación de los
60 recursos, Lambda independiente 200 antes de API, contratos y ownership,
HTTP 200, runtime/SDK, idempotencia de medios/aplicación/API exit 0, datos exit 2
solo por las seis clases y dieciséis entradas declaradas, drift reconciliado y
primera destrucción con ausencia en las catorce categorías. Tras reconstruir
medios/datos/aplicación, Invoke agotó el timeout de transporte de **30 s**.

Los timestamps del emulador muestran arranque a `03:35:46.227 UTC`, creación
Docker a `03:36:15.417` y `/health` 200 a `03:36:19.300` del 12 de noviembre UTC:
unos **33,073 s**, posteriores al vencimiento del cliente. No se observó una
excepción de backend ni reinicio/OOM del emulador. La demora varía entre creación
Docker e inicialización; no se atribuye su causa interna al provider sin evidencia.
El 200 tardío por sí solo no demuestra recepción correcta del cliente.
`timeout-analysis.json`, `emulator-failure.log` y `ciclo.log` conservan la causa.

Se reanudó exclusivamente la fase fallida con las mismas funciones y timeout,
sin modificar el árbol principal, el ZIP ni expectativas. La continuación dio
**exit 0**: Lambda reconstruida 200, API creada, ownership disjunto, HTTP 200 y
segundo destroy con ausencia por API en las catorce categorías. Los cuatro states
efímeros quedaron con cero recursos y cero outputs. La retirada del emulador dio
**exit 0**, sin contenedores, redes ni volúmenes de Floci/proyecto restantes.
Los siete contenedores habituales conservan ID, hora de arranque y estado running.
`run.json`, `continuar.log`, `continuation.json`, `bajar.log` y
`verified-summary.json` conservan esas comprobaciones.

La recuperación no sustituye el exit 1 original ni demuestra un ciclo completo
ininterrumpido en verde. Se reutilizaron las fases válidas, evitando repetir
otro ciclo costoso con las mismas fuentes. El límite de transporte
queda como problema de estabilidad local pendiente de una corrección acotada y
su validación; la actualización autorizada no lo cambia silenciosamente.

La calificación CVE con base vigente y los bloqueos de S-09 siguen pendientes
antes de liberar ese gate; actualizar la identidad no equivale a aceptarlos.

H-032-1 continúa **parcial**. La actualización no introduce entrega SQL ni
resuelve DH-032-2: los schemas evaluados en §10.3 siguen sin write-only para
Lambda. Quedan el gate S-09, las decisiones y el cableado final descritos en
la ficha, además de la autorización y evidencia efectiva de AWS de las fases
posteriores. No se realizaron operaciones contra la cuenta AWS ni publicaciones.

### 11.6 Inventario de esta actualización

**30 archivos de infraestructura** respecto al snapshot inicial de la iteración 7;
ninguno eliminado. Los cambios acumulados de Task032 anteriores a ese snapshot
se conservan. El inventario exacto y los estados Git completos están en
`iteration7/inventory.{json,md}` y `personal-blog-{infra,backend}-status-after.txt`.

- Catorce archivos: `versions.tf` y `.terraform.lock.hcl` en cada uno de los siete
  roots enumerados en §11.2.
- Cuatro controles operativos: `scripts/laboratorio/herramientas.py`,
  `.github/workflows/ci-infra.yml`, `scripts/oidc/guards.py` y
  `scripts/terraform_datos/check_plan_convergencia.py`.
- Tres pruebas: `tests/laboratorio/test_herramientas.py`,
  `tests/oidc/test_guards.py` y `tests/terraform_datos/test_check_plan_convergencia.py`.
- Tres runbooks con referencias operativas: `docs/runbooks/github-oidc-bootstrap.md`,
  `docs/runbooks/terraform-state-bootstrap.md` y `docs/runbooks/rds-private-administration.md`.
- Seis documentos de Task032: este reporte, `docs/tasks/TASK-032-deploy-aws-lambda.md`,
  `docs/project-management/STATUS.md`, `docs/architecture/task032-lambda-design.md`,
  `docs/architecture/task032-infra-security-remediation.md` y
  `docs/architecture/aws-local-parity.md`.

El backend conserva **344/344 archivos idénticos** al inicio de esta iteración,
incluidos los cuatro archivos de Pillow. Frontend permanece limpio. Los doce
archivos protegidos de state/backend, el baseline, la evidencia Floci anterior
y el ZIP cerrado conservan sus SHA-256. El cache anterior de herramientas queda
fuera de los ensayos, que utilizan caches y estados aislados.

Gitleaks **8.30.1**, verificado contra su ZIP fijado, dio **exit 0** sobre los
treinta archivos modificados; el control sintético dio el **exit 7 esperado**.
No se añadieron excepciones. El backend no cambió y conserva el diagnóstico de
sus dos falsos positivos históricos, sin volver a escanearlo. La comprobación
de los nueve documentos afectados revisó **480 enlaces/anclas locales, cero
rotos**. `git diff --check` dio exit 0 en ambos repositorios. Los registros y
hashes finales, incluida la revisión incremental de este registro, están en
`iteration7/final-integrity.json` y sus logs. Las pruebas afectadas mantienen
los mismos inputs de código; no se repitieron por cambios solo documentales.

Para cerrar H-032-1 siguen pendientes: aprobar por separado la identidad de
Terraform en S-09, resolver los otros hallazgos bloqueantes y recalificar con
base vigente, resolver la estabilidad local de Invoke, decidir DH-032-2 y
completar/probar el cableado final señalado en la ficha. La creación, readback,
convergencia, TLS, IAM efectivo y mediciones reales de AWS no están demostrados
por estos ensayos y pertenecen a las fases posteriores autorizables de Task032.

## 12. Iteración 8 — identidad S-09 autorizada y diagnóstico local (2026-11-11)

### 12.1 Aplicación exacta de la autorización

Se comprobó que el baseline inicial conservaba SHA-256
`37e03d2001273ea6208e0a0c865ccc4225577d65d07c216acc06b2581c7dfe7d` y que el
diff aprobado seguía correspondiendo byte a byte a la propuesta de la iteración 7.
`git apply --check` dio exit 0 y se aplicó ese mismo diff. El baseline resultante
tiene SHA-256 **`c6fd730c901261a36da9c0223292e7c6e2969c41ef235d61b738ec2116ead93a`**,
idéntico al JSON propuesto y validado previamente.

Solo cambian seis campos de la entrada `terraform`: `reference`,
`expected_sha256`, `identity_verified_by`, `scope_of_acceptance`, `applicability`
y `upstream_remediation`. Tras sustituir exclusivamente esos seis valores en el
JSON previo, se obtiene el JSON resultante completo. Por tanto, `risk`,
`accepted_findings`, las demás entradas, políticas, fechas y metadatos superiores
permanecen idénticos. Terraform mantiene `accepted_findings: []` y el provider
no recibe ninguna aceptación. La autorización resuelve la identidad pendiente
de §11; no acepta un hallazgo ni cierra S-09 global.

El propio baseline remite a §11.1, que conserva los SHA de CLI/provider para
Linux/Windows, fingerprints GPG y URLs oficiales de sumas y firmas. Se enlazó
además la [evidencia de identidad en la matriz de paridad](../architecture/aws-local-parity.md#711-identidad-de-terraform-conservada-en-documentación-versionada),
un archivo ya versionado, con hashes del ZIP Linux, del archivo de sumas y de
su firma. El workflow verifica procedencia antes del escaneo. Los artefactos y
logs temporales son evidencia complementaria; la identidad y su procedencia no
dependen exclusivamente de `tmp/`. No se hicieron descargas ni verificaciones
de firma redundantes: se contrastaron los hashes conservados.

El primer comprobador auxiliar de solo lectura asumió que toda entrada tenía
`risk` y terminó con `KeyError`; algunas entradas no tienen ese campo. Se corrigió
la comprobación mediante equivalencia del JSON completo tras sustituir solo los
seis valores autorizados. El baseline ya aplicado no se alteró por ese error;
las pruebas S-09 siguientes ejecutan el código de validación existente.

### 12.2 Coherencia y suite de seguridad

| Control ejecutado sobre el árbol real | Resultado |
| --- | --- |
| `vulnerability_gate.py --baseline security/vulnerability-baseline.json --comprobar-coherencia .` | **exit 0**, SHA coincidente en baseline, workflow y lanzador |
| `python -B -m unittest discover -s tests/security -p test_*.py -v` | **120 aprobadas, cero fallos, errores u omisiones** |
| Comparador S-09 con los seis informes conservados y hashes comprobados | **exit 1**, 24 identidades accionables, 15 coincidencias y 9 nuevas |

Los tres fallos y el error de identidad de §11.3 desaparecieron. No cambiaron
tests, expectativas ni guardas. La suite incluye sus controles negativos; no se
sustituye el resultado real por las pruebas hipotéticas de la propuesta anterior.
Se utilizó TEMP externo a Git, configuración AWS vacía y metadata deshabilitada.
Comandos, salidas y hashes se conservan en `iteration8/{coherence,suite}-result.json`
y sus logs. El RED de la iteración 7 conserva su validez: el único input funcional
que cambia para esos controles es el baseline autorizado.

### 12.3 Bloqueos independientes que continúan

El comparador se ejecutó de nuevo porque cambió su baseline, reutilizando los
informes existentes sin ejecutar Trivy ni otra auditoría. Sus fechas se conservan;
no es un inventario CVE nuevo ni prueba de ausencia de vulnerabilidades actuales.

| Artefacto | Identidades nuevas fuera del baseline | Severidad de los informes conservados |
| --- | --- | --- |
| PostgreSQL | **3**: `musl` y `musl-utils` 1.2.6-r2, CVE-2026-107891; `zlib` 1.3.2-r0, CVE-2026-85091 | HIGH |
| Traefik | **2**: `go-jose/v4` 4.1.5, CVE-2026-116587; `x/net` 0.60.0, CVE-2026-78661 | HIGH |
| MinIO | **3**: `go-jose/v4` 4.1.4 en minio, CVE-2026-116587; `x/net` 0.60.0 en minio y mc, CVE-2026-78661 | HIGH |
| Portainer | **1**: `x/net` 0.60.0, CVE-2026-78661 | HIGH |

Terraform 1.17.1 y Floci aportan cero identidades accionables en esos informes.
Las quince coincidencias aceptadas conservan exactamente su alcance y fechas;
no equivalen a artefactos sin vulnerabilidades. Portainer mantiene su revisión
programada del **6 de noviembre**, las comprobaciones tardías anteriores del
10/11 de noviembre y el vencimiento después del **30 de noviembre UTC**.
No se consultaron nuevas releases ni se extendió una excepción. El
[plan de remediación acotado](../architecture/task032-infra-security-remediation.md)
sigue siendo propuesta para las otras imágenes. El gate global **permanece fallido**.

### 12.4 Diagnóstico acotado del timeout de Floci

Se reutilizaron los logs, timestamps y estados finales de la iteración 7; no se
ejecutaron Docker, invocaciones ni otro ciclo en esta iteración. El código existente
construye Invoke directo con el timeout de transporte predeterminado de **30 s**.
El camino HTTP del ciclo usa `solicitar_camino_critico`, **120 s por intento**, con
vías DNS/Host hacia loopback; el helper HTTP de 60 s es otro camino. Estos tiempos
de espera del cliente son distintos del tiempo de ejecución configurado de Lambda.

| Observación existente | Launch → health 200 | Launch → contenedor creado | Contenedor creado → health 200 |
| --- | ---: | ---: | ---: |
| Invoke inicial | 27,963 s | 23,727 s | 4,236 s |
| HTTP posterior | 31,369 s | 1,743 s | 29,626 s |
| Invoke de reconstrucción fallido | 33,077 s | 29,190 s | 3,887 s |

El último payload del backend marca 33,073 s; la tabla usa el logger de Floci.
El cliente venció antes del 200 tardío. La variación ocurre en distintas fases
del arranque y no demuestra por sí sola un único cuello de botella interno de
Docker/init ni una regresión del provider. No hay evidencia de excepción
funcional del backend, OOM o reinicio del emulador en el caso examinado.

El reintento de la iteración 7, con los mismos 30 s, completó Lambda/HTTP 200,
segundo destroy/ausencia y retirada; esto demuestra recuperación funcional,
no estabilidad ni un ciclo ininterrumpido aprobado. Se conserva **ciclo exit 1,
continuación exit 0 y retirada exit 0**. Las ocho fuentes y sus hashes se enumeran
en `iteration8/floci-timeout-review.json`; el diagnóstico también queda aquí,
fuera de `tmp/`.

No se cambia automáticamente ningún timeout. Una corrección posterior que se
autorice debería evaluar un presupuesto de transporte explícito y acotado para
Invoke local, separado de la ejecución Lambda, con TDD focalizado y las mismas
aserciones. Estas tres muestras no justifican un nuevo número como estable ni
reintentos generales del handler. No existe una causa nueva que justifique
repetir ahora el ciclo completo. Los tiempos locales no validan D-12 en AWS.

### 12.5 Estado de H-032-1 y preservación del alcance

Quedan exactamente estos frentes antes de cerrar H-032-1:

1. Resolver los nueve hallazgos independientes mediante remediaciones autorizadas
   de las otras imágenes, conservar las revisiones/vencimientos y recalificar
   S-09 con una base vigente. La identidad Terraform ya está resuelta.
2. Resolver y validar de forma focalizada la estabilidad del transporte Invoke
   local, conservando el fallo y las fases válidas del ciclo anterior.
3. Decidir **DH-032-2** y, tras aprobación, implementar/probar entrega y rotación
   SQL conservando la garantía de ausencia de contraseñas en plan/state.
4. Completar el cableado final VPC/SG, ENI/S3/logs y configuración no secreta con
   límites provisionales; probar el grafo y la guarda de planes con entradas
   sintéticas: contratos, hash del ZIP, recursos permitidos, exclusión API/Function
   URL y ausencia de canarios en plan/state/outputs/logs.

H-032-1 sigue **En progreso, parcial**. La preparación y validación efectiva en
AWS, readback, TLS, IAM, convergencia y mediciones corresponden a H-032-2–H-032-4
y requieren sus autorizaciones; no son evidencia aportada por este cambio.
No se modificaron backend, frontend, herramientas, imágenes, secretos, states
ni backends generados. No se ejecutaron commits, pushes, merges ni PR.
Los snapshots Git, hashes protegidos e inventario de esta iteración y los logs
de las comprobaciones documentales están en `iteration8/`.

### 12.6 Continuación documental del 15 de noviembre

Se reanudó el registro interrumpido, sin nuevas implementaciones. Frente al
snapshot inicial de la iteración 8 existen exactamente **seis archivos cambiados**:
`security/vulnerability-baseline.json` y cinco documentos: este reporte, la ficha,
STATUS, la matriz de paridad y el plan de remediación de infraestructura. Todos
los demás archivos de los tres repositorios conservaban sus hashes al reanudar.
La continuación solo completa esos cinco documentos; no vuelve a editar el baseline.

El baseline real conserva SHA-256
`c6fd730c901261a36da9c0223292e7c6e2969c41ef235d61b738ec2116ead93a`, idéntico al
JSON propuesto. La comparación con `baseline-before.json`, sustituyendo solo
los seis campos autorizados de `terraform`, reproduce todo el JSON actual.
Riesgos, aceptaciones, políticas, fechas y demás entradas permanecen idénticos.
La procedencia sigue accesible en §11.1 y en el documento versionado de paridad
§7.1.1, con hashes, fingerprints y URLs oficiales.

Los logs originales de coherencia, suite y comparador conservan los hashes de
sus archivos `*-result.json`. Sus ejecuciones fueron el **12 de noviembre UTC,
11 de noviembre en Guatemala**: coherencia exit 0, **120/120** y comparador
exit 1 con nueve hallazgos independientes. Los inputs de código y los informes
conservados no cambiaron; no se volvieron a ejecutar esas pruebas ni auditorías.
Tampoco se repitió Floci, se hicieron nuevas mediciones o se cambiaron timeouts.
Las comprobaciones de esta continuación se limitan al diff, JSON autorizado,
integridad y documentación; comandos, inventario y resultados se conservan en
`iteration8/continuation-20261115/`.

La validación documental terminó con **`git diff --check` exit 0 en los tres
repositorios**, **466 enlaces locales y cero rotos**, y **Gitleaks exit 0** sobre
los seis archivos de la iteración. Los doce archivos protegidos mantienen sus
hashes. La revisión incremental del presente registro conserva esos controles;
no se ejecutó ninguna suite ni ciclo adicional.

**Orden recomendado, pendiente de autorización:** comenzar por PostgreSQL local
(tres backports APK en la misma rama Alpine, manteniendo PostgreSQL 17.11), seguir
con Traefik (dos hallazgos) y MinIO/mc (tres, con reconstrucción y procedencia más
complejas). Portainer (uno) requiere revisión prioritaria en paralelo por el
socket administrativo y la revisión programada vencida; no se conoce un candidato
corregido a partir de las consultas conservadas del 10/11 de noviembre. No se
afirma cuál es la última release al 15. Su aceptación temporal vence al terminar
el **30 de noviembre UTC**, sin extensión. El nuevo `x/net` ya bloquea el gate.

Los nueve hallazgos medidos son de **imágenes del Compose local/desarrollo**;
no se trasladan a RDS/S3/API Gateway productivos ni prueban seguridad de AWS.
La alcanzabilidad concreta sigue sin demostrarse. PostgreSQL se recomienda primero
por el cambio mínimo identificado; Portainer conserva la prioridad de revisión por
sus privilegios. El detalle y los gates propuestos están en el
[orden vigente](../architecture/task032-infra-security-remediation.md#orden-vigente-propuesto--revisión-documental-2026-11-15).

H-032-1 sigue parcial por los cuatro frentes de §12.5. DH-032-2 permanece pendiente.
No se modificaron backend, frontend, secretos, states ni backends; no hubo
operaciones AWS ni commits, pushes, merges o PR.

## 13. Iteración 9 — candidato aislado PostgreSQL y revisión de Portainer (2026-11-15)

**Resultado:** los tres HIGH autorizados se eliminan en un candidato PostgreSQL
17.11 reproducible y validado funcionalmente. **No se promueve la receta ni se
reemplaza el servicio habitual:** la DB oficial nueva identifica otros 19 HIGH
persistentes y el gate PostgreSQL `zero-tolerance` da **exit 1**. La condición de
promoción del usuario no se cumple. No se aceptó ninguna vulnerabilidad ni se
actualizó otro paquete para obtener un resultado verde.

### 13.1 Alcance, control y procedencia

Se conservaron los árboles de trabajo, las ramas Task032 y sus HEAD. El snapshot
`iteration9/workspace-before.json` y los siete contenedores habituales se
registraron antes de los ensayos. Todo build, volumen, red, base de datos y
runner de pruebas utiliza nombres privados y datos sintéticos.

La receta base permanece en
`postgres:17.11-alpine@sha256:18cfe3ef5e6815560c98237d6216d1e5119702fb0f3894c8785dd58b8bbe5d73`.
Se conserva PostgreSQL **17.11**, Alpine **3.24.1** dentro de la rama 3.24 y los
pins previos `libcrypto3=3.5.9-r0`, `libssl3=3.5.9-r0`, `libuuid=2.42.3-r1`.
No se utiliza `apk upgrade` ni se actualiza el sistema completo.

El [tracker oficial de musl](https://security.alpinelinux.org/vuln/CVE-2026-107891)
confirma el backport 1.2.6-r3 de la rama 3.24; el
[tracker de zlib](https://security.alpinelinux.org/vuln/CVE-2026-85091) confirma
1.3.2-r1. Se descargaron los tres APK del CDN oficial de esa rama y se verificaron
sus firmas con las claves de la base fijada, sin introducir claves nuevas.
URLs, respuestas, SHA-256 y salida `apk verify` están en `iteration9/pg/provenance/`.

El primer build falló porque el índice actual ya ofrece zlib 1.4-r0 y no publica
la entrada 1.3.2-r1. El APK r1 sigue disponible en el CDN oficial y tiene firma
válida. El segundo intento confirmó que `apk add` 3.0.6 no acepta esa URL como
nombre de paquete. La simulación con el APK local firmado y la restricción exacta
sí pasó. El candidato lo obtiene mediante **`ADD --checksum=sha256:…`**, verifica
su firma al instalarlo y lo elimina del filesystem final. No sube zlib a 1.4.
Los logs fallidos se conservan, sin reemplazarlos por afirmaciones de conformidad.

La imagen habitual `personal-blog-postgres:local` contiene OpenSSL 3.5.8, mientras
la receta vigente anterior a esta iteración fija 3.5.9. El primer control de
inventario detectó correctamente esas dos diferencias adicionales. No se cambió
la expectativa ni la imagen habitual: se construyó un **control de la receta
vigente sin modificar**, en aislamiento, para comparar el delta autorizado.
Su inventario difiere del candidato exclusivamente en los tres paquetes previstos.

### 13.2 Hallazgos y paquetes finales

| Hallazgo original | Control de receta | Candidato final | Resultado |
| --- | --- | --- | --- |
| HIGH CVE-2026-107891, `musl` | 1.2.6-r2 | **1.2.6-r3** | Eliminado en el candidato |
| HIGH CVE-2026-107891, `musl-utils` | 1.2.6-r2 | **1.2.6-r3** | Eliminado en el candidato |
| HIGH CVE-2026-85091, `zlib` | 1.3.2-r0 | **1.3.2-r1** | Eliminado en el candidato |

Se conservan **45 nombres de paquetes**, sin añadidos ni retirados. Todas las
otras versiones permanecen iguales al control, incluidos los tres pins previos.
El contrato de inventario rechazó la imagen anterior antes de construir el
candidato (**RED**) y aprobó el inventario real final (**GREEN**). La diferencia
con el control habitual obsoleto también quedó rechazada y documentada.
Evidencia: `pg/inventory-red.log`, `inventory-final-green.log`, los tres inventarios
APK crudos y `security/comparison-final.json`.

### 13.3 Reproducibilidad e identidad

Los builds iniciales A/B no fueron iguales. El análisis de sus capas mostró una
sola diferencia de contenido: el timestamp de construcción escrito dentro de
`/var/log/apk.log`. `SOURCE_DATE_EPOCH` controla metadatos, no el texto de ese log.
Se verificó la opción soportada **`apk --no-logfile`** y se repitieron solo los
builds afectados. Se conserva íntegro stdout/stderr de cada instalación y build;
no se ocultan inventarios ni hallazgos.

Los builds finales **C/D**, con cache deshabilitada para las instrucciones, son
**idénticos byte a byte**, incluidos archivo OCI, índice, manifest, config y capas.
Se usó un builder propio con BuildKit ya fijado por el proyecto
`sha256:28a898719c18a33f4e8000685287fa36fd0dd9560c6440227d3a732d79bb41d8`, sin
cambiar el builder habitual ni CI. Parámetros: `SOURCE_DATE_EPOCH=1794700800`,
`rewrite-timestamp=true`, sin attestations variables de provenance/SBOM en el OCI.

| Identidad del candidato privado `task032-i9-postgres:candidate` | Valor |
| --- | --- |
| Manifest Linux amd64 / Docker ID | `sha256:8a9fadfc528977e4b6576fbc769c5717de8bd6e35d31a89306087730913e0c31` |
| Config | `sha256:5bcadc1fed40ccd67bc8959147947e3b349279cc80027b818e97770b246c32be` |
| SHA-256 del archivo OCI C y D | `03e6f5ec7a4e6903923a0f3bbe4639d93dc8ac74797f461e0c4581b10907609a` |

Artefactos: `pg/candidate-{c,d}.oci.tar`, `reproducibility-final.json` y
`build-contract-final.json`. No se publicó una imagen ni se reasignó el tag del
servicio habitual. El candidato y el control privados quedan disponibles para revisión.

### 13.4 Validación funcional con datos sintéticos

| Comprobación | Resultado |
| --- | --- |
| Arranque y `pg_isready` | Aprobados |
| SQL, transacciones, roles y privilegios | Aprobados; control DDL negativo conservado |
| Contraseña incorrecta desde cliente de la red de ensayo | Rechazada; no se cambió `pg_hba` |
| Usuario y hardening del Compose | `postgres`/UID 70, rootfs readonly, cap-drop ALL, no-new-privileges, tmpfs y volúmenes propios; `/backup` escribible por postgres |
| Migraciones y conexión backend | **10 aprobadas, cero omitidas**, 7,69 s |
| Dump custom y extracción binaria | `pg_dump`/`docker cp`, SHA-256 verificado |
| Restauración | 18 tablas, datos, columnas y 64 constraints conservados, con la salvedad textual siguiente |
| Persistencia tras reinicio | Aprobada sobre el candidato final |

El dump sintético tiene SHA-256
`a02fa266f9cc025d63339bf816380588fd7cd7f953e74261ea8c4fd55457457a`.
Se restauró en una base nueva con `pg_restore --exit-on-error --no-owner
--no-privileges`, manteniendo los contratos locales existentes.

La comparación textual estricta del esquema **falló y permanece registrada como
`strict_metadata_equal=false`**: cinco CHECK equivalentes se vuelven a representar
con casts de elementos en lugar de un cast de array después del dump/restore.
Todos los demás nombres, tipos, columnas, filas, tablas y constraints coinciden.
Se conservaron los cinco pares exactos y se probaron **50 vectores** con valores
válidos, inválidos, Unicode y NULL/UNKNOWN, además de inserciones en constraints
temporales reales. La equivalencia semántica pasó, sin una normalización genérica
ni sustitución de los resultados estrictos.

También se conservan los fallos auxiliares previos del harness: el control de
contraseña contra loopback ejercitaba `trust`, por lo que se corrigió la ruta del
cliente hacia la red interna propia; locale se midió en `pg_database` porque
`lc_collate` no era un GUC disponible. No se modificó la configuración PostgreSQL
ni se relajó la expectativa. Cada intento retiró sus recursos al terminar.

Las diez pruebas se ejecutaron sobre A. Para reutilizarlas en C se compararon los
bytes de las capas base/ADD, el JSON completo de configuración runtime y todos
los ficheros, permisos, owners y enlaces de la capa RUN: solo difiere el log APK.
La restauración, equivalencia y reinicio se probaron además sobre **C final**.
No se repitieron Pillow, suite backend completa, 120 pruebas S-09 ni Floci.
Evidencia: `validation/verified-functional-summary.json`, los logs de cada intento,
`restore-semantics/` y `pg/runtime-equivalence.json`. Backend conserva sus 344 archivos
y sus locks, sin modificaciones.

### 13.5 Seguridad real y decisión de no promover

Se reutilizó Trivy **0.74.0** autenticado por el SHA fijado en CI, dentro de su
imagen inmutable ya cacheada. Se descargó únicamente una DB oficial nueva de
`ghcr.io/aquasecurity/trivy-db:2`, verificando manifest/capa y manteniéndola igual
para control y candidato:

- Manifest DB: `sha256:a7d1079334c4bfcce7c418d9cd4045ac6cd5cdadbd49ec584f718c0075e6a875`.
- SHA-256 DB: `dcbd479f6de2e82a0d1588afe354c12456dcacd4b8f6128e2046ae0623a67f87`.
- `UpdatedAt=2026-11-16T01:11:02Z`, `NextUpdate=2026-11-17T01:11:02Z`.

Los scanners trabajaron sin red, con entrada/DB readonly y sin socket Docker,
inventario completo y todas las severidades. Un primer intento con el tar OCI
no era admitido como entrada por Trivy; se conservó el fallo y se utilizó el
layout extraído de forma segura, verificando hashes de blobs, manifest y config.
Los escaneos válidos dieron exit 0 de ejecución/inventario, no de aprobación S-09.

| Artefacto con la misma DB | Paquetes | HIGH | MEDIUM | Gate PostgreSQL |
| --- | ---: | ---: | ---: | --- |
| Control de receta vigente | 45 | 22 | 7 | Fallido |
| Candidato C final | 45 | 19 | 7 | **exit 1 / 19 accionables** |

Los tres HIGH autorizados desaparecen. No se introdujo ninguna CVE; las 19
identidades accionables completas del candidato son subconjunto exacto de las
22 del control según las funciones reales de S-09. Persisten **16 HIGH en
krb5-libs 1.22.2-r1** y **3 HIGH en libxslt 1.1.43-r3**, detectados también en la
imagen anterior. Trivy indica correcciones 1.22.3-r0 y 1.1.43-r4; quedan fuera de
la autorización y no se calificó su compatibilidad. Los siete MEDIUM se conservan:
cinco de krb5, uno de libxslt y CVE-2026-4738 de zlib, cuya corrección indicada es
1.4-r0. No se aceptaron ni se ocultaron.

El gate del componente se ejecutó con `validar_baseline` y `evaluar_imagen` del
código existente y la entrada PostgreSQL **real, sin modificar**. Evidencias:
`security/comparison-final.json`, `pg-component-gate-final-result.json`,
`final-current-binding.json`, informes crudos y `evidence.md`. No se reescaneó
el resto del stack; sus seis hallazgos de Traefik/MinIO/Portainer mantienen las
fechas de los informes anteriores. No se presenta una auditoría global nueva.

Por `zero-tolerance`, `accepted_findings: []` y la condición de promoción del
usuario, **`docker/postgres/Dockerfile` permanece intacto**. El diff preparado
`pg/postgres-local-three-fixes.proposed.diff` pasa `git apply --check`, pero no
se aplica. No corresponde un diff de identidad/digest S-09: esa entrada vincula
la receta con referencia genérica y no contiene un digest derivado que deba
actualizarse. No se añade un campo ni se cambia `rationale`, política, riesgo,
aceptación o vencimiento. Baseline SHA-256:
`c6fd730c901261a36da9c0223292e7c6e2969c41ef235d61b738ec2116ead93a`.
Decisión exacta registrada en `pg/s09-decision.json`.

### 13.6 Portainer: consulta pública autorizada

Consulta del **2026-11-15 en Guatemala / 2026-11-16 UTC**: GitHub oficial sigue
publicando **2.45.3 LTS**, del 21 de octubre. DockerHub `latest`, `lts`, `sts` y
`2.45.3` resuelven al mismo digest vigente
`sha256:3609c307943bca8e5c492f69ddd6965df177208b50678a4cff28391c8dd4e96e`.
El tag y mantenimiento conservan `x/net` 0.60.0, `containerd/v2` 2.2.5, Docker
CLI 28.5.1, BuildKit 0.25.1 y go-archive 0.1.0. **No se identificó un artefacto
oficial corregido.** Es evidencia de metadata/fuente y de identidad igual al
artefacto ya auditado; no se escaneó ni actualizó Portainer.
[Release oficial](https://github.com/portainer/portainer/releases/tag/2.45.3) ·
[Metadata oficial latest](https://hub.docker.com/v2/repositories/portainer/portainer-ce/tags/latest) ·
[`go.mod` del tag](https://raw.githubusercontent.com/portainer/portainer/2.45.3/go.mod).

Las ocho respuestas oficiales, headers y hashes están en `iteration9/portainer/`.
`review_on: 2026-11-06` sigue vencida y `expires_after: 2026-11-30` no se extiende:
la aceptación temporal termina después del 30 UTC y se rechaza desde el 1 de
diciembre UTC. El nuevo `x/net` ya bloquea independientemente del vencimiento.

### 13.7 Custodia, archivos y pendientes

Cinco instancias funcionales retiraron sus contenedores, redes y volúmenes propios;
no quedan scanners propios. El builder aislado también fue retirado con su volumen.
Los siete contenedores habituales conservan ID, arranque, imagen, montajes y
ejecución. El tag habitual conserva ID
`sha256:ac609895e6e9f8a4a2d4497a304f823217ff4c75e74150bbacc9f4f2e742a0db`.
Se retienen los OCI privados y evidencias sintéticas para revisión, sin desplegar.

Los cambios entregables de esta iteración son solo el reporte, la ficha,
STATUS, el plan de remediación y la nota de paridad. El candidato, el diff no
aplicado, scripts de ensayo, snapshots e informes viven en `tmp/task032/iteration9/`.
Receta principal, Compose, pins, baseline, backend, frontend y archivos protegidos
de states/backends permanecen intactos. No hubo operaciones AWS ni commits,
pushes, merges o PR.

H-032-1 sigue parcial. Para avanzar con PostgreSQL que cumpla S-09 se requiere
otra autorización acotada para investigar y remediar krb5-libs/libxslt y revisar
el MEDIUM de zlib; esta iteración no la infiere. Siguen pendientes los hallazgos
de otras imágenes, estabilidad del transporte Invoke local, **DH-032-2** y
cableado/guardas finales de Lambda. No se inicia Task033 ni despliegue productivo.

La revisión final acotada de diff, enlaces locales, contenido entregable e
integridad se completó posteriormente y se conserva en
`iteration9/closure-20261122/final-validation.json` y sus logs. Los
resultados de seguridad y de restauración anteriores permanecen separados de
esas comprobaciones documentales; ningún gate fallido se convierte en conforme.

### 13.8 Cierre documental pendiente completado el 2026-11-22

Se verificaron nuevamente Git y los hashes de los registros, sin repetir builds,
pruebas SQL/backend, recuperación o escaneos de la iteración 9. Los OCI C/D
conservan el mismo SHA-256 registrado; los informes de inventario, gate y cada
intento funcional coinciden con sus hashes de vinculación. Se conserva
`strict_metadata_equal=false` y el gate PostgreSQL **exit 1 / 19 accionables**
de aquella DB fechada. Ningún intento fallido se sobrescribió.

El cierre anterior se había detenido en la comparación de Traefik porque trataba
la lista de montajes como ordenada. Los snapshots conservan el mismo conjunto
de montajes y todos sus atributos, junto con ID, arranque, imagen y ejecución.
La comprobación nueva compara un multiconjunto de objetos completos: no ignora
Source, Destination, Type, RW ni duplicados. Se preservó el comprobador original
sin editar y el diagnóstico en `closure-20261122/mount-order-analysis.json`.
Los siete contenedores habituales coinciden y no quedan recursos propios I9.

Checks pendientes completados: **`git diff --check` exit 0 en los tres repositorios,
470 enlaces locales y cero rotos, Gitleaks acotado exit 0** sobre los cinco documentos
y el borrador de receta. Los doce archivos protegidos, el baseline, las recetas
reales, el backend y el frontend permanecen intactos. Las únicas diferencias
entregables frente al inicio de I9 son los cinco documentos indicados en §13.7.
Los resultados son de cierre documental al 22; no se presentan como nuevos
escaneos CVE. La nueva evaluación autorizada de PostgreSQL y Portainer 2.45.4
queda separada de la historia de I9.

## 14. Iteración 10 — evaluación aislada de PostgreSQL y Portainer (2026-11-24)

**PostgreSQL local.** El candidato con `libxml2 2.13.9-r3` cumple `zero-tolerance`
con **0 accionables** y pasó las validaciones funcionales afectadas. La receta
y los insumos quedan preparados para revisión. **Portainer.** 2.45.4 sigue
siendo la última CE/LTS observada y su binario conserva los tres hallazgos
pendientes. Los resultados de la imagen PostgreSQL candidata y la coherencia
del baseline no cierran el comparador global S-09.

### 14.1 Recuperación de la evidencia del 22 de noviembre

El cierre documental de la iteración 9 está en §13.8. Para la primera parte de
la iteración 10 se contrastaron los hashes de ambos OCI, informes Trivy, gate,
dump y resultados de los tres intentos funcionales. Los builds del candidato
de dos parches tienen el mismo SHA-256
`bb25a99b22b6e4528c7f165ec6b9164b5039d79076719ffacf21bf0cd55feb41` y manifest
`sha256:df84e2799872735e70d5b3070bc1be628df1213da95a85526f293e6f2cc0f9e5`.
La comparación con el OCI I9 comprobó dos cambios de versión en 45 paquetes:
`krb5-libs` 1.22.2-r1 → 1.22.3-r0 y `libxslt` 1.1.43-r3 → 1.1.43-r4.

La DB del **2026-11-23 01:05 UTC** (22 local) registró **20 HIGH, 13 MEDIUM y
4 LOW** en el control I9 frente a **1 HIGH, 7 MEDIUM y 4 LOW** en el candidato.
Desaparecieron los **19 HIGH** autorizados. CVE-2026-86144 ya figuraba en el control
con `libxml2` 2.13.9-r2. La evaluación real del componente quedó en **exit 1**.

Los primeros intentos de build conservan el fallo de checksum de zlib, los
errores del harness y la resolución de pins retirados. El build válido utilizó
el OCI I9 por digest como contexto. Las diez pruebas backend y `xslt_process`
aprobaron en el primer intento funcional. El `ldd` sobre el plugin `pgxml.so`
mostró símbolos que resuelve el backend PostgreSQL al cargarlo. Se conserva
ese resultado y la comprobación auxiliar que todavía esperaba que `ldd` listase
la biblioteca consultada entre sus propias dependencias. El tercer intento
aprobó la comprobación de las bibliotecas independientes, la restauración y
el reinicio con el mismo candidato. Conservó `strict_metadata_equal=false`
para cinco CHECK. El registro de cada intento y su limpieza tiene su hash en
`iteration10/resume-20261124/historical-integrity.json`. Se reutilizaron esas
mediciones del 22 local. El nuevo artefacto con otro `libxml2` recibió sus propias
regresiones y escaneo.

#### Identidades HIGH de la primera parte

Las 16 filas Kerberos corresponden a `krb5-libs` **1.22.2-r1 → 1.22.3-r0**. Las
tres filas XSLT corresponden a `libxslt` **1.1.43-r3 → 1.1.43-r4**. HIGH es la
severidad del inventario Trivy. Las condiciones se resumen a partir de los
avisos y registros archivados, sin ensayar explotación.

| CVE | Condición descrita por la fuente |
| --- | --- |
| CVE-2026-107364 | Procesamiento ASN.1 por el KDC accesible a clientes sin autenticar. Riesgo de caída. |
| CVE-2026-112315 | `kadmind` con RPCSEC_GSS. Fugas de memoria durante la decodificación fallida antes de autenticar. |
| CVE-2026-112316 | Cliente autenticado ante `kadmind`. Fuga en la decodificación de datos de administración RPC. |
| CVE-2026-112317 | KDC o `kadmind` que llega a la ruta de error al descifrar material de claves. Riesgo de agotamiento de memoria. |
| CVE-2026-112318 | Operación RPC de políticas de un cliente autenticado. Caída al procesar un nombre nulo. |
| CVE-2026-112319 | Cliente autenticado ante `kadmind`. Asignaciones XDR sin límite causan consumo de memoria o CPU. |
| CVE-2026-112320 | `kadmind` y cambio de modalidad de autenticación en GSS-RPC. Riesgo de agotar memoria. |
| CVE-2026-112321 | Ruta de error de inicialización AUTH_GSSAPI previa a autenticar contra `kadmind`. Riesgo de fuga. |
| CVE-2026-112322 | Limpieza de estados AUTH_GSSAPI en `kadmind` expuesto. Riesgo de consumo de CPU. |
| CVE-2026-112323 | Fallos de inicialización AUTH_GSSAPI en `kadmind` expuesto. Riesgo de agotar memoria. |
| CVE-2026-118380 | Atacante activo en la red frente a servicios RPCSEC_GSS. Riesgo sobre integridad y confidencialidad del RPC. |
| CVE-2026-119079 | KDC que decodifica secuencias ASN.1 sobre TCP antes de autenticar. Riesgo de consumo de CPU. |
| CVE-2026-40355 | Aplicación que acepta GSS con NegoEx registrado. Una entrada remota puede hacer caer el proceso. |
| CVE-2026-40356 | Aceptación GSS con NegoEx registrado. La decodificación remota puede ocasionar una lectura inválida y caída. |
| CVE-2026-71199 | Cliente autenticado en un entorno que exige indicadores de autenticación. Riesgo de eludir la exigencia. |
| CVE-2026-71200 | KDC con PKINIT habilitado y entrada previa a autenticar. Riesgo de caída. |
| CVE-2026-125350 | Aviso de Chromium relativo a procesamiento XML de contenido no confiable y uso después de liberar. Alpine registra el backport XSLT. |
| CVE-2026-87636 | Aviso de Chromium relativo a confusión de tipos al procesar XML. Alpine registra el backport XSLT. |
| CVE-2026-9947 | Aviso de Chromium relativo a uso después de liberar al procesar XML. Alpine registra el backport XSLT. |

Los detalles y los JSON originales se conservan en `iteration10/pg/official/`
y `original-19-findings.json`. La inclusión de las bibliotecas en el inventario
acredita el requisito de parcheo de S-09. El ensayo del blog usa SCRAM y una
transformación XSLT sintética. La autenticación de un realm Kerberos y la
alcanzabilidad de los casos del navegador quedan sin demostrar. La simulación
APK resolvió ambos parches con dependencias ya instaladas. Kerberos usa musl,
bibliotecas de OpenSSL, com_err, keyutils, verto y su configuración. XSLT usa
musl y `libxml2`. [Avisos MIT Kerberos](https://web.mit.edu/kerberos/advisories/) ·
[Alpine SecDB 3.24](https://secdb.alpinelinux.org/v3.24/main.json).

### 14.2 Continuación autorizada con libxml2

Alpine 3.24 publica **`libxml2 2.13.9-r3`** como backport de CVE-2026-86144.
La condición descrita es el procesamiento XInclude con un cargador de recursos
que interpreta entradas externas y pierde la restricción de red configurada.
El APK oficial x86_64 tiene SHA-256
`8b37229c4761cf0eef5089045283526ef43bf335073050515010d34a313186ed` y commit
aports `c7ab030c13f6ad20df0913a5f24c00734f214de8`. Sus dependencias de musl,
liblzma y zlib quedaron satisfechas en la imagen existente.
[Alpine SecDB](https://secdb.alpinelinux.org/v3.24/main.json) ·
[Registro CVE](https://www.cve.org/CVERecord?id=CVE-2026-86144).

La consulta de `libssl3 3.5.9-r0` al CDN y a los mirrors oficiales comprobados
devolvió 404. El índice previo también había retirado revisiones de zlib y
OpenSSL. Se conservan los resultados de las consultas y los fallos de build de
la primera parte. El **paquete portable** en `Task032-entrega/postgres17.11-alpine3.24-20261124/`
contiene el OCI I9 inmutable de 17.11, los tres APK firmados, locks de hashes,
receta y verificador. El OCI preserva las capas con los pins históricos.
La receta comprueba los tres hashes y las firmas contra las claves Alpine de
esa base. Los paquetes se montan readonly durante el build. Los dos builds
finales A/B se ejecutaron con builder `NetworkMode=none`, `apk --no-network`
y timestamp fijo. Los insumos del build provienen del paquete portable.

| Identidad final Linux amd64 | SHA-256 |
| --- | --- |
| Archivo OCI A y B, idénticos byte a byte | `d7981faa3efedfb850d0b74580a24cf81b88add3c8eb7455144b8af072cdac32` |
| Manifest | `43fa2ffe2104ffc3cbb4e8aef73a14ab5e89bf7b526b31806772a8358ecbe41a` |
| Config | `ab56c998ddb032d1d06e271909ef843ee633e226b3d186ea41282be33deb2016` |

El inventario APK y Trivy coincide en **45 paquetes**. Frente al candidato de
dos parches cambia únicamente `libxml2` 2.13.9-r2 → 2.13.9-r3, incluyendo su
identidad APK. Todas las otras versiones e identidades de paquete coinciden.
Frente a la receta anterior a I9 cambian exactamente musl/musl-utils, zlib,
krb5-libs, libxslt y libxml2. Así quedan preservados los pins anteriores a esta
autorización, incluidos `libcrypto3`/`libssl3` 3.5.9-r0 y `libuuid` 2.42.3-r1.

Trivy 0.74.0 verificado escaneó control y candidato por OCI con la misma DB
oficial **2026-11-25 01:10 UTC**, del 24 local, SHA-256
`7092a2aee1cf93bad961bd4d0e0724bb332c5cd89b5f94aa741afa931f48576a` y
manifest `sha256:9b7c42a48da54a9f7ca68e4682a06dbff5c57ea4b6b274a86e69e1a9a056a2af`.
Los escaneos se ejecutaron sin red, socket o actualizaciones de DB internas.
Desapareció CVE-2026-86144 y el inventario pasó de **1 HIGH, 7 MEDIUM, 4 LOW** a
**0 HIGH/CRITICAL, 7 MEDIUM, 4 LOW**, sin identidades nuevas. El evaluador real,
con la entrada `zero-tolerance` y el baseline intacto, devolvió **exit 0 con
0 accionables** para PostgreSQL. Coherencia del baseline también dio exit 0.
La versión de OpenSSL permanece dentro del conjunto previamente autorizado.

### 14.3 Contratos del candidato y propuesta de receta

Las **10 pruebas de migraciones y conexión** sobre la imagen final dieron exit
0 y cero omisiones. Aprobaron arranque, salud, UID 70, hardening, SQL y controles
negativos de DDL, autenticación remota y escritura sobre raíz readonly.
`xslt_process`, `XMLPARSE`/`xpath` y `ldd` sobre `libxml2`, `libxslt` y GSS
aprobaron. El dump custom, restauración de **18 tablas y 64 constraints** y
persistencia tras reinicio también aprobaron. Los **cinco CHECK** conservan
su diferencia textual, `strict_metadata_equal=false`. Aprobaron la comprobación
semántica de los cinco pares, los **50 vectores** y las inserciones de prueba.
Se retiraron los recursos de la validación. Los intentos de I9 y de la primera
parte de I10 se mantienen con sus códigos y diagnósticos originales.

`postgres-recipe.proposed.diff` contiene la receta probada y sus APK/sumas.
Pasó `git apply --check` y quedó preparado para revisión. Su adopción requiere
aprobar la custodia compartida del OCI base y proporcionar el contexto verificado
`pg_i9` en los puntos de build de Compose y CI. La receta actual recibe un ARG
upstream y aún carece de ese contexto. El paquete portable reproduce el candidato
en una estación separada con la imagen BuildKit fijada. Se preserva el camino de
renovación futura de los insumos oficiales. La entrada PostgreSQL de S-09 sigue
vinculada a la receta, con tolerancia cero y sin digest derivado para actualizar.

### 14.4 Portainer

El **22 local** se comprobaron los manifests oficiales y se comparó el binario
2.45.4 con el tarball oficial verificado. La medición registró **312 paquetes,
9 HIGH, 15 MEDIUM y 5 LOW en cada versión**. Los siete accionables tienen las
mismas identidades en 2.45.3 y 2.45.4. CVE-2026-78661 y CVE-2026-95839 quedan
fuera del baseline. CVE-2026-95837 conserva su coincidencia con la aceptación
temporal del digest fijado. El inventario incluye dos HIGH Docker sin revisión
corregida indicada. No se demostró remediación de ninguno de los tres objetivos.
El candidato 2.45.4 tiene índice oficial
`sha256:18616fff2998f8ca0e8ebe7f028658ae1682859cf43f212f81a849c1093ad639` y
manifest amd64 `sha256:0896b627101b651102f4890968a39f6c245f05bf64f028f4723258cc831e2b3e`.

El ensayo sintético **exit 0** verificó HTTPS, setup token, autenticación,
usuarios y certificado tras actualización y reinicio, y rollback con la copia
vieja preservada. El primer intento del harness falló al conectar con la red
interna y se conserva. El ensayo no ejercitó administración del daemon del host
ni migración del volumen habitual. La metadata del contenedor habitual declara
2.45.1, mientras el pin del repositorio es 2.45.3. No se leyó el volumen ni se
accedió a la API habitual. La comparación y los informes son del 22 local.

La **consulta oficial del 24 local** volvió a identificar **2.45.4 LTS** en
GitHub y el mismo digest en los tags LTS y STS de DockerHub. No apareció una
release CE posterior. Se distinguieron las mejoras de autorización de la
aplicación de las dependencias que sigue señalando el escáner. Las notas de la
línea anterior 2.39.9 no acreditan un downgrade compatible. La propuesta
independiente en `Task032-entrega/portainer-20261124/decision.md` compara las
alternativas y conserva el diff 2.45.4 bloqueado para revisión.
[Releases oficiales](https://github.com/portainer/portainer/releases/latest) ·
[Tag LTS oficial](https://hub.docker.com/v2/repositories/portainer/portainer-ce/tags/lts).

Se recomienda **pausar temporalmente Portainer** con autorización y conservar
su volumen. Se pierde la consola, con Docker CLI o Docker Desktop disponibles
para operar el entorno local. El arranque del Compose completo puede reactivar
el servicio y el respaldo admite `-SkipPortainer`. El workflow continúa
escaneando el pin, así que una pausa no resuelve S-09. El vencimiento del
**30 de noviembre de 2026 UTC inclusive** sigue intacto. El baseline rechazará
la aceptación temporal desde el 1 de diciembre UTC. No se recomienda aplicar
el diff de 2.45.4 como remediación de las CVE pendientes.

### 14.5 Estado y custodia

H-032-1 sigue **en progreso y parcial**. Queda pendiente aprobar la adopción de
la receta PostgreSQL y sus insumos, decidir la pausa de Portainer o esperar una
identidad corregida, y resolver los hallazgos fechados de Traefik y MinIO. Las
validaciones de estabilidad del Invoke local, DH-032-2 y el cableado y guardas
finales de Lambda permanecen pendientes. La preparación AWS corresponde a los
hitos posteriores. No se avanzó Task033.

Al reanudar, los siete contenedores habituales conservaban sus ID, imágenes
y montajes. Sus horas de arranque cambiaron entre sesiones. Se tomó un snapshot
nuevo como control de esta continuación y se verificó su integridad al cerrar.
Se retiraron los dos builders de Task032 con sus estados de build y las redes,
volúmenes y contenedores de los ensayos. El registro final está en
`iteration10/resume-20261124/final-validation.json`. Se conservaron los doce
archivos protegidos, el baseline, las recetas de servicios, backend y frontend.
No se realizaron operaciones contra AWS ni commits, merges, pushes o PR.

El cierre verifica `git diff --check`, enlaces locales, integridad de los
artefactos, Gitleaks sobre los entregables y aplicación de los diffs en modo
comprobación. El ensayo de aplicación en copia aislada comprobó igualdad de
la receta y sus APK con los insumos construidos. Se conserva el primer intento
del comprobador de enlaces, que encontró ausente el entorno Markdown previo.
Se reutilizaron sus wheels verificados en un entorno aislado y se verificó el
ZIP oficial de Gitleaks 8.30.1 contra el mismo hash ya fijado.

## 15. Iteración 11 — adopción PostgreSQL y pausa Portainer (2026-11-24)

### 15.1 PostgreSQL

Se aplicó el diff autorizado de la entrega I10. Sus cinco archivos, Dockerfile,
tres APK y `SHA256SUMS`, coinciden byte a byte con la entrega validada. El
[manifiesto](../../docker/postgres/build-manifest.json) conserva PostgreSQL
17.11, Alpine 3.24.1, Linux amd64, las 45 versiones instaladas y su procedencia.

| Paquete corregido | Versión fijada | Custodia |
| --- | --- | --- |
| `musl` | `1.2.6-r3` | OCI base I9 |
| `musl-utils` | `1.2.6-r3` | OCI base I9 |
| `zlib` | `1.3.2-r1` | OCI base I9 |
| `krb5-libs` | `1.22.3-r0` | APK oficial firmado |
| `libxslt` | `1.1.43-r4` | APK oficial firmado |
| `libxml2` | `2.13.9-r3` | APK oficial firmado |

OCI base `sha256:8a9fadfc528977e4b6576fbc769c5717de8bd6e35d31a89306087730913e0c31`.
OCI final `sha256:43fa2ffe2104ffc3cbb4e8aef73a14ab5e89bf7b526b31806772a8358ecbe41a`.
El archivo OCI final reproduce el SHA-256
`d7981faa3efedfb850d0b74580a24cf81b88add3c8eb7455144b8af072cdac32`.
Se conserva el patrón privado de MinIO para la base. El consumidor normal
resuelve exclusivamente GHCR por digest, con el modelo de lectura existente
y sin ampliar permisos del workflow. Tres APK de 1,4 MB en conjunto preservan
sus firmas y hashes en el árbol. El OCI base de aproximadamente 122 MB se
custodiará fuera del historial Git. [Construcción y publicación propuesta](../../docker/postgres/README.md).

El ensayo en un directorio limpio sobre Ubuntu 24.04 usó los archivos que
llevará el repositorio y una copia OCI a OCI hecha con ORAS Linux 1.4.0
verificado. BuildKit fijado, con red `none`, produjo el hash esperado. Se
conservan las advertencias DNS de `apk` al intentar consultar los índices.
El build completó la instalación firmada sin acceso a esos índices. Docker
Desktop cargó el mismo digest. El Compose aislado inició PostgreSQL con
usuario `postgres`, filesystem de solo lectura, sin capabilities ni puertos
publicados, dos volúmenes sintéticos, health correcto y SQL `170011|blog_local`.
El primer `compose down --volumes` dejó el contenedor one-off. Tras identificar
su ID y etiquetas se retiraron el contenedor, la red y los dos volúmenes. Se
verificó ausencia final y el builder efímero quedó retirado.

El `attest` ligó el informe Trivy I10 del 24 local al config digest, DiffIDs y
45 paquetes del OCI reconstruido. Con el baseline real, PostgreSQL dio
**exit 0 y cero accionables**, siete MEDIUM y cuatro LOW en inventario. Es una
reevaluación del mismo informe y artefacto. La coherencia S-09 dio **exit 0**.
El último comparador global aplicado previamente dio **exit 1**. Traefik,
MinIO y Portainer siguen bloqueando su cierre con sus informes fechados.
Se conservan las pruebas funcionales de I10, sus cinco diferencias CHECK
textuales y los intentos fallidos. El ensayo de I11 cubre la nueva integración.

### 15.2 Portainer

La pausa se ejecutó por ID en Docker Desktop. El contenedor real 2.45.1 usa
`sha256:4d616db18cfeb5dd41a69c0958bc825c84483ea9cde1106eb82a5d26f3bd8b0e` con
el volumen `personal-blog-local_portainer_data` en `/data` y socket Docker
montado `ro`. Sigue detenido con la misma imagen, volumen, montajes y huella
de configuración. Los servicios del blog conservaron ID, imagen y arranque.
Sitio, `/health`, `/ready` y `/minio/health/live` dieron HTTP 200 antes y
después. Se conserva el primer intento de inspección que consultó un campo
health ausente. Se corrigió la lectura antes de detener el contenedor.

El Compose activo incluye `portainer` en el arranque general. Se verificó
que el arranque por servicios documentado carece de dependencias hacia él.
El diff de perfil optativo en `Task032-entrega/portainer-20261124/`
pasó `git apply --check` y `compose config`: omitió Portainer por defecto y
conservó su configuración al activar el perfil. La propuesta queda separada.
Continuarán el escaneo del pin 2.45.3 y el vencimiento del **30 de noviembre
de 2026 UTC** inclusive. Los resultados de 2.45.4 permanecen como evidencia
de I10. [Arranque, respaldo y reactivación](../runbooks/local-environment.md#4-arranque).

### 15.3 Cierre offline

Se registraron RED del nuevo verificador y de la configuración anterior de
CI y Compose. Aprobaron **82 pruebas afectadas**: siete del artefacto, quince
de drivers y conexión CI/Compose, 27 de política de artefactos, 28 del
comparador, dos del addendum Floci y tres de puertos del laboratorio. El
primer intento de las pruebas del comparador en Windows dio 18 errores de
decodificación de salida (`cp1252` frente a UTF-8). Las 28 aprobaron en Ubuntu
24.04, con la salida UTF-8 que espera la suite, sin editar sus pruebas. Los
negativos cubren ausencia o alteración de base, un
APK o Dockerfile modificado, identidad e inventario del informe, fallo de
registro sin fallback y rechazo de un OCI final incorrecto antes de load.
Se comprobaron YAML y sintaxis Bash de 34 pasos del workflow, los enlaces
locales, `git diff --check`, el alcance de cambios y el escaneo Gitleaks de la
entrega. Los logs se conservan en `tmp/task032/iteration11/`. Los doce archivos
protegidos conservan los hashes y el baseline conserva
`c6fd730c901261a36da9c0223292e7c6e2969c41ef235d61b738ec2116ead93a`.

**H-032-1 sigue en progreso.** Falta publicar la base I9 en el package privado
`ghcr.io/jeffersondavila/personal-blog-postgres-base:17.11-alpine3.24-task032-i9`
con autorización, comprobar su lectura autenticada y confirmar el workflow en
un runner de GitHub Actions cuando corresponda. El PostgreSQL habitual sigue
con su imagen anterior. Después corresponden las validaciones acotadas de
Traefik y MinIO y una identidad oficial corregida para Portainer. Siguen
pendientes DH-032-2, el cableado y las guardas finales de Lambda, la estabilidad
del Invoke local y la posterior fase AWS. El trabajo se mantuvo en el alcance
offline de Task032. [Orden recomendado](../architecture/task032-infra-security-remediation.md#orden-recomendado-tras-i11).

### 15.4 Continuación del 25 de noviembre

La recuperación verificó los 1 057 archivos registrados al terminar I11 y
los hashes de los dos archivos OCI. La receta, el manifiesto, el verificador,
Compose y el workflow son los mismos que produjeron la reconstrucción Ubuntu
24.04 y el ensayo de Compose. La regla `docker/postgres/apks/*.apk binary`
ahora declara explícitamente los tres paquetes en Git. `git check-attr` muestra
`-text`, `-diff` y `-merge`. Los tres SHA-256 coinciden con la entrega y con el
manifiesto y Git conserva los mismos blobs al aplicar sus atributos. Se conservan
las 82 pruebas de I11 y los comprobantes de integridad y reproducción. El gate
individual PostgreSQL sigue documentado con el informe Trivy de I10, `exit 0`
y cero accionables. La última ejecución global permanece en `exit 1`.

Se verificó que el OCI base contiene 120 258 942 bytes entre el manifiesto,
la configuración y las capas. El destino privado, los scopes del publicador
y lector, la comprobación de visibilidad y la lectura de vuelta están listos.
La política pública de GitHub al 25 de noviembre estima USD 0 al mes por esa
custodia y transferencia. El OCI base original es el único artefacto a publicar.
La publicación es la única autorización nueva para completar esta integración.
La prueba de CI alojado depende además del flujo Git habitual y autorizado, que
hará disponible el workflow con sus disparadores de `push` y `pull_request`.
[Procedimiento y fuentes de costo](../../docker/postgres/README.md#publicación-inicial-propuesta).

En el Compose vigente, `admin` agrega únicamente `migrations` y Portainer
sigue habilitado en el arranque general. Los cinco servicios del blog carecen
de dependencias hacia él. Los runbooks indican arranque explícito, respaldo
con `-SkipPortainer` y recuperación del blog separada de la de Portainer. La
lectura de los scripts confirma que el respaldo solo reanuda un Portainer
que estaba en ejecución y que el ensayo de recuperación usa recursos temporales.

La propuesta separada `Task032-entrega/portainer-20261124/portainer-profile-with-ci.proposed.diff`
agrega `profiles: [portainer]` y conserva la cobertura de los siete servicios en
CI con ambos perfiles. Pasó `git apply --check` y `compose config` con la
plantilla de entorno. En Compose v5.0.1, `up`, `start`, `restart` y una ejecución
administrativa mantuvieron detenido el servicio sintético con su perfil inactivo.
El ensayo aislado usó Alpine sin red, socket ni volúmenes habituales y terminó
sin recursos efímeros. El Compose activo y el escaneo S-09 de Portainer se
conservan. El perfil separado es opcional para los procedimientos documentados
y se requiere para excluir Portainer del arranque general. Su aceptación
mantiene el vencimiento del 30 de noviembre de 2026 UTC inclusive.

La lectura final confirmó que Portainer sigue detenido y que conserva el mismo
ID, imagen, configuración y volumen. Cinco servicios del blog y el builder
habitual de MinIO conservan ID, imagen y montajes. Su hora de arranque difiere
de la muestra anterior y precede a la captura de esta continuación. El primer
cotejo que exigía igualdad de esas marcas quedó registrado. Los cuatro endpoints
de loopback volvieron a dar HTTP 200. La evidencia de esta continuación se conserva
en `tmp/task032/iteration11/closure-20261125/`.

## 16. Iteración 12 — perfil Portainer y publicación PostgreSQL

### 16.1 Base PostgreSQL I9

El usuario autorizó publicar y leer de vuelta exclusivamente
`ghcr.io/jeffersondavila/personal-blog-postgres-base:17.11-alpine3.24-task032-i9`.
Se comprobó el SHA-256 del tar original
`03e6f5ec7a4e6903923a0f3bbe4639d93dc8ac74797f461e0c4581b10907609a`, el manifiesto
`sha256:8a9fadfc528977e4b6576fbc769c5717de8bd6e35d31a89306087730913e0c31`, la
configuración y las capas. Se verificaron 14 blobs y el binario ORAS 1.4.0.
La base conserva los bytes de la entrega. La política publicada de GHCR permite
custodiar y transferir esos 120,3 MB a **USD 0 al mes estimados**.
[Facturación de GHCR](https://docs.github.com/en/billing/concepts/product-billing/github-packages#free-use-of-github-packages).

La comprobación autenticada del propietario detectó `write:packages` con
scopes ajenos a esta operación en las dos credenciales locales disponibles.
Queda pendiente autenticar un PAT acotado de publicación y el principal de
solo lectura. No hubo escritura en GHCR. La copia aislada de fuentes está
preparada para la construcción a partir de la lectura remota. Debe obtener
`sha256:43fa2ffe2104ffc3cbb4e8aef73a14ab5e89bf7b526b31806772a8358ecbe41a`.
La reconstrucción local de I11 y el S-09 individual `exit 0` con cero
accionables conservan su evidencia. La ejecución real en GitHub Actions
queda pendiente de la publicación autorizada de la rama.
[Procedimiento y permisos](../../docker/postgres/README.md#publicación-inicial-propuesta).

### 16.2 Perfil de Portainer

El diff aprobado pasó `git apply --check` y se aplicó a Compose y CI. Se
verificaron cinco servicios por defecto, seis con `admin`, seis con
`portainer` y los siete con ambos perfiles. El paso afectado de CI conserva
su sintaxis y las 15 pruebas del workflow aprobaron. Se reutilizaron los
cinco casos de arranque del ensayo sintético con Compose v5.0.1. El contenedor
habitual permanece detenido. Se conserva el pin escaneado de Portainer y el
vencimiento del **30 de noviembre de 2026 UTC inclusive**.
[Runbook de arranque](../runbooks/local-environment.md#4-arranque).

### 16.3 Bloqueos

H-032-1 sigue en progreso. El último S-09 global dio `exit 1` y siguen
pendientes Traefik, MinIO y Portainer. La próxima remediación acotada propuesta
es validar el digest oficial ya identificado de Traefik 3.7.17. Comparar las
dependencias de `go-jose/v4` y `x/net` y la capa Alpine, escanear la imagen
final y probar las rutas frontend y API y sus controles de exposición en
Compose aislado. La decisión DH-032-2 y las guardas y estabilidad de Lambda
siguen pendientes. [Plan de remediación](../architecture/task032-infra-security-remediation.md#orden-recomendado-tras-i11).

## 17. Iteración 13 — PostgreSQL, Traefik y MinIO/mc

### PostgreSQL terminado offline

La credencial existente del propietario se usó con la autorización acotada a
`ghcr.io/jeffersondavila/personal-blog-postgres-base:17.11-alpine3.24-task032-i9`.
El tag estaba ausente antes de la escritura. El primer intento de copia agotó
su tiempo de espera. Se consultó de nuevo el destino y el reintento confirmó
el tag y la visibilidad privada. El manifiesto remoto es
`sha256:8a9fadfc528977e4b6576fbc769c5717de8bd6e35d31a89306087730913e0c31`.
La lectura autenticada verificó los 14 blobs y su identidad con el original.

El build de Ubuntu 24.04 tomó la base leída de GHCR, usó el builder sin red
y devolvió el manifiesto final
`sha256:43fa2ffe2104ffc3cbb4e8aef73a14ab5e89bf7b526b31806772a8358ecbe41a` y el
SHA-256 de archivo `d7981faa3efedfb850d0b74580a24cf81b88add3c8eb7455144b8af072cdac32`.
Se conserva la evidencia S-09 de I10, exit 0 con cero accionables, vinculada a
los mismos bytes. Queda pendiente la ejecución alojada con el principal de CI.
El PostgreSQL habitual permanece intacto. [Procedimiento](../../docker/postgres/README.md#publicación-inicial-propuesta).

### Traefik 3.7.17

El índice oficial fijado es
`sha256:f4bb143d1135a579b630ed491e17ec50f6f7c9c6a30585ff3d385471d2a86f5a` y su
manifiesto Linux amd64 es
`sha256:e15b8921020b4fd81de5746b170dfceec221d2450711449f6427e4692881511a`.
El binario construido contiene `go-jose/v4` 4.1.6 y `x/net` 0.62.0. Desaparecieron
CVE-2026-116587 y CVE-2026-78661. El gate de tolerancia cero dio **exit 0 y cero
accionables** con Trivy 0.74.0 y la DB publicada el 26 UTC. El inventario
conserva doce MEDIUM y cuatro LOW. Los pins de OpenSSL siguen iguales.
[Release oficial](https://github.com/traefik/traefik/releases/tag/v3.7.17).

En Compose aislado aprobaron ocho rutas, tres negativos, el health check,
loopback, usuario 65532, filesystem de solo lectura, capabilities descartadas,
ausencia de socket y redacción de un canario de logs. El primer fixture HTTP
no arrancó con BusyBox. Se corrigió el fixture a la imagen Python fijada y se
volvió a comprobar el mismo candidato. El informe Trivy se conservó completo
cuando el primer lector encontró una entrada de inventario sin versión. Se
actualizaron solamente el pin de `.env.example` y la receta de Traefik. El
contenedor habitual conserva su imagen y montajes.

### MinIO y mc listos para promoción

La comparación del control y del candidato usó la misma base verificada de Trivy.
Los tres HIGH fuera de R-018-3 desaparecieron. `go-jose/v4` pasó de 4.1.4 a 4.1.6
en MinIO para CVE-2026-116587. `x/net` pasó de 0.60.0 a 0.62.0 en MinIO y `mc`
para CVE-2026-78661. El manifiesto conserva Go 1.27.3, fuentes, nueve capas
heredadas y la capa RPM exacta de Task031. Los dos parches fijan `go.mod` y
`go.sum` y registran los cambios transitivos requeridos.

Los builds A/B recompilaron ambos binarios y produjeron el mismo archivo
SHA-256 `9727f9fe90a0a7b1f58e3226464723edf71018307ec3f50c499597679fe171c7`
y el mismo manifiesto `sha256:58120dc5d1859d3596d67156146f502051019dd020098633271ea788d79f289b`.
Aprobaron S3 y metadatos, descarga firmada, rechazo anónimo, respaldo y
restauración, persistencia tras reinicio y salud. El intento con la identidad
nueva y los hashes binarios previos terminó en exit 1. El gate con la identidad
propuesta terminó en **exit 0, cero accionables nuevos y diez coincidencias
exactas** con las aceptaciones vigentes. Coherencia y 46 pruebas focalizadas
aprobaron en la copia de promoción.

Gitleaks marcó la misma suma pública de `golang.org/x/oauth2` v0.36.0 en
el contexto del parche y en el diff de entrega. La suma exacta coincide con
el registro oficial de Go. Los parches tomaron los nombres de dependencias
que CI ya reconoce, con los mismos bytes. Gitleaks aprobó los cambios en un
índice Git aislado y volvió a detectar la misma suma en un archivo fuera de
esos parches durante el control negativo. La configuración del escáner quedó
intacta. Un builder limpio ejecutó la receta con los nombres definitivos y
reprodujo el OCI A/B byte a byte. Se reutilizaron el inventario y las pruebas
funcionales vinculadas al mismo digest. [Registro oficial de Go](https://sum.golang.org/lookup/golang.org/x/oauth2@v0.36.0).

El inventario sigue mostrando dos CRITICAL sin versión corregida registrada
(CVE-2026-33322 y CVE-2026-33419) y cuatro HIGH en la misma condición
(CVE-2026-34204, CVE-2026-39414, CVE-2026-40344 y CVE-2026-41145). El OCI,
el diff comprobado con `git apply --check`, el SBOM, la procedencia y las
sumas quedan en `Task032-entrega/minio-task032-20261125/`. La autorización
pendiente se limita a publicar el OCI privado exacto y verificar su lectura
antes de promover la identidad preparada. Las políticas, riesgos, aceptaciones
y plazos permanecen iguales.

### Estado de los gates

Aprobaron la coherencia activa de S-09, las quince regresiones del workflow y
la configuración sintética de Compose con el pin de Traefik. El último S-09
global conserva exit 1. Los resultados posteriores son individuales. MinIO
mantiene el pin previo hasta su promoción. Portainer sigue detenido y en el
inventario, con su vencimiento del 30 de noviembre de 2026 UTC. El gate de
Lambda, DH-032-2 y la comprobación focalizada de Invoke siguen pendientes.

### Separación propuesta de gates

Mantener el comparador y el registro S-09 completos. Exigir evidencia S-09
ligada al digest antes de publicar o activar una imagen local. Construir y probar
candidatos en aislamiento. El pin de Portainer y su vencimiento siguen cubiertos
aunque el servicio esté en pausa. Un hallazgo nuevo conserva su fallo y abre una
remediación con propietario y evidencia fechada.

Para autorizar Lambda, exigir un gate independiente sobre el inventario exacto
que consume el despliegue. Debe cubrir ZIP, locks, CA RDS, Terraform y provider
fijados, el plan permitido y sus guardas de identidad y secretos. El inventario
debe fallar si falta un artefacto requerido o aparece una referencia fuera del
perímetro aprobado. Publicar S-09 global y el gate de Lambda como resultados
separados. Los ensayos que dependan de una imagen local bloqueada quedan
pendientes hasta obtener evidencia equivalente con una identidad aprobada. El
despliegue de Lambda sigue sujeto a su gate y a la autorización del plan. El
cambio de gobierno queda como propuesta para decisión explícita.

## 18. Iteración 14 — Promoción MinIO y gate Lambda

**2026-11-26 (America/Guatemala).** MinIO y `mc` se publicaron en el paquete GHCR
privado existente, en un tag nuevo, con el OCI exacto
`sha256:58120dc5d1859d3596d67156146f502051019dd020098633271ea788d79f289b`.
ORAS leyó de vuelta el manifiesto, el config y doce capas. Los tres tags
históricos conservaron sus digests. Se aplicaron los once archivos del diff
validado. S-09 solo cambió los cuatro campos de identidad de MinIO. Los diez
hallazgos aceptados, R-018-3 y todas las condiciones y fechas se preservaron.
Se mantienen registrados los seis HIGH/CRITICAL sin arreglo indicado por Trivy.
Los contenedores habituales y sus volúmenes conservaron su identidad.

El replay del comparador global dio **exit 1** exclusivamente por Portainer.
El informe histórico de Portainer se vinculó al OCI fijado mediante índice,
manifiesto, config y capas. De siete accionables, cinco coinciden con el
baseline y dos quedan fuera, CVE-2026-78661 y CVE-2026-95839. La release 2.45.4
sigue como último LTS observado y su comparación de I10 conservó ambos.
Portainer sigue en pausa, en S-09 y con vencimiento el 30 de noviembre UTC.
Se propone retirar Portainer como herramienta local soportada y operar el
blog con Compose, mediante decisión separada y preservando los datos.
[Releases oficiales](https://github.com/portainer/portainer/releases/tag/2.45.4).

El root de aplicación consume la cuenta y dos subredes privadas con `sg-lambda`
explícito. Conserva ownership de Lambda, rol, política y logs. El servicio
recibe los seis permisos ENI y el código tiene una denegación condicionada al
ARN de la función. El acceso SSM preventivo quedó retirado. Pasaron init con
lock de solo lectura, fmt, validate y 14 pruebas Terraform. Se revisó un plan
binario sintético de cuatro altas y una copia de estado v4 vacío con los
binarios fijados, dentro de un contenedor sin red. Los primeros ensayos
descubrieron diferencias de representación JSON de un state nuevo y se
ajustó la guarda sin aceptar recursos previos.

El job separado de CI valida contratos sintéticos. El gate de Lambda comprobó
el expediente offline de ZIP, fuentes, locks, CA, Terraform y provider,
vinculado a los informes históricos. El control negativo `--preplan` devolvió
`TRIVY_DB_VENCIDA`. La actualización focalizada de Trivy sobre el ZIP y los dos
binarios exactos dio **cero accionables en los tres** con DB oficial del
27 de noviembre UTC, válida hasta el 28 a las 01:08 UTC. El gate completo
aprobó ese expediente vigente y la revisión del plan binario sintético en
el mismo ensayo aislado. Se conservó el `pip-audit` del mismo lock y todo
el inventario. El comparador de S-09 local
conserva sus pasos y políticas. [Operación y autorización](../architecture/task032-lambda-design.md#8-gates-y-primera-autorización-de-plan).

Floci recibió cinco `/health` correctos en 15.922–17.875 s. El primer ensayo
conserva sus cuatro mediciones y el error del lector de `Timeout`. La
repetición acotada leyó `Configuration.Timeout=30`. Se retiraron cinco
volúmenes de código atribuibles a las sondas después de comprobar que estaban
libres. Las
muestras previas de I7 alcanzaron 33.077 s. El cliente reserva 45 s solo
para esta sonda local y no la reintenta. Lambda conserva sus 30 s de ejecución.
Las muestras no establecen percentiles ni latencias de AWS.

H-032-1 sigue abierto. La recomendación de DH-032-2 es SSM directo con endpoint
privado en dos AZ. El mínimo modelado asciende a USD 31.08/mes antes de
variables sobre la base histórica, frente a USD 20. Quedan por aprobar D-23
y presupuesto, implementar entrega y rotación, y renovar la evidencia
del artefacto resultante. [Decisión de credenciales](../architecture/task032-sql-credentials-options.md#1-recomendación-y-conflicto-que-exige-decisión).

## 19. Iteración 15 — DH-032-2 y preparación del primer plan

El usuario aprobó SSM directo mediante endpoint privado en dos AZ, la
enmienda D-23, y USD 35/mes brutos condicionados al costo completo antes de
cualquier apply. El modelo incluye RDS, cómputo, logs, S3, dominio, SSM/KMS,
transferencia y reserva HTTP. Estima **USD 32.62** a 730 h y **USD 33.12**
a 744 h con los supuestos registrados. Elegibilidad de PrivateLink y costo
real se verifican en la fase autorizada. [Presupuesto y lecturas](../runbooks/task032-primer-plan-lambda.md).

Terraform de datos añadió el SG del endpoint y sus dos reglas TCP/443,
más la interfaz SSM IPv4 en las dos subredes privadas con DNS privado.
La política exige el rol y el único parámetro de `blog_app`. El root de
aplicación conserva sus cuatro recursos y recibe solo referencias, con
acceso SSM condicionado al endpoint y KMS a clave, servicio y contexto.
El gate rechaza cambios preexistentes en el plan de red y un rol o política
más amplios. Se preservan las custodias SQL de Task031.

El backend verifica identidad, versión y tipo del parámetro. Su cache
TTL de 60 s se invalida si la renovación falla. El driver recibe
`verify-full`, la CA regional fijada y la contraseña solo al conectar.
SQLAlchemy invalida conexiones si cambia la versión. `/health` sigue
operativo sin leer SSM. Pasaron las pruebas de expiración, error, rotación,
pool y TLS configurado. Un mock inicial salió de su ámbito y llegó al SDK.
La revisión local mostró ausencia de credenciales y perfil por defecto
disponibles, sin evidencia de solicitud firmada. La repetición bloqueó
el transporte y el ensayo del paquete productivo usó Stubber en una red
Docker deshabilitada.

ZIP definitivo `9236ed80f82c4010188d728bfa0ca3937321c581e692546ba85453994587e810`,
43 508 495 bytes, 41 distribuciones sin cambios e idéntico en A/B con wheels
por hash y red deshabilitada. La CA conserva su SHA-256 aprobado.
El paquete pasó `/health` 200, una lectura SSM sintética exacta y el control
de URL sin contraseña. Se generó y verificó con el CLI fijado un plan binario
sintético de aplicación con el ZIP definitivo. La red pasó el provider
simulado y la guarda de diff con estados de ensayo. Se conservó Invoke I14.
Un plan sintético del root completo de datos con el provider fijado y
solo STS simulado en loopback reprodujo los marcadores de sensibilidad
de Terraform. La guarda inicial los rechazó. La corrección valida
atributos vacíos de la custodia write-only y sigue rechazando valores.
Se comprobó además el state v4 escrito por Terraform 1.16.7 y se añadió
el control directo sobre el valor SSM en el state crudo. El primer
`init` del ensayo quedó limitado por el espacio del tmpfs aislado.
El scan de release del ZIP definitivo se renueva para la ventana de preplan,
sin presentar los informes de I14 como cobertura del ZIP de I15.

Aprobaron 55 pruebas Terraform de datos y 15 de aplicación, 72 de topología
y 11 del gate. Backend registró 567 pruebas unitarias aprobadas y una
omitida por creación de symlinks en Windows. Ruff de los archivos afectados
y mypy de `app` aprobaron. Las 12 pruebas del lector SSM aprobaron sobre
el código definitivo con las credenciales AWS ausentes y transporte bloqueado.
La primera copia de Terraform datos omitió
plantillas `*.tftpl`. Se corrigió la copia y aprobaron init de solo lectura,
fmt y validate en ambos roots.

Portainer queda retirado como herramienta soportada y permanece detenido.
Compose y Docker Desktop cubren la operación. El perfil archivado y la
cobertura S-09 preservan su historial y vencimiento. No se reabrió
mantenimiento de imágenes. El baseline conserva la identidad aprobada
en I14.

Los doce archivos protegidos conservaron sus hashes. Las cuatro sondas
habituales devolvieron HTTP 200 y la inspección confirmó la identidad,
los montajes y la política de reinicio de los contenedores habituales.
Se verificó la ausencia de recursos Docker efímeros de I15, los hashes
de la entrega, Gitleaks de los cambios y `git diff --check`. Frontend
continúa limpio.

**H-032-1 completa offline.** El siguiente paso requiere permiso exclusivo
para las lecturas inventariadas. Los planes de red y aplicación, sus applies
y la comprobación efectiva de IAM, TLS, RDS y costos conservan sus propias
autorizaciones.

## 20. Iteración 16 — Verificación AWS de solo lectura

STS confirmó la cuenta de D-06, `us-east-2` y la sesión federada existente
`PersonalBlogAdministrator`. El rol tiene `AdministratorAccess` y las
16 decisiones IAM simuladas fueron permitidas. La simulación no acredita
la aceptación del futuro apply por parte de EC2. El inventario registra
73 lecturas. Los cuatro resultados de ausencia esperados corresponden a
los dos locks, la función de aplicación y su rol de ejecución.

- **D-06 y medios.** Estados v4 de datos y medios, con linajes separados,
  seriales 18 y 3, y 39 y 7 recursos administrados. Las versiones S3
  coincidieron antes y después de cada lectura. Los buckets de state y de
  medios conservan ownership, versionado, AES256, bloqueo de acceso
  público y política de transporte TLS. El state de datos conserva slots
  write-only sin valores persistidos. El inventario de keys de aplicación
  contiene solo datos y medios. Tampoco existían el grupo de logs ni la
  función `blog-prod-backend`. La evidencia de identidad y los contratos
  con IDs quedaron en la custodia D-06. Los cuerpos de los states se
  procesaron en memoria.
- **Red, RDS y SSM.** Dos subredes privadas en Ohio, DNS de VPC habilitado,
  rutas locales y gateway S3 para ambas subredes. Se cotejaron los SG por
  referencia, el prefijo de S3 y el bucket privado. No se detectaron NAT,
  IGW, endpoint SSM previo ni un nombre o zona privada en conflicto. RDS
  PostgreSQL 17.11 sigue privado en `db.t4g.micro` Single-AZ, gp3 20 GiB
  con 3000 IOPS y 125 MiB/s, cifrado y backups de un día. El grupo aplicado
  exige SSL y TLS 1.2 como mínimo. La CA efectiva es
  `rds-ca-rsa2048-g1`. Solo se consultaron los metadatos del SecureString
  Standard de `blog_app`, versión 1, y la clave ya asignada a
  `alias/aws/ssm`. El servicio SSM anuncia interfaz IPv4, DNS privado y
  política de endpoint en las dos AZ. La cuota es 50 y la VPC carece de
  endpoints de interfaz. AWS incluye PrivateLink en Free Tier. La
  elegibilidad se comprobó por lectura y la creación conserva su
  autorización separada. [Servicios en Free Tier](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html) ·
  [Servicios y políticas de PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/aws-services-privatelink-support.html).
- **Capacidad.** Lambda reportó 1000 ejecuciones regionales, 1000 sin
  reserva y 900 reservables tras el mínimo regional de 100. Hay margen
  para reservar 20. RDS conservó la fórmula de
  `max_connections` y reportó tres slots de superusuario y dos
  `reserved_connections`. CloudWatch observó máximo de cero conexiones
  en 14 días. La previsión conserva 40 conexiones del pool y hasta 20
  sondas de la envolvente D-12. El valor efectivo de
  `max_connections` y el uso bajo carga requieren la prueba autorizada
  de aplicación. [Concurrencia reservada](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html) ·
  [Fórmula de RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Limits.html).

**D-13.** El plan de cuenta reportó `FREE/ACTIVE`, USD 133.96 de crédito
restante y expiración el 15 de marzo de 2027 UTC. Noviembre registró USD
13.82 brutos, USD 13.82 en créditos y USD 0.00 de neto e impuestos a
precisión de centavos. Ocho alarmas operativas y el AWS Budget mensual de
USD 5, que excluye créditos y reembolsos, conservan sus umbrales. Su
pronóstico de USD 14.29 aún excluye las altas de Task032. Se sostienen
USD 32.62 a 730 horas y USD 33.12 a 744 horas en el modelo bruto de todo
el proyecto. Al sustituir el fijo de RDS de 744 horas por el pronóstico
vigente de AWS, la sensibilidad queda en USD 33.21, con USD 1.79 de
margen. El modelo conserva la reserva de dominio y los tiers gratuitos
previstos para partidas externas. El escenario poscrédito aplica las
mismas tarifas brutas, antes de franquicias. La continuidad tras la
expiración de Free requiere decisión aparte. Antes de apply se vuelve a
verificar el costo total, incluidos cambios de consumo, impuestos y
partidas externas. El autoscaling de gp3 hasta 50 GiB sumaría USD 3.45
si se alcanzara. La telemetría observó más de 17 GiB libres y cero
créditos de CPU excedentes cobrados en la ventana.
[Costo de PrivateLink](https://aws.amazon.com/privatelink/pricing/) ·
[Planes de cuenta](https://docs.aws.amazon.com/us_en/awsaccountbilling/latest/aboutv2/free-tier-plans.html).

**Compatibilidad de la guarda.** El state real de Task031 fue escrito con
Terraform 1.16.2. La prueba reprodujo el rechazo de la versión en la guarda
local y se comprobó con `terraform show -json` 1.17.1 sobre un state v4
sintético. Se añadió la versión observada a la lista cerrada. Aprobaron
las cuatro pruebas de red, con los rechazos de drift, secretos, rotación
y reglas abiertas preservados.

El contrato privado de red contiene la cuenta, la VPC, sg-lambda, las dos
AZ y el bucket cotejados. La referencia para aplicación incorpora RDS,
SSM y KMS. El ID de endpoint se incorpora tras su futuro readback. El
origen del sitio se resuelve para la fase de aplicación. El estado de
Portainer y el resultado histórico de S-09 se conservan con la aceptación
vencida el 30 de noviembre UTC. Se mantienen separadas ambas fases de plan.

**Gate Lambda `--preplan --fase red`, exit 0.** El ZIP definitivo conservó
SHA-256 `9236ed80f82c4010188d728bfa0ca3937321c581e692546ba85453994587e810`.
La única renovación auditó 41 dependencias del lock con `pip-audit`
y cero hallazgos. Trivy dio cero accionables en ZIP, Terraform CLI 1.17.1
y AWS Provider 6.72.0. El expediente
`c52e72c131b2ab302d5030320dbcb1def9b8e90bfdd05c2ea8064c7daf732cf3`
vence con la base de Trivy el **2 de diciembre de 2026 a las 19:05
(America/Guatemala)**, 3 de diciembre a la 01:05 UTC.

**H-032-2 queda lista para solicitar el primer plan de red.** La
autorización requerida se limita a generar y revisar el plan guardado de
`terraform-datos` con SG del endpoint, ingreso y egreso TCP/443 y la
interfaz SSM en las dos AZ. Se revisarán el hash, la convergencia de los
recursos previos y la ausencia de secretos antes de solicitar apply. Este
checkpoint consistió en lecturas y comprobaciones locales. [Runbook](../runbooks/task032-primer-plan-lambda.md#4-guardas-validación-y-rollback).

## 21. Ejecución productiva de Task032

Fecha local **2026-12-01, America/Guatemala**. Operaciones con la sesión
federada verificada de `PersonalBlogAdministrator`, en `us-east-2`, con
Terraform 1.17.1, AWS Provider 6.72.0 y locking nativo de S3.

| Operación | Altas / cambios / bajas | SHA-256 del plan guardado |
| --- | --- | --- |
| Red, `terraform-datos` | 4 / 0 / 0 | `9e9c6d5e690c10ecc967abd316c6c0212dcf55161c29400d892692988181d8ee` |
| Lambda, root `terraform` | 4 / 0 / 0 | `9cd7d0c935ca00486b1fc21b9dc844aca672fbe1271e9b9a66a83f46abfe27b8` |
| Corrección del arranque KMS, root `terraform` | 0 / 1 / 0 | `0f2327964529f5c5ef120ae5e89677e94ef6e71079e127903e3a860113be2841` |

Cada apply ejecutó el binario validado con el gate Lambda. El bloqueo I17
se resolvió con el descifrado interno autorizado del provider. Se usaron
entradas sintéticas efímeras y se validaron los atributos write-only y las
tres versiones iniciales. Los planes, state y diagnósticos se conservaron
dentro de D-06. El refresh de datos normalizó metadatos de lectura de
RDS y del gateway S3, cotejados con AWS. Los 39 recursos anteriores
quedaron en `no-op` y se comprobó su integridad después de aplicar.

El endpoint quedó disponible con DNS privado, dos ENI en distintas
AZ privadas, reglas TCP/443 y política acotada al rol y a `blog_app`.
El state de datos conserva su linaje y administra 43 recursos. El state
independiente de Lambda administra cuatro. El ZIP desplegado conserva
SHA-256 `9236ed80f82c4010188d728bfa0ca3937321c581e692546ba85453994587e810`.
La función conserva Python 3.12 x86_64, 512 MiB, timeout de 30 s, concurrencia
reservada de 20, logs de 14 días, pool de 1 + 1 y caché SSM de 60 s.
El origen provisional `https://blog.invalid` mantiene pendiente D-07.
Function URL y política de acceso público ausentes. API Gateway queda
en su root independiente para Task033.

**Convergencia.** Los planes completos con locking devolvieron exit 0
en aplicación y datos, con cuatro y 43 recursos respectivamente. En
datos se cotejaron la hora de restauración móvil y el reflejo de las
dos reglas nuevas en sus grupos de seguridad. En aplicación se
comprobó que el bloque inline reflejado por IAM coincidía con la
política corregida. Las versiones de S3 de ambos states se conservaron
durante los planes y se comprobó la liberación del locking. Medios
conserva su versión S3 de I16. Los metadatos de los tres SecureString
confirmaron versión 1. Se verificaron los doce archivos locales
protegidos, Portainer detenido y las cuatro sondas del blog local en
HTTP 200.

**Corrección de KMS.** Las primeras dos sondas por ruta fallaron antes del
handler. El diagnóstico confirmó `KMSAccessDeniedException`. Una denegación del rol
abarcaba `alias/aws/lambda`. AWS confirmó que esa clave administrada es
distinta de la de SSM. La corrección deja el descifrado de configuración
sin secretos en manos del servicio para el contexto del ARN exacto de la
función y lo bloquea desde su código. La única sentencia IAM de permiso
`kms:Decrypt` sigue acotada a SSM y al parámetro de aplicación. El único
cambio real del plan fue la política inline recién creada. El refresh
representó tags y layers vacíos y reflejó en el rol su misma política
inline, contra el state anterior. Los negativos probaron que el plan de
reparación rechaza acciones ajenas, drift efectivo y contenidos desconocidos.
IAM Simulator no evaluó la clave de sesión `lambda:SourceFunctionArn` al
inyectarla. Se conservó ese resultado y se probó por separado la lógica
`Null` con un contexto sintético. El arranque con la clave real se
comprobó mediante Invoke y CloudTrail.
[Cifrado predeterminado de Lambda](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars-encryption.html) ·
[Contexto del ARN de origen](https://docs.aws.amazon.com/lambda/latest/dg/permissions-source-function-arn.html).

**Producción.** 38 respuestas HTTP 200 mediante Invoke directo. Las
oleadas de `/ready` usaron paralelismo de cliente 1, 5, 10 y 20.
RDS registró 37 sesiones autenticadas de `blog_app` con TLS 1.3.
El ZIP y su DSN aprobado aplican `verify-full` con la CA regional.
`/ready` ejecutó `SELECT 1` y `ListObjectsV2` por el prefijo de sonda
del bucket privado. CloudTrail confirmó el descifrado SSM del parámetro
de `blog_app` por el rol, además del arranque con la clave administrada
de Lambda. La simulación IAM denegó el acceso a `blog_migrate`,
`blogadmin`, las lecturas SSM fuera del endpoint y las escrituras S3
fuera de `medios/*`. CloudWatch registró 38 informes, cinco en frío y
33 calientes, con 193 MiB máximos. El p95 de duración fue 2 579 ms
en frío y 118 ms en caliente. El p95 de inicialización fue 3 903 ms.
CloudWatch midió un máximo de ocho ejecuciones simultáneas, cero errores
y cero throttles. RDS registró las aperturas en sus logs. La serie
`DatabaseConnections` por minuto no captó las sesiones breves.
CloudTrail registró cinco lecturas correctas de SSM por el endpoint y
cinco descifrados para el parámetro de `blog_app`. La revisión de logs de
la ventana no halló indicios de credenciales.

**Seguridad y presupuesto.** Se reutilizaron los escaneos vigentes del
ZIP, locks y binarios. El expediente de la reparación vincula únicamente
la nueva huella del módulo IAM. El modelo de 744 h conserva **USD 33.21
brutos mensuales**, con **USD 1.79** de margen bajo D-13. La cuenta
continúa `FREE/ACTIVE`. Portainer queda archivado y detenido. El gate
global S-09 devolvió exit 2 por el vencimiento de Portainer el 30 de
noviembre UTC. Con los mismos informes archivados de I14, el gate del
alcance soportado devolvió exit 0 con diez hallazgos cotejados con sus
aceptaciones vigentes. La regresión reprodujo el bloqueo del alcance
soportado al validar la fecha del componente retirado. El cambio
conserva la validación estructural del historial y el vencimiento
obligatorio en la comparación global. El baseline quedó íntegro.
Pasaron 16 pruebas de guardas Lambda, 45 de seguridad y workflow y 15
de Terraform del root de aplicación. Coherencia S-09 y Gitleaks del
diff de ambos repositorios aprobaron. Los dos falsos positivos
históricos del backend permanecen en §3.2.

**GitHub Actions.** Se publicaron solo las ramas Task032 para ejecutar CI.
El primer runner de backend detectó un error de tipado en la prueba de SSM.
La corrección quedó en esa prueba, con mypy, Ruff, 12 pruebas focalizadas y
Gitleaks aprobados. El runner del commit `04f1c88` terminó con 2 000
pruebas aprobadas, más el paso inicial de 13 pruebas de migraciones.
Pasaron las auditorías, el arranque aislado y las verificaciones del ZIP.
Los dos ZIP de CI son idénticos al ZIP desplegado en AWS. El runner
verificó la lectura del paquete privado MinIO.
[CI del backend](https://github.com/jeffersondavila/personal-blog-backend/actions/runs/46805627881).

Infra `e85af6b` aprobó el job de contrato Lambda, el acceso privado a
GHCR y la construcción verificada de PostgreSQL y MinIO. El gate S-09
del alcance soportado devolvió **exit 1** con la base nueva de Trivy.
Son **14 HIGH nuevos de imágenes locales**, 10 de PostgreSQL y 4 de
Traefik. Los diez residuales vigentes de MinIO conservaron su identidad.
Los hallazgos locales bloquean la promoción de esas imágenes. El gate
Lambda aprobado conserva su resultado propio.
[CI de infraestructura](https://github.com/jeffersondavila/personal-blog-infra/actions/runs/46805267952).

| Paquete fijado | CVE nuevas en CI | Correcciones indicadas por Trivy |
| --- | --- | --- |
| `libcrypto3` y `libssl3` 3.5.9-r0, PostgreSQL y Traefik | CVE-2026-107494 y CVE-2026-124709 en cada paquete e imagen | 3.5.10-r0 y 3.5.9-r2, respectivamente |
| `libxml2` 2.13.9-r3, PostgreSQL | CVE-2026-11979, CVE-2026-86138, CVE-2026-86139, CVE-2026-86140, CVE-2026-86142 y CVE-2026-86143 | 2.13.9-r5 para CVE-2026-11979, 2.13.9-r4 para las otras cinco |

**Cierre aún pendiente.** El resultado de permisos DML y rechazo de DDL
de Task031 queda como evidencia histórica. `/ready` es de solo lectura y
esta ejecución no usó la entrega de contraseñas de la ejecutora de
Task031. Quedan la comprobación productiva de DML y DDL, los
controles TLS negativos del cliente y la ventana de medición de D-12.
La muestra fría observada está por debajo del mínimo y la inactividad
de 14 días requiere observación real. Una sonda nueva para SQL tendría
que usar el lector SSM de la función, datos sintéticos y rollback de la
transacción, dentro de un alcance aprobado. La aprobación formal,
integración y Task033 quedan pendientes.

## 22. Validación final de Task032

**2026-12-06, America/Guatemala.** Se conservaron los ocho recursos
desplegados en §21, los tres states remotos y el SHA-256 del ZIP
`9236ed80f82c4010188d728bfa0ca3937321c581e692546ba85453994587e810`.
La validación final usa el endpoint SSM de dos zonas y la Lambda privada
en `us-east-2`.

### Sonda SQL y controles productivos

La sonda reutilizó el lector SSM, el driver y la CA regional del ZIP
aprobado. Su función independiente usó las mismas subredes, grupo
de seguridad y rol de Lambda. Una política temporal aplicó a su ARN
la misma denegación de llamadas EC2 desde el código. El handler recibió
una marca sintética y las contraseñas se mantuvieron en memoria.

| Control | Resultado |
| --- | --- |
| Identidad y DML | RDS autenticó `blog_app` con TLS 1.3 de 256 bits y `verify-full`. El catálogo de RDS confirmó `SELECT`, `INSERT`, `UPDATE` y `DELETE` por omisión para las tablas de `blog_migrate`, sin capacidad de delegar. Pasó un `SELECT` sintético. Aún hay cero tablas de `blog_migrate` en `public`, por lo que la prueba de permisos se hizo sobre la ACL y la sonda no escribió filas. |
| DDL | `CREATE TABLE` en `public` y `CREATE TEMP TABLE` devolvieron SQLSTATE `42501`. Se revirtieron ambos savepoints y la transacción. Una segunda conexión confirmó que la tabla de prueba no existe. |
| Negativos TLS | La CA ajena se rechazó al validar el certificado y el hostname ajeno se rechazó al comprobar su nombre. RDS rechazó la conexión sin cifrado. Los tres intentos usaron un valor sintético. |
| Mínimo privilegio | Se denegaron las selecciones de versión inexistente de `blogadmin` y `blog_migrate` por SSM, solicitadas sin descifrado. S3 denegó el listado fuera del prefijo autorizado. |

Seis pruebas focalizadas y el arranque Linux aislado de la sonda
aprobaron. Los dos primeros uploads del ZIP completo fallaron en el
transporte. Se verificó su limpieza y se usó un ZIP más pequeño,
conservando byte a byte las dependencias y el código de runtime que
la sonda necesitaba. Su primer Invoke reveló que el chequeo confundía
el límite del rol con el límite del servidor. Se comprobó la capacidad
real en la siguiente prueba y se conservaron los intentos anteriores.

### Arranque y configuración aprobada de D-12

Se obtuvieron 28 arranques en frío nuevos mediante `/health` con HTTP
200. Dieciocho fueron en `$LATEST` y diez en una copia inmutable del
mismo ZIP y configuración. Se usaron dos oleadas de hasta 18
peticiones. La versión numerada temporal se retiró por su cualificador.
CloudTrail registró solo su publicación y retirada en la función
productiva. Cambió el identificador de revisión del plano de control.
La marca de modificación, el ZIP, la configuración operativa y las
versiones de S3 de los states conservaron su identidad.
[Versiones de Lambda](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html).

| Muestra | Invocaciones | Duración p50 / p95 / p99 | Inicialización p50 / p95 / p99 | Memoria máxima |
| --- | ---: | --- | --- | ---: |
| `/health`, frío, I19 | 28 | 116 / 127 / 133 ms | 3 738 / 3 884 / 3 936 ms | 145 MiB |
| Frío, I18, conservar por separado | 5 | 2 499 / 2 579 / 2 579 ms | 3 672 / 3 903 / 3 903 ms | 193 MiB en la serie I18 |
| Caliente, I18 | 33 | 88 / 118 / 2 455 ms | — | 193 MiB en la serie I18 |

El total de arranques fríos verificados es **33**. La configuración
inicial aprobada queda en 512 MiB, timeout de 30 s, concurrencia
reservada de 20, pool de 1 + 1, caché SSM de 60 s y retención de logs
de 14 días. Task040 recibe la observación de 14 días de inactividad y
las pruebas intensivas de capacidad, conexiones y recuperación.

RDS devolvió **79** en `max_connections`. El rol `blog_app`
conserva su límite de 89 y queda sujeto al límite global menor.
Con 40 conexiones de aplicación y 23 reservadas para PostgreSQL,
migraciones, administración, monitorización y rotación de conexiones,
quedan **16** de margen teórico. Task040 debe cotejar el margen bajo
carga y calibrar la alarma de Task031 que usa el umbral de 100
conexiones, derivado de la estimación anterior de 112.
[Configuración de alarmas de Task031](TASK-031-report.md).

### Salud después de la retirada y presupuesto

Se verificó la ausencia de las funciones y políticas temporales,
de sus grupos de logs y de la versión temporal. La red conservó
el inventario de interfaces, la política productiva conservó su
huella y los tres states conservaron sus versiones de S3. Los tres
SecureString siguen en versión 1. Portainer conserva su contenedor
detenido.

`/health` devolvió 200. La primera lectura de `/ready` devolvió
503 al agotar el presupuesto de la sonda de almacenamiento. Su
único reintento devolvió 200 en 269 ms de ejecución. CloudWatch
registró 31 invocaciones, concurrencia máxima de 18, cero errores
de plataforma y cero throttles. RDS registró cinco aperturas autenticadas con TLS
como `blog_app` en la ventana. La serie de conexiones por minuto
no captó esas sesiones breves. La revisión de 186 líneas de
Lambda y 47 de RDS no halló indicios de secretos. El expediente
privado de D-06 conserva el intento fallido y los resultados de
las comprobaciones.

La cuenta siguió `FREE/ACTIVE`. Se usó el mayor entre el modelo
AWS de 744 h y el pronóstico mensual de AWS, más la reserva de
dominio y USD 0.05 para la prueba. La cota comprobada antes y
después fue **USD 33.17 brutos**, con **USD 1.83** de margen
respecto de D-13. Los doce archivos protegidos conservaron sus
huellas. [Tarifas de Lambda](https://aws.amazon.com/lambda/pricing/).

### Seguridad de imágenes locales y CI

El usuario aprobó el cierre independiente de Lambda. Se conservan los
chequeos de seguridad de Lambda, el CI de backend con 2 000 pruebas y
la reproducción exacta del ZIP. El CI de infraestructura mantiene el
fallo de S-09 por 10 HIGH de PostgreSQL local y 4 de Traefik local.
S-09 sigue bloqueando la promoción de las imágenes afectadas.
Portainer permanece detenido y archivado y su aceptación conserva la
fecha de vencimiento. El baseline y los workflows conservaron sus
identidades.
[CI del backend](https://github.com/jeffersondavila/personal-blog-backend/actions/runs/46805627881) ·
[CI de infraestructura](https://github.com/jeffersondavila/personal-blog-infra/actions/runs/46805267952) ·
[Mantenimiento local pendiente](../architecture/task032-infra-security-remediation.md#mantenimiento-pendiente-de-postgresql-y-traefik-locales).

El 2026-12-06, la API de GitHub informó `protected: false` para
`main` y ausencia de checks obligatorios en ambos repositorios. La
publicación de ese cierre documental reutilizó las ejecuciones
anteriores. Task032 quedó **Lista para validación** según su
[matriz de aceptación](../tasks/TASK-032-deploy-aws-lambda.md#6-criterios-de-aceptación).
La aprobación humana se rige por [WORKFLOW](../project-management/WORKFLOW.md).
[Omisión de ejecuciones documentales](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/skip-workflow-runs).

## 23. Aprobación de Task032

El 2026-12-27 (America/Guatemala) el usuario emitió
`approved: Task/032-Desplegar-AWS-Lambda` conforme al
[flujo de cierre](../project-management/WORKFLOW.md). Quedan aprobados
los hitos H-032-1 a H-032-5 y las decisiones que permiten operar Lambda
en privado, con el root de API Gateway reservado a Task033.

El cierre documental se apoya en las validaciones de las secciones 21
y 22. La cota de **USD 33.17 brutos** del mes de 744 h quedó dentro del
techo de **USD 35**. Task040 conserva la verificación después de 14 días
de inactividad, la prueba intensiva de capacidad y la calibración de
la alarma de conexiones.

La enmienda del 2026-12-06 mantiene separados el gate Lambda y el S-09
de imágenes locales. Los **10 HIGH de PostgreSQL** y **4 HIGH de Traefik**
siguen registrados y bloquean su promoción. Portainer queda en el
historial de S-09 con su aceptación vencida.
[Resultados de CI y de seguridad](#seguridad-de-imágenes-locales-y-ci).
