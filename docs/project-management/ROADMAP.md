# ROADMAP — Blog Personal

**2026-12-30 (America/Guatemala) — Task034 En progreso, implementación offline terminada.**
El usuario aprobó las 12 decisiones. Están implementadas y ensayadas sin cuentas. Falta publicar el sitio en
Cloudflare Pages, autorizado con condiciones. Los cambios en AWS siguen sin autorizar y la API sigue cerrada. Avance sin cambios:
**33/41**, ETAPA 10 **4/7**; **1 En progreso y 7 Pendientes**.
[Ficha](../tasks/TASK-034-deploy-cloudflare-pages.md) ·
[Diseño](../architecture/task034-cloudflare-pages-design.md) ·
[Reporte](../task-reports/TASK-034-report.md) ·
[Runbook](../runbooks/task034-cloudflare-pages.md).

**2026-12-29 (America/Guatemala) — Task033 Aprobada.**
La Lambda está actualizada y la API existe en AWS, validada y **cerrada** hasta que Task034 tenga el
aviso por correo. El avance es de **33/41** y la ETAPA 10, de **4/7**.
[Registro de aprobación](../task-reports/TASK-033-report.md#15-aprobación-de-task033).

**2026-12-29 (America/Guatemala) — Task033 Lista para validación.**
La Lambda quedó actualizada y la API, creada y validada en AWS. **La API está cerrada** hasta
que Task034 tenga el aviso por correo. El costo real se lee el 2026-12-31. Avance sin cambios:
**32/41**, ETAPA 10 **3/7**.
[Reporte](../task-reports/TASK-033-report.md#14-despliegue-y-validación-en-aws) ·
[Runbook](../runbooks/task033-api-gateway.md).

**2026-12-29 (America/Guatemala) — Task033 En progreso, despliegue autorizado.**
El usuario aceptó desplegar con los hallazgos conocidos de Pillow, Terraform y el
provider de AWS, sin esperar versiones corregidas, y autorizó los dos applies con
condiciones. Los hallazgos quedan como
[deuda con vencimiento](STATUS.md#deuda-de-seguridad-de-task033). Avance sin cambios:
**32/41**, ETAPA 10 **3/7**. [Reporte](../task-reports/TASK-033-report.md) ·
[Runbook](../runbooks/task033-api-gateway.md).

**2026-12-28 (America/Guatemala) — Task033 En progreso, fase offline terminada.**
La API, el gate, el runbook y el límite de imágenes de 4 MiB están probados sin AWS.
Falta la fase 3, el despliegue, bloqueada y sin autorizar. Espera versiones oficiales
corregidas de Pillow, Terraform y el provider de AWS
([cómo adoptarlas](../runbooks/adoptar-versiones-corregidas.md)). Avance sin cambios:
**32/41**, ETAPA 10 **3/7**. [Reporte](../task-reports/TASK-033-report.md) ·
[Runbook](../runbooks/task033-api-gateway.md).

**2026-12-27 (America/Guatemala) — Task033 En progreso, implementación offline.**
El usuario aprobó el diseño de API Gateway y autorizó implementarlo sin operar en AWS.
El despliegue sigue bloqueado hasta tener versiones oficiales corregidas de Terraform,
del provider de AWS y de Pillow, y autorización expresa. Task034 recibe un requisito
nuevo: aviso por correo antes de dejar la API abierta. Avance sin cambios: **32/41**,
ETAPA 10 **3/7**.
[Ficha](../tasks/TASK-033-deploy-api-gateway.md) ·
[Diseño](../architecture/task033-api-gateway-design.md).

**2026-12-27 (America/Guatemala) — Task032 Aprobada.**
El despliegue de Lambda privada queda aprobado con H-032-1 a H-032-5
completos. El avance es de **32/41** y la ETAPA 10 de **3/7**.
[Registro de aprobación](../task-reports/TASK-032-report.md#23-aprobación-de-task032).

**2026-12-06 (America/Guatemala) — Task032 Lista para validación.**
Lambda privada quedó desplegada y validada con SSM, RDS y S3.
La seguridad del despliegue Lambda se valida en su gate propio. Los 14
HIGH de PostgreSQL y Traefik locales quedan asignados a mantenimiento
posterior de infraestructura local, antes de promover sus nuevas
imágenes bajo S-09.
[Validación final](../task-reports/TASK-032-report.md#22-validación-final-de-task032) ·
[Seguimiento de los hallazgos](../architecture/task032-infra-security-remediation.md#mantenimiento-pendiente-de-postgresql-y-traefik-locales).

**2026-12-01 (America/Guatemala) — Task032 En progreso, Lambda privada desplegada.**
Red SSM en dos AZ y Lambda con el ZIP definitivo, acceso efectivo a RDS con
TLS y a S3 privado. API Gateway corresponde a Task033. El informe de Task032
registra los controles del plan, pruebas productivas y condiciones de cierre.
[Reporte de ejecución](../task-reports/TASK-032-report.md#21-ejecución-productiva-de-task032).

**2026-11-10 (America/Guatemala) — Task032 En progreso, H-032-1 offline autorizado.**
Participan infra y backend (CA del ZIP y Pillow 13.0.0 con locks reproducibles).
La regresión de Pillow y los dos ZIP quedaron validados. DH-032-1 aprobada e implementada: API separada
reutilizando su módulo original, cuatro roots y contrato Lambda por variables. Entrega
del secreto, D-23 y presupuesto siguen pendientes de DH-032-2. Ciclo completo Floci exit 0:
cuatro roots, Lambda directa/HTTP, reconstrucción y dos ausencias verificadas. El reporte
conserva sus límites; no hay autorización de AWS ni publicación. Task033 no se inicia.
**31/41 aprobadas**, ETAPA 10 **2/7**; **1 En progreso y 9 Pendientes**.
Esta entrada sustituye el estado anterior de Task032; la historia fechada debajo se conserva.
[Ficha](../tasks/TASK-032-deploy-aws-lambda.md) · [Reporte](../task-reports/TASK-032-report.md).

**2026-10-27 — `Task/031.1-Corregir-Discrepancias-Documentales-Pre-Task032` Lista para validación.** Mantenimiento
documental **fuera de las 41**. La auditoría previa a `Task/032` encontró **nueve discrepancias verificadas** (H1–H9)
entre la documentación vigente y el estado aprobado, todas documentales. Se corrigen sin cambiar decisiones, código
funcional, infraestructura ni políticas de seguridad, y la historia se conserva con complementos fechados. Avance sin
cambios: **31/41 ≈ 76 %**, ETAPA 10 **2/7 ≈ 29 %**; **`Task/032` Pendiente, no iniciada**. *(Fecha UTC, como el
cierre de `Task/031`; en America/Guatemala, la noche del 2026-10-26.)*
[Ficha](../tasks/TASK-031.1-correct-pre-task032-documentation-discrepancies.md) ·
[Reporte](../task-reports/TASK-031.1-report.md).

**2026-10-21 — `Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch` APROBADA** mediante
`approved: Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch`, con la aceptación expresa de las excepciones 5, 6 y 8. Segunda tarea aprobada de la
**ETAPA 10: 2/7 ≈ 29 %**; avance global **31/41 ≈ 76 %**. Red privada, RDS privada, SSM, alarmas de D-11, rol de
D-20 y ejecutora de D-24 desplegados y convergentes; PITR real con integridad. **D-20 Resuelta**; **D-11 y D-19
siguen abiertas**. Siguiente: `Task/032`, **Pendiente y no iniciada**.
[Ficha](../tasks/TASK-031-deploy-network-rds-ssm-cloudwatch.md).

**2026-10-03 — `Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch` En progreso: H-031-1 completado,
solo trabajo offline.** Rama nacida de `main` (`6c31d1d`) el 2026-10-01. El usuario autorizó
`H-031-1` con **DH-1** (root propio `terraform-datos`, state `application/data/terraform.tfstate`),
**DH-2** (contraseña master efímera y *write-only*), **DH-3 modificada** (identidad operativa
mínima `PersonalBlogDataOperator`; la administrativa solo como bootstrap en el nuevo checkpoint
**H-031-IAM**), **DH-4** con condiciones, **DH-5** (laboratorio antes de H-031-3) y **DH-6** con
frontera (ejecutora solo en H-031-5). Entregado: módulos `red` y `base_de_datos`, root de datos
con **22/22** pruebas, guarda offline del plan, control negativo de DH-2, laboratorio de **tres
roots** ejecutado de verdad contra Floci —ciclo completo, canario ausente del plan, el state y las
salidas— y el diseño exacto de la identidad en código **no aplicado**. **Cero recursos AWS, cero
state remoto, cero IAM.** Propuestas pendientes de aprobación; avance sin cambios: **30/41 ≈
73 %**, ETAPA 10 **1/7 ≈ 14 %**. [Ficha](../tasks/TASK-031-deploy-network-rds-ssm-cloudwatch.md) · [Reporte](../task-reports/TASK-031-report.md).

**H-031-1A — READY FOR H-031-IAM (2026-10-03).** Historia: un primer ciclo local quedó
**rechazado** porque el segundo plan incluía `resource_drift` no declarado en
`aws_db_instance.domain_dns_ips` (`null → []`) y la guarda omitía esa sección
([§14.5](../task-reports/TASK-031-report.md#145-ciclo-final-y-punto-de-detención)). No se amplió
ninguna tolerancia de forma automática: se investigó y la causa es la **representación del
SDKv2 del provider**, no Floci. Solo después la guarda del laboratorio pasó a juzgar
`resource_drift` con lista cerrada y controles negativos —la productiva no cambió— y un ciclo
nuevo y todos los gates quedaron en verde
([§15](../task-reports/TASK-031-report.md#15-h-031-1a--resolución-del-bloqueo-de-domain_dns_ips-2026-10-03)).
Estado vigente: **21 recursos** (22 = historia de H-031-1) en datos; grupo por omisión **no gestionado ni usado**, RDS solo `sg-rds`, `sg-lambda` y
`sg-admin` explícitos en Task/032 y H-031-5. Sin reclamación de SG ajenos ni Allow de IAM
para el operador; la simulación se hará **desde bootstrap**. **DN-3 cerrada por eliminación**.
**DN-2:** refresh-only preferido solo si AWS demuestra drift, con STOP, evidencia, revisión
y autorización explícita posterior; nunca preautorizado. **Cero AWS real en H-031-1A.**
H-031-IAM: ver el párrafo siguiente.

**H-031-IAM — COMPLETE (2026-10-04), por decisión operacional del usuario.** `PersonalBlogDataOperator`
—rol, tres políticas y tres adjuntos— y `AWSServiceRoleForRDS` existen en AWS, creados con planes revisados y
autorizados. La corrección S-10 está aplicada: la Red *default* es la corregida y la original queda como
versión no *default*. `simulate-principal-policy` contra el rol vivo da 62/62, Access Analyzer no tiene
hallazgos y el bootstrap converge 0/0/0 sin drift. **Decisión del usuario:** no se configura
`personal-blog-datos`, y las operaciones reales restantes de Task/031 usan el perfil existente `personal-blog`
(`PersonalBlogAdministrator`). El operador se conserva creado y validado, sin modificarlo ni usarlo como
contexto operativo; no se crea IAM adicional ni se toca el usuario de entrada. Es una decisión operacional, no
una limitación técnica. **H-031-2-ALIGN READY**: `terraform-datos` y `check_plan.py` exigen ya exactamente
`PersonalBlogAdministrator`, y el procedimiento de la contraseña efímera está definido. **H-031-2 PLAN READY FOR APPLY REVIEW**
(2026-10-04): plan de 21 creates, `PLAN_OK`, sin drift ni apply ([§26](../task-reports/TASK-031-report.md#26-h-031-2--plan-guardado-de-red-y-rds-sin-apply-2026-10-04)). **H-031-3 APPLY FAILED / RECOVERY REVIEW REQUIRED** (2026-10-05, [§27.4](../task-reports/TASK-031-report.md#274-h-031-3--reintento-apply-fallido-en-el-parameter-group-2026-10-05)): 20 de 21 recursos creados, sin instancia RDS. **H-031-3-RECOVERY: DN-2 DRIFT REVIEW REQUIRED** ([§28](../task-reports/TASK-031-report.md#28-h-031-3-recovery--corrección-de-d-22-y-plan-de-recuperación-2026-10-05)): D-22 corregida, plan de recuperación 2/0/1 sin apply. **H-031-3-RECOVERY-DN2: REFRESH PLAN REJECTED (`OUTPUTS`)** ([§29](../task-reports/TASK-031-report.md#29-h-031-3-recovery-dn2--refresh-only-plan-only-rechazado-por-las-salidas-2026-10-05)); sin apply. **H-031-3 DN-2 REFRESH PLAN READY** ([§30](../task-reports/TASK-031-report.md#30-h-031-3-recovery-dn2-outputs--alineación-de-la-guarda-dn-2-2026-10-05)): mismo plan, `DN2_REFRESH_PLAN_OK`; sin apply. **H-031-3 DN-2 REFRESH APPLIED / RECOVERY PLAN READY** ([§31](../task-reports/TASK-031-report.md#31-h-031-3-dn-2--refresh-only-aplicado-y-nuevo-plan-de-recuperación-2026-10-05)): state reconciliado (serial 2, taint conservado, AWS sin cambios), plan de recuperación 2/0/1 con `RECOVERY_PLAN_OK`; sin recovery apply ni RDS. **H-031-3 RECOVERY APPLY FAILED / REVIEW REQUIRED** ([§32](../task-reports/TASK-031-report.md#32-h-031-3--recovery-apply-fallido-restricción-del-plan-gratuito-de-la-cuenta-2026-10-05)): `FreeTierRestrictionError` por la retención de backups; parameter group reemplazado, 20/21 sin taint, **sin RDS**. **H-031-3 RECOVERY-2 DECISION READY** ([§33](../task-reports/TASK-031-report.md#33-h-031-3-recovery-2--plan-de-cuenta-y-parameter-group-de-cuatro-parámetros-2026-10-05)): cuenta `FREE`/`ACTIVE` hasta 2027-03-15; retención máxima desconocida; parameter group de cuatro parámetros. Espera la decisión de retención y plan de cuenta. **H-031-3 RECOVERY-3-FREE: DRIFT REVIEW REQUIRED** ([§34](../task-reports/TASK-031-report.md#34-h-031-3-recovery-3-free--retención-temporal-de-1-día-y-plan-de-recuperación-2026-10-05)): se mantiene FREE con retención temporal de 1 día; plan 1/1/0 sin destroy ni replace, `resource_drift = 1` de representación; sin apply. **H-031-3 RECOVERY-3-FREE PLAN READY** ([§35](../task-reports/TASK-031-report.md#35-h-031-3-recovery-3-free-drift--excepción-exacta-de-drift-en-la-guarda-2026-10-05)): excepción exacta de ese drift; mismo plan con `RECOVERY_3_FREE_PLAN_OK`; sin apply ni RDS. **H-031-3 RECOVERY-3-FREE APPLY FAILED / REVIEW REQUIRED** ([§36](../task-reports/TASK-031-report.md#36-h-031-3-recovery-3-free--apply-interrumpido-por-credenciales-caducadas-2026-10-05)): `ExpiredToken` a mitad del apply; **RDS existe (`available`, retención 1)** pero el state remoto no la registra; `errored.tfstate` local y lock retenido. **H-031-3 STATE RECOVERED / UNTAINT RETENIDO** ([§37](../task-reports/TASK-031-report.md#37-h-031-3-recovery-state--lock-liberado-y-state-restaurado-untaint-retenido-2026-10-05)): lock liberado, `state push` sin `-force` (21/21); la instancia sigue `tainted` porque su registro en el state está incompleto; revisión requerida. **H-031-3 TAINTED INSTANCE REFRESH PLAN READY** ([§38](../task-reports/TASK-031-report.md#38-h-031-3-recovery-state-refresh--plan-refresh-only-de-la-instancia-tainted-2026-10-05)): refresh-only con 36 atributos contrastados con AWS, sin cambios de infraestructura y con el taint conservado; `INSTANCE_REFRESH_PLAN_OK`; sin apply. **STOP de frescura antes del apply** ([§39](../task-reports/TASK-031-report.md#39-h-031-3-recovery-state-refresh-apply--stop-de-frescura-antes-del-apply-2026-10-05)): `latest_restorable_time` avanza solo; decisión requerida. **H-031-3 MOVING ATTRIBUTE CONTRACT READY** ([§40](../task-reports/TASK-031-report.md#40-h-031-3-moving-attribute--contrato-del-atributo-móvil-y-criterio-de-convergencia-2026-10-05)): contrato móvil y `ACTIONABLE_CONVERGENCE_OK` definidos; el mismo plan da `INSTANCE_REFRESH_PLAN_OK` con un describe fresco; sin apply. **H-031-3 STATE REFRESHED / CONVERGENCE REVIEW REQUIRED** ([§41](../task-reports/TASK-031-report.md#41-h-031-3--refresh-only-aplicado-readback-4040-y-untaint-convergencia-en-revisión-2026-10-06)): refresh-only aplicado, readback 40/40, untaint (21/21, 0 taints); convergencia «No changes» con drift móvil, pero la guarda la rechaza por exigir `applyable = true`; corrección propuesta. **H-031-3: convergencia aceptada** ([§42](../task-reports/TASK-031-report.md#42-h-031-3-convergence-guard-fix--guarda-corregida-y-el-mismo-json-aceptado-2026-10-06)): guarda corregida con TDD; el mismo JSON da `ACTIONABLE_CONVERGENCE_OK`, caso B; sin apply. **H-031-3 COMPLETE** ([§43](../task-reports/TASK-031-report.md#43-h-031-3-markdown-link-gate--pin-durable-de-la-gate-de-enlaces-y-cierre-de-h-031-3-2026-10-06)): gate de enlaces completa con un pin durable nuevo (`markdown-it-py` 4.2.0 y `mdurl` 0.1.2, con SHA-256 versionados) y **0 enlaces rotos**; seguridad y regresión en verde; sin cambios en AWS, state ni plan de convergencia. **H-031-5 IMPLEMENTATION READY / LAMBDA QUOTA PENDING** ([§44](../task-reports/TASK-031-report.md#44-h-031-5--ejecutora-privada-de-d-24-por-fases-implementación-offline-y-cuota-lambda-2026-10-06)): ejecutora privada de D-24 por fases, implementada y probada offline (*shell* sin base de datos, solo `sg-admin`, IAM mínimo, RC=1 y 4 recursos nuevos); sin plan productivo porque la cuota de concurrencia sigue en 10. **H-031-5-LAMBDA-QUOTA** ([§45](../task-reports/TASK-031-report.md#45-h-031-5-lambda-quota--rol-vinculado-creado-solicitud-a-101-rechazada-por-aws-2026-10-07)): se creó el rol vinculado de Service Quotas (única mutación) y la solicitud a 101 fue **rechazada por AWS**, que exige un valor mayor que el por omisión (1000); no quedó registrada y la decisión es del usuario. State en serial 8 y 21/21, sin cambios. **REMAINDER — H-031-6 a H-031-9 PREPARADOS OFFLINE / BLOCKERS REMAINING** ([§46](../task-reports/TASK-031-report.md#46-remainder--h-031-6-a-h-031-9-preparados-offline-aws-bloqueado-por-la-cuota-de-lambda-2026-10-07)): ejecutora h0316 (`verify`, `identidades`, `sintetico` y `export`) con artefacto fijado e integración local real en verde; operador, restore PITR, alarmas de D-11 y rol de D-20 preparados como código y módulos no cableados, con pruebas. **Ninguna llamada a AWS**: la cuota de Lambda (10) bloquea todo apply de `terraform-datos` y, por decisión del usuario del 2026-10-07, no se repite la solicitud. Propuestas pendientes de aprobación: mecanismo de credenciales, modos de provisión, D-20 y cierre de R-12. **H-031-8 y H-031-9 — APLICADOS Y CONVERGENTES / BLOCKERS REMAINING** ([§47](../task-reports/TASK-031-report.md#47-h-031-8-y-h-031-9--alarmas-de-d-11-y-rol-de-d-20-aplicados-y-convergentes-2026-10-08-a-2026-10-15)): por decisión del usuario, `terraform-datos` se reordenó: la ejecutora sale del root hasta la cuota, con módulo, artefacto, RC=1 y guarda intactos. Las 8 alarmas de D-11, sin acciones, y el rol `PersonalBlogLecturaGrafana` de D-20 (confianza con ExternalId, solo métricas y alarmas, sin logs) se aplicaron con plan guardado, guarda de lista cerrada, apply exacto, readback, simulación IAM 20/20 y convergencia con las guardas originales. El usuario aprobó una excepción puntual de la ventana móvil y dos refresh-only guardados de normalizaciones del provider. State en serial 12, 31/31. D-19 verificado para integrar: trial sin método de pago y comprobación pendiente al terminar. Hallazgo: la alarma `memoria` está en `ALARM` en reposo, con la calibración pendiente. Siguen B1 (cuota de Lambda: H-031-5, H-031-6 y H-031-7), B3 y B4. «Save & test» de Grafana (2026-10-16): API de métricas validada; la prueba combinada sale en rojo solo por la denegación prevista de logs (`logs:DescribeLogGroups`); Explore con métricas reales de RDS: **PASS** (2026-10-16), con lo que queda validada la ruta Grafana Cloud → AssumeRole → CloudWatch → RDS. Los estados de alarma en Grafana no se han probado: sus anotaciones requieren `DescribeAlarmHistory`, que no se concede. **B1, B3 y B4: DECISIONES DEL USUARIO DEL 2026-10-16** ([§48](../task-reports/TASK-031-report.md#48-bloqueos-b1-b3-y-b4--decisiones-del-usuario-del-2026-10-16)). B1: una única solicitud de cuota de Lambda (1001, con caso permitido); AWS abrió un caso (**CASE_OPENED**), sin tocar D-24 ni RC=1. B3: supervisión manual de solo lectura de los backups, con TDD (25 pruebas) y ejecución real en OK. B4: R-12 sigue **abierto** y documentado, con seguimiento en Task/040; BitLocker queda pendiente de verificación elevada. H-031-5 preparado offline (guarda con la línea base real de 31 recursos, fase `h0315`, refresh-only de normalizaciones y recableado validado). **No** es READY: H-031-5, H-031-6 y H-031-7 siguen sin evidencia de AWS (B1). **D-24 MODIFICADA (2026-10-18) — aprobada por el usuario el 2026-10-19, con la nueva semántica de §40** ([§49](../task-reports/TASK-031-report.md#49-d-24-modificada-y-plan-de-h-031-5-2026-10-18)): la ejecutora vuelve al root **sin concurrencia reservada**; las escrituras administrativas se excluyen con un bloqueo de aviso de PostgreSQL y B1 deja de bloquear, con la solicitud a 1001 abierta. Contrato de §40 enmendado: las 24 h miden la frescura del valor de AWS. **H-031-5 DESPLEGADA Y CONVERGENTE (2026-10-19)** ([§49.15](../task-reports/TASK-031-report.md#4915-aprobación-de-d-24-y-40-y-apply-de-h-031-5-2026-10-19)): apply exacto del plan autorizado (4 creates), *readback* y `selfcheck` exactos, refresh-only preautorizado de normalizaciones y convergencia 0/0/0; state en serial 15, 35/35. La cuota de Lambda ya es 1000. **2026-10-20** ([§50](../task-reports/TASK-031-report.md#50-trabajo-de-codex-retomado-laboratorio-completo-y-preparación-de-h-031-6-y-h-031-7-2026-10-19-y-2026-10-20)): trabajo de Codex retomado y revisado (dos falsos positivos de la guarda de H-031-6 corregidos con TDD); **laboratorio: CICLO COMPLETO** con H-031-6 cableado; gates 32/32; H-031-7 reanudable sin segundo restore. **Plan real de H-031-6 verificado** ([§50.12](../task-reports/TASK-031-report.md#5012-plan-real-de-h-031-6-2026-10-20)): `H0316_PLAN_OK`, 4 creates, 1 update en sitio y 0 destrucciones (SHA-256 `8d1a7307…7a6d`); sin apply. **2026-10-20 y 2026-10-21** ([§51](../task-reports/TASK-031-report.md#51-h-031-6-aplicada-y-verificada-y-h-031-7-completa-2026-10-20-y-2026-10-21)): **H-031-6 APLICADA Y CONVERGENTE** (apply 4/1/0, refresh-only `H0316_REFRESH_OK` y `ACTIONABLE_CONVERGENCE_OK` 0/0/0 sobre 39 recursos) **y SQL CONFORME** (`blog_migrate` y `blog_app` con D-23 y D-12; TLS `verify-full` con controles negativos; DDL rechazado a `blog_app`; `export` validado sin tablas de aplicación); **H-031-7 COMPLETA**: PITR real con integridad `true`, RPO 180 s y RTO 774 s, temporal eliminada con un único `DeleteDBInstance`, marcador retirado, cero residuos y productiva idéntica a su línea base; el incidente del 404 de backups automáticos, corregido con TDD. **CIERRE TÉCNICO COMPLETADO — Lista para validación**; el usuario la **aprobó el 2026-10-21** (párrafo inicial). Alineación: ([§25](../task-reports/TASK-031-report.md#25-h-031-2-align--terraform-datos-exige-personalblogadministrator-2026-10-04); decisión en
[§24](../task-reports/TASK-031-report.md#24-h-031-iam--complete-por-decisión-operacional-del-usuario-2026-10-04)). Historia: plan inicial [§16](../task-reports/TASK-031-report.md#16-h-031-iam--plan-guardado-sin-apply-2026-10-03), apply y S-10 [§17](../task-reports/TASK-031-report.md#17-h-031-iam--apply-ejecutado-stop-en-la-simulación-2026-10-03), corrección [§18](../task-reports/TASK-031-report.md#18-h-031-iam-s10-fix--diseño-simulación-y-plan-stop-por-resource_drift-2026-10-03),
refresh-only [§19](../task-reports/TASK-031-report.md#19-h-031-iam-state-refresh--plan-refresh-only-preparado-sin-apply-2026-10-04) y [§20](../task-reports/TASK-031-report.md#20-h-031-iam-state-refresh-apply--exit-1-con-state-persistido-stop-2026-10-04) —exit 1 con state persistido, aceptado después—, replan [§21](../task-reports/TASK-031-report.md#21-h-031-iam--state-aceptado-y-nuevo-plan-s-10-sin-apply-2026-10-04), apply de S-10
[§22](../task-reports/TASK-031-report.md#22-h-031-iam-s10-fix--aplicada-y-verificada-login-del-operador-pendiente-2026-10-04) y preparación del login, detenida [§23](../task-reports/TASK-031-report.md#23-h-031-iam-login-prep--stop-el-usuario-de-entrada-ya-tiene-permisos-signin-2026-10-04).
Los resultados anteriores de H-031-1 se conservan como historia; validación nueva en el reporte.

**2026-10-01 — Task/030.2 Aprobada** mediante
`approved: Task/030.2-Corregir-Drift-Documental-Post-Merge`, mantenimiento documental
**fuera de las 41**. Resultado final de Task/030 reconciliado, deuda temporal de urllib3 explícita y fila
canónica de Task/029 corregida bajo **H-030.2-counter-fix**. Antes del merge,
**H-030.2-CI-Alpine-repair**, aprobada con el entregable, subió `libcrypto3`/`libssl3` a
**3.5.9-r0** en las imágenes de PostgreSQL y Traefik para restaurar CI Infra. Task/030 sigue **Aprobada**.
Gates en verde; avance **30/41 ≈ 73 %**, **11 pendientes**, ETAPA 10 **1/7 ≈ 14 %**;
**Task/031 Pendiente, no iniciada**.
[Ficha](../tasks/TASK-030.2-correct-post-merge-documentation-drift.md) ·
[Reporte](../task-reports/TASK-030.2-report.md).

**2026-09-29 — `Task/030-Desplegar-Amazon-S3` APROBADA** mediante
`approved: Task/030-Desplegar-Amazon-S3`. Primera tarea aprobada de la **ETAPA 10: 1/7 ≈
14 %**; avance global **30/41 ≈ 73 %**. Bootstrap D-06 y bucket de medios productivo
convergentes, `S3Storage` validado contra AWS real y DEF-030-1/2/3 cerrados; **`B-016-1`
sigue abierto**. Siguiente: `Task/031`, **Pendiente y no iniciada**.
[Ficha](../tasks/TASK-030-deploy-amazon-s3.md).

**2026-09-29 — Task/030 Lista para validación: READY FOR FINAL APPROVAL.** Bucket de medios
en su root propio, creado, verificado y **0/0/0 con drift 0**; **DEF-030-1**, **DEF-030-2** y
**DEF-030-3** corregidos; laboratorio de dos roots ejecutado de verdad y retirado sin
residuos; AWS final sin apply y sin drift. **No Aprobada**; `Task/031` sin iniciar.
Avance sin cambios, **29/41 ≈ 71 %**. [Ficha](../tasks/TASK-030-deploy-amazon-s3.md).

**2026-09-28 — Task/030 En progreso.** Abre ETAPA 10 (0/7 aprobadas); H-030-1
autorizado, aplicado y verificado: siete recursos del bootstrap D-06, incluido BPA
global. H-030-2 autorizado: el primer state se migró, se detuvo en H-030-4 por lineage/serial
y quedó validado tras el refresh-only autorizado; **el state OIDC también está migrado
y validado**, con convergencia sin drift y sin necesitar refresh-only. **Contención de
locking y recovery demostrados**, locales retirados y **EX-028-C7 Extinguida** el
2026-09-28: **H-030-2 COMPLETO**. **D-08 Resuelta para el MVP** ese mismo día, sin URL
estable, sin CDN y sin servicio nuevo; **`B-016-1` sigue abierto**. **Enmienda de
`Task/025`**: el bucket de medios pasa a un root propio, `terraform-medios`, que reutiliza el
módulo compartido; la regla de paridad queda precisada. Resta el **apply** del S3 de medios.
**29/41 ≈ 71 %**
y ETAPA 09 **Completada 3/3**. [Ficha](../tasks/TASK-030-deploy-amazon-s3.md).

**2026-09-21 — Task/028 En progreso: implementación local autorizada.** Base main
`65fbf860a7ba47460eecad70431f0ba8f5bcfab1`; solo infra. Diseño de trabajo aceptado;
AWS/GitHub y publicaciones requieren autorización posterior. Avance **27/41 ≈ 66 %**,
ETAPA 09 **1/3 ≈ 33 %**. [Ficha](../tasks/TASK-028-github-oidc-aws.md).

**2026-09-22 — Ejecución de Task/028:** creación de la rama, implementación local,
reconciliación documental y checkpoint local completo.

**2026-09-24 — Checkpoint AWS real de solo lectura y plan de Task/028.** Caso
realmente observado **A** con ownership **A**; Terraform **1.16.2** y provider AWS
**6.64.0**. La guarda oficial devolvió `PLAN_OK` con
`json_sha256=d2cb84f13c4a83e105bcf4804796572361f7332f336f942ab716f972d108d2cf` y el
plan binario revisado quedó en
`f36914411a3dea4d479ffc6bb8aa035de743fa29c509508c7a2d519d4784b008`, con **dos**
creaciones administradas: proveedor OIDC y rol de validación. La custodia cifrada y
su recuperación real se verificaron antes del plan. **Cero mutaciones AWS; apply no
autorizado ni ejecutado**, y ninguna publicación preparada. Task/028 sigue **En
progreso**: el avance permanece en **27/41 ≈ 66 %** y ETAPA 09 en **1/3 ≈ 33 %**.
[Reporte §12](../task-reports/TASK-028-report.md).

**2026-09-24 — Primera federación real de Task/028 demostrada.** Se aplicó
exactamente el plan revisado `f3691441…84b008`: **dos** recursos creados —proveedor
IAM OIDC y rol `PersonalBlogGitHubOidcValidation`—, con readback que confirma trust
exacta, **cero políticas gestionadas y cero inline**. La primera ejecución premerge
terminó en verde: federación STS con JWT genuino, `GetCallerIdentity` esperado,
`iam:ListRoles` con **AccessDenied** y audiencia incorrecta con
**InvalidIdentityToken**; cero JWT y cero credenciales en el log. **D-028-A:** el
Account ID y el ARN del rol se aceptan como identificadores no secretos visibles en
logs públicos; no se convierten en secrets. Revisión de EX-028-C7: **2026-10-24**.
Task/028 sigue **En progreso** —faltan transición de trust Task → main, segunda
publicación y reconfirmación postmerge—; el avance permanece en **27/41 ≈ 66 %** y
ETAPA 09 en **1/3 ≈ 33 %**. [Reporte §13](../task-reports/TASK-028-report.md).

**2026-09-25 — Trust final main-only aplicada en Task/028.** El estado cambió de
custodia de CloudShell a la estación local (**D-028-C**), único escritor desde
entonces. La transición consumió el plan revisado `007559b2…dc8072a5`: proveedor
`no-op`, rol `update` y **un solo atributo**, `assume_role_policy`. `plan-check` y la
compuerta de transición pasaron dos veces, antes y justo antes del apply. IAM
confirma trust **sin DateLessThan**, subject exclusivamente `refs/heads/main`,
MaxSessionDuration 3600, **cero políticas gestionadas y cero inline**. Convergencia
posterior limpia: `CONVERGE_MAIN_RC=0`, `RESOURCE_DRIFT_COUNT=0`, sin refresh-only.
También se corrigió un defecto propio de la guarda: `plan_check` exigía el esquema
`https://` en el URL del proveedor mientras IAM lo devuelve sin él, lo que rechazaba
un plan correcto. Task/028 sigue **En progreso**; el avance permanece en **27/41 ≈
66 %** y ETAPA 09 en **1/3 ≈ 33 %**. [Reporte §15-§16](../task-reports/TASK-028-report.md).

**2026-09-25 — Task/028 Lista para validación; bloqueo externo H-028-1.** La segunda
publicación demostró el rechazo: `Task fresh-token STS: AccessDenied (expected)` con un
JWT nuevo desde la rama Task, porque la trust ya solo acepta `main`. La custodia
EX-028-C7 quedó **cerrada**: tres copias cifradas con AES256, custodiadas fuera del
equipo, y la copia final autoritativa recuperada y verificada de extremo a extremo
—ciphertext, descifrado, tar, `SHA256SUMS` 6/6, estado v4 con lineage coincidente,
exactamente rol + proveedor, sin `deposed`, trust main-only—. **`CI Infra` sigue en
rojo por H-028-1**: la imagen de MinIO dejó de estar públicamente accesible en las
ubicaciones oficiales comprobadas, ajeno a Task/028 y con propietario en el área de imágenes: es bloqueo de integración, no de
implementación. Sin PR, sin merge y sin tocar `dev`. El avance **no cambia** hasta la
aprobación: sigue en **27/41 ≈ 66 %** y ETAPA 09 en **1/3 ≈ 33 %**.
[Reporte §17-§18](../task-reports/TASK-028-report.md).

**2026-09-26 — Task/028 vuelve a En progreso para resolver H-028-1 en la misma tarea.**
Por decisión del usuario, H-028-1 no se delega a otra tarea. Causa raíz establecida con
evidencia: `minio/minio` **dejó de estar públicamente accesible** —exige autenticación en
quay.io, no existe en Docker Hub—, mientras otros **69** repositorios del mismo namespace siguen
públicos, lo que descarta un cambio de autenticación del registro. Ninguna ubicación
oficial sirve ese digest; `aistor/minio` es otro producto con otra licencia. El artefacto
**no se ha perdido**: la caché local conserva la base con sus nueve `diff_ids` idénticos a
`build-manifest.json`. El problema es de **accesibilidad anónima** desde el runner, no de
integridad ni de procedencia. La parte AWS/OIDC/estado/custodia queda terminada y no se
reabre. [Reporte §19](../task-reports/TASK-028-report.md).

**2026-09-26 — H-028-1 y H-028-2 resueltas; Task/028 Lista para validación.** H-028-1 se
resolvió con un **espejo privado** que republicó los bytes del manifiesto sin alterarlos y
conserva por tanto el mismo digest `sha256:a1a8bd4a…cbaba2`; la reconstrucción reprodujo el
digest de salida idéntico. El acceso de `CI Infra` a ese paquete privado usa un **secreto de
repositorio** (`GHCR_MINIO_READ_TOKEN`, PAT classic, **solo `read:packages`**, caduca el
**2027-09-25**), porque en un repositorio público el secreto es **el único límite que GitHub
impone** frente a un PR desde un fork: `packages: read` del `GITHUB_TOKEN` habría expuesto el
paquete, y una condición dentro del workflow no es una frontera. El paquete sigue **privado**
y no se concedió *Manage Actions access*. El valor del PAT no se leyó, ni se registró, ni se
imprimió; **requiere rotación antes de su caducidad**.

Al revalidar apareció **H-028-2**: `CVE-2026-84445` (`GO-2026-6443`) **alcanzable** —no solo
presente— en `minio`, `mc` y Portainer, demostrado con `govulncheck -mode binary`. Se resolvió
**corrigiendo, sin aceptar riesgo nuevo**: Portainer por actualización a **2.45.1 LTS**
(16 → 4 accionables) y MinIO y `mc` por **corrección técnica en el derivado**, que ahora
reconstruye **los dos binarios** con `grpc v1.83.2` desde dependencias congeladas en parches
versionados y hasheados. Identidad de recipe **nueva** `sha256:247a1cd3…f80702` —11 layers, 9
heredados, constructor `golang:1.27.1` fijado con `GOTOOLCHAIN=local`—; la identidad de
Task/027.1 se **conserva** por digest, sin mover etiquetas ni sobrescribir nada. El rebuild
desde cero reprodujo exactamente la identidad registrada. Resultado: baseline de MinIO **99 →
10 accionables, 89 resueltos, 0 identidades nuevas**, `CVE-2026-84445` **2 → 0**; govulncheck
pasa de 102 a 21 hallazgos alcanzables en `minio` y de 85 a 7 en `mc`, y deja de reportar
`GO-2026-6443` en ambos. Validación funcional de la imagen ensamblada con las restricciones
reales del Compose local, incluido `mc mirror` de ida y vuelta comparado por `sha256`.

**2026-09-26 — el derivado corregido queda publicado y en consumo.** Bajo autorización humana
acotada —que **no** aprueba la tarea—, la identidad D-1 se publicó en el GHCR **privado** con
una etiqueta **nueva**, subiendo los **bytes** del artefacto ya validado por la API de
distribución: el digest se preserva **por construcción**. De 12 blobs, **9 ya estaban** en el
repositorio —los layers heredados— y solo se subieron el `config` y los dos de binario. La
identidad de Task/027.1 se comprobó **antes, después y en la relectura**: sigue en
`sha256:84c67632…059129`; dos etiquetas distintas, ninguna movida ni sobrescrita.

Verificado **releyendo desde el registro**: manifiesto en crudo cuyo `sha256` reproduce
`sha256:247a1cd3…f80702`, `config_digest`, 11 layers con los 9 heredados intactos, y los dos
layers de reemplazo abiertos uno a uno con `sha256`, tamaño, modo `0755` y propietario `0:0`
exactos. `.env.example` y `.env` apuntan ya a esa identidad **por etiqueta y digest**, nunca a
una etiqueta móvil. Con las copias locales borradas antes, el `pull` es real y el contenedor en
marcha ejecuta `sha256:247a1cd3…f80702`; dentro de él, `sha256sum` de los dos binarios da los
valores corregidos y **ninguno** coincide con los de la identidad anterior. Flujo de los
runbooks ejercitado: lectura de los medios reales sin escribir nada, y escritura de ida y
vuelta en un bucket desechable que se eliminó al terminar. **Ya no existe identidad corregida
sin publicar ni consumidor apuntando a la vulnerable.** H-028-1 y H-028-2 quedan **cerradas**.
[Reporte §26.11](../task-reports/TASK-028-report.md).

**`CI Infra` vuelve a verde**: `success` en `490c6c0`, los 32 pasos, incluidos *Log in to GHCR
for the private MinIO base*, *Build the project images* y *No secrets in the full history*.
Gate S-09 sobre las seis imágenes: 25 accionables comparados, `RESULTADO: CORRECTO`.
`Verify AWS OIDC` `success` con `AccessDenied (expected)`. El runner reprodujo **el mismo
digest, los mismos hashes de los dos binarios y los mismos `sha256` de SBOM y procedencia**
que el build local: la reproducibilidad queda comprobada en **dos máquinas independientes**.

Sin PR, sin merge y sin tocar `dev`. El avance **no cambia** hasta la aprobación: sigue en
**27/41 ≈ 66 %** y ETAPA 09 en **1/3 ≈ 33 %**.
[Reporte §20-§26](../task-reports/TASK-028-report.md).

**2026-09-26 — el runtime de Portainer, corregido: H-028-2 cierra de verdad.** La declaración
anterior de cierre era **prematura** y el usuario lo señaló: `.env` y `.env.example` ya fijaban
Portainer 2.45.1, pero el **contenedor en ejecución** seguía siendo `2.39.7` con
`CVE-2026-84445` alcanzable. Configuración corregida no es runtime corregido.

Se cerró **fail-closed**, sin cambiar ninguna versión ni ninguna decisión: primero respaldo con
el procedimiento propio de `Task/004` —conjunto `20260927-020353`, integridad **8/8**— y
**restauración probada** en una instancia temporal sin socket de Docker que respondió `HTTP 200`
con el **mismo `InstanceID`**; solo entonces `docker compose up -d --no-deps portainer`. Cinco
de los seis contenedores conservan su Id: **únicamente Portainer se recreó**.

Después: `Image` = `2.45.1@sha256:4d616db1…3bd8b0e`, su API declara **`2.45.1`**, **cero**
contenedores con la imagen 2.39.7, `InstanceID` **preservado**, migración `2.43.0 → 2.44.0 →
2.45.0 → 2.45.1` registrada en el log, **0** líneas de `ERR`/`FTL`/`panic`, UI `HTTP 200`, y el
endurecimiento intacto —`read_only`, `cap_drop: ALL`, `no-new-privileges`, puerto solo en
loopback—. El `portainer.db` cambia de hash y se explica **midiéndolo**: BoltDB reescribe el
archivo al arrancar, no al detenerse; la copia del respaldo sí es byte a byte la registrada
antes de migrar.

Verificando la UI apareció un matiz que conviene no maquillar: pasados cinco minutos Portainer se
bloquea con «timed out for security purposes». **No lo causó la migración.** Se midió arrancando
el respaldo **previo** con la imagen 2.39.7 en un puerto aparte: responde
`404 — No administrator account found`, igual que la instancia migrada. **La instalación nunca se
inicializó**, así que no había usuarios ni entornos que preservar y el bloqueo es preexistente.
Queda **crear la cuenta de administrador**, anterior a Task/028 y ajeno al
criterio de cierre de H-028-2: no la bloquea. Cuando se decida, el agente reinicia Portainer y el
usuario completa únicamente la interfaz web. [Reporte §26.11.7](../task-reports/TASK-028-report.md).

**2026-09-26 — `Task/028-GitHub-OIDC-AWS` APROBADA** por el usuario mediante
`approved: Task/028-GitHub-OIDC-AWS`. **D-028-A**, **D-028-B** y **D-028-C** pasan a
**Aceptadas y Vigentes** sin ADR nuevo —la tarea no crea ni reemplaza ninguno—, la excepción
**EX-028-C7** queda **cerrada** con custodia externa cifrada y recuperación verificada, y el
runbook `github-oidc-bootstrap.md` pasa a **Vigente**. **H-028-1** y **H-028-2** quedan
**cerradas**, resueltas dentro de esta misma tarea por decisión del usuario. El avance pasa de
**27/41 ≈ 66 %** a **28/41 ≈ 68 %** y la **ETAPA 09** de **1/3 ≈ 33 %** a **2/3 ≈ 67 %**.

Lo que la aprobación **no** convierte en hecho: la **reconfirmación postmerge** desde `main` no
existe todavía —requiere el merge humano y nunca fue prerrequisito—, el rol **no acredita
despliegue** —cero políticas gestionadas y cero inline—, y lo observado en Floci sigue siendo
hipótesis hasta la ETAPA 10. La configuración inicial de Portainer es anterior a la tarea y
ajena a su cierre. [Ficha](../tasks/TASK-028-github-oidc-aws.md) ·
[Reporte](../task-reports/TASK-028-report.md).

**2026-09-27 — `Task/028.2-Reconsiderar-PostgreSQL-Produccion-RDS` Lista para
validación.** Mantenimiento de arquitectura y gobierno: **no cuenta entre las 41 y no
altera el avance**, que sigue en **28/41 ≈ 68 %**, con la **ETAPA 09** en **2/3 ≈ 67 %**.
Propone sustituir el modelo PostgreSQL en VPS + PgBouncer
([ADR-007](../adr/ADR-007-production-postgresql-on-vps.md)) por **Amazon RDS for
PostgreSQL privado** ([ADR-010](../adr/ADR-010-production-postgresql-on-rds.md),
**Propuesta — pendiente de aprobación**). **Task/029 conserva su ID**, pasa a
`Task/029-Preparar-PostgreSQL-Produccion-en-RDS` y sigue **Pendiente**. Se propone ampliar
`Task/031` a red y RDS, con dependencia de `Task/030`. **Cero recursos AWS, cero
secretos, cero `apply`.** La reconfirmación postmerge de Task/028 que el párrafo anterior
daba por pendiente se demostró el 2026-09-26 y quedó registrada por `Task/028.1`.
[Ficha](../tasks/TASK-028.2-reconsider-production-postgresql-rds.md) ·
[Reporte](../task-reports/TASK-028.2-report.md).

**2026-09-27 — `Task/028.2-Reconsiderar-PostgreSQL-Produccion-RDS` APROBADA** por el
usuario mediante `approved: Task/028.2-Reconsiderar-PostgreSQL-Produccion-RDS`.
[ADR-010](../adr/ADR-010-production-postgresql-on-rds.md) pasa a **Aceptada**: PostgreSQL de
producción en **Amazon RDS for PostgreSQL privado**, con la Lambda conectada a la VPC y sin
NAT Gateway por defecto. [ADR-007](../adr/ADR-007-production-postgresql-on-vps.md) pasa a
**Reemplazada** y se conserva como historia; ADR-003 y ADR-008 quedan **modificados
parcialmente** y ADR-006 no cambia. El canónico
[production-postgresql-rds.md](../architecture/production-postgresql-rds.md) pasa a
**Vigente**. **D-16**, **D-17** y **D-18** quedan **cerradas por no aplicabilidad**;
**D-22**, **D-23** y **D-24** quedan **abiertas**, con owner `Task/029`; **D-13 no cambia**.
**R-41** queda **cerrado por no aplicabilidad** y **R-29** a **R-42** reformulados.
`Task/029-Preparar-PostgreSQL-Produccion-en-RDS` sigue **Pendiente** y `Task/031` pasa a
`Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch`, dependiente de `Task/030`. Mantenimiento: **no
cuenta entre las 41 y no altera el avance** —**28/41 ≈ 68 %**, **ETAPA 09 2/3 ≈ 67 %**—.
**La aprobación no crea recursos**: cada uno exige su tarea propietaria y la autorización
explícita del usuario. [Ficha](../tasks/TASK-028.2-reconsider-production-postgresql-rds.md) ·
[Reporte](../task-reports/TASK-028.2-report.md).

Lo siguiente conserva el registro fechado de Task/027 + Task/027.1; no describe
el estado vivo de Git/GitHub.

> **2026-09-21 — Addendum Floci de Task/027.1: APROBADO** por el usuario mediante
> `approved: Task/027.1-Corregir-Regresion-S09-MinIO`. Sus decisiones pasan a **Aceptadas
> y Vigentes**, sin ADR nuevo. La primera aprobación MinIO del 2026-09-20 se conserva
> como historia. Floci **2.1.0** por digest, baseline **70 → 2, −68/+0**; **H-025-1
> cerrada técnicamente**, H-025-6 abierta con dos identidades. S-11 revalidado, con cold
> start, parser API y aislamiento DNS desde Lambda real. **240 pruebas**, S-09 **126
> exactas, 0 nuevas**; MinIO **99/99** y BuildKit intactos.
>
> **Task/028 Aprobada el 2026-09-26; avance vigente 28/41 ≈ 68 %; Stage09 / ETAPA 09 2/3 ≈ 67 %.**
> Task/027.1 es mantenimiento: **no cuenta entre las 41 y no altera el avance**.
> *(Este bloque decía «Task/027 Aprobada; 27/41 ≈ 66 %; ETAPA 09 1/3 ≈ 33 %» y «Task/028 permanece
> Pendiente, no iniciada». Era cierto hasta el 2026-09-26.)*
> La aprobación humana determina el avance, independientemente de la rama y del PR.
>
> Observado el **2026-09-21**: el usuario cerró sin merge #47 y #48 el
> `2026-09-21T02:38:32Z` y `2026-09-21T02:38:38Z`. GitHub es la fuente viva. Ese mismo
> día, con una autorización posterior y separada, `Task/027.1` quedó **consolidada íntegra
> dentro de `Task/027` mediante `merge --no-ff`**, con su historial completo y sin
> *squash*, *rebase* ni *cherry-pick* selectivo. **`Task/027` es la única rama de entrega**
> y el destino del **único PR nuevo** `Task/027 → main`, cuyo número y estado se consultan
> en GitHub. **#47 y #48 no se reabren y no representan la entrega final.** `dev` no se
> modifica en esta fase y **solo el usuario fusiona hacia `main`**.
> [Evidencia y cierre por fases](../task-reports/TASK-027.1-report.md#15-reconciliación-documental-y-estrategia-de-cierre--2026-09-21)
> · [Consolidación](../task-reports/TASK-027.1-report.md#17-consolidación-en-task027--2026-09-21).

Vista resumida y ordenada de todo el proyecto: 13 etapas (00 → 12) y 41 tareas.

- **Aprobación del addendum Floci:** 2026-09-21 — el usuario aprobó mediante `approved: Task/027.1-Corregir-Regresion-S09-MinIO` el **addendum Floci** del mantenimiento `Task/027.1-Corregir-Regresion-S09-MinIO`, descubierto durante su propio cierre y ampliado por instrucción expresa siguiendo el precedente de `Task/020.3`. **No cuenta entre las 41 tareas** y **no altera el avance**: sigue en **27/41 ≈ 66 %**, ETAPA 09 **1/3 ≈ 33 %**, por la aprobación de `Task/027` del 2026-09-17. Entrega **Floci 2.0.1 → 2.1.0** con el digest del índice OCI verificado remotamente y plataforma `linux/amd64` explícita; **healthcheck sin curl ni paquetes nuevos** (Bash `/dev/tcp`, HTTP 200 y seis servicios `running`) con controles negativos por estado HTTP, servicio ausente, detenido e inexistente; **baseline 70 → 2 por intersección exacta** con las identidades históricas —**68 retiradas, 0 añadidas**—, de modo que las siete regresiones de 2.0.1 desaparecen y **ninguna se acepta**; **H-025-1 cerrada técnicamente** —`PutParameter` conserva Tags y el segundo plan da **exit 0**, y se retira del lanzador la tolerancia a `tags_all`, con regresión que vuelve a fallar—; **parser de API Gateway** aislado y compatible con camelCase/PascalCase, *fail-closed* ante JSON/HTTP inválido; **S-11 revalidado de verdad**: plan/apply de **21 recursos**, readback, **Lambda cold real** y segunda invocación, API → Lambda, Logs, aislamiento, `destroy` y ausencia verificada incluyendo API Gateway. Hallazgo adicional propio: **el DNS de Floci reenviaba consultas externas desde Lambda**; el Compose confina los resolutores a loopback IPv6, desactiva el fallback público y se comprueba **desde el contenedor Lambda real**, no con una sonda genérica de red. Gates: **240 pruebas** (64 seguridad + 176 laboratorio), **S-09 CORRECTO con 126 identidades exactas y 0 nuevas**, **Gitleaks 8.30.1 en 0 hallazgos**, ambos Compose válidos y enlaces Markdown sin roturas. **MinIO no se reconstruye ni se republica:** **99/99**, mismo OCI, mismo digest de GHCR, paquete **privado** y visibilidad **sin modificar**; BuildKit de `df3ba33` intacto. **H-025-6 sigue ABIERTA** con dos identidades (`CVE-2026-4878` en `libcap`, `CVE-2026-54369` en `libacl`); **H-025-7** conserva sus nueve; **R-018-3 sigue ABIERTO**. **Floci sigue siendo laboratorio local**, nunca se despliega a AWS, y **no se declara paridad completa**: lo observado en el emulador es hipótesis hasta la ETAPA 10 (ADR-006). El cierre se detiene tras publicar la rama: **sin PR, sin integración en `dev`, sin cambiar a `Task/027` y sin iniciar `Task/028`**. [Ficha §21](../tasks/TASK-027.1-fix-s09-minio-regression.md) · [Reporte §14–§16](../task-reports/TASK-027.1-report.md).
- **Primera aprobación histórica (alcance MinIO):** 2026-09-20 — mantenimiento `Task/027.1-Corregir-Regresion-S09-MinIO` **Aprobado** mediante `approved: Task/027.1-Corregir-Regresion-S09-MinIO`. Sus decisiones **D-027.1-A** a **D-027.1-F** pasan a **Aceptadas y Vigentes**, sin ADR nuevo. **No cuenta entre las 41 tareas** y **no altera el avance**: el valor vigente es **27/41 ≈ 66 %** por la aprobación de Task/027; **26/41** corresponde solo al main histórico tras Task/026. Corrige la única identidad **accionable y corregible** que quedaba del residual de MinIO —`CVE-2026-79921` en `github.com/rabbitmq/amqp091-go v1.10.0`— reconstruyendo `/usr/bin/minio` desde el **commit exacto** del mismo release `RELEASE.2025-09-07T16-13-09Z` con `amqp091-go v1.13.0`. La imagen pasa a ser un **derivado reproducible de upstream**: el runtime oficial se conserva byte a byte y solo cambia ese archivo, verificado *layer* a *layer* contra `docker/minio/build-manifest.json`. **El residual baja de 100 a 99 identidades, 0 nuevas**; `amqp091-go` queda en **0** hallazgos. **`R-018-3` sigue ABIERTO.** **La tolerancia cero de `postgres` y `traefik` no se toca** y el atestado de identidad es **nominal**: `accepted-baseline` **no** se generaliza a las imágenes propias. Gates locales de `CI Infra` sobre el estado final **todos en verde**, incluidos Terraform `fmt`/`init`/`validate` con el lanzador fijado del proyecto, **45** pruebas de seguridad, **162** del laboratorio, gate **S-09** `CORRECTO` con **194** accionables comparados y **Gitleaks 8.30.1** en **0** hallazgos. **Publicación en GHCR: HECHA y verificada** el 2026-09-19 bajo autorización acotada que **no** aprueba la tarea: se publicó **exactamente el OCI validado, sin reconstruir**, y `sha256:84c67632…059129` es a la vez el manifiesto OCI local **y el RepoDigest remoto** —el manifiesto crudo descargado de GHCR reproduce ese `sha256`, el registro conservó `mediaType` OCI, config y los 10 layers—. **S-09 repetido contra la referencia remota**: `CORRECTO`, MinIO **99/99**, **0 nuevas**, `amqp091-go v1.13.0`, `CVE-2026-79921` ausente; `.env.example` **resuelve**. **El paquete se publicó PRIVADO y su visibilidad no se modificó**. Antes de la primera aprobación, el material correspondiente esencial de AGPL aún no estaba versionado; el cierre del 2026-09-20 lo publicó, como se registra a continuación. Durante la fase previa a la aprobación: **cero commit, push de Git, merge y PR**; con la aprobación, el cierre hizo *commit*, integró en `dev` con `--no-ff`, publicó `dev` y la rama Task y abrió el PR **`Task/027.1 → main`**, **sin fusionarlo**. El *push* deja el **código correspondiente de AGPL** versionado en este repositorio **público**; **SBOM y procedencia aún no se publican junto a la imagen**. `Task/027` conserva su aprobación del 2026-09-17; `Task/028` no se inicia. Los cierres posteriores sin merge de #47/#48 quedan fechados en la cabecera. [Ficha](../tasks/TASK-027.1-fix-s09-minio-regression.md) · [Reporte](../task-reports/TASK-027.1-report.md).
- **Aprobación de la tarea canónica:** 2026-09-17 — `Task/027-Configurar-Cuentas-y-Presupuestos` **Aprobada** mediante `approved: Task/027-Configurar-Cuentas-y-Presupuestos`. Gates A–E y DoD completos con evidencia saneada. **D-13 resuelta:** USD 20/mes global y USD 5/mes AWS. El presupuesto mensual y cuatro alertas porcentuales están verificados, con un EMAIL privado por alerta, cero SNS y cero Budget Actions. El usuario conservó conscientemente el par CAD predeterminado 1/1 sin cambios; su origen automático es inferido. Billing Home mostró Free Plan activo y créditos/días restantes positivos tras la creación, sin upgrade; cero access keys y sesiones AWS cerradas. El usuario atestó cero recursos de aplicación atribuibles a Task/027. La validación local de Git, enlaces y patrones de secretos pasó. ETAPA 09 sigue **En progreso, 1/3 (≈ 33 %)** y el proyecto **27/41 ≈ 66 %**; Task/028 permanece Pendiente hasta el cierre Git de Task/027. [Ficha](../tasks/TASK-027-cloud-accounts-and-budgets.md) · [Reporte](../task-reports/TASK-027-report.md).
- **Actualización anterior:** 2026-09-15 — `Task/026-Runbooks-de-Despliegue` **Aprobada** mediante `approved: Task/026-Runbooks-de-Despliegue`. El avance pasa a **26/41 ≈ 63 %** y la **ETAPA 08** queda **Completada** con **4 de 4 — 100 %** y sus **17 criterios de salida cumplidos**. Rama creada sólo en infra desde `main` actualizado y limpio (`940a5318…`); backend y frontend en solo lectura. Se implementan cinco runbooks, destino explícito, binding fail-closed de Floci, aprobación humana ligada al SHA-256 del plan, inventario con `boto3` desde el ZIP canónico y drift controlado. Ciclo real contra el laboratorio: 21 recursos, `GET /health` **200**, drift introducido y reconciliado, dos `destroy` con ausencia verificada por API y reconstrucción intermedia; **0 residuos Docker**. **202/202** pruebas y gates estáticos en verde, incluidos Compose, enlaces Markdown y **Gitleaks 8.30.1 en 0 hallazgos**. **DEF-026-1** y **DEF-026-2**, encontrados durante la ejecución real, corregidos con regresión. **Rollback NO ejecutado: precondición ausente**, registrado sin fingir éxito y convertido en deuda con propietario. Sus decisiones **D-026-A** a **D-026-J** pasan a **Aceptadas y Vigentes** sin ADR nuevo, y los **cinco runbooks** de despliegue pasan a **Vigentes**. **Cero AWS real, cero credenciales reales:** el modo `production` sigue bloqueado y el bucket S3 de estado no existe. [Ficha](../tasks/TASK-026-deployment-runbooks.md) · [Reporte](../task-reports/TASK-026-report.md).
- **Actualización anterior:** 2026-09-14 — `Task/025-Terraform-Cloud` **Aprobada** mediante `approved: Task/025-Terraform-Cloud`. El avance pasa a **25/41 ≈ 61 %** y la **ETAPA 08** queda **En progreso** con **3 de 4 — 75 %**: **no está completada**. Entrega Terraform **portable** con un **solo grafo de 21 recursos** —provider oficial `hashicorp/aws = 6.64.0`, CLI `= 1.16.2`, lock **versionado** para `linux_amd64` y `windows_amd64`— y lo **ejecuta de verdad** contra el laboratorio AWS local: `apply`, pruebas funcionales, idempotencia, `destroy` con ausencia verificada, reconstrucción y segundo `destroy`. **Camino crítico demostrado** (R-25), **D-06 RESUELTA**, cero recursos AWS reales y excepciones humanas H-025-1/H-025-6/H-025-7 conservadas sin declararlas resueltas. [Ficha](../tasks/TASK-025-terraform-cloud.md) · [Reporte](../task-reports/TASK-025-report.md).
- **Actualización de la fase previa a la aprobación:** 2026-09-14 — `Task/025-Terraform-Cloud` **Lista para validación**, **no aprobada**. El avance **no cambia**: sigue en **24/41 ≈ 59 %** y la **ETAPA 08** en **2 de 4 — 50 %**, porque una tarea En progreso no cuenta. Entrega Terraform **portable** con un **solo grafo de 21 recursos** —provider oficial `hashicorp/aws = 6.64.0`, CLI `= 1.16.2`, lock **versionado** para `linux_amd64` y `windows_amd64`— y lo **ejecuta de verdad** contra el laboratorio AWS local: `apply`, pruebas funcionales de S3, SSM, IAM, Lambda y Logs, idempotencia, `destroy` con **ausencia verificada por API**, **reconstrucción**, *smoke* y segundo `destroy`. **Camino crítico demostrado** (R-25): `GET /health` por HTTP real API Gateway v2 → Lambda → *handler* devolvió **200** con el **mismo cuerpo** que el entorno local. Matriz de paridad rellenada con evidencia real y **sin ninguna celda de «paridad completa»**; tres limitaciones del emulador registradas sin disimular. **D-06** queda como **propuesta de resolución, pendiente de aprobación**. **Cero recursos AWS reales.** **S-09 decidido el 2026-09-14:** el usuario autorizó una excepción **temporal y limitada** de **79 identidades** (70 del emulador ligadas a su digest, 9 de Terraform), registrada en el baseline canónico y revalidada con prueba positiva y ocho controles negativos. **H-025-6** y **H-025-7** dejan de ser bloqueantes, **sin** declararse resueltos. El criterio de aceptación **7** **no se cumple literalmente** (**H-025-1**) y el usuario **aceptó esa divergencia como excepción del laboratorio**: **11 PASS literal + 1 PASS con excepción humana**, ningún FAIL. **Revisión final superada, sin bloqueos.** **D-11**, **D-12** y **H-023-3** siguen abiertos. Corregidas **D-025-1**, **D-025-2** y **C-025-1**.
- **Actualización anterior:** 2026-09-13 — `Task/024-Artefacto-ZIP-Lambda` **Aprobada** mediante `approved: Task/024-Artefacto-ZIP-Lambda`. El avance pasa a **24/41 ≈ 59 %** y la **ETAPA 08** queda **En progreso** con **2 de 4 — 50 %**: **no está completada**, `Task/025` y `Task/026` siguen Pendientes. Entrega el artefacto ZIP **reproducible byte a byte** —mismo SHA-256 en construcciones independientes—, construido dentro de la imagen oficial del runtime de Lambda fijada por digest, con **41/41** distribuciones de ejecución y **0** de desarrollo, y el *handler* **ejecutado desde el ZIP** en un proceso Linux aislado con tres controles negativos. **T-04 Satisfecho y Vigente**; **P-06 conservado**; **P-07** con la evidencia del tramo de artefacto y el arranque real pendiente de `Task/032`. **D-12 ABIERTA**; **H-023-3** sigue **abierto y no diagnosticado**. **D-024-A a D-024-K Aceptadas y Vigentes**, sin ADR nuevo. Corregidas **D-024-1**, **D-024-2** y **D-024-3**.
- **Actualización previa:** 2026-09-13 — `Task/023-Compatibilidad-FastAPI-Lambda` **Aprobada** mediante `approved: Task/023-Compatibilidad-FastAPI-Lambda`. El avance pasa a **23/41 ≈ 56 %** y la **ETAPA 08** queda **En progreso** con **1 de 4 — 25 %**: **no está completada**, `Task/024`, `Task/025` y `Task/026` siguen Pendientes. **T-04 Satisfecho y Vigente**; **P-06 revalidado/conservado**; **P-07 no tocado**. **H-023-3** sigue **abierto y no diagnosticado**. Ramas creadas desde `main` en **backend** e **infra**; **frontend en solo lectura, sin rama**. Corregida la columna *Repos* de la fila de `Task/023` (**D-023-1**).
- **Actualización anterior:** 2026-09-12 — `Task/022-Validacion-Local-Production-Like` **Aprobada** mediante `approved: Task/022-Validacion-Local-Production-Like`. Con ella la **ETAPA 07 queda Completada** (1/1, 100 %) y el avance pasa a **22/41 ≈ 54 %**. Los **ocho** criterios de salida cumplidos, **T-07 Satisfecho** y **siete** defectos de los runbooks corregidos y revalidados con una reconstrucción y una recuperación reales. Siguiente: **ETAPA 08 — Preparación Cloud + AWS Local Parity**, **sin cuentas cloud**. **D-21**, **R-018-3**, **R-021-1** y **R-018-4** siguen abiertos.
- **Anterior:** 2026-09-12 — Task020.3 **Aprobada** mediante `approved: Task/020.3-Corregir-Registro-MinIO-CI-Backend`; con ella la **ETAPA 06 queda Completada**. Task020 y Task021 siguen **Aprobadas**; el avance permanece en **21/41 ≈ 51 %** porque el mantenimiento **no cuenta** entre las 41. La descarga MinIO quedó reparada y **B-020.3-C resuelto**: el gate Trivy de la imagen backend pasó de 12 accionables a **0**, con la política S-09 intacta. Siguiente: **ETAPA 07 — Validación Local**, con `Task/022` **Pendiente, no iniciada**. S-09 conserva su definición y verificaciones canónicas en [NFR](../architecture/non-functional-requirements.md)
- **Estrategia:** local-first (ver [ADR-001](../adr/ADR-001-local-first.md)), extendida a la
  infraestructura con **AWS Local Parity** — ver
  [aws-local-parity.md](../architecture/aws-local-parity.md) y
  [ADR-006](../adr/ADR-006-local-aws-parity-with-floci.md) (**Aceptada**)
- **Capa de datos de producción:** **Amazon RDS for PostgreSQL privado**, con la Lambda
  conectada a la VPC — ver [production-postgresql-rds.md](../architecture/production-postgresql-rds.md)
  y [ADR-010](../adr/ADR-010-production-postgresql-on-rds.md) (**Aceptada** el 2026-09-27,
  `Task/028.2`). Sustituye a PostgreSQL autogestionado en **VPS externo** con PgBouncer
  ([production-postgresql-vps.md](../architecture/production-postgresql-vps.md) ·
  [ADR-007](../adr/ADR-007-production-postgresql-on-vps.md), **Reemplazada**; se conserva
  como historia y no se ejecuta)
- **Arquitectura objetivo de producción:** Cloudflare → Pages → API Gateway → Lambda en VPC →
  TLS → **RDS privado**, con S3, SSM `SecureString`, **CloudWatch mínimo** y
  **Grafana Cloud** vía la integración **D-20** — ver
  [target-production-architecture.md](../architecture/target-production-architecture.md),
  [ADR-008](../adr/ADR-008-observability-grafana-cloud-and-alloy.md) (**Aceptada**, con
  enmienda parcial de ADR-010)
- **Avance global:** **28/41 ≈ 68 %** (28 de 41 tareas aprobadas)

> **Corrección de `Task/028.2`, 2026-09-27.** Esta viñeta de dato vigente seguía diciendo
> **27/41 ≈ 66 %** tras la aprobación de `Task/028` del 2026-09-26; las entradas fechadas
> ya decían **28/41 ≈ 68 %**. Mismo defecto que D-025-2, corregido igual: sin tocar las
> entradas fechadas.

> **Corrección de `Task/025` (D-025-2), 2026-09-14.** Esta viñeta es un **dato vigente**, no un registro fechado, y declaraba **54 % (22 de 41)**: el valor que quedó al aprobarse `Task/022`, sin actualizar cuando se aprobaron `Task/023` y `Task/024`. Las entradas fechadas de arriba ya decían **24/41 ≈ 59 %**, así que el documento se contradecía consigo mismo. **Las entradas fechadas no se tocan**: eran correctas en su fecha.

Estados oficiales: `Pendiente` · `En progreso` · `Lista para validación` · `Aprobada` ·
`Bloqueada` · `Descartada`.

> El porcentaje de avance se calcula **solo** con tareas en estado `Aprobada`.
> Ninguna tarea puede marcarse `Aprobada` sin autorización explícita del usuario.

> **Tareas de mantenimiento.** Las tareas con sufijo (`Task/002.1`, `Task/005.1`,
> `Task/005.2`, `Task/005.3`, `Task/005.4`, `Task/005.5`, `Task/005.6`, `Task/005.7`,
> `Task/006.1`, `Task/006.2`, …) son mantenimiento de gobierno: **no forman parte de estas
> 41** y **no alteran el avance**. Su estado se registra en [`STATUS.md`](STATUS.md).

> **Exposición de la auditoría para el dashboard — `Task/012.1` (2026-09-05, aprobada).**
> Mantenimiento **funcional** de la API administrativa, previo a que `Task/015` pueda
> entregar su dashboard. `MVP_SCOPE.md` §3.3 exige como alcance mínimo los *«últimos eventos
> de auditoría»*, y ninguna de las **38 operaciones HTTP** administrativas de entonces los
> leía: el módulo `audit` no tenía capa de presentación y su puerto solo escribía. Añade
> **una** operación de solo lectura —`GET /api/v1/admin/audit-events`—, paginada con la
> envoltura única y sin filtros, con un DTO de cinco campos que **no** incluye
> `ip_address`, `actor_id`, `event_metadata` ni `request_id`. **Sin migración**: el índice
> cronológico ya existe. La inmutabilidad de `AuditEvent` queda intacta y leer no audita,
> comprobado contando filas reales. **1572 pruebas en verde** (+45 sobre el baseline de
> `main`). **No cuenta** dentro
> de las 41, **41 identificadores intactos** y avance **sin cambios**. Ficha:
> [TASK-012.1](../tasks/TASK-012.1-audit-events-for-dashboard.md) · Reporte:
> [TASK-012.1-report.md](../task-reports/TASK-012.1-report.md).

> **Formalización de la arquitectura objetivo de producción — `Task/006.2` (2026-08-23,
> aprobada).**
> Mantenimiento transversal de arquitectura y planificación, previo a `Task/007`. Da
> contraparte **textual** al diagrama `images/Infraestructura.png` que el usuario actualizó
> en `main`, y alinea documentación, roadmap, decisiones y riesgos con él. Cierra el modelo
> de **secretos del VPS**, el **papel de Docker** y la **observabilidad de producción**
> —CloudWatch mínimo + Grafana Cloud con Alloy— y abre **D-17** a **D-20** con propietario.
> **0 funcionalidad**, **0 recursos cloud**, **41 identificadores intactos** y avance **sin
> cambios**. Documento canónico:
> [target-production-architecture.md](../architecture/target-production-architecture.md) —
> **Vigente** ·
> [ADR-008](../adr/ADR-008-observability-grafana-cloud-and-alloy.md) — **Aceptada**.

> **Cierre de los hallazgos finales de certificación — `Task/005.7` (2026-08-16).**
> Mantenimiento transversal previo a `Task/006`, sobre la mega auditoría final de Claude y
> Codex. Ambos reprodujeron los **mismos dos defectos** de la fundación de testing y
> discreparon en severidad; se adoptó **el criterio más estricto**: corregirlos, no
> diferirlos. Queda cerrado que un `.env` del desarrollador no puede alterar la suite **ni
> durante la *collection***, y que las *fixtures* oficiales de integración no entregan acceso
> a PostgreSQL ni a Alembic antes de validar el destino. La concurrencia de la suite queda
> **diferida con propietario explícito** (**R-37**, `Task/020`). **0 funcionalidad nueva**,
> **41 identificadores intactos** y avance **sin cambios**.

> **Cierre de fundaciones — `Task/005.6` (2026-08-16).** Mantenimiento transversal previo a
> `Task/006`: política de finales de línea en los tres repositorios, aislamiento de la suite
> frente al `.env` del desarrollador, base de datos de pruebas dedicada con guardas
> *fail-closed*, verificación semántica de `commit`/`rollback` y corrección del estado
> documental. **0 funcionalidad nueva**, **41 identificadores intactos** y avance **sin
> cambios**. Añade la regla de gobierno de
> [WORKFLOW §6.1](WORKFLOW.md): los documentos versionados registran estado **duradero**; el
> estado transitorio de Git y GitHub se consulta **en vivo**.

> **Alineación posterior a la auditoría — `Task/005.5` (2026-08-16).** Se corrigieron
> dependencias invertidas, propietarios ausentes y *gates* que exigían recursos futuros.
> **Los 41 identificadores, sus nombres y su orden no cambian**; no se añadió, eliminó ni
> renumeró ninguna tarea. Ver el *mapa de responsabilidades transversales* al final de este
> documento.

---

## Resumen de etapas

| # | Etapa | Tareas | Aprobadas | Avance | Estado | Depende de |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | Fundación y Gobierno | 2 | 2 | 100 % | **Completada** | — |
| 01 | Infraestructura Local | 2 | 2 | **100 %** | **Completada** | 00 ✔ |
| 02 | Fundaciones de las Aplicaciones | 3 | 3 | **100 %** | **Completada** | 01 ✔ |
| 03 | Dominio y Backend | 5 | **5** | **100 %** | **Completada** | 02 ✔ |
| 04 | Experiencia del Usuario | 3 | **3** | **100 %** | **Completada** | 03 ✔ |
| 05 | Calidad y Seguridad | 3 | **3** | **100 %** | **Completada** | 04 ✔ |
| 06 | Integración Continua | 3 | **3** | **100 %** | **Completada** | 05 ✔ |
| 07 | Validación Local | 1 | **1** | **100 %** | **Completada** | 06 ✔ |
| 08 | Preparación Cloud + AWS Local Parity | 4 | **4** | **100 %** | **Completada** | 07 ✔ |
| 09 | Cuentas y Seguridad Cloud | 3 | **3** | **100 %** | **Completada** | 08 ✔ |
| 10 | Despliegue Cloud | 7 | **4** | **≈ 57 %** | **En progreso** | 09 ✔ |
| 11 | Automatización de Despliegues | 3 | 0 | 0 % | Pendiente | 10 |
| 12 | Lanzamiento y Operación | 2 | 0 | 0 % | Pendiente | 11 |
| | **Total** | **41** | **33** | **≈ 80 %** | | |

---

## ETAPA 00 — Fundación y Gobierno

**Objetivo:** dejar los tres repositorios preparados, con reglas de trabajo, sistema
documental de seguimiento y un MVP y arquitectura acordados antes de escribir código.

**Dependencias:** ninguna.
**Hito que completa:** *Gobierno del proyecto establecido y alcance del MVP cerrado.* ✔
**Completada:** 2026-07-26.
**Ficha:** [STAGE-00-foundation.md](../stages/STAGE-00-foundation.md)
**Documentos producidos:** [MVP_SCOPE](../product/MVP_SCOPE.md) ·
[USER_FLOWS](../product/USER_FLOWS.md) · [CONTENT_MODEL](../product/CONTENT_MODEL.md) ·
[software-architecture](../architecture/software-architecture.md) ·
[api-contracts](../architecture/api-contracts.md) ·
[non-functional-requirements](../architecture/non-functional-requirements.md) ·
[security-boundaries](../architecture/security-boundaries.md) ·
[open-decisions](../architecture/open-decisions.md)

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/001-Inicializar-Workspace-y-Roadmap` | Preparar repositorios, documentación y seguimiento. | infra, frontend, backend | — | **Aprobada** (2026-07-26) |
| `Task/002-Definir-MVP-y-Arquitectura` | Definir requerimientos funcionales, arquitectura de software, contratos generales y límites del MVP. | infra | 001 | **Aprobada** (2026-07-26) |

---

## ETAPA 01 — Infraestructura Local

**Objetivo:** disponer de un entorno local reproducible con Docker Compose, con datos
persistentes y capacidad de respaldo y recuperación.

**Dependencias:** Etapa 00.
**Hito que completa:** *Entorno local reproducible y recuperable.* ✔
**Completada:** 2026-07-31.
**Ficha:** [STAGE-01-local-infrastructure.md](../stages/STAGE-01-local-infrastructure.md)
**Documentos producidos:** [local-environment.md](../runbooks/local-environment.md) ·
[local-backup-and-recovery.md](../runbooks/local-backup-and-recovery.md) ·
[scripts/backup/](../../scripts/backup/README.md)
**Decisiones resueltas:** D-05 — **Traefik v3** como reverse proxy local, a implementar en
`Task/007` (ver [open-decisions.md](../architecture/open-decisions.md)).

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/003-Crear-Infraestructura-Local` | Docker Compose. PostgreSQL. MinIO. Portainer. Redes. Volúmenes. Healthchecks. | infra | 002 | **Aprobada** (2026-07-29) |
| `Task/004-Backups-y-Recuperacion-Local` | Backup y restauración de PostgreSQL. Objetos, metadatos y tags de MinIO. Respaldo de Portainer. Reconstrucción del entorno. | infra | 003 | **Aprobada** (2026-07-31) |

---

## ETAPA 02 — Fundaciones de las Aplicaciones

**Objetivo:** establecer la base profesional de backend y frontend e integrarlos con la
infraestructura local.

**Dependencias:** Etapa 01.
**Hito que completa:** *Frontend y backend arrancan e integran contra PostgreSQL y MinIO.*
**Ficha:** [STAGE-02-application-foundations.md](../stages/STAGE-02-application-foundations.md)
**Estado:** **Completada** el 2026-08-23. **3 de 3** tareas aprobadas.
**Hito alcanzado:** *Frontend y backend arrancan e integran contra PostgreSQL y MinIO.* ✔

> **Guardrail de `Task/007` — añadido en `Task/006.2`, aprobada.** La arquitectura objetivo
> de producción es **Cloudflare Pages → API Gateway → Lambda/FastAPI → TLS →
> VPS/PgBouncer/PostgreSQL**; **S3** para object storage; **SSM `SecureString`** para los
> secretos de la Lambda; **CloudWatch mínimo + Grafana Cloud** para observabilidad; **Alloy**
> en el VPS.
>
> **`Task/007` NO implementa estos servicios productivos**, pero **tampoco debe crear
> acoplamientos locales que impidan sustituir MinIO, PostgreSQL o el proxy local por sus
> implementaciones productivas.** Su naturaleza **no cambia**: sigue siendo integración
> **local**. Detalle:
> [target-production-architecture.md](../architecture/target-production-architecture.md) §24.
>
> *(Guardrail histórico de una tarea aprobada. Con la enmienda de `Task/028.2`,
> el destino productivo de PostgreSQL es RDS privado; el criterio no cambia: sustituirlo es
> configuración y despliegue, nunca dominio.)*

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/005-Fundacion-Backend-FastAPI` | Base profesional de FastAPI. Configuración. Logging. PostgreSQL. Alembic. Pruebas. Dockerfile. | backend, infra (documentación) | 004 | **Aprobada** (2026-08-12) |
| `Task/006-Fundacion-Frontend-React` | React. TypeScript. Vite. Router. Cliente HTTP. Pruebas. Build. | frontend, infra (documentación) | 004 | **Aprobada** (2026-08-18) |
| `Task/007-Integracion-Local` | Integrar frontend, backend, PostgreSQL y MinIO **a nivel de infraestructura**: contenedores, red, nombres de servicio, configuración disponible y healthchecks. Reverse proxy **Traefik v3**. Docker Compose completo. Supervisión desde Portainer. **No implementa lógica de objetos ni acceso directo de FastAPI a MinIO**: eso es `Task/010`. | infra, frontend | 005, 006 | **Aprobada** (2026-08-23) |

---

## ETAPA 03 — Dominio y Backend

**Objetivo:** modelar el dominio del blog y exponer las APIs pública y administrativa
con almacenamiento de archivos y autenticación.

**Dependencias:** Etapa 02.
**Avance:** **5 de 5 aprobadas** (`Task/008`, el 2026-08-25; `Task/009`, el 2026-08-27; `Task/010`, el 2026-08-28; `Task/011`, el 2026-09-01; `Task/012`, el 2026-09-03).
**Hito que completa:** *Backend funcionalmente completo para el MVP.*
**Ficha:** [STAGE-03-domain-and-backend.md](../stages/STAGE-03-domain-and-backend.md)
**Estado:** **Completada** el 2026-09-03. **5 de 5** tareas aprobadas.
**Hito alcanzado:** *Backend funcionalmente completo para el MVP.* ✔

> **Test-first obligatorio en toda la etapa.** `Task/008` a `Task/012` construyen el backend
> funcional: cada comportamiento nuevo empieza por una prueba que falla
> (**RED → GREEN → REFACTOR**), con matriz de casos previa y evidencia registrada en el
> reporte. Regla completa: [`BACKEND_TESTING_STRATEGY.md`](BACKEND_TESTING_STRATEGY.md).

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/008-Modelo-de-Datos` | Perfil. Artículos. Reviews de libros. Videos. Proyectos. Etiquetas. Medios. Administrador. Auditoría. **Test-first**: invariantes y transiciones; migraciones validadas con integración real. | backend, infra (documentación) | 007 | **Aprobada** (2026-08-25) |
| `Task/009-API-Publica` | Consultas públicas. Paginación. Filtros. Búsqueda. Contenido publicado. **Test-first**: contrato HTTP y el caso negativo de contenido no publicado. | backend, infra (documentación) | 008 | **Aprobada** (2026-08-27) |
| `Task/010-Almacenamiento-Compatible-S3` | Interfaz `ObjectStorage`, `MinIOStorage` **y el código de `S3Storage`**, con pruebas de contrato comunes — **sin AWS real**. Imágenes y miniaturas. Persiste **claves de objeto**, nunca URLs prefirmadas. **Test-first**: contrato primero, después integración con MinIO. | backend, infra (documentación y Compose) | 008 | **Aprobada** (2026-08-28) |
| `Task/011-Autenticacion-Administrativa` | Login. **Sesión opaca *server-side* con cookie `HttpOnly`**. Protección reutilizable de endpoints. **Rate limiting en PostgreSQL**. Auditoría. **Resuelve D-15, D-02 y D-09**. Migración `0003`. **Test-first**: casos negativos de acceso dentro del alcance. | backend, infra (documentación) | 008 | **Aprobada** (2026-09-01) |
| `Task/012-API-Administrativa` | CRUD. Borradores. Publicación. Archivado. Gestión de imágenes. **23 rutas administrativas**, todas autenticadas. Cierra la forma de las transiciones, los campos mínimos para publicar, el formato del *slug*, la **escritura y exigencia del texto alternativo donde se usa la imagen** y el catálogo de auditoría del CRUD. **Sin migración nueva.** **Test-first**: matriz de transiciones antes del caso de uso. | backend, infra (documentación) | 009, 010, 011 | **Aprobada** (2026-09-03) |

---

## ETAPA 04 — Experiencia del Usuario

**Estado:** **Completada** el 2026-09-05 — **3 de 3 aprobadas, 100 %**.

**Objetivo:** construir el sistema de diseño, el sitio público y el panel administrativo.

**Dependencias:** Etapa 03.
**Hito que completa:** *Blog usable de extremo a extremo en local.*
**Ficha:** [STAGE-04-user-experience.md](../stages/STAGE-04-user-experience.md)

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/013-Sistema-de-Diseno` | Tokens semánticos. Fundación global y estrategia única de foco. Tipografía. Responsive intrínseco. Primitivas `Container`, `Stack`, `Button`, `Card`, `Badge`. Accesibilidad base: **A-05**, **A-06**, **A-07** e inicio de **A-01**. **Resuelve D-03**: CSS Modules más CSS Custom Properties, sin biblioteca visual de terceros. | frontend, infra (documentación) | 012 | **Aprobada** (2026-09-04) |
| `Task/014-Sitio-Publico` | Inicio. Quién soy. Artículos y detalle. Reviews y detalle. Videos. Proyectos y detalle. Contacto. Búsqueda y filtro por etiqueta. Página 404. Estados de carga, vacío y error. Markdown sanitizado (ADR-005). Imágenes por `access_url` con `alt_text`. **Asume A-02 y A-04**, continúa **A-01**; **cierra la lista de proveedores de video**. Sin SEO (`Task/016`) ni panel (`Task/015`). | frontend, infra (documentación) | 013 | **Aprobada** (2026-09-05) |
| `Task/015-Panel-Administrativo` | Acceso y sesión administrativa sobre la cookie `HttpOnly` de `Task/011`. Dashboard básico. Listados y formularios de los cuatro tipos publicables. Editor Markdown y **vista previa con el mismo pipeline sanitizado** de `Task/014` (**resuelve D-04**, sin dependencias nuevas). Carga y selección de imágenes. Etiquetas y perfil. Transiciones de publicación. **Asume A-03, A-08, S-03 en la vista previa y P-05.** Sin SEO ni auditoría de accesibilidad (`Task/016`), sin CORS ni cabeceras (`Task/018`). | frontend, infra (documentación) | 013, 014 | **Aprobada** (2026-09-05) — **sin bloqueos**. **18 superficies**, **600 pruebas** en verde y **0 dependencias nuevas**. Su dashboard consume además `GET /api/v1/admin/audit-events`, que entregó `Task/012.1` |

---

## ETAPA 05 — Calidad y Seguridad

**Objetivo:** elevar el producto a estándar publicable: SEO, accesibilidad, rendimiento,
observabilidad y endurecimiento de seguridad.

**Dependencias:** Etapa 04 — **Completada** ✔ (2026-09-05).
**Estado:** **Completada** el 2026-09-08 — **3 de 3** aprobadas, **100 %**.
Se conservan las limitaciones declaradas de rendering (**D-21**) y los riesgos
residuales de imágenes registrados en [STAGE-05](../stages/STAGE-05-quality-security.md).
**Hito que completa:** *Producto con calidad y seguridad verificables.*
**Ficha:** [STAGE-05-quality-security.md](../stages/STAGE-05-quality-security.md)

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/016-SEO-Accesibilidad-y-Rendimiento` | Metadatos. Open Graph. Sitemap. Robots. Optimización. Accesibilidad. **Verificación comprobable** del *rendering* de la SPA por URL directa y ante *crawlers*, con **criterio explícito de reconsideración** si no se satisface. `og:image` con URL estable, no expirable. **El backend participa** por el `sitemap.xml` derivado de contenido publicado y por la exposición de la miniatura (deuda 2 de `Task/010`). | frontend, backend, infra (documentación + wiring local mínimo) | 014, 015 | **Aprobada** (2026-09-06) — **E-02**, **E-04**, **E-05**, **E-07** y **E-08** cumplidos; **E-03 NO cerrado** y **E-06 parcial**. Volver a medir tras implementar demostró que un *crawler* sin JavaScript sigue sin recibir metadatos por URL: no era falta de código, así que se abre **D-21** con **ADR-009** en *Propuesta*, sin elegir estrategia. **688** pruebas de frontend y **1631** de backend en verde, **0 dependencias nuevas**. En `infra`, además de la documentación, **tres líneas de *wiring* local** autorizadas: dos variables del Compose y el enrutado de `/sitemap.xml` en Traefik |
| `Task/017-Observabilidad-Local` | Logs JSON. Correlation ID. Healthchecks. Auditoría. Diagnóstico con Portainer. **Solo entorno local: no es owner del monitoreo del VPS productivo** (`Task/029`, `Task/040`; con la enmienda de `Task/028.2`, el monitoreo productivo es de `Task/031`–`Task/033` y lo valida `Task/040`). **La telemetría debe ser portable**: el dominio no se acopla a CloudWatch, Grafana, Loki ni Prometheus — es el **principio 9** de [`overview.md`](../architecture/overview.md) §5 y [ADR-008](../adr/ADR-008-observability-grafana-cloud-and-alloy.md), **no O-09**. | backend, infra | 014, 015 | **Aprobada** ✔ (2026-09-06) |
| `Task/018-Endurecimiento-de-Seguridad` | Dependencias. Imágenes Docker. Secretos. CORS. Headers. Archivos. Autenticación. | infra, frontend, backend | 016, 017 | **Aprobada** (2026-09-08). **E-06 cerrado** por HTTP; riesgos residuales documentados |

---

## ETAPA 06 — Integración Continua

**Objetivo:** automatizar verificación de calidad en cada cambio, en los tres repositorios.

**Dependencias:** Etapa 05.
**Hito que completa:** *CI verde en los tres repositorios.*
**Ficha:** [STAGE-06-continuous-integration.md](../stages/STAGE-06-continuous-integration.md)

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/019-CI-Frontend` | Lint. Type-check. Tests. Build. Formato y auditoría npm (S-09 frontend). | frontend, infra (documentación) | 018 | **Aprobada** (2026-09-08) — workflow `CI Frontend` en cada `push` y `pull_request`, un job en `ubuntu-24.04` con Node 22.23.2, build antes de las pruebas para no omitir las guardas SEO/P-05, y `npm audit` sin umbral. Ejecución **34305529115** en `success`: **704** pruebas, **0** vulnerabilidades. *En la fecha de esa aprobación*, **S-09 global** esperaba backend en `Task/020`, infra y escaneo del historial en `Task/021` |
| `Task/020-CI-Backend` | Ruff. MyPy. Pytest. Migraciones. Build Docker. Escaneo. | backend, infra (documentación) | 018 | **Aprobada** (2026-09-10) — workflow `CI Backend` en cada `push` y `pull_request`, un job secuencial en `ubuntu-24.04` con Python 3.12.14, PostgreSQL y MinIO efímeros del runner, suite completa con `-W error` y escaneo con política fail-closed. **R-14 resuelto** con dos *locks* transitivos con hashes e instalación `--require-hashes`, más detección de desfase. **S-09 backend satisfecho**; *en la fecha de esa aprobación*, **S-09 global** esperaba `Task/021`. Hallazgos heredados STAGE-06 y B-020-1/2/3 resueltos con autorización durante el preflight. [Reporte](../task-reports/TASK-020-report.md) |
| `Task/021-CI-Infraestructura` | Docker Compose config. Validación de scripts. Escaneo de secretos. *(Hasta `Task/025` esta celda decía «**Terraform todavía no existe** (llega en `Task/025`)», cierto cuando se escribió. **C-025-1 (2026-09-14, antes de su aprobación):** `Task/025` introdujo los primeros `.tf` y amplía este workflow con `fmt`, `init -lockfile=readonly`, `validate`, las pruebas de las guardas del laboratorio y la validación de su Compose. La guarda de alcance se invirtió: ahora falla si los `.tf` **desaparecen**.)* | infra | 018 | **Aprobada** (2026-09-12) — MinIO pasa a **Quay** con el **mismo release y el mismo digest**, contenido OCI idéntico y **100/100** identidades; baseline no regenerado. CI `34670245277` sobre `a3434eb`, por `push`, **`completed/success`** en **42 s** con **19/19** pasos, **116** identidades exactas, **0** fuera del baseline y **0** secretos. **S-09 infraestructura** satisfecho por ese gate; el residual de MinIO **no se resolvió** y **R-018-3** sigue **ABIERTO**. Con ella la ETAPA 06 alcanza **3 de 3 tareas aprobadas**; al registrar esa aprobación, el **cierre de la etapa quedó pendiente** de la evidencia global restante; seguimiento posterior en Task020.3. **Historia preservada:** la CI final `34663425054` sobre `94c5e67` terminó en failure en dos intentos porque el acceso **anónimo** a ese manifiesto devolvió **HTTP 401**. **Antecedente previo al bloqueo:** D-021-A/B e identidad corregidas; revisión humana explícita de tres severidades, 13/13 regresiones, local y nuevo run `34636624843` sobre `43c1bf2` verdes: 56 s, 19 pasos success, 116 coincidencias exactas, 0 fuera del baseline. No aprobada. Evidencia anterior a la revisión: workflow `CI Infra` en cada `push` y `pull_request`: Compose con los 7 servicios, 26 variables, 6 scripts PowerShell, 3 Python, historial completo de secretos con Gitleaks 8.30.1 y gate S-09 con **baseline exacto de riesgo aceptado** para las imágenes third-party. Ejecución histórica **34604423915** sobre `4808d7c`, por `push` en **`success`** en **51 s**, 15 de 15 pasos. **B-021-1/2/3 resueltos** con autorización explícita. [Reporte](../task-reports/TASK-021-report.md) |

---

**Mantenimiento Task020.3 — Aprobada (2026-09-12).** No forma
parte de las 41 tareas y no altera el avance. Recupera CI Backend cambiando el registro de MinIO a
Quay, con el mismo release y digest. `34491446991` **attempt 1** fue success
el 2026-09-10; **attempt 2** falló el 2026-09-12 al descargar desde Docker Hub.
La evidencia posterior de STAGE-06 y el resultado de este mantenimiento se
registran en su [reporte](../task-reports/TASK-020.3-report.md).
*Observado el 2026-09-12 UTC:* run **34713222925**, push, `e8693eb`, attempt 1,
**completed/failure**, 291 s. MinIO desde Quay y 1855 tests en verde; gate
Trivy de la imagen backend falla con **12 accionables (9 HIGH, 3 CRITICAL)**.
La sesión se detuvo y pidió autorización: **B-020.3-C** era un defecto
independiente del cambio de registro.
*Observado el 2026-09-12 UTC, tras autorizar la corrección:* run
**34719123905**, push, `32c3992`, attempt 1, **completed/success**, 296 s,
**25 de 25 pasos en success**; inventario Trivy **149** en Debian 13.7 con
**CRITICAL 0** y gate accionable **0**. **B-020.3-C resuelto** aplicando las
actualizaciones de seguridad de Debian en la etapa `runtime` del Dockerfile,
sin tocar Python, distribución base, digest del `FROM`, locks ni la política
S-09. Con su aprobación el mismo 2026-09-12, la **ETAPA 06 quedó Completada**.
Task022 quedó **iniciada y aprobada el 2026-09-12**, con los ocho criterios de salida de la
ETAPA 07 cumplidos y **T-07 Satisfecho**. El avance pasó a **22/41 ≈ 54 %**.

## ETAPA 07 — Validación Local

**Objetivo:** validar el sistema completo en condiciones similares a producción, desde
cero y con datos reales de prueba.

**Dependencias:** Etapa 06.
**Hito que completa:** *Blog validado íntegramente en local. Puerta de entrada a la nube.*
**Ficha:** [STAGE-07-local-validation.md](../stages/STAGE-07-local-validation.md)

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/022-Validacion-Local-Production-Like` | Reconstrucción completa. Migraciones. Seed. Flujo administrativo. Publicación. Persistencia. Backups. Revisión en Portainer. | backend, infra (frontend en solo lectura) | 019, 020, 021 | **Aprobada** (2026-09-12) — los **8** criterios de salida cumplidos y **T-07 Satisfecho**; **7** defectos de los runbooks corregidos y revalidados. Semilla local con TDD completo. **H-8 Resuelto**: defecto adicional de invocación detectado por CI durante la integración aprobada y corregido sin relajar pruebas; ejecución posterior **34730284072 GREEN 25/25** (2026-09-13 UTC). Suite final backend **Windows: 1875 passed, 1 skipped; CI Linux: 1876 passed**; **704** pruebas de frontend en verde. [Detalle](../task-reports/TASK-022-report.md#14-h-8--defecto-del-entregable-descubierto-por-la-ci-durante-el-cierre) |

---

## ETAPA 08 — Preparación Cloud + AWS Local Parity

**Objetivo:** dejar todo listo para la nube **sin crear cuentas ni recursos reales**, y
**validar la IaC ejecutándola** contra un laboratorio AWS local.

**Dependencias:** Etapa 07.
**Hito que completa:** *Artefactos e IaC listos y **ejecutados** en un laboratorio AWS local.*
**Ficha:** [STAGE-08-cloud-ready.md](../stages/STAGE-08-cloud-ready.md)

> **AWS Local Parity.** Desde `Task/005.2` (2026-08-15), esta etapa deja de limitarse a
> `terraform fmt` + `validate` —que comprueban sintaxis, no comportamiento— e incorpora
> `plan`, `apply`, inspección, *drift* controlado, `destroy` y reconstrucción **contra un
> emulador AWS local**, con **una sola definición de Terraform** para ambos destinos y
> **cero recursos AWS reales**. Los **4 identificadores y nombres de tarea no cambian**.
> Estrategia: [aws-local-parity.md](../architecture/aws-local-parity.md) ·
> [ADR-006](../adr/ADR-006-local-aws-parity-with-floci.md) (**Aceptada**).

> **Corrección de la columna *Repos* — 2026-09-13 (`Task/023`).** La fila de `Task/023`
> declaraba solo `backend`, omitiendo el repositorio de documentación. No era una
> excepción deliberada: [`WORKFLOW.md`](WORKFLOW.md) §6 obliga a actualizar `STATUS.md`,
> `ROADMAP.md`, la ficha y el reporte en **cada** tarea, y §7 sitúa esos documentos
> **solo** en `personal-blog-infra`. Las tareas comparables ya lo declaraban así
> —`Task/019` «frontend, infra (documentación)», `Task/020` «backend, infra
> (documentación)», `Task/022` «backend, infra»—. La **propiedad funcional de `Task/023`
> sigue siendo `backend`**. La fila de `Task/024` arrastraba la misma omisión y quedó
> anotada para su propio preflight.
>
> **Cierre de esa anotación — 2026-09-13 (`Task/024`, D-024-1).** La fila de `Task/024`
> declara ya «backend, infra (documentación)». Su **propiedad funcional sigue siendo
> `backend`**: lo que faltaba era el repositorio donde viven ficha, reporte, `STATUS.md`,
> `ROADMAP.md` y la ficha de etapa. `personal-blog-frontend` **no participa**.

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/023-Compatibilidad-FastAPI-Lambda` | Adaptador de FastAPI para API Gateway HTTP API y Lambda. Compatible además con la Lambda emulada del laboratorio. | backend, infra (documentación) | 022 ✔ | **Aprobada** (2026-09-13) — `app/lambda_handler.py` sobre `mangum==0.22.0` con `lifespan="off"`; **T-04 Satisfecho y Vigente**; 42 pruebas nuevas y flujo administrativo real a través del *handler*. **H-023-3** sigue **abierto y no diagnosticado** |
| `Task/024-Artefacto-ZIP-Lambda` | Paquete Linux reproducible. Validación de tamaño. Checksums. **Artefacto validable ejecutándolo** en el laboratorio. | backend, infra (documentación) | 023 ✔ | **Aprobada** (2026-09-13) — ZIP reproducible byte a byte (`6580410109207f33…`) construido en la imagen oficial del runtime de Lambda fijada por digest; **41/41** distribuciones de ejecución y **0** de desarrollo; **41,28 MiB** comprimido y **108,80 MiB** descomprimido; *handler* ejecutado **desde el ZIP** en un proceso Linux aislado, con cargas nativas y **tres controles negativos** de aislamiento. Lleva el avance a **24 de 41 — 59 %** y la ETAPA 08 a **2 de 4 — 50 %**. [Reporte](../task-reports/TASK-024-report.md) |
| `Task/025-Terraform-Cloud` | Terraform **portable**: módulos compartidos, provider AWS oficial, destino local y destino real. `plan`/`apply`/`destroy` **ejecutados en local**. Matriz de paridad. Guardas *fail-closed*. Resuelve **D-06**. **Amplía el CI de `Task/021` con `terraform fmt` y `validate`.** Sin recursos reales. | infra | 022, **024** | **Aprobada** (2026-09-14) — Ciclo completo ejecutado contra el laboratorio local y **camino crítico demostrado** (`GET /health` → **200** por API Gateway v2 → Lambda). **Resultado histórico del 2026-09-14 sobre 2.0.1:** 11 PASS literal + 1 con excepción humana (H-025-1); 79 identidades S-09 aceptadas temporalmente (H-025-6/H-025-7). El addendum 027.1, **aprobado el 2026-09-21**, cierra técnicamente H-025-1 y reduce H-025-6 a dos identidades; H-025-7 permanece en nueve. **D-06 RESUELTA**; el bucket de estado **no existe**. [Ficha](../tasks/TASK-025-terraform-cloud.md) · [Reporte](../task-reports/TASK-025-report.md) |
| `Task/026-Runbooks-de-Despliegue` | Creación. Validación del destino. Rollback. *Drift*. Destrucción. Recuperación. Transición a AWS. | infra | 024, 025 | **Aprobada** (2026-09-15) — cinco runbooks **Vigentes**, guardas *fail-closed* endurecidas y ciclo real completo contra el laboratorio; **rollback real no ejecutado** por precondición ausente, registrado como deuda sin fingir evidencia. Completó la **ETAPA 08** (4/4) y llevó el avance histórico del 2026-09-15 a **26/41 ≈ 63 %**, antes de la aprobación de Task/027. Sin AWS real. [Ficha](../tasks/TASK-026-deployment-runbooks.md) · [Reporte](../task-reports/TASK-026-report.md) |

---

## ETAPA 09 — Cuentas y Seguridad Cloud

**Estado: COMPLETADA, 3/3 = 100 %.** Task/027 aprobada el 2026-09-17; Task/028 aprobada el 2026-09-26; **Task/029 aprobada el 2026-09-27**.
*(Corregido en `Task/028.2`: esta línea seguía diciendo «1/3 ≈ 33 %» y «Task/028 En progreso».)*
*(`Task/029`, 2026-09-27: la etapa se cierra con su aprobación; el avance global pasa a 29/41.)*

**Objetivo:** crear las cuentas cloud con controles de costo y acceso **antes** de
desplegar nada.

**Dependencias:** Etapa 08.
**Hito que completa:** *Cuentas cloud seguras, con presupuesto y **acceso de GitHub Actions a
AWS sin credenciales permanentes** (OIDC, `Task/028`).* La identidad del **VPS hacia AWS**
sigue abierta en **D-16** (`Task/029`), y **Cloudflare y el proveedor del VPS** pueden exigir
otro modelo (`Task/039`). Acotado en `Task/005.6`. *(Enmienda de `Task/028.2`:
sin VPS, D-16 tiene cierre por no aplicabilidad (2026-09-27); Cloudflare sigue pudiendo exigir
otro modelo en `Task/039`. El hito añade «diseño RDS preparado», sin provisión en esta etapa.)*
**Ficha:** [STAGE-09-cloud-accounts.md](../stages/STAGE-09-cloud-accounts.md)

> **`Task/029` vuelve a cambiar de alcance, no de número — `Task/028.2`, aprobada el
> 2026-09-27.** Pasa a
> `Task/029-Preparar-PostgreSQL-Produccion-en-RDS`: **decide y prepara** el RDS privado y
> **no provisiona nada**. Las tres notas siguientes son **historia** del modelo VPS
> (`Task/005.3`, `Task/005.5`, `Task/006.2`); de ellas se conserva vigente el principio de
> `Task/005.5` —*una tarea no exige evidencia de recursos que se crean después*—. El
> identificador `029` no cambia y el roadmap sigue teniendo **41 tareas**.
> [Ficha](../tasks/TASK-029-prepare-production-postgresql-rds.md) ·
> [canónico RDS](../architecture/production-postgresql-rds.md) ·
> [ADR-010](../adr/ADR-010-production-postgresql-on-rds.md).

> **`Task/029` cambia de alcance, no de número.** Desde `Task/005.3` (2026-08-15,
> **aprobada**) la base de datos de producción deja de ser un servicio administrado y pasa
> a ser **PostgreSQL autogestionado en un VPS externo, con PgBouncer delante**, mientras el
> backend permanece en AWS Lambda. **El identificador `029` no cambia** y el roadmap sigue
> teniendo **41 tareas**. Estrategia:
> [production-postgresql-vps.md](../architecture/production-postgresql-vps.md) ·
> [ADR-007](../adr/ADR-007-production-postgresql-on-vps.md).

> **`Task/029` define y prepara; no valida contra recursos que todavía no existen**
> (aclarado en `Task/005.5`). Los *gates* que exigen S3 (`Task/030`) o la Lambda real
> (`Task/032`) se validan en su tarea propietaria y, definitivamente, en `Task/040`. Ver
> [STAGE-09](../stages/STAGE-09-cloud-accounts.md).

> **`Task/029` absorbe tres materias más — `Task/006.2` (2026-08-23, aprobada).** El
> **identificador `029` no cambia** y el roadmap sigue teniendo **41 tareas**. Se le confirma
> el *ownership* de: **el mecanismo de secretos cifrados del host** (**D-17**; SOPS + age es
> candidato, no decisión), **el mecanismo de configuración del sistema operativo** (**D-18**;
> Ansible, cloud-init o scripts idempotentes — **nunca Terraform**) y **la instalación y
> configuración de Grafana Alloy** como agente del *baseline* de observabilidad que ya tenía
> asignado. Detalle:
> [target-production-architecture.md](../architecture/target-production-architecture.md) §9,
> §11 y §17.

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/027-Configurar-Cuentas-y-Presupuestos` | AWS. Cloudflare. MFA. Presupuestos. Alertas. | infra | 026 | **Aprobada** (2026-09-17) — Gates A–E y DoD completos; D-13 resuelta: USD 20 global/USD 5 AWS. Free Plan/créditos preservados; cero access keys, Organizations, Identity Center, SNS y Budget Actions; CAD 1/1 conservado sin cambios. [Ficha](../tasks/TASK-027-cloud-accounts-and-budgets.md) · [Reporte](../task-reports/TASK-027-report.md) **Historia del 2026-09-21: su rama fue la entrega consolidada:** integra además el mantenimiento `Task/027.1-Corregir-Regresion-S09-MinIO` mediante `merge --no-ff`, que **no cuenta entre las 41** y **no altera el avance**. [Ficha 027.1](../tasks/TASK-027.1-fix-s09-minio-regression.md) · [Reporte 027.1](../task-reports/TASK-027.1-report.md) |
| `Task/028-GitHub-OIDC-AWS` | Federación **GitHub Actions → AWS**, rol de validación sin políticas; no despliegue ni identidad VPS (D-16). EX-028-C7 y transición Task → main. | infra | 027 | **Aprobada** (2026-09-26) — reconfirmación postmerge demostrada el 2026-09-26 y registrada por `Task/028.1`. [Ficha](../tasks/TASK-028-github-oidc-aws.md) · [Reporte](../task-reports/TASK-028-report.md). *(Corregido en `Task/028.2`: la columna seguía en «En progreso».)* |
| `Task/029-Preparar-PostgreSQL-Produccion-en-RDS` | **Redefinida por `Task/028.2`, aprobada el 2026-09-27** *(antes `Task/029-Preparar-PostgreSQL-Produccion-en-VPS`: selección del VPS por costo, región y RTT medido; PgBouncer; TLS, certificado y SCRAM; firewall y SSH; backup fuera del host; Alloy; D-16, D-17 y D-18)*. **Decide y prepara; no provisiona.** Decide **D-22** (red, topología y capacidad), **D-23** (TLS, KMS, secretos y autenticación SQL), **D-24** (canal privado de administración y migraciones) y **D-10** (backups, PITR, RPO/RTO). Deriva el presupuesto preliminar de conexiones y decide si se evalúa RDS Proxy (**D-12**). Repite el inventario de tráfico de la Lambda, con el candidato **sin NAT** como preferido. Modelo de **costo bruto, créditos, desembolso y escenario poscrédito** frente a **D-13**, con decisión explícita si no cabe. Contratos de módulos, *state* e identidades, y planes de prueba y runbooks para `Task/030`–`Task/040`. Diseño de **R-12**, **R-43** y **R-44**. **Cero recursos**: ningún criterio exige RDS, Lambda, restore ni RTT reales. `Task/028.2` quedó aprobada el 2026-09-27; al iniciar rige `main` actualizado tras la normalización del WORKFLOW. [Ficha](../tasks/TASK-029-prepare-production-postgresql-rds.md) | infra | 027, 028 | **Aprobada** (2026-09-27) — ejecutada solo en infra desde `main` limpio en `d96d5d5`. **Cero recursos AWS, cero `apply`, cero secretos**; backend y frontend intactos. **D-22**, **D-23**, **D-24** y **D-10** quedaron **Resueltas**, con presupuesto preliminar de **D-12** —que **sigue abierta**— y estimaciones de **D-11**/**D-19**. **Aprobada** (2026-09-27) mediante `approved: Task/029-Preparar-PostgreSQL-Produccion-en-RDS`. **D-22**, **D-23**, **D-24** y **D-10** quedan **Resueltas** y **EX-029-D13** **Aceptada y Vigente**; **D-12 sigue abierta** con su presupuesto preliminar aprobado y cierre en `Task/032`. **Cierra la ETAPA 09 (3/3)** y el avance pasa a **29/41 ≈ 71 %**. Inventario A–E repetido: **clase D vacía**, candidato **sin NAT** viable. **Las cuatro decisiones humanas quedaron resueltas por el usuario el 2026-09-27:** región **us-east-2**; **EX-029-D13**, excepción acotada y fechada al sublímite AWS con el **techo global de USD 20/mes intacto**; créditos verificados **USD 120** con límite **2027-03-15** —y el hallazgo de que **manda la fecha, no el saldo**: caducarían ≈ 34 sin usar—; y **se conserva el plan gratuito**, con la continuidad diferida a una decisión fechada A/B. Consecuencia obligatoria: **D-10 incorpora una vía de salida fuera de la cuenta**, porque los *backups* administrados no sobreviven a su cierre (**R-47** reformulado). **No queda ninguna decisión humana pendiente en su alcance.** [Decisiones](../architecture/production-postgresql-rds-decisions.md) · [Runbook](../runbooks/rds-private-administration.md) · [Reporte](../task-reports/TASK-029-report.md) |

---

## ETAPA 10 — Despliegue Cloud

**Objetivo:** desplegar el blog en la nube y publicar el primer contenido real.

**Dependencias:** Etapa 09.
**Hito que completa:** *Blog en línea y accesible por dominio propio.*
**Ficha:** [STAGE-10-cloud-deployment.md](../stages/STAGE-10-cloud-deployment.md)

> **Reutiliza, no reinventa.** `Task/030`–`Task/033` materializan contra AWS real los
> **módulos de aplicación ya construidos y validados en Task/025**. Excepción
> explícita: Task/030 crea el bootstrap independiente de D-06 (S3 solo para estado,
> privado/versionado/cifrado/public access block, lock nativo sin DynamoDB), migra
> el estado OIDC y gestiona el estado del bootstrap del propio bucket antes de
> aplicar aplicación. El backend debe preexistir al grafo que lo utiliza.
> Aquí se documenta qué funcionó sin
> cambios, qué exigió otra configuración, qué exigió adaptación y qué no era simulable en
> local, y se actualiza la
> [matriz de paridad](../architecture/aws-local-parity.md) con evidencia real. **AWS real es
> la autoridad final.**

> **Observabilidad — precisado en `Task/006.2`, aprobada.** `Task/031` mantiene
> **CloudWatch en modo mínimo** —retención corta y explícita, alarmas imprescindibles— y
> **decide D-20**: con qué mecanismo IAM de **solo lectura** accederá Grafana Cloud a
> CloudWatch. **Sigue siendo solo AWS: no observa el VPS**, cuya telemetría la envía
> **Grafana Alloy** desde `Task/029`.

> **Enmienda de `Task/028.2`, aprobada el 2026-09-27.** Con
> [ADR-010](../adr/ADR-010-production-postgresql-on-rds.md), **red y RDS** pasan a
> `Task/031`, que conserva el ID y pasa a llamarse
> `Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch`. Es la tarea de servicios AWS previa a la
> Lambda. **Amplía** los módulos comunes de `Task/025` con recursos que ese grafo no tenía,
> sin duplicar el grafo local/cloud ni reabrir `Task/025`. Pasa a **depender de
> `Task/030`**: el backend de estado **D-06** debe existir antes de su primer `apply`, y
> **EX-028-C7 no se extiende** a ningún recurso de aplicación. Sin Alloy, `Task/031`
> **decide e implementa D-20**. El tramo «backups del VPS» y **D-16** de `Task/030` pierden
> objeto. Contrato de evidencia por tarea:
> [canónico RDS §7](../architecture/production-postgresql-rds.md#7-propietarios-dependencias-y-evidencia).

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/030-Desplegar-Amazon-S3` | Bucket. CORS. Políticas. URLs prefirmadas. Lifecycle. Object storage y medios. Valida `S3Storage` contra S3 real. Resuelve **D-08**. **Excepción D-06:** bootstrap independiente del bucket de estado y protecciones, migración OIDC y custodia/migración del estado del propio bootstrap; extinguir EX-028-C7 antes de aplicar aplicación. *(Enmienda `Task/028.2`: se retiran el **destino de los backups del VPS** y la **materialización de D-16**, que pierden objeto con los backups administrados de RDS. Una política de bucket con `aws:SourceVpce` no debe romper las URLs prefirmadas del navegador.)* | infra | 029 | **Aprobada** (2026-09-29) — [ficha](../tasks/TASK-030-deploy-amazon-s3.md); **H-030-2 COMPLETO** con **EX-028-C7 Extinguida**; **D-08 Resuelta (MVP)**; S3 de medios aplicado y convergente; DEF-030-1/2/3 corregidos |
| `Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch` | **Nombre y alcance fijados por `Task/028.2`, aprobada el 2026-09-27** *(antes `Task/031-Desplegar-SSM-y-CloudWatch`, dependiente de 029)*. **SSM `SecureString`** para los secretos de la Lambda, con permisos IAM mínimos. **CloudWatch mínimo**: logs y métricas nativas, retención corta y explícita (**D-11**), alarmas mínimas. **Integración AWS → Grafana Cloud**: decide **e implementa** **D-20** con modelo IAM de solo lectura, previa verificación de **D-19**. **Solo AWS.** Además: **VPC, subnets, security groups y rutas o *endpoints*** elegidos en **D-22**; **RDS privado** con *parameter group*, KMS y credenciales según **D-23**; **acceso operativo privado** según **D-24**; **restore sintético y PITR** demostrados con integridad y tiempos (**D-10**); runbooks, inventarios y guardas ampliados antes de operar esos recursos; filas de la matriz de paridad. Se aplica con identidad operativa humana, mínima y autorizada; no con el rol de `Task/028` ni con el de CI de `Task/039` | infra | 030 | **Aprobada** (2026-10-21) — [ficha](../tasks/TASK-031-deploy-network-rds-ssm-cloudwatch.md); red privada, RDS privada, SSM, alarmas de D-11, rol de D-20 y ejecutora de D-24 aplicados y convergentes; PITR real con integridad; excepciones 5, 6 y 8 aceptadas; **D-20 Resuelta**, **D-11 y D-19 abiertas** |
| `Task/032-Desplegar-AWS-Lambda` | FastAPI en Lambda privada por ZIP. Rol IAM mínimo, endpoint SSM de interfaz en dos AZ para `blog_app` (**D-23**), RDS con TLS `verify-full` y S3 por gateway existente. Memoria, tiempo de ejecución, concurrencia y pool medidos según **D-12**. Retención explícita según **D-11**. | infra y backend | 030, 031 | **Aprobada** (2026-12-27). [Ficha](../tasks/TASK-032-deploy-aws-lambda.md) · [Diseño](../architecture/task032-lambda-design.md) |
| `Task/033-Desplegar-API-Gateway` | **HTTP API**. Rutas hacia la Lambda. CORS. Throttling. Dominio del API si corresponde. *(Enmienda `Task/028.2`: logs y métricas del API con la política **D-11** fijada en `Task/031`.)* *(Diseño del 2026-12-27: el CORS queda solo en el backend, el dominio pasa a `Task/035` y la tarea incluye además los límites de imágenes y las pruebas de R-46.)* | infra, backend, frontend | 032 | **Aprobada** (2026-12-29). [Ficha](../tasks/TASK-033-deploy-api-gateway.md) · [Diseño](../architecture/task033-api-gateway-design.md) |
| `Task/034-Desplegar-Cloudflare-Pages` | **Cloudflare Pages**: build de React, variables del build y publicación de la SPA. **Owner del despliegue del frontend**; DNS, CDN y WAF son de `Task/035`. **Requisito del 2026-12-27:** la API no queda abierta de forma permanente sin al menos un aviso por correo que funcione para sus alarmas de peticiones y de 5xx ([propuesta y costo](../architecture/task033-api-gateway-design.md#61-aviso-por-correo-requisito-de-task034)). | infra, frontend | 033 | **En progreso** — diseño aprobado. [Ficha](../tasks/TASK-034-deploy-cloudflare-pages.md) · [Diseño](../architecture/task034-cloudflare-pages-design.md) |
| `Task/035-Configurar-DNS` | Dominio principal, `www`, `api` y `media` si corresponde. **DNS, CDN y WAF de Cloudflare.** Resuelve **D-07**; la topología lógica ya viene fijada por **D-15** (`Task/011`). | infra | 034 | Pendiente |
| `Task/036-Publicar-Primer-Contenido` | **Primera ejecución de las migraciones en producción.** Administrador. Perfil. Artículo. Review. Video. Imágenes. *(Enmienda `Task/028.2`: las migraciones van por el **canal privado D-24**, con identidad SQL distinta de la aplicación, **backup previo** y plan de reversión o *roll-forward*; recuperación del administrador **R-43** y purga **R-44** según el diseño de `Task/029`.)* | backend, frontend; infra si el diseño **D-24**/**R-44** lo requiere | 035 | Pendiente |

---

## ETAPA 11 — Automatización de Despliegues

**Objetivo:** que cada cambio aprobado llegue a la nube de forma automática y controlada.

**Dependencias:** Etapa 10.
**Hito que completa:** *CD operativo, sin acciones destructivas automáticas.*
**Ficha:** [STAGE-11-deployment-automation.md](../stages/STAGE-11-deployment-automation.md)

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/037-Deploy-Automatico-Frontend` | GitHub Actions hacia Cloudflare Pages. | frontend | 036 | Pendiente |
| `Task/038-Deploy-Automatico-Backend` | GitHub Actions hacia Lambda usando OIDC. **Canal repetible de migraciones en producción**: quién las ejecuta, desde dónde, con qué credencial, en qué orden respecto al despliegue, cómo se revierte y qué impide una ejecución accidental. *(Enmienda `Task/028.2`: el canal se construye sobre **D-24**, porque un *runner* público no alcanza un RDS privado solo por OIDC; ejecuciones serializadas; rol de despliegue backend separado del de validación de `Task/028` y del de Terraform.)* | backend | 036 | Pendiente |
| `Task/039-Automatizar-Terraform` | Plan revisable. Apply protegido. Sin destrucción automática. Validación de IaC en CI sobre emulador **efímero**, sin credenciales cloud. **Credenciales, rotación, *scopes*, entornos protegidos y guardas de destino para los tres providers: AWS, Cloudflare y VPS.** **Terraform no sustituye a Ansible, cloud-init ni a los scripts idempotentes** en la configuración del sistema operativo del VPS (**D-18**, `Task/029`). *(Enmienda `Task/028.2`: **dos** providers, AWS y Cloudflare; **red y RDS** entran en inventarios, guardas de cuenta, región y entorno, y en la protección contra borrado. La nota sobre el sistema operativo del VPS pierde objeto.)* | infra | 037, 038 | Pendiente |

---

## ETAPA 12 — Lanzamiento y Operación

**Enmienda de Task032, 2026-12-06.** Task040 incorpora la observación real
de 14 días de inactividad de Lambda y las pruebas intensivas de capacidad,
conexiones y recuperación. D-12 fija por separado la configuración
inicial ya medida en Task032.
[D-12](../architecture/open-decisions.md#d-12--límites-exactos-de-lambda).

**Objetivo:** validar producción de extremo a extremo y proteger el costo de forma
permanente.

**Dependencias:** Etapa 11.
**Hito que completa:** *Blog lanzado, operado y con costo bajo control.*
**Ficha:** [STAGE-12-launch-and-operations.md](../stages/STAGE-12-launch-and-operations.md)

| Tarea | Descripción | Repos | Depende de | Estado |
| --- | --- | --- | --- | --- |
| `Task/040-Validacion-Final-Produccion` | Comprobación **end-to-end** de lo realmente implementado: **Cloudflare** (DNS, CDN, WAF), **Pages**, **API Gateway**, **Lambda**, **S3**, **SSM**, HTTPS, dominio, login, contenido, SEO, responsive y rollback. **Y la capa de datos: conexión a PgBouncer, PostgreSQL, disponibilidad y disco del VPS, TLS y vigencia del certificado, backup reciente y restore vigente, runbooks.** **Y la observabilidad: CloudWatch mínimo, Grafana Cloud y Alloy operando de verdad**, más la integración de **D-20** si existe. *(Enmienda `Task/028.2`: la capa de datos es **RDS privado**. Se verifican conexión con TLS verificado desde la Lambda real; casos negativos de red, security groups e IAM; capacidad y conexiones bajo carga; **backup reciente y restore aislado** con RPO/RTO medidos; DR y rollback. En observabilidad, CloudWatch y Grafana vía **D-20** con alertas disparadas en prueba segura; sin Alloy.)* **Y, por decisiones del usuario del 2026-10-21 al cerrar `Task/031`, dos asuntos de D-11, que sigue abierta: el alertamiento efectivo de RDS (implementar canales de notificación aprobados, conectar las alarmas y demostrar la recepción en una prueba segura) y la calibración de la alarma `memoria` (medir `FreeableMemory` en reposo y bajo carga, ajustar el umbral con Terraform y probar que la alarma discrimina) ([STAGE-12](../stages/STAGE-12-launch-and-operations.md)).** | infra, frontend, backend | 039 | Pendiente |
| `Task/041-Proteccion-de-Costos` | Presupuestos. Alarmas. Retención. Límites. Revisión periódica. **Todos los recursos productivos que cuestan dinero, no solo AWS: VPS, dominio, IPv4 si aplica, almacenamiento de backups, snapshots, transferencia, Cloudflare si aplica y Grafana Cloud** (**D-19**). Precios **vigentes en el momento**, nunca heredados, y **confirmación de que los tiers gratuitos siguen siendo aplicables** (**R-38**). *(Enmienda `Task/028.2`: sin VPS; con RDS, snapshots y restores temporales, *endpoints* y KMS. **Costo bruto** separado del **crédito consumido**, el desembolso, el vencimiento y el escenario poscrédito; sin elevar **D-13** automáticamente.)* | infra | 040 | Pendiente |

---

## Mapa de responsabilidades transversales

Registrado en `Task/005.5` tras la auditoría. Resuelve las cadenas que atraviesan varias
tareas y que antes no tenían un propietario inequívoco. **No añade tareas ni cambia
identificadores.**

> **Enmienda de `Task/028.2`, aprobada el 2026-09-27.** La tabla
> siguiente conserva las cadenas de `Task/005.5` y `Task/006.2`. Las cadenas **Backup
> productivo**, **Identidad del VPS**, **Certificado TLS de PgBouncer**, **Observabilidad
> del VPS**, **Migraciones**, **Credenciales CI multi-provider**, **Backend de estado**,
> **Observabilidad de producción**, **Secretos del VPS**, **Configuración del sistema
> operativo** y **Costo de la observabilidad** tienen sustituto en la tabla de enmienda
> que la sigue, vigente desde el 2026-09-27. `S3Storage`, **D-08**, **D-15** y la telemetría portable no cambian.

| Cadena | Define / construye | Materializa | Valida antes del lanzamiento |
| --- | --- | --- | --- |
| **`S3Storage`** | `Task/010` — interfaz, `MinIOStorage`, código de `S3Storage`, pruebas de contrato | `Task/030` — bucket, políticas, CORS, *lifecycle*, prefirmadas · `Task/032` — *wiring* | `Task/040` |
| **Backup productivo** | `Task/029` — mecanismo, cifrado, retención, RPO/RTO y **restore demostrado** off-host | `Task/030` — destino S3, política, permisos y retención definitiva | `Task/040` — backup reciente y **restore vigente** |
| **Identidad del VPS hacia AWS** (**D-16**) | `Task/029` — **decide** el mecanismo y sus restricciones de seguridad | `Task/030` — crea el principal, la política y el destino | `Task/040` |
| **Certificado TLS de PgBouncer** | `Task/029` — emisión, CA, *hostname*, instalación, renovación y confianza desde el cliente | `Task/029` | `Task/040` — validación real desde Lambda y vigencia |
| **Observabilidad del VPS** | `Task/029` — *baseline*: uptime, CPU, RAM, disco, PostgreSQL, PgBouncer, fallo de backup, caducidad de certificado | `Task/029` | `Task/040` |
| **Migraciones en producción** | `Task/036` — **primera** ejecución | `Task/038` — canal repetible, credencial, orden, *rollback* y protección | `Task/040` |
| **Medios públicos y URLs** (**D-08**) | `Task/010` — persiste **claves de objeto** · `Task/016` — `og:image` estable | `Task/030` — resuelve **D-08** | `Task/040` |
| **Credenciales CI multi-provider** | `Task/028` — **solo** GitHub → AWS | `Task/039` — AWS, Cloudflare y VPS: rotación, *scopes*, entornos protegidos y guardas de destino | `Task/040` |
| **Backend de estado D-06** | Task/025 — mecanismo resuelto; Task/028 — EX-028-C7 solo bootstrap OIDC | Task/030 — excepción bootstrap S3 dedicado, protecciones, migración OIDC y custodia/migración del estado del propio bucket | Task/030 antes de aplicar aplicación; Task/039 acceso mínimo desde CI |
| **Topología lógica de dominios** (**D-15**) | `Task/011` — mismo *site*, subdominios o dominios separados; cookies y CORS | `Task/018` — CORS efectivo | `Task/035` — dominio concreto y DNS (**D-07**) |
| **Observabilidad de producción** (`Task/006.2`) | `Task/029` — **Grafana Alloy** y el *baseline* del VPS · `Task/031` — **CloudWatch mínimo** y la base de **D-20** | `Task/029`, `Task/031` | `Task/040` — que **opera de verdad**, no que está configurada |
| **Telemetría portable de la aplicación** (`Task/006.2`) | `Task/017` — logs JSON y correlation ID, **sin acoplar el dominio a ningún destino** | `Task/018` — redacción y endurecimiento | `Task/040` |
| **Secretos del VPS** (**D-17**, `Task/006.2`) | `Task/029` — herramienta, custodia y rotación de la clave | `Task/029` | `Task/040` |
| **Configuración del sistema operativo del VPS** (**D-18**, `Task/006.2`) | `Task/029` — mecanismo y *drift* | `Task/029` · `Task/039` no lo sustituye con Terraform | `Task/040` |
| **Costo de la observabilidad** (**D-19**, `Task/006.2`) | `Task/027` — presupuesto (**D-13**) | `Task/031`, `Task/029` | `Task/041` — **precios reales del momento** |

**Reglas que esto fija:**

- **Ninguna tarea exige como evidencia final algo que solo existe después de ella.**
- `Task/017` es observabilidad **local**; `Task/031` es **solo AWS**. Ninguna de las dos
  observa el VPS: eso es de `Task/029` con **Grafana Alloy**, verificado por `Task/040`.
- **El backup tiene un único owner por tramo**: mecanismo en `Task/029`, destino y retención
  en `Task/030`, verificación en `Task/040`. **No se duplica.**
- `Task/029` **define y prepara**; `Task/030`/`Task/032` **materializan**; `Task/040`
  **verifica**, no implementa.

### Enmienda — ADR-010, aprobada el 2026-09-27

| Cadena | Define / construye | Materializa | Valida antes del lanzamiento |
| --- | --- | --- | --- |
| **Backup productivo** *(sustituye a la fila homónima)* | `Task/029` — **D-10**: retención, PITR, snapshots, RPO/RTO, *deletion protection* | `Task/031` — provisión y **restore sintético + PITR demostrados** · `Task/036` — backup previo a las primeras migraciones | `Task/040` — backup reciente y **restore vigente** con el esquema real |
| **Identidad del VPS hacia AWS** (**D-16**) | **Cerrada por no aplicabilidad** el 2026-09-27: los backups administrados no escriben desde un host | — | — |
| **TLS hacia la base de datos** *(sustituye a «Certificado TLS de PgBouncer»)* | `Task/029` — **D-23**: CA, `verify-full`, TLS obligatorio y rotación de CA | `Task/031` — *parameter group* · `Task/032` — cliente | `Task/040` — desde la Lambda real y con la rotación planificada |
| **Telemetría de RDS** *(sustituye a «Observabilidad del VPS»)* | `Task/029` — costo; `Task/031` — señales y umbrales (**D-11**) | `Task/031` | `Task/040` — alarmas disparadas en prueba segura |
| **Red, VPC, security groups, *endpoints* y RDS** (**D-22**) | `Task/029` — topología, capacidad y rutas, **sin NAT** preferido | `Task/031` | `Task/032` — tráfico real · `Task/040` — casos negativos, carga y DR |
| **Credenciales de BD, KMS y secretos** (**D-23**) *(sustituye a «Secretos del VPS»)* | `Task/029` | `Task/031` — almacenamiento, KMS e IAM · `Task/032` — entrega y rotación | `Task/040` — casos negativos sin revelar valores |
| **Canal privado y migraciones** (**D-24**) *(amplía «Migraciones en producción»)* | `Task/029` — diseño del canal | `Task/031` — acceso operativo · `Task/036` — **primera** migración · `Task/038` — canal repetible | `Task/040` |
| **Conexiones y RDS Proxy** (**D-12**) | `Task/029` — presupuesto preliminar | `Task/032` — medición y límites | `Task/040` — carga, saturación y recuperación |
| **Operación administrada** *(sustituye a «Configuración del sistema operativo del VPS», **D-18** con cierre N/A (2026-09-27))* | `Task/029` — **D-22**: versión, ventana, *parameter group* | `Task/031` — runbooks y guardas · `Task/039` — plan en CI | `Task/040` |
| **Credenciales CI multi-provider** | `Task/028` — **solo** GitHub → AWS | `Task/039` — **AWS y Cloudflare** | `Task/040` |
| **Backend de estado D-06** | Task/025 — mecanismo resuelto; Task/028 — EX-028-C7 **solo** bootstrap OIDC, **no extensible** | Task/030 — bootstrap, migración OIDC y **extinción de EX-028-C7: hecha el 2026-09-28** | **Cumplido** en Task/030 **antes** del primer `apply` de aplicación, incluido el de `Task/031`; Task/039 acceso mínimo desde CI |
| **Observabilidad de producción** | `Task/031` — CloudWatch mínimo, señales RDS, **D-11** y **D-20** implementada | `Task/031` · `Task/032`/`Task/033` — señales de Lambda y API | `Task/040` |
| **Costo de la observabilidad** (**D-19**) | `Task/027` — presupuesto (**D-13**) · `Task/029` — estimación | `Task/031` — verificación antes de integrar | `Task/041` |
| **Identidades separadas** | `Task/028` — rol de validación **intacto y sin políticas** | Humana operativa (`Task/031`) · ejecución Lambda (`Task/032`) · despliegue backend (`Task/038`) · Terraform (`Task/039`) · integración Grafana (`Task/031`) | `Task/040` |
| **Respaldos locales** (**R-12**) | `Task/029` — contrato de custodia | `Task/031` — revisión y runbook local | `Task/040` |
| **Recuperación del administrador y purga** (**R-43**, **R-44**) | `Task/029` — diseño | `Task/036` | `Task/038`, `Task/040` |

Las reglas anteriores se mantienen con dos precisiones de `Task/028.2`: **el backup tiene un
único owner por tramo** —estrategia en `Task/029`, provisión y restore sintético en
`Task/031`, verificación en `Task/040`—, y **`Task/029` define y prepara;
`Task/030`/`Task/031`/`Task/032` materializan; `Task/040` verifica**. Ninguna tarea exige
evidencia de un recurso que crea una tarea posterior, y el grafo no tiene ciclos.

> **Estado de la columna «Define / construye» tras `Task/029`, aprobada el 2026-09-27.** Todas las filas cuyo propietario de definición es `Task/029`
> están **entregadas**: *backup* productivo (**D-10**), TLS hacia la base de datos
> (**D-23**), red/VPC/SG/*endpoints*/RDS (**D-22**), credenciales/KMS/secretos (**D-23**),
> canal privado y migraciones (**D-24**), conexiones y RDS Proxy (**D-12** preliminar),
> operación administrada, costo de la telemetría (**D-19**), respaldos locales (**R-12**) y
> recuperación del administrador y purga (**R-43**, **R-44**). El reparto **no cambia** y el
> grafo sigue sin ciclos: `Task/029` no exigió evidencia de ningún recurso futuro.
>
> **Las dos condiciones previas que `Task/029` planteó quedaron resueltas por el usuario el
> 2026-09-27**, el mismo día:
>
> 1. **Gate de D-13: resuelto con excepción acotada.** El costo bruto mínimo de RDS es **≈
>    15.48 USD/mes** de AWS frente al sublímite de **5.00**. El usuario aceptó el exceso para
>    la etapa experimental financiada con créditos: **EX-029-D13** suspende **solo** el
>    sublímite AWS, **conserva íntegro el techo global de USD 20/mes**, vence con los créditos
>    o el **2027-03-15** y **no autoriza ningún recurso**.
> 2. **Paid Plan: descartado como prerrequisito.** El usuario decidió conservar el plan
>    gratuito. `Task/031` **no** depende de un cambio de plan.
>
> **Lo que sí se añade a la cadena** es una fila nueva, consecuencia de la segunda decisión:
>
> | Cadena | Define / construye | Materializa | Valida antes del lanzamiento |
> | --- | --- | --- | --- |
> | **Vía de salida fuera de la cuenta** *(nueva, 2026-09-27)* | `Task/029` — **D-10**: exportación lógica por el canal privado, sin NAT ni servicio nuevo | `Task/031` — modo `export` del ejecutor y permisos mínimos | `Task/040` — **restaurar desde ella** en un PostgreSQL 17.11 local · `Task/041` — gate fechado del **2027-03-15** |
>
> Existe porque los *backups* administrados, los *snapshots* y el bucket **viven dentro de la
> cuenta y desaparecen con ella**: sin esta vía, la opción «no continuar» no sería ejecutable
> (**R-47**).
>
> Nada de esto sustituye al gate de **D-06**, que sigue siendo de `Task/030` y sigue siendo el
> primero. Contenido:
> [paquete de decisiones](../architecture/production-postgresql-rds-decisions.md).

---

## Cálculo del avance

```
avance_etapa  = tareas_aprobadas_en_etapa / tareas_totales_en_etapa
avance_global = tareas_aprobadas_totales  / 41
```

Avance global de **33/41 ≈ 80 %** tras la aprobación de `Task/033` el 2026-12-29. ETAPA 10 con **4/7 ≈ 57 %**. ETAPA 09 completada con **3/3 = 100 %** el 2026-09-27 tras la aprobación de `Task/029`.

> **Corrección de *drift* documental, 2026-09-06.** Este bloque afirmaba `9 / 41 = 22 %`
> mientras [STATUS.md](STATUS.md) registraba **16 / 41**: el cálculo había dejado de
> actualizarse en aprobaciones anteriores. El valor canónico es y era el de `STATUS.md`.
> **No lo causó `Task/017` y no contó como trabajo funcional suyo**; se corrigió aquí porque
> la tarea ya modificaba este documento para su propio estado. El **17.º** del numerador es
> `Task/017`, aprobada el 2026-09-06 — eso sí es avance.

**Precisión sobre O-09.** La fila de `Task/017` ligaba la *telemetría portable* a **O-09**.
Son cosas distintas y ambas se conservan intactas: la portabilidad es el **principio 9** de
[`overview.md`](../architecture/overview.md) §5, cerrado por `Task/006.2` con
[ADR-008](../adr/ADR-008-observability-grafana-cloud-and-alloy.md); **O-09** es la
privacidad de la telemetría **exportada a un tercero**, y sus propietarios siguen siendo
`Task/029`, `Task/018` y `Task/040`. `Task/017` **no** es owner de O-09. *(Enmienda
de `Task/028.2`, aprobada el 2026-09-27: sin agente de host, la telemetría exportada sale por la
integración **D-20**; el propietario `Task/029` pasa a ser `Task/031`.)*

Las tareas de mantenimiento (`Task/002.1`, `Task/005.1`, `Task/005.2`, `Task/005.3`,
`Task/005.4`, `Task/005.5`, `Task/005.6`, `Task/005.7`, `Task/006.1`, `Task/006.2`) **no
entran en el numerador ni en el denominador**.

> **Precisión de `Task/027.1`, 2026-09-18.** Esa enumeración es **ilustrativa, no
> exhaustiva**: se escribió cuando los mantenimientos llegaban hasta `Task/006.2` y no se
> amplió después. La regla es la que manda y **no depende de la lista**: **ninguna tarea con
> numeración `NNN.M` entra en el numerador ni en el denominador**, incluidas
> `Task/009.1`, `Task/012.1`, `Task/013.1`, `Task/019.1`, `Task/020.1`, `Task/020.2`,
> `Task/020.3`, `Task/026.1` y **`Task/027.1-Corregir-Regresion-S09-MinIO`**.
> Esta última recibió su primera aprobación para MinIO el 2026-09-20 y la del addendum
> Floci el 2026-09-21. **Ninguna de las dos altera el avance.** El denominador sigue
> siendo **41** y el numerador solo lo mueve la aprobación de una tarea canónica.

Ver estado vigente en [STATUS.md](STATUS.md).
