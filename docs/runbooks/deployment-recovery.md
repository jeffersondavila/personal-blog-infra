# Runbook — Recuperar o reconstruir un despliegue

> **Actualización de Task032 — 2026-11-04, DH-032-1 autorizada offline.** El laboratorio
> incorpora cuatro roots: **medios → datos → aplicación → API**, con destrucción inversa
> y state propio por root. `terraform-api` reutiliza `api_http`; API recibe nombre,
> invoke ARN y timeout de Lambda mediante variables explícitas. La separación se aplica
> igual a local y producción; solo se ejecuta contra Floci. La validación local de API
> conserva la regresión existente y **no inicia Task033 ni autoriza desplegarla en AWS**.
> DH-032-2 sigue pendiente; D-23 y los secretos SQL de Task031 no se modifican.
> [Ficha](../tasks/TASK-032-deploy-aws-lambda.md) ·
> [Diseño](../architecture/task032-lambda-design.md) ·
> [Reporte](../task-reports/TASK-032-report.md).
>
> Las notas fechadas de Task030/031 que siguen describen sus topologías y ensayos
> históricos. Para el estado de comprobación del ciclo nuevo, ver
> [§4.1](#41-task032--ciclo-de-cuatro-roots).

> **Alcance futuro RDS — Task/028.2, aprobada el 2026-09-27.** Este runbook conserva
> el alcance probado de Task/026. Task/031 H-031-1/H-031-1A amplía el laboratorio con
> tres roots, **21 recursos de datos**, guardas e inventario de red/RDS en modo mock.
> La operación productiva, permisos efectivos, snapshots/restore/PITR, KMS y seguridad
> siguen pendientes de sus checkpoints autorizados en AWS.
> Task/036/038 añade migraciones privadas y Task/040 verifica DR/restore integral.
> [Contrato RDS](../architecture/production-postgresql-rds.md). No autoriza AWS ni
> extiende EX-028-C7; D-06 en Task/030 precede al primer apply de aplicación.


| Campo | Valor |
| --- | --- |
| **Estado** | **Vigente** — aprobado en `Task/026` (2026-09-15) |
| **Entorno ejecutable hoy** | Laboratorio AWS local exclusivamente |
| **Recupera** | Ausencia total o `apply` parcial con estado conservado |
| **No recupera** | Estado perdido, DB, secretos reales ni datos no respaldados |

## 1. Clasificar antes de actuar

| Situación observada | Acción |
| --- | --- |
| APIs vacías y estado existente/vacío | Reconstrucción con `recuperar` |
| `apply` interrumpido, estado conservado | Reconciliación con `recuperar` |
| Drift local controlado del SSM de ensayo | Reconciliación estrecha; el ciclo canónico la demuestra |
| Estado ausente pero APIs con recursos | **ABORTAR**; no aplicar ni destruir a ciegas |
| Artefacto/manifiesto sin procedencia | **ABORTAR** y reconstruir desde un `ref` aprobado |
| Incidente de datos o DB | Fuera de alcance; escalar al mecanismo de backup aprobado |

## 2. Preparar laboratorio y artefacto

Desde el directorio padre de los repositorios:

```powershell
$Task026Workspace = (Resolve-Path .).Path
$Task026Infra = Join-Path $Task026Workspace 'personal-blog-infra'
$Task026Backend = Join-Path $Task026Workspace 'personal-blog-backend'
$Task026Paquete = Join-Path $Task026Backend 'lambda_package/task026'
$Task026Zip = Join-Path $Task026Paquete 'personal-blog-backend-lambda.zip'

Push-Location $Task026Backend
python scripts/empaquetar_lambda.py construir --destino lambda_package/task026
python scripts/empaquetar_lambda.py verificar lambda_package/task026
Pop-Location

Push-Location $Task026Infra
python scripts/laboratorio/laboratorio.py --modo local levantar --lambda-zip $Task026Zip
Pop-Location
```

## 3. Recuperar con estado conservado

```powershell
Push-Location $Task026Infra
python scripts/laboratorio/laboratorio.py --modo local recuperar --lambda-zip $Task026Zip
Pop-Location
```

El plan puede contener únicamente `create` y `update`; cualquier `delete`, reemplazo o
tipo ajeno aborta. El operador revisa y confirma con `APLICAR <sha256-completo>`. Después
se exige inventario, inspección `boto3`, runtime correcto y `/health` = 200.

Si el plan no se puede explicar por la ausencia o el `apply` parcial observado,
**ABORTAR**, incluso si la lista cerrada lo permitiría.

**Task032, DH-032-1 (2026-11-04):** el orden vigente de reconciliación es
**medios → datos → aplicación → API**. Cada root revisa su plan y exige su propia
confirmación cuando cambia. Aplicación publica su contrato antes de preparar API;
un fallo detiene los roots siguientes. `validar` agrega salidas de ambos propietarios
sin confundirlas; un rollback de artefacto modifica solo aplicación y lee API.
Los comandos no leen `terraform_remote_state` ni usan `-target`.

Si el state de aplicación todavía contiene recursos de API o su permiso, detenerse y
conservarlo para una migración explícitamente revisada. La extracción del módulo no
autoriza destruir esos recursos ni moverlos automáticamente a otro state. Los ejemplos
heredados de Task026 muestran la mecánica de comandos; en Task032 se utiliza el ZIP ya
verificado y su manifiesto conservado, sin reconstruir artefactos con evidencia vigente.

> **Ampliado el 2026-10-03 por `Task/031` (H-031-1), aprobada el 2026-10-21.** Orden de reconciliación:
> **medios → datos → aplicación**, cada root con su plan y su confirmación si cambia; un
> reemplazo o una destrucción en datos se rechazan antes del apply.
>
> **Actualizado el 2026-09-29 por `Task/030` (DEF-030-2), aprobada ese mismo día.** `recuperar` reconcilia primero **medios** y después **aplicación**. Si el bucket
> falta, su root se crea —con su propio plan y su propia confirmación— **antes** de tocar
> aplicación; si está sano, su plan sale sin cambios y se conserva **sin apply ni
> confirmación**; un **reemplazo** de medios se rechaza antes del apply; un fallo en medios
> impide continuar. El contrato nombre/ARN se obtiene antes del root de aplicación.
> Evidencia: **pruebas controladas** de integración; no se provocó un incidente real
> (§27.4 del [reporte de Task/030](../task-reports/TASK-030-report.md)).

## 4. Ensayo canónico completo

Para certificación local —no para una operación humana de producción— existe un ciclo
autocontenido:

```powershell
Push-Location $Task026Infra
python scripts/laboratorio/laboratorio.py --modo local ciclo --lambda-zip $Task026Zip
python scripts/laboratorio/laboratorio.py --modo local bajar
Pop-Location
```

El ciclo ejecuta CREATE → VALIDATE → inspección con `boto3` → segundo plan → drift
controlado → reconciliación → DESTROY → ausencia → RECONSTRUCCIÓN → smoke → segundo
DESTROY → ausencia. El drift permitido es exactamente
`/blog-lab/local/storage_region`; el plan debe recrear su dirección Terraform y, fuera
de ella, aplicación debe converger (H-025-1 quedó resuelta con Floci 2.1.0). El segundo
plan de datos solo tolera las diferencias estrechas del emulador declaradas en la
[matriz de paridad](../architecture/aws-local-parity.md) y en `DIFERENCIAS_DEL_DESTINO_LOCAL_DE_DATOS` de
`scripts/laboratorio/laboratorio.py` —seis clases con Floci 2.3.0—, nunca drift nuevo ni `ignore_changes`.

> **Ampliado el 2026-10-03 por `Task/031` (H-031-1A), aprobada el 2026-10-21.**
> El segundo plan de datos es **un único** plan guardado con `-detailed-exitcode` cuyo JSON se
> lee **siempre**, también con `exit 0`. Se juzgan **las dos** secciones: `resource_changes`
> contra las diez diferencias del emulador y `resource_drift` contra una lista **cerrada** de
> cinco entradas —por dirección, acciones exactas, conjunto exacto de atributos y forma de la
> transición—; `deferred_changes` debe estar vacío. Cualquier entrada, atributo, acción o
> valor fuera de lista **detiene** el ciclo. `domain_dns_ips: null → []` figura en la lista
> como representación del SDKv2 del provider, **no** del emulador: contra AWS el gate
> productivo lo rechaza y se aplica DN-2 ([reporte de Task/031 §15](../task-reports/TASK-031-report.md#15-h-031-1a--resolución-del-bloqueo-de-domain_dns_ips-2026-10-03)).

> **Actualizado el 2026-10-27 (`Task/031.1`).** Las cifras de la nota anterior son las de H-031-1A y se conservan
> como historia. Su evolución:
> - **Desde H-031-6** (ciclo del 2026-10-20, [reporte de Task/031 §50.3](../task-reports/TASK-031-report.md#503-laboratorio-causa-y-corrección-del-fallo-del-ciclo-completo)):
>   la lista cerrada de `resource_drift` tiene **16** entradas y `resource_changes` toleraba **12** clases.
> - **Con Floci 2.3.0** (mantenimiento de CI de `Task/031`, 2026-10-26): `resource_changes` tolera **6** clases. La
>   entrada de `aws_db_instance` exige `latest_restorable_time` con el contrato `instante_movil` de la convergencia
>   productiva.
>
> La fuente es `scripts/laboratorio/laboratorio.py`. El resumen del ciclo imprime lo observado en las dos secciones,
> ya juzgado contra esas listas.

### 4.1 Task032 — ciclo de cuatro roots

Para un ensayo nuevo y exclusivamente offline, usar una copia de fuentes sin states ni
backends generados anteriores y un `PERSONAL_BLOG_CACHE` nuevo fuera de Git. Aportar el ZIP
de aplicación y su manifiesto existentes y `PERSONAL_BLOG_EJECUTOR_ZIP` apuntando al ZIP
H-031-6 ya construido: el lanzador exige su pin antes de datos. Las imágenes por digest y
el provider fijado deben estar disponibles localmente; el ensayo usa un mirror exclusivo
sin descargas. Si falta un artefacto, detener y aportar su ruta, conservando el log y el
estado del ensayo; no reconstruir ni sustituir una evidencia válida automáticamente.

**2026-11-08: ciclo completo, exit 0.** El ensayo iniciado el 2026-11-04 y reanudado sin
reinicializar sus states validó Lambda directa antes de API, contratos y ownership de los
cuatro states, HTTP 200, idempotencia, drift controlado, dos teardowns con ausencia por
APIs en 14 categorías y reconstrucción con HTTP 200. La retirada del emulador dio exit 0,
sin residuos. Medios/aplicación/API convergieron en exit 0; datos solo presentó las seis
clases y 16 entradas de drift ya declaradas. Se conservaron todos los controles y la
evidencia del primer intento abortado por faltar la ruta del ZIP H-031-6. Los resultados
históricos de tres roots de Task031 no se reescriben ni sustituyen este ensayo.

Task032 ejecuta este ensayo en una copia de fuentes y con una ubicación de cache/estado
dedicada, conservando los backends generados, configuraciones y states operativos existentes.
Un error se registra y detiene el ciclo; retirar Floci no demuestra que Terraform haya
destruido sus recursos. El [reporte de Task032](../task-reports/TASK-032-report.md) conserva
el resultado real y sus limitaciones. Este ensayo local no demuestra SQL/TLS hacia RDS,
IAM efectivo ni conectividad y costos productivos.

## 5. Estado perdido o incoherente

En Windows, el estado local vive normalmente bajo
`$env:LOCALAPPDATA/personal-blog-infra/estado/local/`; si se definió
`PERSONAL_BLOG_CACHE`, deriva de su directorio padre. Nunca está en Git ni dentro de
Floci.

> **Actualizado el 2026-09-28** por la enmienda `Task/030 H-030-4-root-medios`. Ahora hay
> **dos estados hasta Task/030; tres desde Task/031, uno por root**, cada uno en su subdirectorio:
>
> - `estado/local/aplicacion/terraform.tfstate` — función, API, parámetros, logs y rol;
> - `estado/local/medios/terraform.tfstate` — bucket de medios;
> - `estado/local/datos/terraform.tfstate` — red privada y RDS *(desde `Task/031`)*.
>
> Antes había un único `estado/local/terraform.tfstate`. Si encuentras esa ruta, es de una
> ejecución anterior a la enmienda: **consérvala como evidencia y no la reutilices**. El
> orden de recuperación es el de creación —medios primero, porque el grafo de aplicación
> recibe su nombre y su ARN como entradas— y el de destrucción es el inverso.

**Topología de Task032 desde DH-032-1, 2026-11-04:** cuatro estados independientes bajo
la ubicación de estado local elegida para el ensayo:

- `estado/local/medios/terraform.tfstate` — bucket de medios;
- `estado/local/datos/terraform.tfstate` — red y RDS, con sus recursos de datos existentes;
- `estado/local/aplicacion/terraform.tfstate` — función, parámetros, logs y rol, **sin API**;
- `estado/local/api/terraform.tfstate` — API HTTP, integración, ruta, stage y permiso.

Las rutas del bloque anterior son historia de la distribución previa; no se reasigna su
contenido por cambiar el código. Si contienen API dentro de aplicación, la guarda rechaza
su reutilización y se exige revisión de migración. No borrar ni sobrescribir states o
backends generados para hacer que coincidan con la topología nueva.

Si falta y las APIs aún muestran recursos:

1. no ejecutes `apply`, `destroy`, `state rm` ni importaciones improvisadas;
2. conserva Floci y el almacenamiento actual;
3. registra inventario, rutas de estado y último artefacto conocido;
4. restaura una copia válida del estado si existe;
5. si no existe, abre una decisión humana para importar o retirar recursos uno a uno.

El laboratorio no usa backend S3: sus states son locales por diseño. *(Hasta `Task/030`
esta frase decía que el bucket de state no existía; desde el 2026-09-28 existe, pero solo
guarda states productivos, nunca los del laboratorio.)*

## 6. Cuando Floci no alcance paridad

- Si la API no existe o diverge sin afectar seguridad, registrar el caso en la matriz y
  dejar la comprobación AWS-only.
- Si la divergencia afecta IAM, privacidad S3, cifrado, alarmas o endpoint público, no
  declarar recuperación productiva: Floci no es autoridad.
- Si impide identificar destino, revisar plan, destruir o verificar ausencia, detener la
  operación. No sustituir evidencia por “el contenedor se apagó”.
- No añadir `ignore_changes`, recursos alternativos ni condicionales locales al grafo.

## 7. Transición futura a AWS real

Antes del primer intento real se requieren: bootstrap del estado, identidad efímera,
presupuesto, `tfvars` aprobado, locks, backups, observabilidad y ventana de cambio. Se
ejecutará primero `init`/`plan` sin mutación, se verificará la cuenta real autorizada y se
repetirán los gates AWS-only. Hasta entonces `--modo production` debe fallar cerrado.

## 8. RDS productivo con retención temporal de 1 día (plan FREE)

Regla operativa de `Task/031` H-031-3-RECOVERY-3-FREE ([reporte §34](../task-reports/TASK-031-report.md#34-h-031-3-recovery-3-free--retención-temporal-de-1-día-y-plan-de-recuperación-2026-10-05)). Mientras la cuenta AWS siga en
el plan **FREE**, `blog-prod-postgres` conserva backups automáticos y PITR de solo **1 día**, una excepción
temporal; el objetivo de D-10 sigue siendo 7. Por eso:

1. **Antes de una migración de esquema o de cualquier cambio destructivo de la base**, se crea un *snapshot*
   manual de la instancia y se verifica que llegue a `available` antes de continuar. Si no se puede
   verificar, el cambio no empieza.
2. El *snapshot* manual es un punto de control **elegido**. **No sustituye** al PITR ni lo amplía, y no
   cambia la retención.
3. Crearlo exige la autorización de la tarea que haga el cambio. Este runbook **no** autoriza crear
   *snapshots* ahora ni automatizarlos todavía.
4. Al pasar voluntariamente al plan **PAID**, se restaura `dias_de_retencion_de_backups = 7` con su propio
   plan revisado, y esta sección deja de aplicarse.
