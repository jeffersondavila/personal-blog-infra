# STATUS — Estado del proyecto Blog Personal

**2026-12-30 (America/Guatemala) — Task034 En progreso, implementación offline terminada.**
El usuario aprobó las 12 decisiones. Están implementadas y ensayadas sin cuentas. Falta publicar el sitio en
Cloudflare Pages, autorizado con condiciones. Los cambios en AWS siguen sin autorizar y la API sigue cerrada. Avance sin cambios:
**33/41**, ETAPA 10 **4/7**; **1 En progreso y 7 Pendientes**.
[Ficha](../tasks/TASK-034-deploy-cloudflare-pages.md) ·
[Diseño](../architecture/task034-cloudflare-pages-design.md) ·
[Reporte](../task-reports/TASK-034-report.md) ·
[Runbook](../runbooks/task034-cloudflare-pages.md).

**2026-12-29 (America/Guatemala) — Task033 Aprobada.**
El usuario aprobó la tarea con la API desplegada, validada y **cerrada**. Están cumplidos doce
de los trece criterios; el costo real sigue en seguimiento y se lee el 2026-12-31. Los 13
hallazgos de su [deuda](#deuda-de-seguridad-de-task033) siguen sin corregir. El avance global
alcanza **33/41 (≈ 80 %)** y la ETAPA 10, **4/7 (≈ 57 %)**. Quedan **8 Pendientes**.
[Registro de aprobación](../task-reports/TASK-033-report.md#15-aprobación-de-task033).

**2026-12-29 (America/Guatemala) — Task033 Lista para validación: desplegada, validada y cerrada.**
La Lambda ejecuta el ZIP nuevo y la API existe en AWS con sus once recursos. Se validó
durante cinco minutos y **quedó cerrada**, a la espera del aviso por correo de Task034.
Doce de los trece criterios están cumplidos. El costo real se lee el 2026-12-31 y no
bloquea la aprobación. Se desplegó con 13 hallazgos conocidos y **sin corregir**, que son
[deuda](#deuda-de-seguridad-de-task033) con vencimiento. Avance sin cambios: **32/41**,
ETAPA 10 **3/7**; **1 Lista para validación y 8 Pendientes**.
[Reporte](../task-reports/TASK-033-report.md#14-despliegue-y-validación-en-aws) ·
[Runbook](../runbooks/task033-api-gateway.md) ·
[Ficha](../tasks/TASK-033-deploy-api-gateway.md).

**2026-12-29 (America/Guatemala) — Task033 En progreso, despliegue autorizado.**
El usuario aceptó desplegar la API con los hallazgos conocidos de Pillow, Terraform y
el provider de AWS, sin esperar versiones corregidas. Autorizó los dos planes y sus
applies, solo si se cumplen las
[condiciones del runbook](../runbooks/task033-api-gateway.md#1-condiciones-de-entrada).
El gate admite esos 13 hallazgos exactos, solo en esta tarea y hasta su vencimiento.
**No están corregidos:** quedan como [deuda](#deuda-de-seguridad-de-task033). Avance
sin cambios: **32/41**, ETAPA 10 **3/7**; **1 En progreso y 8 Pendientes**.
[Decisiones](../architecture/task033-api-gateway-design.md#151-decisiones-del-2026-12-29) ·
[Reporte](../task-reports/TASK-033-report.md).

**2026-12-28 (America/Guatemala) — Task033 En progreso, fase offline terminada.**
Los recursos de API Gateway, las dos fases nuevas del gate, el runbook y el límite de
imágenes de 4 MiB están implementados y probados sin AWS. Con los informes reales de
vulnerabilidades, el gate bloquea el despliegue por Pillow, Terraform y el provider.
Ese día no había ninguna versión oficial corregida de las tres; el
[procedimiento para adoptarlas](../runbooks/adoptar-versiones-corregidas.md) está
ensayado. Tras una [revisión final](../task-reports/TASK-033-report.md#10-revisión-final),
ocho de los trece criterios están cumplidos. Los otros cinco son del despliegue y la
validación en AWS, que no están autorizados. Avance sin cambios: **32/41**, ETAPA 10
**3/7**; **1 En progreso y 8 Pendientes**.
[Reporte](../task-reports/TASK-033-report.md) ·
[Runbook](../runbooks/task033-api-gateway.md) ·
[Ficha](../tasks/TASK-033-deploy-api-gateway.md).

**2026-12-27 (America/Guatemala) — Task033 En progreso, implementación offline.**
El usuario aprobó el diseño de API Gateway, con sus 13 decisiones y cuatro
precisiones. Autorizó implementarlo offline: sin plan ni apply contra AWS y sin
cambios en la Lambda desplegada. Esto no aprueba la tarea ni su despliegue, que exige
versiones oficiales corregidas de Terraform, del provider de AWS y de Pillow, y
autorización expresa. Avance sin cambios: **32/41**, ETAPA 10 **3/7**; **1 En
progreso y 8 Pendientes**.
[Ficha](../tasks/TASK-033-deploy-api-gateway.md) ·
[Diseño](../architecture/task033-api-gateway-design.md).

**2026-12-27 (America/Guatemala) — Aceptación temporal de hallazgos de S-09.**
Mantenimiento posterior a Task032, que sigue cerrada. Para recuperar CI, el
usuario aceptó el riesgo de 39 HIGH de MinIO, Terraform, Floci y el provider
de AWS hasta el 2027-01-31, y el de CVE-2026-137940 en Pillow hasta el
2027-01-09. No están corregidos y una CI verde no autoriza un despliegue.
[Riesgo, fechas y corrección esperada](../architecture/s09-aceptaciones-temporales.md).

**2026-12-27 (America/Guatemala) — Task032 Aprobada.**
El usuario aprobó el despliegue de Lambda privada y la configuración
inicial de D-12. El avance global alcanza **32/41 (≈ 78 %)** y la ETAPA 10
**3/7 (≈ 43 %)**.
[Registro de aprobación](../task-reports/TASK-032-report.md#23-aprobación-de-task032).

**2026-12-06 (America/Guatemala) — Task032 Lista para validación.**
Lambda privada y SSM en dos AZ operativos. TLS, permisos SQL y
aislamiento comprobados. Se retiró la sonda y se verificó el acceso
por Invoke. La cota del mes de 744 h es de USD 33.17 brutos, incluida
la reserva de la prueba. D-12 queda fijada para la operación inicial.
Task040 recibe la observación prolongada y las pruebas de capacidad.
S-09 conserva los 14 HIGH locales bajo mantenimiento posterior.
[Validación final](../task-reports/TASK-032-report.md#22-validación-final-de-task032).

## Deuda de seguridad de Task033

El 2026-12-29 el usuario aceptó el riesgo de estos 13 hallazgos para desplegar la API, y se
desplegó ese día. Siguen sin corregir.

| Hallazgos | Riesgo | Responsable | Vence después del (UTC) | Corrección |
| --- | --- | --- | --- | --- |
| **Pillow 13.0.0**, dentro de la Lambda: CVE-2026-137940, MEDIUM | Una división o un módulo de `ImageMath` puede terminar el proceso. La aplicación no usa `ImageMath` | Propietario del proyecto | 2027-01-09. Revisión el 2027-01-02 | Pillow 13.1.0, un ZIP nuevo y su despliegue |
| **Terraform 1.17.1**, en el equipo del operador y en CI: 6 HIGH | Una respuesta de red o un archivo manipulados pueden agotar CPU o memoria o cerrar el programa. Con un proxy `https://`, el proxy podría ver una petición; aquí no se usa ninguno | Propietario del proyecto | 2027-01-31. Revisión el 2027-01-15 | Versión oficial con Go 1.26.12 o 1.27.5, `x/net` 0.64.0 y `klauspost/compress` 1.20.2, o posteriores |
| **Provider de AWS 6.72.0**, en los mismos sitios: 6 HIGH | El mismo que Terraform | Propietario del proyecto | 2027-01-31. Revisión el 2027-01-15 | Versión oficial con Go 1.27.5 y `x/net` 0.64.0, o posteriores |

- Al vencer, el gate bloquea cualquier despliegue nuevo y CI falla. **Lo ya desplegado no
  cambia:** la Lambda sigue con Pillow 13.0.0 hasta que se despliegue un ZIP corregido.
- Prorrogar una fecha exige otra decisión del propietario.
- Lista exacta: [`excepcion.py`](../../scripts/lambda_gate/excepcion.py). Riesgo de cada CVE:
  [aceptaciones de S-09](../architecture/s09-aceptaciones-temporales.md#riesgo-de-cada-cve).
  Cómo corregirlos: [procedimiento](../runbooks/adoptar-versiones-corregidas.md).

## Registro de Task032 hasta la iteración 14

La base I9 de PostgreSQL está publicada en GHCR privada. ORAS verificó la
lectura de los 14 blobs y una copia limpia en Ubuntu reprodujo exactamente el
OCI de I10. La implementación offline de PostgreSQL queda completa. La prueba
del principal de CI espera la ejecución alojada con la rama autorizada.

En I13, Traefik 3.7.17 quedó fijado por digest tras aprobar S-09 con cero
accionables y pruebas de rutas y hardening. También quedó verificado el candidato
reproducible de MinIO y `mc` que se publicó en I14. [Resultados de I13](../task-reports/TASK-032-report.md#17-iteración-13--postgresql-traefik-y-miniomc).

El perfil optativo `portainer` quedó aplicado. Compose validó cinco servicios
por defecto y siete con `admin` y `portainer` en CI. Portainer continúa detenido
y dentro del escaneo S-09. [Iteración 12](../task-reports/TASK-032-report.md#16-iteración-12--perfil-portainer-y-publicación-postgresql).

La iteración 11 integró la receta PostgreSQL 17.11 de I10 en Compose y CI.
Un ensayo desde Ubuntu 24.04 reprodujo exactamente el OCI fijado, y Compose
local inició ese digest con datos sintéticos, health y SQL correctos.
**S-09 PostgreSQL exit 0 / 0 accionables** con el informe I10 vinculado a esos
bytes. Al cierre de I11, la publicación privada de la base I9 en GHCR y la
comprobación autenticada de un runner limpio seguían pendientes. La continuación declaró
binarios los tres APK, comprobó sus hashes y precisó el procedimiento de
publicación privada y lectura. El PostgreSQL habitual conserva su contenedor
y volúmenes. [Publicación propuesta](../../docker/postgres/README.md#publicación-inicial-propuesta).

El Portainer habitual 2.45.1 quedó detenido con su imagen, configuración y
volumen preservados. El sitio, `/health`, `/ready` y MinIO devolvieron HTTP 200.
El pin 2.45.3 permanece en S-09 y su aceptación vence el **30 de noviembre de
2026 UTC** inclusive. En I11 el gate global seguía bloqueado por Traefik, MinIO y
Portainer. La operación habitual usa servicios explícitos. El perfil de
Portainer y su ajuste de cobertura CI se prepararon como propuesta independiente.
[Cierre de I11](../task-reports/TASK-032-report.md#154-continuación-del-25-de-noviembre).

La iteración 10 concluyó los ensayos aislados de PostgreSQL. Dos builds finales
idénticos conservaron 17.11 y los 45 paquetes. `libxml2` 2.13.9-r3 eliminó el
último HIGH del candidato de dos parches. **S-09 PostgreSQL exit 0 / 0 accionables**,
con siete MEDIUM y cuatro LOW. Aprobaron diez pruebas backend, XML/XSLT, enlace de
bibliotecas, recuperación y persistencia, con cinco CHECK textualmente distintos
y equivalencia semántica comprobada. La receta y los insumos portables quedaron
entonces listos para aprobación de adopción.

Portainer 2.45.4 sigue como última CE/LTS en la consulta oficial del 24. Los
escaneos comparativos del 22 conservan 29 hallazgos por versión y siete
accionables. El ensayo sintético de actualización, reinicio y rollback aprobó.
Persistieron los tres objetivos CVE y se recomendó la pausa temporal.
[Resultados de la iteración 10](../task-reports/TASK-032-report.md#14-iteración-10--evaluación-aislada-de-postgresql-y-portainer-2026-11-24).

Inicio autorizado después del cierre de Task031/031.1. Ficha, diseño y primera implementación
de empaquetado de la CA RDS y validaciones del módulo cómputo. Infra y backend participan;
frontend intacto. **DH-032-1 aprobada para implementar offline:** separación Lambda/API
en cuatro roots, contratos explícitos, CI y guardas de ownership implementados.
DH-032-2 seguía pendiente en esa etapa.
[Comparación de seguridad y costo](../architecture/task032-sql-credentials-options.md).
Pillow 13.0.0 aplicado al backend real con locks reproducibles. Su validación Linux
dio **1 987 pruebas aprobadas y 1 omitida por UTC**, más **283 específicas**, Ruff y
mypy correctos. Los dos ZIP nuevos son idénticos y conservan el pin de la CA.
La confirmación del backend real del 10 de noviembre dio pip-audit exit 0 en ambos
locks y gate Trivy backend exit 0 con base oficial renovada. El ZIP conserva solo
el aviso medio previo de Mako en su inventario Python.
Los 890 casos de integración omitidos por falta de PostgreSQL/MinIO ya aprobaron en
servicios locales efímeros. Antes de actualizar las herramientas: **355 pruebas de laboratorio**, **17 Terraform** de los
roots afectados y **120 de seguridad** aprobadas. **Ciclo Floci anterior exit 0** con
cuatro roots: Lambda directa, HTTP, idempotencia, drift, reconstrucción y dos ausencias
verificadas en 14 categorías; emulador retirado sin residuos. AWS continúa sin autorización.
Gitleaks backend registró exit 1 por dos fixtures históricas. Se conservó el
diagnóstico sin nuevas excepciones. H-032-1 todavía estaba incompleta.
La auditoría inicial de infraestructura registró 11 hallazgos nuevos de S-09 y uno del provider.
La revisión pública tardía de Portainer del 10 de noviembre observó CE/LTS
2.45.3 y el bloqueo de `x/net`. El baseline conserva la fecha
programada del 6 de noviembre y el vencimiento después del 30 de noviembre UTC.
La consulta pública del 11 de noviembre confirmó la misma release; la continuación
documental de la iteración 8 del día 15 no repitió esa consulta.
La **iteración 9** sí realizó la consulta oficial autorizada el **15 de noviembre
local / 16 UTC**. En esa fecha la última CE/LTS era 2.45.3 y los aliases oficiales conservaban
el digest fijado. Tag y mantenimiento conservan las dependencias afectadas;
no se identificó un artefacto corregido. Las fechas de revisión y vencimiento no cambian.
La actualización offline autorizada a Terraform **1.17.1 / provider 6.72.0** ya
está aplicada en los siete roots, locks, herramientas, CI y guardas. Otra copia
del árbol actual completó **28 gates y 99 pruebas**, en Linux sin red. Laboratorio
355, datos 726 y bootstrap 12 aprobaron; OIDC dio 62 aprobadas y 1 omitida.
En la iteración 8 se aplicó, con autorización expresa, el diff exacto de seis
metadatos de identidad de Terraform en S-09. **Coherencia exit 0 y 120 pruebas
de seguridad aprobadas**: desaparecieron los tres fallos y el error anteriores.
Riesgos, aceptaciones, políticas y vencimientos permanecen idénticos.
El replay fechado conserva **9 hallazgos nuevos** de las otras imágenes; los
escaneos del 10 de noviembre observaron cero en las herramientas nuevas, sin
presentarse como un escaneo actualizado. Lambda sigue sin write-only y DH-032-2
pendiente. [Implementación y gates](../task-reports/TASK-032-report.md#11-iteración-7--actualización-coordinada-autorizada-2026-11-11).
El comparador con los informes conservados sigue en **exit 1**, con los nueve
hallazgos independientes; no es un escaneo nuevo ni un gate global aprobado.
[Identidad aplicada y pendientes](../task-reports/TASK-032-report.md#12-iteración-8--identidad-s-09-autorizada-y-diagnóstico-local-2026-11-11).
El ciclo Floci con las herramientas nuevas dio **exit 1** en Invoke de la Lambda
reconstruida: timeout de transporte 30 s, respuesta local 200 observada tras 33 s.
Las fases previas aprobaron; la recuperación separada dio **exit 0** con Lambda y
HTTP 200, segundo destroy/ausencia en 14 categorías y retirada sin residuos.
Los siete contenedores habituales permanecen intactos. Sigue pendiente resolver
la estabilidad del timeout; el ciclo original conserva su fallo.
La revisión acotada de los logs en la iteración 8 conserva ese diagnóstico:
Invoke usa 30 s de transporte, el camino HTTP del ciclo 120 s por intento;
arranques observados de 27,963 a 33,077 s. La causa interna de la variabilidad
Docker/inicialización y una relación causal con el provider no están demostradas.
No se cambió ningún timeout ni se repitió el ciclo.
La continuación documental del **15 de noviembre** conserva los hashes de la
evidencia y del baseline autorizado. Orden propuesto, sin implementación:
PostgreSQL (3 backports), Traefik (2), MinIO/mc (3); revisión de Portainer (1)
prioritaria en paralelo por socket Docker y fechas. Los nueve hallazgos medidos
corresponden a imágenes de desarrollo local, no a RDS/S3/API Gateway productivos.
**Historial de iteración 9 — PostgreSQL aislado:** los tres HIGH autorizados desaparecen en un
candidato reproducible byte a byte, manteniendo 17.11 y cambiando solo musl/musl-utils
a 1.2.6-r3 y zlib a 1.3.2-r1 entre 45 paquetes. La DB oficial nueva detecta además
19 HIGH y 7 MEDIUM persistentes; el control de receta anterior tiene 22 HIGH y
7 MEDIUM. **Gate PostgreSQL exit 1 / 19 accionables**, sin aceptaciones nuevas.
Por la condición de promoción autorizada y `zero-tolerance`, **no se incorpora
el candidato a la receta versionada ni se reemplaza el servicio habitual**.
Se conserva el diff de receta preparado para revisión. El baseline permanece intacto;
su entrada PostgreSQL no exige actualización de digest. [Resultados de la iteración 9](../task-reports/TASK-032-report.md#13-iteración-9--candidato-aislado-postgresql-y-revisión-de-portainer-2026-11-15).
Arranque, SQL, hardening y diez pruebas backend aprobaron. Respaldo/restauración
de 18 tablas y 64 constraints y persistencia tras reinicio demostrados: cinco
CHECK cambian representación textual de casts y conservaron semántica en 50
vectores e inserciones; la comparación textual estricta sigue registrada como falsa.
Todos los recursos de ensayo se retiraron; los siete contenedores habituales
conservan identidad, arranque, imagen y montajes.
Sin consultas de la cuenta AWS, planes productivos, mutaciones cloud, commit ni publicación.
Avance aprobado sin cambios: **31/41**, ETAPA 10 **2/7**; ahora **1 En progreso y 9 Pendientes**.
Esta entrada posterior en la secuencia sustituye el estado «Task032 no iniciada» de las
entradas históricas inferiores, algunas fechadas en UTC.
[Ficha](../tasks/TASK-032-deploy-aws-lambda.md) ·
[Diseño](../architecture/task032-lambda-design.md) · [Reporte](../task-reports/TASK-032-report.md).

**2026-10-27 — `Task/031.1-Corregir-Discrepancias-Documentales-Pre-Task032` Lista para validación.** Mantenimiento
documental creado desde `main` limpio y actualizado, **solo en infra**. **No cuenta entre las 41 y no altera el
avance**: sigue en **31/41 ≈ 76 %** y la ETAPA 10 en **2/7 ≈ 29 %**. **`Task/031` no se reabre** y ninguna decisión
cambia. *(Fecha UTC, como el cierre de `Task/031`; en America/Guatemala, la noche del 2026-10-26.)*

La auditoría previa a `Task/032` encontró **nueve discrepancias verificadas** entre la documentación vigente y el estado
aprobado, todas documentales:
- **H1:** PROJECT_INSTRUCTIONS §16 daba `Task/029` por Pendiente; se aprobó el 2026-09-27.
- **H2:** la entrada del 2026-10-26 de STATUS y el reporte de `Task/031` afirmaban como vigente el estado de su PR,
  contra [WORKFLOW §6.1](WORKFLOW.md#61-estado-duradero-frente-a-estado-transitorio).
- **H3 y H4:** el runbook de recuperación y la matriz de paridad describían el laboratorio de Floci 2.1.0; con 2.3.0
  tolera 6 clases de diferencia y 16 entradas de deriva.
- **H5:** R-018-3 contaba 99 identidades aceptadas de MinIO; el baseline tiene 10 desde `Task/028`.
- **H6 a H8:** comentarios de `.env.example`, `ci-infra.yml` y `terraform-datos/variables.tf`; ningún valor, paso ni
  validación cambia.
- **H9:** la arquitectura objetivo daba por abiertas D-22, D-23, D-24 y D-10, resueltas el 2026-09-27; **D-12** la
  cierra `Task/032`.

Historia intacta: el punto 4 de §53.6 del reporte de `Task/031` y la nota de H-031-1A del runbook se conservan, con un
complemento fechado. Gates en verde ([reporte §8](../task-reports/TASK-031.1-report.md#8-gates-y-validaciones)).
**Cero AWS, cero Terraform apply; baseline S-09 y excepciones de seguridad sin cambios.** `Task/032` sigue **Pendiente
y no iniciada**. [Ficha](../tasks/TASK-031.1-correct-pre-task032-documentation-discrepancies.md) ·
[Reporte](../task-reports/TASK-031.1-report.md).

**2026-10-26 — Mantenimiento de CI de `Task/031`, en la misma rama y el mismo PR #57.** S-09 falló por CVE de Go y
de paquetes de sistema publicadas después de la aprobación. Se corrigieron sin aceptar riesgo nuevo, salvo **una**
aceptación temporal autorizada cuya caducidad hace cumplir la gate:
- provider AWS 6.70.0, Terraform 1.16.7, Traefik v3.7.16 y Floci 2.3.0, con su adaptación del laboratorio;
- derivado de MinIO con contrato v3: pcre2 dentro del derivado y Go 1.27.3;
- Portainer 2.45.3, con CVE-2026-95837 aceptada solo hasta el 2026-11-30.

Ningún cambio en AWS; el estado aprobado, el avance y las decisiones no cambian. La fusión del PR es exclusiva del
usuario, y su estado vivo se consulta en GitHub ([WORKFLOW §6.1](WORKFLOW.md#61-estado-duradero-frente-a-estado-transitorio)).
*Observado el 2026-10-27: PR #57 fusionado en `main` con el merge `1fdc843`; normalización `main → dev` en
`f833014`.* [Reporte §53](../task-reports/TASK-031-report.md#53-mantenimiento-de-ci-tras-la-aprobación-2026-10-22-a-2026-10-26).

**2026-10-21 — `Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch` APROBADA** por el usuario mediante
`approved: Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch`, con la aceptación expresa de las excepciones 5, 6 y 8 —backups de 1 día por el
plan FREE, `PersonalBlogAdministrator` como identidad operativa y alarmas sin alertamiento efectivo—, con sus
restricciones, responsables y seguimientos. La aceptación **no cierra D-11 ni D-19** y **no autoriza cambios
adicionales en AWS**. *(Fecha UTC, como el resto del cierre; en America/Guatemala, la noche del 2026-10-20.)*

**Segunda tarea aprobada de la ETAPA 10: 2/7 ≈ 29 %.** El avance global pasa a **31/41 ≈ 76 %** y quedan
**10 tareas pendientes, de `Task/032` a `Task/041`**.

**Lo que queda en producción, convergente.** Root `terraform-datos` con 39 recursos y convergencia 0/0/0: red
privada sin NAT, RDS privada con TLS forzado y cifrado `aws/rds`, las tres credenciales SQL en SSM `SecureString`,
8 alarmas de D-11 sin acciones, el rol de D-20 y la ejecutora privada de D-24. PITR real demostrado con integridad,
RPO 180 s y RTO 774 s.

**Decisiones.** **D-20 pasa a Resuelta.** **D-11 sigue abierta**: el alertamiento efectivo y la calibración de
`memoria` son de `Task/040`. **D-19 sigue abierta**, con la comprobación del trial en `Task/041`. El registro queda
en 5 abiertas y 16 resueltas. Pasan a **Vigentes** los runbooks de Grafana y de supervisión de backups, y el
segundo *lifecycle* de la regla de paridad (§4.1.1.1). **Ningún ADR nuevo.**

**Seguimientos que la aprobación deja vivos:** R-12 en `Task/040`; la exportación con datos reales en `Task/036` y
`Task/040`; la retención de 7 días al pasar al plan PAID; la supervisión manual de los backups (B3).

**La aprobación no crea recursos**: tras ella no se ejecutó Terraform ni ninguna operación de AWS. `Task/032` sigue
**Pendiente y no iniciada**; como toda Task, nace de `main` actualizado y limpio tras la normalización `main → dev`.
[Ficha](../tasks/TASK-031-deploy-network-rds-ssm-cloudwatch.md) ·
[Reporte §52](../task-reports/TASK-031-report.md#52-aprobación-y-cierre-2026-10-21).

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

**2026-10-01 — Task/030.2 Aprobada** por el usuario mediante
`approved: Task/030.2-Corregir-Drift-Documental-Post-Merge`. Mantenimiento documental
**fuera de las 41 tareas**: entregable final de Task/030 y origen actual de
MinIO en CI Backend reconciliados; deuda **DT-030-URLLIB3** explícita. Bajo
**H-030.2-counter-fix**, la fila canónica de Task/029 refleja **Aprobada (2026-09-27)**,
con su historia preservada. Antes del merge, la enmienda **H-030.2-CI-Alpine-repair**,
aprobada con el entregable, llevó `libcrypto3`/`libssl3` a **3.5.9-r0** en las imágenes de
PostgreSQL y Traefik, tras una deriva externa del índice de Alpine v3.24 que rompía CI Infra
([NFR](../architecture/non-functional-requirements.md#1-seguridad)).
Task/030 permanece **Aprobada**. Gates en verde y avance
sin cambios: **30/41 ≈ 73 %**, **11 pendientes**; ETAPA 10 **1/7 ≈ 14 %**;
**Task/031 Pendiente, no iniciada**.
[Ficha](../tasks/TASK-030.2-correct-post-merge-documentation-drift.md) ·
[Reporte](../task-reports/TASK-030.2-report.md).

**2026-09-29 — `Task/030-Desplegar-Amazon-S3` APROBADA** por el usuario mediante
`approved: Task/030-Desplegar-Amazon-S3`.

**Primera tarea aprobada de la ETAPA 10: 1/7 ≈ 14 %.** El avance global pasa a **30/41 ≈
73 %** y quedan **11 tareas pendientes, de `Task/031` a `Task/041`**.

**Lo que queda Vigente con la aprobación.** El bootstrap **D-06** —bucket de state dedicado,
tres keys en S3 con `use_lockfile=true` y sin DynamoDB— y el root **`terraform-medios`** con el
bucket de medios productivo, **convergente 0/0/0 con `resource_drift = 0`**. La precisión de
la regla de paridad (§4.1.1 de [aws-local-parity](../architecture/aws-local-parity.md)) ya era
Vigente desde el 2026-09-28. El runbook
[terraform-state-bootstrap.md](../runbooks/terraform-state-bootstrap.md) pasa a **Vigente**, y
los cinco runbooks del laboratorio conservan su estado Vigente con la ampliación a **dos
roots** incorporada. **D-08 sigue Resuelta (MVP)** y el registro de decisiones no cambia: 6
abiertas y 15 resueltas. **Ningún ADR nuevo.**

**Defectos cerrados:** DEF-030-1 en el backend —`S3Storage` contra AWS real—, DEF-030-2 y
DEF-030-3 en el herramental del laboratorio. **Deuda que la aprobación deja viva:**
**`B-016-1` abierto**; reanudar un `destruir` interrumpido entre roots no es posible
relanzándolo (§27.9 del reporte); las dos *fixtures* sintéticas del backend siguen sin
*allowlist* de Gitleaks.

**La aprobación no crea recursos**: no se ejecutó ningún apply tras ella. `Task/031` sigue
**Pendiente y no iniciada**; nacerá de `main` después de que el usuario fusione los PR y se
normalice `main → dev`.
[Ficha](../tasks/TASK-030-deploy-amazon-s3.md) · [Reporte §28](../task-reports/TASK-030-report.md).

**2026-09-29 — `Task/030-Desplegar-Amazon-S3` Lista para validación: READY FOR FINAL
APPROVAL.** Bajo `authorize: Task/030 H-030-5-lab-two-roots-runtime` se corrigieron los dos
defectos del herramental que habían detenido la tarea. **DEF-030-2**: `crear`, `validar`,
`rollback`, `destruir` y `recuperar` operan ya sobre los **dos roots** —medios primero al
crear, orden inverso al destruir, contrato por variables explícitas y sin
`terraform_remote_state`—, con **44 pruebas**. **DEF-030-3**: la identidad del runtime se
acepta por una lista **cerrada** de representaciones sin relajar la igualdad exacta del image
ID, con **16 pruebas**. **Ejecución real** contra el laboratorio: ciclo completo, `crear`
—planes revisados de 8 y 13 altas—, `validar` —`GET /health` **HTTP 200** y runtime
**COINCIDE** bajo Docker 29.1.3— y `destruir` en orden inverso —13 y 8 bajas, ambos states a
**0/0**, inventario vacío por API—. `rollback` y `recuperar` quedan demostrados por **pruebas
controladas**, no por un incidente real. Laboratorio retirado con **0** contenedores, redes y
volúmenes. `terraform-medios` devuelto a su backend S3 con `init -reconfigure` y su
`TF_DATA_DIR` privado, **sin migrar ningún state**. **AWS final**, sin apply: bootstrap
intacto, locks ausentes, bucket de medios correcto y plan normal **0/0/0 con
`resource_drift = 0`**, 7/7 no-op. Gates: `tests/laboratorio` **236**, oidc **60**,
terraform_state **12**, security **88**, Terraform **16/16**, Gitleaks limpio, 0 enlaces
rotos y **0** apariciones del Account ID; backend **29 passed**, Ruff y mypy en verde.
**D-08 Resuelta (MVP)**; **`B-016-1` sigue abierto**. **No está Aprobada**: la única
aprobación válida es `approved: Task/030-Desplegar-Amazon-S3`. Sin commit, push, PR ni
merge; `Task/031` sin iniciar. Avance sin cambios, **29/41 ≈ 71 %**.
[Ficha](../tasks/TASK-030-deploy-amazon-s3.md) · [Reporte §27](../task-reports/TASK-030-report.md).

**2026-09-28 — Task/030 y ETAPA 10 En progreso.** El usuario autorizó H-030-1:
apply del plan revisado y verificación AWS de **7 altas, 0 cambios, 0 destrucciones**.
BPA **global de cuenta** y bucket, versioning, SSE-S3, ownership, TLS y tags verificados.
**H-030-4-refresh-apply completado:** aplicado solo el binario refresh-only
autorizado, infraestructura 0/0/0, nueva versión S3, lineage preservado y serial
1→2. Nuevo plan normal **exit 0, 0/0/0, resource_drift=0**, recursos/outputs no-op,
checks pass; no reescribe state y deja lock ausente. **H-030-2 migró después el
state OIDC** a su propia key: reprodujo el patrón conocido de Terraform 1.16.2 —solo
lineage y serial, con recursos, outputs y check_results idénticos— y su convergencia
salió limpia **sin refresh-only**: exit 0, 0/0/0, drift 0, ocho checks pass, sin lock
residual. `PersonalBlogGitHubOidcValidation` sigue con **cero políticas gestionadas,
cero inline y sin permissions boundary**; trust y proveedor intactos; el rol no se usó
como identidad de Terraform. Los dos bootstrap quedan validados contra S3 (§§14–15 del
reporte). **Contención del locking nativo demostrada:** dos operadores sobre la misma
key, lock confirmado por lectura y segunda operación rechazada por error de adquisición
del state lock —`PutObject` 412 `PreconditionFailed`—, una sola versión de `.tflock`
para las dos operaciones, liberación normal, state intacto y **sin force-unlock**.
**Recovery por versión demostrado** en las dos keys, incluida una versión anterior:
**0 desviaciones**, sin crear versiones nuevas y sin tocar nada autoritativo (§16).
Originales y backups intactos. **Cierre de H-030-2:** los states locales quedaron
retirados como fuentes operativas y archivados como **backups históricos inactivos**
con manifiesto y marcador, sus `local.tfbackend` retirados, el scaffolding de la
prueba de contención eliminado y **EX-028-C7 Extinguida el 2026-09-28**. S3 es la
**única** fuente operacional de ambos roots. La **custodia local** quedó alineada con
su contrato bajo `H-030-2-custodia-local`: se rectificó una afirmación propia falsa
—`bootstrap/terraform-state` **sí** tenía la ACL prometida— y se endureció lo que de
verdad heredaba lectura de `%LOCALAPPDATA%`, dejando **0 de 35** resource states
históricos y **0 de 23** evidencias de state OIDC legibles por `CodexSandboxUsers`, sin
tocar los `terraform-data` operativos. Revalidación AWS posterior completa: identidad,
locks ausentes, ambos states con 0 desviaciones y ambos planes 0/0/0 con drift 0.
**H-030-2 COMPLETO**, lo que **no** aprueba ni cierra Task/030.
**2026-09-28 — D-08 Resuelta para el MVP** (`H-030-D08-MVP`): bucket de medios **privado**,
presigned GET **dinámico** para borrador y publicado, persistencia **solo** de `object_key`,
**sin URL pública estable**, **sin CDN**, `og:image` con la imagen estática del sitio
(D-016-A), TTL **900 s**, CORS **lista vacía**, *lifecycle* 30/7 días,
`forzar_destruccion = false` y **cero servicios nuevos ni coste fijo**. **`B-016-1` queda
explícitamente ABIERTO** como limitación de producto aceptada.
**Enmienda de `Task/025` aplicada ese mismo día** (`H-030-4-root-medios`): el almacenamiento
de medios pasa a un **root propio**, `terraform-medios`, que **reutiliza** el módulo
compartido sin duplicar ningún `aws_s3_*`; el grafo de aplicación deja de administrar el
bucket y recibe **nombre y ARN por variables**, sin `terraform_remote_state`. La regla de
paridad queda **precisada**: prohíbe la divergencia, no la separación de *state ownership*
([§4.1.1](../architecture/aws-local-parity.md)).
**Apply del S3 de medios ejecutado y verificado** (`H-030-3`): 7 altas, readback correcto en
los diez puntos —BPA, `BucketOwnerEnforced`, versionado, AES256, TLS-only, *lifecycle* 30/7,
CORS ausente y tags—, y tras un `refresh-only` autorizado (`H-030-4-refresh-media-state`) la
convergencia quedó **0/0/0 con `resource_drift = 0`**, siete recursos no-op y sin lock.
**DEF-030-1 encontrado y corregido:** las URL prefirmadas de `S3Storage` fallaban contra AWS
real con 403 `SignatureDoesNotMatch` porque el estilo de direccionamiento solo se declaraba
cuando había endpoint propio, y `botocore` construía el anfitrión global mientras la firma
llevaba alcance de región. Corregido en `personal-blog-backend` bajo la **BACKEND TEST-FIRST
LAW** —matriz, RED demostrado con tres regiones, GREEN mínimo de una condición, refactor
declarado innecesario— con **1974 passed** en la suite completa contra PostgreSQL y MinIO
reales y **14/14** comprobaciones contra el bucket real, incluido presigned GET **HTTP 200**
desde el anfitrión regional y borrado que da **404 `NoSuchKey`**.
**Ciclo real del laboratorio ejecutado:** la topología de dos roots quedó demostrada —medios
primero, states separados, 8 altas, salidas inyectadas por variables, root de aplicación con
**cero** recursos S3 y 13 altas— y el camino crítico verde, `GET /health` **HTTP 200**. El
ciclo, sin embargo, **terminó con código 1**: **parada H-030-5** por **DEF-030-2** —la
enmienda de dos roots no llegó a los subcomandos `crear`, `validar`, `rollback`, `destruir` y
`recuperar`, que siguen operando sobre un solo root— y **DEF-030-3** —la aserción de identidad
del runtime compara cadenas de referencia y rompe con Docker 29.1.3 aunque el image ID
coincida exactamente—. Ninguna guarda se relajó. Teardown completo en orden inverso, ambos
states a **0 recursos** y laboratorio retirado sin residuos. Se añadió el **gate de CI que
faltaba** para `terraform-medios`. Gates: **19/19** de Terraform, **336** pruebas Python de
infra, sin secretos, **0** enlaces rotos y **0** apariciones del Account ID.
**Task/030 NO está lista para aprobación.**
Avance **29/41 ≈ 71 %**; ETAPA 09 **Completada 3/3**; ETAPA 10
**En progreso, 0/7 aprobadas**. D-06 continúa Resuelta, **D-08 Resuelta (MVP)** —el registro
pasa a **6 abiertas** y **15 resueltas**— y **EX-028-C7 Extinguida.** Sin inicio de Task/031.
[Ficha](../tasks/TASK-030-deploy-amazon-s3.md) · [Reporte](../task-reports/TASK-030-report.md).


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

**2026-09-26 — `Task/028.1-Corregir-Drift-Documental-Post-Merge` APROBADA** mediante
`approved: Task/028.1-Corregir-Drift-Documental-Post-Merge`.
Mantenimiento de gobierno documental; **no cuenta entre las 41** y **no altera el avance**, que
sigue en **28/41 ≈ 68 %** con la **ETAPA 09** en **2/3 ≈ 67 %**. Rama creada desde `main`
actualizado y limpio, SHA base `e0fa95b9ee367fc0026a15f3e0afad3c5a012c26`; solo infra.

Cierra el único drift que dejó la fusión de `Task/028`: dos casillas declaraban pendiente la
**reconfirmación postmerge** cuando su evidencia ya existía. No era un error de `Task/028` sino
un **desfase de orden**: el criterio 8 dice que esa validación no es prerrequisito de la
aprobación pero sí obligatoria antes de dar la tarea por integrada, y `Verify AWS OIDC` solo
corre en `main` por `workflow_dispatch`, así que en el instante de aprobar y fusionar la casilla
**tenía que estar abierta**.

Evidencia registrada, con fechas locales de Guatemala y los `timestamp` de GitHub en UTC:
`CI Infra` **success** en `main` (`e0fa95b`), **`Verify AWS OIDC` success** por
`workflow_dispatch` en `main` (`e0fa95b`, ejecución `36294958979`) con `GetCallerIdentity` de la
cuenta y el rol esperados, `iam:ListRoles: AccessDenied` y audiencia incorrecta rechazada, y
`CI Infra` **success** en `dev` normalizado (`ba276e3`). Queda marcado el **cuarto criterio
asociado a `Task/028`** —trust final y reconfirmación postmerge—, **séptimo** de la lista global
de criterios de salida de la etapa.

**No toma ninguna decisión arquitectónica** y **no promueve ningún ADR**; tampoco mueve ningún
contador. `ROADMAP.md` no se actualiza por estado ni avance, conforme a
[WORKFLOW §6](WORKFLOW.md): la ETAPA 09 no cambia.
[Ficha](../tasks/TASK-028.1-correct-post-merge-documentation-drift.md) ·
[Reporte](../task-reports/TASK-028.1-report.md).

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
validación.** Mantenimiento de arquitectura y gobierno, rama creada solo en infra desde
`main` actualizado y limpio. **No cuenta entre las 41 y no altera el avance**: **28/41 ≈
68 %**, **ETAPA 09 2/3 ≈ 67 %**. Propone **Amazon RDS for PostgreSQL privado** en lugar
del modelo VPS + PgBouncer ([ADR-010](../adr/ADR-010-production-postgresql-on-rds.md),
**Propuesta — pendiente de aprobación**; ADR-007 sigue **Aceptada** hasta entonces, y la
instrucción actual del usuario suspende nuevas ejecuciones del modelo VPS). `Task/029`
conserva su ID, pasa a `Task/029-Preparar-PostgreSQL-Produccion-en-RDS` y sigue
**Pendiente**. Se propone ampliar `Task/031` a red y RDS, con dependencia de `Task/030`.
Nuevas decisiones **D-22** a **D-24** propuestas; cierre por no aplicabilidad **propuesto**
para **D-16** a **D-18** y **R-41**; riesgos **R-29** a **R-42** reconciliados abajo.
**Cero recursos AWS, cero secretos, cero `apply`.** `Task/028` y `Task/028.1` no se
reabren; su reconfirmación postmerge del 2026-09-26 quedó registrada por `Task/028.1`.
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

**2026-09-27 — `Task/029-Preparar-PostgreSQL-Produccion-en-RDS` Lista para validación.**
Rama `Task/029-Preparar-PostgreSQL-Produccion-en-RDS` creada **solo en infra** desde `main`
actualizado y limpio: base `d96d5d569a673d2a0ddfae3cc9b09cfff078b837`, `HEAD == main`
verificado al crearla. **Cuenta entre las 41**, pero **el avance no se mueve hasta la
aprobación**: **28/41 ≈ 68 %**, **ETAPA 09 2/3 ≈ 67 %**.

**Decide y prepara; no provisiona. Cero recursos AWS, cero `apply`, cero `import`, cero
operaciones sobre el *state*, cero secretos generados o leídos, cero llamadas mutantes a
AWS.** `personal-blog-backend` y `personal-blog-frontend` quedan **intactos**: se
inspeccionaron en solo lectura y no hizo falta rama en ellos.

Entrega **D-22**, **D-23**, **D-24** y **D-10** como **Propuesta — pendiente de
aprobación**, más el presupuesto preliminar de **D-12** y las estimaciones que **D-11** y
**D-19** pedían, con precios y capacidades **re-verificados el 2026-09-27** contra la AWS
Price List API (publicación **2026-09-24**) y la documentación oficial. Paquete completo:
[production-postgresql-rds-decisions.md](../architecture/production-postgresql-rds-decisions.md);
runbook preparado y no ejecutado:
[rds-private-administration.md](../runbooks/rds-private-administration.md).

Decisiones propuestas: **us-east-2** *(requiere confirmación del usuario)* · PostgreSQL
**17.11**, la misma versión que local y el CI del backend · **db.t4g.micro** · **gp3 20
GiB** con *autoscaling* a 50 · **Single-AZ**, con **R-29** aceptado por escrito · 2 subnets
privadas en 2 AZ, **sin NAT** · **`verify-full`** con el bundle de la CA dentro del ZIP ·
clave KMS **gestionada por AWS** · **SSM `SecureString`**, sin migrar a Secrets Manager ·
**IAM DB auth descartada** porque exige 300–1000 MiB extra sobre 1 GiB de instancia ·
**RDS Proxy descartado** (+22.70/mes) con criterio objetivo de reincorporación ·
retención **7 días**, PITR, **RPO ≤ 15 min** y **RTO ≤ 4 h** · canal privado por **Lambda
ejecutora dedicada** serializada.

**El inventario de tráfico A–E se repitió** sobre el commit base y la **clase D quedó
vacía**: el candidato **sin NAT** es viable con el código vigente.

**Dos resultados requieren decisión del usuario y no los puede tomar el agente:**

1. **El gate de D-13 no se cumple.** El mínimo absoluto de RDS es **USD 13.98/mes** de
   costo bruto y **≈ 15.48/mes** con el resto de AWS: **3,1× el sublímite de USD 5**. **No
   existe configuración de RDS que quepa en USD 5.** El techo global de USD 20 **sí** se
   sostiene (≈ 16.48, margen ≈ 3.52). **D-13 no se cambia aquí.**
2. **El Free Plan cierra la cuenta.** Según la documentación de AWS consultada hoy, el plan
   que `Task/027` observó activo **termina a los 6 meses o al agotar los créditos, lo que
   ocurra primero, y entonces la cuenta se cierra automáticamente con pérdida de acceso a
   los recursos y a los datos**. Ningún *backup* administrado sobrevive al cierre de su
   cuenta. Se propone que el **paso a Paid Plan sea prerrequisito de `Task/031`**. Riesgo
   nuevo **R-47**.

El saldo, la elegibilidad y el vencimiento de los créditos **los verifica el usuario en
privado**: el agente no lee facturación.
[Ficha](../tasks/TASK-029-prepare-production-postgresql-rds.md) ·
[Reporte](../task-reports/TASK-029-report.md).

**2026-09-27 — `Task/029`: el usuario resolvió H-1 a H-4; la tarea sigue Lista para
validación.** Segunda ronda dentro de la misma tarea y la misma rama. **Cero recursos AWS,
cero `apply`, cero *state*, cero secretos, cero cambios en Billing y cero activación de Paid
Plan.** El avance sigue sin moverse: **28/41 ≈ 68 %**, ETAPA 09 **2/3 ≈ 67 %**.

| Punto | Decisión del usuario |
| --- | --- |
| **H-1 región** | **`us-east-2`** aceptada como región objetivo, con la justificación técnica investigada |
| **H-2 presupuesto** | Se acepta que el **costo bruto de AWS supere el sublímite de USD 5/mes** durante la etapa experimental financiada con créditos, **sin maquillar** la estimación de ≈ 15.48/mes. Formalizado como **EX-029-D13** |
| **H-3 créditos** | Verificados por el usuario: **USD 120.00**, límite **2027-03-15**, 170 días, USD, sin restricciones de servicio observadas |
| **H-4 plan de cuenta** | **No** se pasa a Paid Plan y **no** es prerrequisito de `Task/031`. Se conserva el plan gratuito; la continuidad se decide explícitamente antes del agotamiento o del **2027-03-15**, entre **A** pagar o **B** desmontar/migrar/preservar |

**EX-029-D13** suspende **solo** el sublímite AWS de **D-13**, **conserva íntegro el techo
global de USD 20/mes** —≈ 16.48 con ≈ 3.52 de margen—, vence con los créditos o el
2027-03-15, **no autoriza ningún recurso** y **no se renueva por inercia**. **D-13 sigue
Resuelta**: la excepción la acota, no la reabre. Ningún otro presupuesto sube.

**Hallazgo del cálculo: manda la fecha, no el saldo.** USD 120 a 15.48/mes durarían **7,75
meses**, pero solo quedan **5,55** hasta el límite: **caducarían ≈ USD 34 sin usar**. No hay
que optimizar para estirar el saldo, y eso **no** justifica acelerar `Task/030` ni saltarse el
gate de **D-06**. **Desembolso de AWS durante el periodo: 0.00** —el plan gratuito no genera
cargos, y el mecanismo que lo garantiza es el que **cierra la cuenta**—.

**Consecuencia de diseño obligatoria, y es lo sustantivo de esta ronda.** La opción B **no era
ejecutable**: los *backups* automáticos de RDS, los *snapshots* y el bucket de medios **viven
dentro de la cuenta y desaparecen con ella**. `Task/029` añade por eso una **vía de salida** a
**D-10**: exportación lógica por el canal privado de **D-24** —`COPY … TO STDOUT` con
`psycopg`, sin `pg_dump`— a un prefijo dedicado del bucket por el **gateway endpoint**, y
descarga por un humano autorizado a su estación, con custodia en el respaldo local de
`Task/004` (**R-12**). **Sin NAT, sin servicio nuevo y sin binario añadido.** Criterio de
salida: **`Task/040` debe restaurar desde ella** en un PostgreSQL 17.11 local; un CSV en un
bucket **no** es una salida probada.

**R-47 reformulado el mismo día:** ya no exige el cambio de plan —el usuario decidió lo
contrario—, sino que la decisión de continuidad se tome **a tiempo y con la vía de salida
probada**, con la fecha **2027-03-15** y el saldo como gate operativo de `Task/041`.

**No queda ninguna decisión humana pendiente dentro del alcance de `Task/029`.** Queda **un
dato opcional por verificar, sin efecto bloqueante**: si el **2027-03-15** es además la fecha
de finalización del plan gratuito —hipótesis por coincidencia aritmética, no hecho
verificado—, la severidad de no decidir a tiempo pasa de «empiezan los cargos» a «se cierra la
cuenta». La política elegida es correcta en su calendario en ambos casos.
[Decisiones §11](../architecture/production-postgresql-rds-decisions.md#11-decisiones-del-usuario--h-1-a-h-4-resueltas) ·
[Reporte](../task-reports/TASK-029-report.md).

**2026-09-27 — `Task/029-Preparar-PostgreSQL-Produccion-en-RDS` APROBADA** por el usuario
mediante `approved: Task/029-Preparar-PostgreSQL-Produccion-en-RDS`.

**Cierra la ETAPA 09: 3/3 = 100 %.** El avance global pasa a **29/41 ≈ 71 %** y quedan **12
tareas pendientes, de `Task/030` a `Task/041`**. Es la primera tarea canónica aprobada de la
etapa desde `Task/028` y la última de ella.

**Decisiones promovidas.** **D-22** —región, topología y capacidad—, **D-23** —TLS, KMS,
secretos y autenticación SQL—, **D-24** —canal privado de administración y migraciones— y
**D-10** —recuperación— pasan a **Resueltas**. El registro queda en **7 abiertas** —D-07,
D-08, D-11, D-12, D-19, D-20 y D-21—, **14 resueltas** y **3 cerradas por no aplicabilidad**.
**D-12 sigue abierta**: se aprueba su presupuesto **preliminar** —112 / 89 / 40 con
`pool_size=1`, `overflow=1` y RC=20— y la cierra `Task/032` **con medición**. **D-11** y
**D-19** conservan sus propietarios con la estimación de costo incorporada.

**EX-029-D13 queda Aceptada y Vigente.** Suspende **solo** el sublímite AWS de **D-13**
durante la etapa financiada con créditos; **el techo global de USD 20/mes no se modifica** y
ningún otro presupuesto sube. **D-13 sigue Resuelta**. Vence con el agotamiento de los
créditos o el **2027-03-15**, lo que ocurra primero, **no se renueva por inercia** y **no
autoriza ningún recurso**.

**Documentos que pasan a Vigente:**
[production-postgresql-rds-decisions.md](../architecture/production-postgresql-rds-decisions.md)
y el runbook [rds-private-administration.md](../runbooks/rds-private-administration.md), este
último **Vigente pero no ejecutado**: no existen RDS ni ejecutor. **ADR-010 no se modifica**
—sigue **Aceptada**— y **no se creó ningún ADR nuevo**: `Task/029` la instancia, no la
reemplaza.

**La aprobación no crea recursos.** Cada uno sigue exigiendo su tarea propietaria y la
autorización explícita del usuario. **El gate de D-06 sigue siendo el primero** y es de
`Task/030`; **EX-028-C7 no se extiende**.

**Compromisos con fecha que esta aprobación deja vivos:** la **vía de salida** de D-10 debe
estar **probada por `Task/040`** —un CSV en un bucket no es una salida probada—, y la decisión
de continuidad **A pagar / B desmontar** debe tomarse **antes del agotamiento del crédito o
del 2027-03-15**, con `Task/041` como gate (**R-47**, **Abierto**). Los riesgos **R-29** a
**R-35**, **R-38** a **R-40**, **R-42**, **R-12**, **R-43** y **R-44** siguen **abiertos** con
su tramo de diseño entregado; el recuento se mantiene en **48**.

`Task/030-Desplegar-Amazon-S3` queda como **próxima tarea, Pendiente y no iniciada**.
[Ficha](../tasks/TASK-029-prepare-production-postgresql-rds.md) ·
[Reporte](../task-reports/TASK-029-report.md) ·
[Decisiones](../architecture/production-postgresql-rds-decisions.md).

**2026-09-28 — `Task/029.1-Corregir-Drift-Documental-Post-Merge` Lista para validación.**
Mantenimiento documental creado desde `main` limpio en `ce53ec9`, **solo en infra y solo bajo
`docs/`**. **No cuenta entre las 41 y no altera el avance**: sigue en **29/41 ≈ 71 %** y ETAPA
09 en **3/3**. **`Task/029` no se reabre**: no se toca ninguna decisión —**D-10**, **D-22**,
**D-23**, **D-24**, **EX-029-D13**— ni el contenido sustantivo de **R-47**, que conserva
severidad **Alta** y sigue **Abierto**.

La auditoría encontró **nueve** afirmaciones invalidadas, no una:

1. La frase de Git ya identificada en el reporte de `Task/029` —«sin commit, sin push, sin PR,
   sin merge»—, sustituida por una **§13.1** que distingue **pre-aprobación** y
   **post-aprobación** con los SHA reales, **sin borrar la afirmación original**.
2. **Tres cifras de gates que se contradecían entre sí**: la ficha declaraba **497** en un sitio
   y **526** en otro, y el reporte **526**. Se fijan en **530**, que es lo que el gate de cierre
   midió de verdad y lo que registra el mensaje del commit `a3de55d`. **No** se usa el número
   nuevo del árbol: falsearía lo que aquella tarea comprobó.
3. **Cuatro estados que seguían diciendo «Propuesta»** tras la aprobación —la nota de aporte a
   la tabla de riesgos, el intro de **R-47**, la *Vista rápida* y la fila del ROADMAP—, alineados
   con lo que [open-decisions.md](../architecture/open-decisions.md) ya declaraba: **Resueltas**,
   con **D-12** aún abierta.

Auditoría **A = 36 · B = 4 · C = 9 → 0**. El primer barrido buscaba `sin PR` como subcadena y
capturaba «sin **Pro**xy» y «sin **pro**visionar»; con límite de palabra las apariciones en
contexto de `Task/029` pasaron de **414 a 48**. **Historia ajena intacta**: ni una línea de
`Task/028`, `Task/028.2`, `Task/005.3` o `Task/001`.

Gates: `git diff --check`, UTF-8/LF/controles/BOM, **1.867 enlaces en todo `docs/` con 0
rotos**, grafo sin ciclos, Gitleaks 8.30.1 sin hallazgos, `terraform/` sin cambios y
backend/frontend intactos. Los **13 encabezados duplicados** detectados son **preexistentes en
`main`** —10 en este archivo, 2 en `TASK-024-report.md`, 1 en `open-decisions.md`—, ninguno en
los archivos de esta tarea y **fuera de su alcance**.

**Cero AWS, cero Terraform, cero `apply`, *state* intacto, cero secretos y Billing sin tocar.**
`Task/030` sigue **Pendiente y no iniciada**.
[Ficha](../tasks/TASK-029.1-correct-post-merge-documentation-drift.md) ·
[Reporte](../task-reports/TASK-029.1-report.md).

**2026-09-28 — `Task/029.1-Corregir-Drift-Documental-Post-Merge` APROBADA** por el usuario
mediante `approved: Task/029.1-Corregir-Drift-Documental-Post-Merge`.

**Mantenimiento documental: no cuenta entre las 41 y no altera el avance.** Sigue en **29/41
≈ 71 %** y ETAPA 09 en **3/3**. **Ninguna decisión se tocó** —**D-10**, **D-22**, **D-23**,
**D-24** y **EX-029-D13** intactas— y **R-47** conserva severidad **Alta**, estado **Abierto** y
su mitigación sin cambios: solo se desambiguó la fecha de alta.

**Nueve correcciones en cuatro archivos**, preservando la historia en todos los casos:

1. La frase de Git del reporte de `Task/029` pasa a una **§13.1** con dos fases —pre-aprobación
   sin commit ni PR; post-aprobación con `d98c03c`, `a3de55d`, `affacaa`, PR #53, `ce53ec9` y
   `076b2f5`—, **sin borrar la afirmación original**.
2. **Cuatro cifras de gates** que se contradecían: **497** y **526** en la ficha y **526** en el
   reporte quedan en **530**, la que midió el gate de cierre de `Task/029`; y el propio reporte
   de `Task/029.1` pasa de **5** a **6 archivos (4 modificados + 2 nuevos)**, porque el 5 venía
   de una ejecución anterior a la creación de ese mismo archivo. Esta última la detectó **el
   usuario** en la revisión.
3. **Cuatro estados que seguían diciendo «Propuesta»** tras la aprobación —nota de aporte a la
   tabla de riesgos, intro de **R-47**, *Vista rápida* y fila del ROADMAP—, alineados con lo que
   [open-decisions.md](../architecture/open-decisions.md) ya declaraba: **Resueltas**, con
   **D-12** aún abierta.

Auditoría **A = 36 · B = 4 · C = 9 → 0**, verificada con asertos explícitos y contrapruebas de
que la historia sigue presente. **Historia ajena intacta**: de las 24 apariciones de «5
archivos» en `docs/`, **23 son de otras tareas** y no se tocaron.

**Regla de método que deja esta tarea:** tres cifras de gate derivaron en esta cadena —497, 526
y 5— siempre por la misma causa, **anotar el resultado antes de cerrar el entregable**. Las
cifras de gates se escriben en la **última** ejecución y con su desglose verificable
([reporte §5.2](../task-reports/TASK-029.1-report.md)).

Gates en verde sobre el estado definitivo: `git diff --check`, UTF-8/LF/controles/BOM en **6
archivos**, **1.867 enlaces en todo `docs/` con 0 rotos**, grafo sin ciclos y Gitleaks 8.30.1 sin
hallazgos. Los **13 encabezados duplicados** son **preexistentes en `main`** y quedan fuera de
alcance. **Cero AWS, cero Terraform, cero `apply`, *state* intacto, cero secretos y Billing sin
tocar.** `Task/030` sigue **Pendiente y no iniciada**.
[Ficha](../tasks/TASK-029.1-correct-post-merge-documentation-drift.md) ·
[Reporte](../task-reports/TASK-029.1-report.md).

Lo siguiente conserva el registro fechado de Task/027 + Task/027.1; no describe
el estado vivo de Git/GitHub.

**Registro histórico del 2026-09-21:** **entrega consolidada en `Task/027`**; **addendum Floci de
`Task/027.1-Corregir-Regresion-S09-MinIO` APROBADO** por el usuario mediante
`approved: Task/027.1-Corregir-Regresion-S09-MinIO`. Sus decisiones pasan a **Aceptadas y
Vigentes**, **sin ADR nuevo**. La primera aprobación del 2026-09-20 corresponde al alcance
MinIO; se conserva como historia, junto con su publicación y los commits anteriores.

Floci **2.1.0**, solo laboratorio local: baseline **70 → 2**, **68 retiradas, 0 añadidas**;
**H-025-1 cerrada técnicamente** (etiquetas persistidas, segundo plan **exit 0**),
**H-025-6 abierta con dos identidades exactas**. Parser API Gateway corregido y reenvío
DNS externo bloqueado desde Lambda real. **240 pruebas**; S-09 completo: **126 exactas,
0 nuevas**. MinIO **99/99**, mismo OCI/GHCR; BuildKit de `df3ba33` intacto.

**Avance vigente: 27/41 ≈ 66 %. Task/027 Aprobada; Stage09 / ETAPA 09: 1/3 ≈ 33 %, En
progreso.** `Task/027.1` es mantenimiento y no cuenta entre las 41. `Task/028` permanece
**Pendiente, no iniciada**. El avance depende de la aprobación humana, no de qué rama
contenga los documentos ni de la fusión de un PR. **26/41** solo describe el cierre
histórico de `Task/026` y el `main` anterior a la aprobación de `Task/027`.

**Observado el 2026-09-21:** el usuario cerró sin merge los
[PR #47](https://github.com/jeffersondavila/personal-blog-infra/pull/47) y
[PR #48](https://github.com/jeffersondavila/personal-blog-infra/pull/48), con `closedAt`
`2026-09-21T02:38:32Z` y `2026-09-21T02:38:38Z`, respectivamente, y `mergedAt=null`
en ambos. El cierre ocurrió el 2026-09-20 en Guatemala. Es un hecho histórico;
Git/GitHub son la fuente viva de ramas, PR y checks.

**Fase ejecutada el 2026-09-21:** tras la aprobación del addendum se crearon sus
commits sobre `df3ba33` y se publicó la rama `Task/027.1`, que quedó en `39b6d59`,
deteniéndose sin PR y sin integrarla en `dev`. **Con la autorización posterior del
usuario, esa rama quedó consolidada dentro de
`Task/027-Configurar-Cuentas-y-Presupuestos` mediante `merge --no-ff`**, conservando
su historial completo: sin *squash*, sin *rebase* y sin *cherry-pick* selectivo.
`Task/027` es ahora la **única rama de entrega** y el destino del **único PR nuevo**
`Task/027 → main`; su número y URL se consultan en GitHub, no en este documento. Los
[PR #47](https://github.com/jeffersondavila/personal-blog-infra/pull/47) y
[PR #48](https://github.com/jeffersondavila/personal-blog-infra/pull/48) siguen
**cerrados sin merge** y **no representan la entrega final**. `dev` no se modifica en
esta fase y **solo el usuario fusiona hacia `main`**.

[Evidencia y limitaciones](../task-reports/TASK-027.1-report.md#14-addendum-floci--regresión-s-09-descubierta-durante-el-cierre-de-task0271).

---

Riesgo nuevo **H-028-1** (2026-09-25): `CI Infra` no puede construir la imagen de
MinIO porque el digest fijado dejó de estar públicamente accesible en las ubicaciones
oficiales comprobadas; ajeno a Task/028 y con propietario en el área de imágenes.
**Resuelto el 2026-09-26** (espejo privado byte a byte que preserva el digest).

Riesgos vivos de Task/028: pérdida/duplicación del estado temporal, proveedor
compartido, sesiones ya emitidas, políticas de recursos fuera del inventario y main
sin protección. EX-028-C7 quedó **Extinguida el 2026-09-28** en Task/030 H-030-2,
antes de cualquier apply de aplicación, de modo que su revisión a 30 días queda sin
objeto; permisos backend/Terraform en Task/038/039 y validación en Task/040.
Ninguna prueba local acredita federación ni autorización real.

## Vista rápida

| Campo | Valor |
| --- | --- |
| **Tarea en ejecución** | `Task/034-Desplegar-Cloudflare-Pages` — **En progreso**. Implementación offline terminada. Publicación en Cloudflare autorizada con condiciones; AWS, no. [Ficha](../tasks/TASK-034-deploy-cloudflare-pages.md) · [Diseño](../architecture/task034-cloudflare-pages-design.md) |
| **Deuda de índice urllib3** | **DT-030-URLLIB3 — abierta**. Fecha global congelada, excepción temporal por paquete con `--exclude-newer-package` y `--upgrade-package`. Propietario: mantenimiento de dependencias del backend. Retirar cuando la fecha global admita naturalmente urllib3 **2.8.0 o superior compatible**, con ambos locks reproducibles sin la excepción y gates existentes en verde. [Criterio completo](../architecture/non-functional-requirements.md#71-deuda-viva-dt-030-urllib3). |
| **Etapa actual** | **ETAPA 10 — Despliegue Cloud — En progreso, 4/7 aprobadas (≈ 57 %)** tras `Task/033`. ETAPA 09 **Completada 3/3** por Task/029. |
| **Mantenimiento anterior (historia)** | Task/027.1 aprobado el 2026-09-21; consolidación en Task/027 y cierre postmerge comunicados por el usuario. No cuenta entre las 41. Git/GitHub son la fuente viva. |
| **Tarea anterior** | `Task/026-Runbooks-de-Despliegue` quedó **Aprobada** el 2026-09-15 y cerrada post-merge; `Task/026.1` corrigió dos frases transitorias y también quedó cerrada post-merge sin contar en las 41. ETAPA 08 permanece **Completada (4/4, 100 %)**. Los cinco runbooks están Vigentes; el modo `production` sigue bloqueado, el bucket de estado no existe y toda evidencia de Floci sigue siendo hipótesis local. [Ficha](../tasks/TASK-026-deployment-runbooks.md) · [Reporte](../task-reports/TASK-026-report.md) |
| **Task/026 (historia)** | **Registro del 2026-09-15:** **`Task/026-Runbooks-de-Despliegue` — Aprobada** el 2026-09-15 mediante `approved: Task/026-Runbooks-de-Despliegue`; en aquella fecha `Task/027` aún estaba pendiente; fue aprobada después, el 2026-09-17. Rama creada sólo en infra desde `main` actualizado y limpio, SHA base `940a531827602ae04db37ddc5b15b5722500cc37`; backend y frontend en solo lectura, sin rama. Entrega cinco runbooks, destino explícito, binding de Floci fail-closed, planes humanos ligados a SHA-256, inspección `boto3` desde el ZIP y drift controlado. Ciclo real ejecutado contra el laboratorio: **21 recursos creados**, `GET /health` **200**, drift introducido y reconciliado, **dos `destroy`** con ausencia verificada por API y reconstrucción intermedia; **0 residuos Docker** al terminar. **202/202** pruebas y gates estáticos en verde, incluidos Compose, enlaces Markdown y **Gitleaks 8.30.1 en 0 hallazgos**. Dos defectos propios encontrados durante la ejecución real y corregidos con regresión: **DEF-026-1** (`botocore` no podía leer `endpoints.json` importando desde el ZIP) y **DEF-026-2** (la política IAM aparecía como actualización dependiente al recrear el SSM). **Rollback NO ejecutado: precondición ausente**, registrado sin fingir éxito y convertido en deuda con propietario. **Cero AWS real.** **APROBADA:** sus decisiones **D-026-A** a **D-026-J** pasan a **Aceptadas y Vigentes** sin ADR nuevo, los cinco runbooks pasan a **Vigentes**, y **el avance pasa de 25/41 ≈ 61 % a 26/41 ≈ 63 %**, completando la **ETAPA 08**. [Ficha](../tasks/TASK-026-deployment-runbooks.md) · [Reporte](../task-reports/TASK-026-report.md) |
| **Antecedente: `Task/024`** | `Task/024-Artefacto-ZIP-Lambda` quedó **Aprobada** el 2026-09-13. Ramas creadas **desde `main`** en **backend** (`8795ac7…`) e **infra** (`7397eca…`); **frontend en solo lectura, sin rama**. Entrega el **artefacto ZIP de despliegue**: `scripts/empaquetar_lambda.py` instala las dependencias **dentro de la imagen oficial del runtime de Lambda para Python 3.12, `linux/amd64`, fijada por digest** —el backend se desarrolla en Windows y **13** de sus **41** distribuciones de ejecución traen binarios nativos— con `--require-hashes`, `--only-binary=:all:` y `--no-compile`. **Reproducibilidad demostrada byte a byte:** dos construcciones independientes dieron el mismo SHA-256 `6580410109207f33…`, **43 288 578 bytes** comprimidos (41,28 MiB) y **114 086 988** descomprimidos (108,80 MiB), **3 975** entradas y **41/41** distribuciones de ejecución sin ninguna de las **20** de desarrollo. El *handler* respondió **200** a `GET /health` **ejecutado desde el ZIP** en un proceso Linux `-I -S -W error`, sin árbol de fuentes, sin `site-packages`, sin `.env` y sin credenciales; Argon2, Pillow y el driver binario de PostgreSQL **ejercitados**, y **tres controles negativos** de aislamiento. **49 pruebas nuevas** —48 pasan en Windows, 1 se omite—; suite **1965 passed, 3 skipped**. **0 dependencias nuevas.** **Con su aprobación el avance pasó de 23/41 ≈ 56 % a 24/41 ≈ 59 %.** [Ficha](../tasks/TASK-024-lambda-zip-artifact.md) · [Reporte](../task-reports/TASK-024-report.md) |
| **Antecedente de la tarea actual** | `Task/023-Compatibilidad-FastAPI-Lambda` quedó **Aprobada** el 2026-09-13. Abrió la ETAPA 08. Ramas creadas **desde `main`** en **backend** (`e0e3c08…`) e **infra** (`f8a64b4…`); **frontend en solo lectura, sin rama**. Entrega el adaptador FastAPI ↔ Lambda / API Gateway HTTP API v2 como **un solo archivo** (`app/lambda_handler.py`) más una línea de `pyproject.toml`: `app/main.py`, el `Dockerfile` y el Compose **no cambian**, y `uvicorn app.main:app` sigue siendo el entrypoint local. **T-04 Satisfecho técnicamente** —dos guardas recorren `app/` con `ast` y fallan si el adaptador se filtra—; **P-06 revalidado**, no reinventado. `lifespan="off"` decidido tras verificar la fuente de la versión **fijada** con su digest comprobado contra PyPI, y protegido por tres capas. **42 pruebas nuevas**; suite **1918 passed, 1 skipped** con PostgreSQL y MinIO reales, incluida la **sesión administrativa real** recorrida a través del handler. **1 dependencia nueva** autorizada, `mangum==0.22.0`, sin transitivas nuevas y sin mover `--exclude-newer`. **Con su aprobación el avance pasó de 22/41 ≈ 54 % a 23/41 ≈ 56 %.** *(Hasta `Task/024` esta celda cerraba con «Avance sin cambios: 22/41 ≈ 54 %», cierto solo durante su fase previa a la aprobación: D-024-3.)* [Ficha](../tasks/TASK-023-fastapi-lambda-compatibility.md) · [Reporte](../task-reports/TASK-023-report.md) |
| **Antecedente anterior** | `Task/022-Validacion-Local-Production-Like` quedó **Aprobada** el 2026-09-12. Ramas Task creadas desde `main` en **backend** (`4a36bb5…`) e **infra** (`184c833…`); **frontend validado en solo lectura, sin modificaciones**. Entrega la **semilla local** —el `Administrator` y el `Profile` que la base local nunca tuvo— con TDD completo, y **siete defectos de los runbooks** que solo una reconstrucción real podía destapar, todos corregidos y revalidados. Suite final backend: **Windows 1875 passed, 1 skipped; CI Linux 1876 passed**, tras resolver **H-8** durante la integración CI aprobada; **704** pruebas de frontend en verde; **0 dependencias nuevas**. [Ficha](../tasks/TASK-022-local-production-like-validation.md) · [Reporte](../task-reports/TASK-022-report.md) |
| **Task/028 — aprobación histórica** | **`Task/028-GitHub-OIDC-AWS`** — **Aprobada** el 2026-09-26 mediante `approved: Task/028-GitHub-OIDC-AWS`. El avance pasa a **28 de 41 — ≈ 68 %** y la **ETAPA 09** a **2 de 3 — ≈ 67 %**. **D-028-A a D-028-C Aceptadas y Vigentes**, sin ADR nuevo; **EX-028-C7 cerrada** con custodia externa cifrada y recuperación verificada de extremo a extremo; runbook `github-oidc-bootstrap.md` **Vigente**. Federación OIDC real contra AWS: rol `PersonalBlogGitHubOidcValidation` con **cero políticas gestionadas y cero inline**, trust exclusiva de `main` verificada contra IAM, `AccessDenied` e `InvalidIdentityToken` exactos, y segunda publicación premerge con JWT nuevo desde la rama Task también **denegada como se esperaba**. **Cero access keys permanentes y cero uso de root.** **H-028-1 cerrada**: `minio/minio` dejó de estar públicamente accesible en las ubicaciones oficiales comprobadas y se resolvió con un espejo **privado** que republica los bytes del manifiesto y conserva el digest, con un **secreto de repositorio** como único límite que GitHub impone frente a forks. **H-028-2 cerrada**: `CVE-2026-84445` era **alcanzable** —no solo presente— y se **corrigió**, no se aceptó: Portainer a **2.45.1 LTS** en configuración **y en runtime**, y `minio` y `mc` **reconstruidos** con `grpc v1.83.2` en un derivado de identidad nueva `sha256:247a1cd3…f80702`, **publicado y en consumo**, con el residual aceptado de MinIO de **99 a 10, 89 resueltos y 0 identidades nuevas**. La identidad de Task/027.1 se conserva por digest, sin mover etiquetas. **La reconfirmación postmerge sigue abierta** y nunca fue prerrequisito; el rol **no acredita despliegue** |
| **Tarea canónica aprobada anterior** | **`Task/027-Configurar-Cuentas-y-Presupuestos`** — **Aprobada** el 2026-09-17 mediante `approved: Task/027-Configurar-Cuentas-y-Presupuestos`. El avance pasa a **27 de 41 — ≈ 66 %** y la **ETAPA 09** queda **En progreso, 1 de 3 — ≈ 33 %**. **D-13 resuelta** y D-027-A a D-027-E **Aceptadas y Vigentes**, sin ADR nuevo. AWS Free Plan/créditos y Cloudflare Free conservados; presupuesto y cuatro alertas verificados; par CAD 1/1 conservado sin cambios. Cero access keys, Organizations, Identity Center, SNS, Budget Actions y recursos de aplicación atribuibles a la tarea; sesiones AWS cerradas |
| **Task/026 — historia del main de origen (2026-09-15)** | **`Task/026-Runbooks-de-Despliegue`** — **Aprobada** el 2026-09-15 por el usuario mediante `approved: Task/026-Runbooks-de-Despliegue`. Con ella el avance pasa a **26 de 41 — 63 %** y la **ETAPA 08** queda **Completada, 4 de 4 — 100 %**. **D-026-A** a **D-026-J** pasan a **Aceptadas y Vigentes**, sin ADR nuevo; los cinco runbooks de despliegue pasan a **Vigentes**. **El rollback real sigue sin ejecutarse** —no existe versión desplegable anterior distinta— y queda como deuda **DT-026-1**, no como evidencia. **D-11**, **D-12** y **H-023-3** siguen **abiertos** |
| **Tarea canónica aprobada anterior** | **`Task/026-Runbooks-de-Despliegue`** — **Aprobada** el 2026-09-15 por el usuario mediante `approved: Task/026-Runbooks-de-Despliegue`. Con ella el avance pasó a **26 de 41 — 63 %** y la **ETAPA 08** quedó **Completada, 4 de 4 — 100 %**. **D-026-A** a **D-026-J** pasaron a **Aceptadas y Vigentes**, sin ADR nuevo; los cinco runbooks de despliegue pasaron a **Vigentes**. **El rollback real sigue sin ejecutarse** —no existe versión desplegable anterior distinta— y queda como deuda **DT-026-1**, no como evidencia. **D-11**, **D-12** y **H-023-3** siguen **abiertos** |
| **Tarea canónica aprobada anterior** | **`Task/025-Terraform-Cloud`** — **Aprobada** el 2026-09-14 mediante `approved: Task/025-Terraform-Cloud`. Llevó el avance a **25 de 41 — 61 %** y la **ETAPA 08** a **3 de 4 — 75 %**. **D-06 RESUELTA**; **D-11**, **D-12** y **D-13** estaban abiertas en esa fecha; D-13 se resolvió con Task/027. Las decisiones de la tarea pasan a **Aceptadas y Vigentes**, sin ADR nuevo. **La aprobación original de Task/025 incluyó dos excepciones humanas:** H-025-1 (criterio 7 no literal en 2.0.1) y 79 identidades de S-09 (H-025-6/H-025-7). El addendum 027.1 cierra técnicamente H-025-1 y reduce H-025-6 a dos identidades; requiere nueva aprobación. H-025-7 conserva sus nueve riesgos y condiciones de revisión. **Nada de lo observado en el emulador es hecho de AWS real:** sigue siendo hipótesis hasta la ETAPA 10 (ADR-006, límite 5) |
| **Tarea canónica aprobada anterior** | **`Task/024-Artefacto-ZIP-Lambda`** — **Aprobada** el 2026-09-13 por el usuario mediante `approved: Task/024-Artefacto-ZIP-Lambda`. Con ella el avance pasa a **24 de 41 — 59 %** y la **ETAPA 08** queda **En progreso, 2 de 4 — 50 %**. **No completa la etapa.** **T-04 Satisfecho y Vigente**, **P-06 conservado**; **P-07** recibe la evidencia del tramo de artefacto y deja el arranque real para `Task/032`. **D-12** sigue **ABIERTA** y **H-023-3** sigue **abierto y no diagnosticado**. **D-024-A a D-024-K Aceptadas y Vigentes**, sin ADR nuevo |
| **Tarea canónica aprobada previa** | **`Task/023-Compatibilidad-FastAPI-Lambda`** — **Aprobada** el 2026-09-13 por el usuario mediante `approved: Task/023-Compatibilidad-FastAPI-Lambda`. Con ella el avance pasó a **23 de 41 — 56 %** y la **ETAPA 08** quedó **En progreso, 1 de 4 — 25 %** *en esa fecha*. **No completa la etapa.** **T-04 Satisfecho y Vigente**, **P-06 revalidado/conservado**, **P-07 no tocado**. **H-023-3** sigue **abierto y no diagnosticado** |
| **Tarea canónica aprobada precedente** | **`Task/022-Validacion-Local-Production-Like`** — **Aprobada** el 2026-09-12 por el usuario. Con ella la **ETAPA 07 quedó Completada** y el avance pasó a **22 de 41 — 54 %** |
| **Resultado histórico de `Task/021`, aprobada el 2026-09-12** | **Aprobada** mediante `approved: Task/021-CI-Infraestructura`. Workflow `CI Infra` en cada `push` y `pull_request`, un job en `ubuntu-24.04` que valida Compose con sus **7** servicios y **26** variables, las dos familias de scripts, el historial completo de secretos con Gitleaks 8.30.1 y el gate **S-09** con **baseline exacto de riesgo aceptado** para las imágenes de terceros fijadas por digest. MinIO se toma de **Quay** con el mismo release y el **mismo digest** `sha256:14cea…`, tras demostrar byte a byte que el contenido OCI es idéntico. *Observado el 2026-09-12 UTC:* la ejecución **34670245277**, por `push` sobre `a3434eb`, concluyó **`success`** en **42 s** con **19 de 19** pasos, **116** identidades exactas, **0** hallazgos fuera del baseline y **0** secretos en los logs. **S-09 infraestructura** satisfecho técnicamente por ese gate; **el residual de MinIO no se resolvió**: son **100** hallazgos aceptados temporalmente bajo **R-018-3**, que sigue **ABIERTO**. Detalle en el [reporte](../task-reports/TASK-021-report.md). Cuenta en el avance: **21 de 41** |
| **Tarea aprobada anterior a `Task/021`** | `Task/020-CI-Backend` — **Aprobada** el 2026-09-10 mediante `approved: Task/020-CI-Backend`. Workflow `CI Backend` en cada `push` y `pull_request`, un job secuencial en `ubuntu-24.04` con Python 3.12.14, PostgreSQL y MinIO efímeros del runner, migraciones sobre el motor real, suite completa con `-W error` y escaneo de imagen *fail-closed*. **R-14 cerrado**: dos *locks* transitivos con hashes, instalación `--require-hashes` y detección de desfase. *Observado el 2026-09-10:* cuatro ejecuciones `push` en **`success`**, la última **34488083060** en **295 s** con **1855** pruebas, **0** omitidas y **0** vulnerabilidades accionables. El baseline destapó y corrigió dos defectos reales preexistentes: la regresión de `anyio` y tres vulnerabilidades de `httpx2`. **S-09 backend** satisfecho; *en esa fecha* **S-09 global** seguía abierto a falta de `Task/021`, aprobada después. Detalle en el [reporte](../task-reports/TASK-020-report.md). Llevó el avance a **20 de 41** |
| **Tarea aprobada anterior a `Task/020`** | `Task/019-CI-Frontend` — **Aprobada** el 2026-09-08 mediante `approved: Task/019-CI-Frontend`. Automatización de los gates canónicos del frontend —formato, lint, tipos, build, pruebas— y de su porción de **S-09** mediante `npm ci` con lockfile reproducible y `npm audit` del árbol completo. *Observado el 2026-09-08 (Guatemala) / 2026-09-09 UTC:* la ejecución de GitHub Actions **34305529115**, disparada por `push`, concluyó **`success`** en **79 s** con **704** pruebas en **75** archivos y **0** vulnerabilidades. Advertencia heredada del futuro cargador nativo de Vite corregida con regresión permanente. **0 dependencias nuevas**. Detalle en el [reporte](../task-reports/TASK-019-report.md). Cuenta en el avance: **19 de 41** |
| **Tarea aprobada anterior a `Task/019`** | `Task/018-Endurecimiento-de-Seguridad` — **Aprobada** el 2026-09-08 por el usuario mediante `approved: Task/018-Endurecimiento-de-Seguridad`. Mínimo privilegio en PostgreSQL y MinIO; cabeceras y CORS por superficie; **E-06 cerrado sin JavaScript**; errores opacos, redacción y subidas endurecidas. **1854** pruebas de backend y **703** de frontend en verde; **0 dependencias nuevas**. Riesgos residuales declarados en el [reporte](../task-reports/TASK-018-report.md). Cuenta en el avance: **18 de 41** |
| **Tarea aprobada anterior a `Task/018`** | `Task/017-Observabilidad-Local` — **Aprobada** mediante `approved: Task/017-Observabilidad-Local`. Correlation ID `X-Request-ID` de extremo a extremo —respuesta, todas las líneas de log de la petición y `audit_events.request_id`—, `GET /ready` con sonda real de PostgreSQL y almacenamiento bajo **presupuesto total** por debajo del `timeout` del proxy, redacción automática de secretos en el log (cierra el plano local de **R-36**) y `healthCheck` de Traefik en `/ready` conservando `/health` como liveness de Docker. **1808** pruebas de backend en verde y **1** omitida (estructural de Windows), con `-W error`. **0 dependencias nuevas**. **O-07** quedó verificado por Docker por el agente; la comprobación en la **interfaz de Portainer** la cubre la aprobación del usuario, y así consta (reporte §22). Detalle en el [reporte](../task-reports/TASK-017-report.md). Cuenta en el avance: **17 de 41** |
| **Tarea aprobada anterior a `Task/017`** | `Task/016-SEO-Accesibilidad-y-Rendimiento` — **Aprobada** mediante `approved: Task/016-SEO-Accesibilidad-y-Rendimiento`. **E-02**, **E-04**, **E-05**, **E-07**, **E-08** cumplidos; **E-03 NO cerrado** y **E-06 parcial**, ambos con su motivo medido. **688** pruebas de frontend y **1631** de backend en verde. **0 dependencias nuevas**. Detalle en el [reporte](../task-reports/TASK-016-report.md). Cuenta en el avance: **16 de 41** |
| **Tarea aprobada anterior a `Task/016`** | `Task/015-Panel-Administrativo` — **Aprobada** el 2026-09-05. **18 superficies**, dashboard completo, sesión administrativa, editor Markdown y medios. **600 pruebas**, cero dependencias nuevas. **D-04 resuelta**; completa ETAPA 04 |
| **Tarea aprobada anterior** | `Task/014-Sitio-Publico` — **Aprobada** el 2026-09-05 por jeffersondavila. **Doce superficies** del sitio público sobre el sistema de diseño y los diez recursos públicos del API, con estados de carga, vacío, error y `404`; estado del listado en la URL; imágenes solo por `access_url` con `alt_text`; **Markdown sanitizado** (ADR-005) en un pipeline único reutilizable por `Task/015`; videos con **lista cerrada** `youtube`/`vimeo` y *fail-closed*; enlaces externos seguros. Asume **A-02** y **A-04**, continúa **A-01**. **440 pruebas** en verde y **dos** dependencias nuevas autorizadas |
| **Tarea aprobada previa** | `Task/012-API-Administrativa` — **Aprobada** el 2026-09-03 por jeffersondavila. Las **23 rutas administrativas** del contrato, validación de publicación por tipo, *slug* estable, transiciones seguras ante concurrencia, **escritura y exigencia del texto alternativo donde se usa la imagen** y auditoría de once acciones nuevas. **Completa la ETAPA 03** |
| **Tarea aprobada de la ETAPA 03** | `Task/011-Autenticacion-Administrativa` — **Aprobada** el 2026-09-01. Los **tres** endpoints de autenticación, **Argon2id**, sesión opaca *server-side*, bloqueo de cuenta seguro ante concurrencia, límite de tasa en PostgreSQL y auditoría sin secretos. Cierra **D-15**, **D-02** y **D-09** |
| **Tarea aprobada anterior de la ETAPA 03** | `Task/010-Almacenamiento-Compatible-S3` — **Aprobada** el 2026-08-28. Interfaz `ObjectStorage` con **dos implementaciones reales** que superan la misma suite de contrato, gestión de imágenes y miniaturas, y cierre de **D-009-O** |
| **Mantenimiento aprobado anterior** | `Task/004.2-Corregir-Drift-Documental-Post-Merge` — **Aprobada** el 2026-09-06 por jeffersondavila. Aplica el **criterio 12** al contenido durable que dejó `Task/004.1`: cuatro afirmaciones sobre el pull request estaban escritas **en presente** y dejaron de ser ciertas al fusionarse. Se convierten en hechos históricos fechados, sin eliminar evidencia, y se añade la observación fechada de la fusión y la normalización. **No cuenta en las 41 tareas** ni altera el avance |
| **Primera aprobación de Task/027.1 — historia** | El usuario aprobó el alcance MinIO el **2026-09-20** mediante `approved: Task/027.1-Corregir-Regresion-S09-MinIO`. MinIO fue publicado y verificado el **2026-09-19**, sin reconstruir el OCI; residual **99/99**, `amqp091-go v1.13.0`, atestado nominal y tolerancia cero de PostgreSQL/Traefik intactos. El cierre original publicó commits y creó el PR #48; su cierre posterior sin merge queda fechado en la cabecera. El código correspondiente esencial fue versionado; SBOM/procedencia junto al paquete siguen pendientes. **El addendum Floci posterior requiere nueva aprobación.** [Ficha](../tasks/TASK-027.1-fix-s09-minio-regression.md) · [Reporte](../task-reports/TASK-027.1-report.md). |
| **Mantenimiento aprobado anterior a `Task/027.1`** | `Task/020.3-Corregir-Registro-MinIO-CI-Backend` — **Aprobada** el 2026-09-12 por el usuario mediante `approved: Task/020.3-Corregir-Registro-MinIO-CI-Backend`. Restauró la reproducibilidad de **CI Backend**: MinIO pasa a **Quay** con el mismo release y digest, y la etapa `runtime` del Dockerfile aplica las actualizaciones de seguridad de Debian que resuelven **B-020.3-C** —12 hallazgos accionables (9 HIGH, 3 CRITICAL) que el repositorio no introdujo—. Evidencia: [CI Backend 34719123905](https://github.com/jeffersondavila/personal-blog-backend/actions/runs/34719123905), **completed/success**, 25/25 pasos, **1855** pruebas, gate Trivy accionable **0**; y [CI Infra 34722681706](https://github.com/jeffersondavila/personal-blog-infra/actions/runs/34722681706), **completed/success**, 19/19 pasos. **D-020.3-A/B/C resueltas.** Con ella la **ETAPA 06 queda Completada**. **No cuenta en las 41 tareas** ni alteró el avance, que *en esa fecha* era **21/41 — 51 %**. [Reporte](../task-reports/TASK-020.3-report.md) |
| **Mantenimiento aprobado anterior a `Task/020.3`** | `Task/020.2-Corregir-Autodescripcion-Obsoleta-de-Task020.1` — **Aprobada** el 2026-09-10 por el usuario mediante `approved: Task/020.2-Corregir-Autodescripcion-Obsoleta-de-Task020.1`. Corrige el único residual **D** que dejó `Task/020.1`: una celda de su propio reporte describía el registro de STATUS solo en su fase pre-aprobación, cuando STATUS ya lo había promovido a mantenimiento aprobado. La celda conserva ahora ambos momentos. **C = 0 · D = 0** tras el barrido del criterio 12. **No cuenta en las 41 tareas** ni altera el avance: **20/41 — 49 %** y ETAPA 06 **2/3 — 67 %** intactos |
| **Mantenimiento aprobado anterior a `Task/020.2`** | `Task/020.1-Corregir-Drift-Documental-Post-Merge` — **Aprobada** el 2026-09-10 por el usuario. Aplica el **criterio 12** al contenido durable que dejó `Task/020`: **nueve** afirmaciones de clase **C** convertidas en hechos fechados y **ocho** contradicciones de clase **D** corregidas, entre ellas **B-020-4** —un contador vivo dentro del registro histórico de `Task/002.1`, restaurado a su valor probado de **2 de 41 ≈ 5 %**— y **B-020-5** —cinco encabezados «Última tarea aprobada» simultáneos, reducidos a uno—. **No cuenta en las 41 tareas** ni altera el avance: **20/41 — 49 %** y ETAPA 06 **2/3 — 67 %** intactos |
| **Mantenimiento aprobado previo** | `Task/019.1-Corregir-Drift-Documental-Post-Merge` — **Aprobada** el 2026-09-09 por el usuario. Aplica el **criterio 12** al contenido durable que dejó `Task/019`: **ocho** afirmaciones de clase **C** convertidas en hechos fechados y **una** contradicción de clase **D** corregida —las decisiones de `Task/019` seguían descritas como *Propuesta* pese a estar ya vigentes—. La causa fue que `Task/019` era la primera tarea cuya evidencia dependía de su propio cierre. **No cuenta en las 41 tareas** ni altera el avance |
| **Mantenimiento anterior a `Task/004.2`** | `Task/004.1-Corregir-Backup-Rutas-Literales` — **Aprobada** el 2026-09-06 por jeffersondavila. Corrige un defecto **demostrado en ejecución** del sistema de respaldo de `Task/004`: una ruta ya resuelta se pasaba a parámetros de PowerShell que interpretan comodines, de modo que una clave de objeto con `[` abortaba el respaldo. El mismo defecto afectaba a la **prueba de restauración**. Respaldo real, verificación y restauración **superados** sobre 64 objetos, 44 de ellos con corchetes. **No cuenta en las 41 tareas** ni altera el avance |
| **Mantenimiento anterior a `Task/004.1`** | `Task/012.1-Exponer-Auditoria-Para-Dashboard` — **Aprobada** el 2026-09-05 por jeffersondavila. Añade **una** operación administrativa de solo lectura, `GET /api/v1/admin/audit-events`, que cierra la laguna entre `MVP_SCOPE.md` §3.3 y la API administrativa. **Sin migración**, sin filtros y sin datos personales; la inmutabilidad de `AuditEvent` queda intacta y leer no audita. **No cuenta en las 41 tareas** ni altera el avance |
| **Mantenimiento anterior** | `Task/013.1-Corregir-Drift-Documental-Post-Merge` — **Aprobada** el 2026-09-04. Convierte en instantánea histórica fechada la sección 24 del reporte de `Task/013`, que conservaba estado operativo de Git redactado en presente. **No cuenta en las 41 tareas** ni altera el avance |
| **Mantenimiento previo** | `Task/009.1-Corregir-Drift-Documental-Post-Merge` — **Aprobada** el 2026-08-27. Cierra el drift documental posterior a la fusión de `Task/009` y añade el **criterio 12** a la Definition of Done. No cuenta en las 41 tareas |
| **Mantenimiento anterior a `Task/009`** | `Task/006.2-Formalizar-Arquitectura-Objetivo-Produccion` — **Aprobada** el 2026-08-23. Formaliza la arquitectura objetivo de producción y acepta **ADR-008**. No cuenta en las 41 tareas |
| **Mantenimiento tras `Task/006`** | `Task/006.1-Corregir-Drift-Documental-Post-Merge` — **Aprobada** el 2026-08-21. Cierra el drift documental posterior a la fusión de `Task/006`. No cuenta en las 41 tareas |
| **Tarea recién aprobada** | `Task/027-Configurar-Cuentas-y-Presupuestos` — **Aprobada** el 2026-09-17. Gates A–E y DoD completados con evidencia saneada; D-13 resuelta. El agente no operó el navegador ni recibió datos privados. [Ficha](../tasks/TASK-027-cloud-accounts-and-budgets.md) · [Reporte](../task-reports/TASK-027-report.md) |
| **Mantenimiento consolidado** | `Task/027.1-Corregir-Regresion-S09-MinIO` — **Aprobada** el 2026-09-21 y publicada en `39b6d59`; integrada en esta rama con `merge --no-ff`, con su historial íntegro. Es mantenimiento: **fuera de las 41** y **sin efecto en el avance**. |
| **Última tarea canónica aprobada** | `Task/033-Desplegar-API-Gateway` — **Aprobada** el 2026-12-29. Lambda actualizada y API Gateway creada y validada en AWS. La API queda **cerrada** hasta que `Task/034` tenga el aviso por correo. [Ficha](../tasks/TASK-033-deploy-api-gateway.md) · [Reporte](../task-reports/TASK-033-report.md#15-aprobación-de-task033) |
| **Task/032 — aprobación histórica** | `Task/032-Desplegar-AWS-Lambda` — **Aprobada** el 2026-12-27. **Tercera de la ETAPA 10 (3/7)**; el avance pasó a **32/41 ≈ 78 %**. H-032-1 a H-032-5 completos. Lambda privada con SSM en dos AZ, RDS con TLS y S3. [Ficha](../tasks/TASK-032-deploy-aws-lambda.md) · [Reporte](../task-reports/TASK-032-report.md#23-aprobación-de-task032) |
| **Task/031 — aprobación histórica** | `Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch` — **Aprobada** el 2026-10-21 mediante `approved: Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch`, con la aceptación expresa de las excepciones 5, 6 y 8. **Segunda de la ETAPA 10 (2/7)**; el avance pasó a **31/41 ≈ 76 %**. Root `terraform-datos` convergente 0/0/0 con 39 recursos: red privada sin NAT, RDS privada con TLS forzado y cifrado `aws/rds`, credenciales SQL en SSM `SecureString`, 8 alarmas de D-11 sin acciones, rol de D-20 y ejecutora privada de D-24; PITR real con integridad (RPO 180 s, RTO 774 s). **D-20 Resuelta**; **D-11 y D-19 seguían abiertas al cierre de Task031**. Solo infra; backend y frontend sin rama. [Ficha](../tasks/TASK-031-deploy-network-rds-ssm-cloudwatch.md) · [Reporte §52](../task-reports/TASK-031-report.md#52-aprobación-y-cierre-2026-10-21) |
| **Task/030 — aprobación histórica** | `Task/030-Desplegar-Amazon-S3` — **Aprobada** el 2026-09-29 mediante `approved: Task/030-Desplegar-Amazon-S3`. **Primera de la ETAPA 10 (1/7)**; el avance pasa a **30/41 ≈ 73 %**. Bootstrap **D-06** en S3 con lock nativo, **EX-028-C7 Extinguida**, **D-08 Resuelta (MVP)**, bucket de medios productivo en `terraform-medios` **0/0/0 con drift 0**, `S3Storage` validado contra AWS real y **DEF-030-1/2/3** cerrados. **`B-016-1` sigue abierto.** Ramas en infra y backend; frontend sin rama. [Ficha](../tasks/TASK-030-deploy-amazon-s3.md) · [Reporte](../task-reports/TASK-030-report.md) |
| **Task/029 — aprobación histórica** | `Task/029-Preparar-PostgreSQL-Produccion-en-RDS` — **Aprobada** el 2026-09-27 mediante `approved: Task/029-Preparar-PostgreSQL-Produccion-en-RDS`. **Cierra la ETAPA 09 (3/3)** y el avance pasa a **29/41 ≈ 71 %**. **D-22**, **D-23**, **D-24** y **D-10** quedan **Resueltas** y **EX-029-D13** **Aceptada y Vigente**; **D-12 sigue abierta**. Ejecutada en dos rondas en la misma rama. Solo en infra, creada desde `main` limpio en `d96d5d5` con `HEAD == main` verificado. **Cero recursos AWS, cero `apply`, cero secretos, cero cambios en Billing.** Dejó **D-22**, **D-23**, **D-24** y **D-10** **Resueltas** y **EX-029-D13** **Aceptada y Vigente**, con el presupuesto preliminar de **D-12**, que **sigue abierta**. **Las cuatro decisiones humanas quedaron resueltas por el usuario el mismo día:** región **us-east-2**; **EX-029-D13**, excepción acotada y fechada al sublímite AWS —**techo global de USD 20/mes intacto**—; créditos verificados **USD 120** con límite **2027-03-15**; y **se conserva el plan gratuito**, con la continuidad diferida a una decisión fechada. Consecuencia obligatoria: **D-10 incorpora una vía de salida fuera de la cuenta**, porque los *backups* administrados no sobreviven a su cierre (**R-47**). **No queda ninguna decisión humana pendiente en su alcance.** [Ficha](../tasks/TASK-029-prepare-production-postgresql-rds.md) · [Reporte](../task-reports/TASK-029-report.md) · [Decisiones](../architecture/production-postgresql-rds-decisions.md) |
| **Próxima tarea prevista** | `Task/035-Configurar-DNS` — **Pendiente, no iniciada**. Solo después de cerrar Task034 y del flujo de normalización de [WORKFLOW §2.1](WORKFLOW.md). |
| **Avance global** | **33/41 ≈ 80 %** tras `Task/033` (2026-12-29). Las tareas de mantenimiento se computan por separado. |
| **Correcciones heredadas Task020** | Observado el 2026-09-09: STAGE-06 tenía avance 0 %, README backend §3 describía Task010/ETAPA 03 y head 0002, y el Total de ROADMAP conservaba 18 / 44 %. Las tres contradicciones D preexistentes se corrigieron con autorización expresa durante el preflight; **B-020-3A** (D) y **B-020-3B** (C) en el reporte de Task019 también. **Todas resueltas.** No reabren Task019 ni Task019.1 |
| **Defectos reales que destapó el baseline de Task020** | Medido el 2026-09-10 al resolver las dependencias en Linux, invisible hasta entonces: `anyio` 4.15.0 marcó obsoleto `anyio.abc.BlockingPortal`, que `starlette.testclient` sigue usando, y `pytest -W error` fallaba al recolectar; se acotó `anyio<4.15` con la medición escrita junto a la dependencia. Y `pip-audit` devolvió **3 vulnerabilidades con corrección publicada** en `httpx2` 2.10.0, una **HIGH** (CVE-2026-84382, CVSS 7.5): la tarea se detuvo y el usuario autorizó subir a 2.12.0. Ninguno de los dos afecta a la imagen de producción |
| **Bloqueos activos** | **Ninguno abierto.** **No existe defecto bloqueante demostrado atribuible a `Task/023`.** **H-023-3** no es un bloqueo: es una **observación abierta no diagnosticada** —un fallo de `test_dos_publicaciones_simultaneas_solo_prosperan_una` en una ejecución completa, sin traza conservada y **no reproducido** en ocho intentos posteriores—. No se declara resuelto, no se declara descartado y **no se atribuye al adaptador Lambda**, que no participa en el camino de código de ese test. **Debe vigilarse en la CI**; si reaparece, el cierre **se detiene** y se analiza. **B-020.3-C — RESUELTO** el 2026-09-12: el gate Trivy de la imagen backend pasó de 12 hallazgos accionables (9 HIGH, 3 CRITICAL, exit 1) a **0 accionables, exit 0**, tras autorización explícita del usuario para aplicar las actualizaciones de seguridad de Debian en la etapa `runtime` del Dockerfile. La política S-09 no se relajó: sigue siendo `--severity HIGH,CRITICAL --ignore-unfixed --exit-code 1`, sin `.trivyignore` ni baseline de backend. **Historia preservada:** `Task/021` cerró aprobada el 2026-09-12 sin bloqueos abiertos. **Antecedente histórico:** el bloqueo del 2026-09-12 UTC —acceso **anónimo** a **ese manifiesto** de MinIO rechazado con **HTTP 401 / `UNAUTHORIZED`** en el run `34663425054` sobre `94c5e67`, dos intentos— se conserva como **hecho histórico** y no se reescribe. No se afirma que Docker Hub esté roto, privado o retirado: solo se demostró esa denegación durante esos intentos. La vía de salida está **autorizada explícitamente**: tomar MinIO desde **Quay**, con el **mismo release**, el **mismo digest** `sha256:14cea…`, contenido OCI idéntico verificado byte a byte y las **mismas 100** identidades aceptadas. No se cambian imágenes, versiones, baseline, política, *settings* ni secretos. **R-018-3** sigue **ABIERTO**. **Antecedente del 2026-09-11:** La detención por tres identidades CRITICAL→HIGH de CVE-2026-56854 quedó resuelta al sustituir exclusivamente esas severidades tras autorización explícita; gate local verde y ejecución 34636624843 conforme sobre 43c1bf2, observada el mismo día. **B-021-3** quedó **Resuelto** el 2026-09-11 por decisión explícita del usuario: S-09 de infraestructura usa **tolerancia cero** en las imágenes que construye el proyecto y **baseline exacto de riesgo aceptado** en las de terceros fijadas por digest. El residual de MinIO y Portainer **no se corrige ni se oculta**: queda enumerado, ligado a su digest y vigilado por la CI, que falla ante cualquier hallazgo accionable nuevo. **B-021-1** y **B-021-2**, D documentales heredadas, se corrigieron con autorización explícita durante el preflight del 2026-09-10. **Antecedentes del cierre de 2026-09-10:** Task020 cerró sin bloqueos: B-020-1/2/3 se resolvieron con autorización en el preflight, D-020-1/2/3 en la revisión previa a la aprobación, y los dos defectos reales del baseline se corrigieron. **B-020-4** y **B-020-5**, detectados durante el cierre aprobado de `Task/020` y **fuera de su alcance**, los corrigió `Task/020.1`, **Aprobada** el 2026-09-10. **B-020-4:** el registro histórico de `Task/002.1` (mantenimiento de 2026-07-26) llevaba una fila «Avance global» con **44 % — 18 de 41**, un contador vivo dentro de un registro histórico que no era cierto en esa fecha ni después; el valor real de aquel día, **2 de 41 ≈ 5 %**, quedó probado en el commit `700be94` y restaurado con su fecha. **B-020-5:** había **cinco** encabezados «Última tarea aprobada» simultáneos, porque cada tarea añadía el suyo sin degradar el anterior; ahora queda **uno**, el de `Task/020`, y los cuatro heredados pasaron a encabezados históricos. `Task/016` quedó **Aprobada** con **4 limitaciones acotadas**, cada una con propietario: **B-016-1** `og:image` por contenido — **sigue ABIERTO** tras resolverse **D-08** para el MVP el 2026-09-28: su decisión 4 es que **no exista** URL estable por contenido, así que la limitación queda **aceptada como producto**, no desbloqueada (**D-08**, `Task/030`) · **B-016-2** Open Graph por URL sin JavaScript (**D-21** / **ADR-009**, sin tarea asignada) · **B-016-3** código HTTP `404` real (`Task/034`) · **B-016-4** evidencia con contenido real (`Task/022`) — **RESUELTO** el 2026-09-12 con la aprobación de `Task/022`: la semilla local creó el administrador y el perfil, y el recorrido administrativo real generó contenido publicado con imágenes, de modo que la evidencia que faltaba ya existe. **B-015-1** sigue **resuelto** por `Task/012.1` |
| **Riesgos abiertos** | **47** (R-01, **R-08**, **R-14** y **R-41** cerrados —este último **por no aplicabilidad** el 2026-09-27, `Task/028.2`—; **R-021-1**, el residual de la imagen de Portainer, añadido el 2026-09-11 por `Task/021`, con su tabla en la sección de riesgos; **R-14** lo cierra la aprobación de `Task/020` el 2026-09-10; **R-018-1** a **R-018-4** añadidos el 2026-09-07 por `Task/018`, registrados con su tabla en la sección de riesgos; **R-29** a **R-35** abiertos desde el 2026-08-15; **R-36** añadido en `Task/005.6`; **R-37** en `Task/005.7`; **R-38** a **R-42** desde el 2026-08-23, `Task/006.2`; **R-43** a **R-46** desde el 2026-09-01, `Task/011`; **R-016-1** a **R-016-11** desde el 2026-09-05 con la definición de `Task/016`, registrados en su ficha §16) *(`Task/028.2`, 2026-09-27: el recuento baja de 48 a 47 por el cierre de **R-41**; R-29 a R-40 y R-42 siguen abiertos, reformulados para RDS.)* *(`Task/029`, 2026-09-27: el recuento sube de 47 a **48** con **R-47**, el cierre automático de la cuenta en el Free Plan. **ID nuevo y no reutilizable**: `Task/028.2` acordó no crear IDs para los riesgos del cambio a RDS porque cabían en los existentes, y este **no cabe** — no es costo imprevisto (**R-02**) ni error humano (**R-35**), sino el ciclo de vida del plan de la cuenta, que ningún ID cubría.)* |
| **Decisiones abiertas** | **4** de 24 IDs: D-07, D-11, D-19 y D-21. **17** resueltas —D-10, D-22, D-23 y D-24 el 2026-09-27 con `Task/029`; **D-08** el 2026-09-28 con `Task/030`, alcance MVP; **D-20** el 2026-10-21 con `Task/031`; **D-12** el 2026-12-06 con `Task/032`, configuración inicial— y **3 cerradas por no aplicabilidad** (D-16 a D-18). La medición prolongada de **D-12** es de `Task/040`. **D-11 sigue abierta**: el alertamiento efectivo y la calibración de `memoria` son de `Task/040`; **D-19**, con la comprobación del trial en `Task/041`. Excepción vigente: **EX-029-D13**, que acota el sublímite AWS de **D-13** hasta el agotamiento de los créditos o el **2027-03-15** |

> **Recuento tras la aprobación de `Task/018`, 2026-09-08:**
> **18 de 41 — 44 %**; ETAPA 05 **Completada, 3 de 3 — 100 %**.
> **E-06 cerrado** por HTTP; **D-21** sigue abierta y **ADR-009** en Propuesta.
>
> **Recuento histórico tras la aprobación de `Task/017`, 2026-09-06:** el avance pasa a
> **17 de 41 — 41 %** y la ETAPA 05 a **2 de 3 — 67 %**. `Task/016`, aprobada el mismo día,
> lo había dejado en 16 de 41 — 39 %. La aprobación del usuario es el hecho que suma avance;
> las tareas de mantenimiento no cuentan en las 41.
>
> **Resultado histórico de `Task/016`, aprobada el 2026-09-06:** **E-03** quedó **no
> cerrado** y **E-06 parcial**, ambos con su motivo **medido** en cuatro canales.
> **E-06 se cierra con la aprobación de `Task/018` del 2026-09-08**. Lo que se
> aprobó respecto del *rendering* es **haber abierto** la reconsideración: **D-21** sigue
> **Abierta** y **ADR-009** en **Propuesta**.

---

## Aprobación del addendum Floci — `Task/027.1-Corregir-Regresion-S09-MinIO`

**Aprobado el 2026-09-21** por el usuario (`jeffersondavila`) mediante
`approved: Task/027.1-Corregir-Regresion-S09-MinIO`. Esta segunda aprobación cubre el
**addendum Floci** descrito en la
[ficha §21](../tasks/TASK-027.1-fix-s09-minio-regression.md) y el
[reporte §14–§16](../task-reports/TASK-027.1-report.md); la del 2026-09-20 cubría el
alcance MinIO y se conserva como historia en la sección siguiente.

**No cuenta en las 41 tareas y no altera el avance:** sigue en **27/41 ≈ 66 %**, con la
**ETAPA 09 en 1/3 ≈ 33 %**, cifras que fija la aprobación de `Task/027` del 2026-09-17.

Con esta aprobación:

- Las decisiones del addendum —consumir Floci **2.1.0** por digest, reducir el baseline
  exclusivamente por intersección con el riesgo histórico, exigir **convergencia literal**
  de SSM, usar el Bash ya presente en la imagen para el healthcheck, **cerrar el reenvío
  DNS** del laboratorio e interpretar el inventario de API Gateway sin falsos negativos—
  pasan de **Propuesta** a **Aceptadas y Vigentes**, **sin ADR nuevo**. Ninguna altera una
  decisión arquitectónica aceptada: **Floci sigue siendo laboratorio local**, nunca se
  despliega a AWS, y **no se declara paridad completa** (ADR-006).
- **H-025-1 queda cerrada técnicamente:** `PutParameter` conserva Tags y el segundo plan da
  **exit 0**; se retira del lanzador la tolerancia a `tags_all` y una regresión vuelve a
  fallar.
- **H-025-6 sigue ABIERTA con dos identidades exactas** (`CVE-2026-4878` en `libcap`,
  `CVE-2026-54369` en `libacl`), tras retirar 68 y no añadir ninguna. **H-025-7 conserva
  sus nueve riesgos** de Terraform.
- **R-018-3 sigue ABIERTO** con **99** identidades: el derivado de MinIO no lo cierra.
- El alcance MinIO **no se reconstruye ni se republica**: mismo OCI, mismo digest de GHCR,
  paquete **privado** y visibilidad **sin modificar**.
- **Lo observado en Floci sigue siendo hipótesis** hasta validarse en AWS real (ETAPA 10).

**Límite del cierre.** Por instrucción expresa del usuario, esta aprobación autoriza
únicamente registrar la aprobación, crear los commits del addendum y **publicar la rama
`Task/027.1`**. **No** autoriza pull request, integración en `dev`, cambio a `Task/027` ni
iniciar `Task/028`.

---

## Historia de la primera aprobación — `Task/027.1-Corregir-Regresion-S09-MinIO`

**Registro histórico del alcance MinIO, 2026-09-18 a 2026-09-20.** Las mediciones de esta
sección pertenecen a esa fase; el addendum actual figura en la cabecera y el reporte §14–15.

**Primera aprobación** el **2026-09-20** mediante
`approved: Task/027.1-Corregir-Regresion-S09-MinIO`. **No cuenta en las 41 tareas** y **no
altera el avance**, que lo fija la última tarea canónica aprobada. Sus decisiones **D-027.1-A** a
**D-027.1-F** pasan a **Aceptadas y Vigentes**, **sin ADR nuevo**.

### Qué corrige

El baseline de S-09 aceptaba **100** hallazgos accionables de MinIO bajo **R-018-3**. Uno de
ellos —`CVE-2026-79921`, HIGH, en `github.com/rabbitmq/amqp091-go v1.10.0`, corregido en
`1.13.0`— **sí tenía remedio**: no en una imagen más reciente, que no existe, sino
recompilando el binario del **mismo release** con la dependencia actualizada. Mantenerlo
aceptado equivalía a tratar como irremediable algo corregible.

El resultado es un **derivado reproducible de upstream**: mismo release
`RELEASE.2025-09-07T16-13-09Z`, mismo runtime oficial, **un solo archivo distinto**.

| Antes | Después |
| --- | --- |
| 100 identidades aceptadas | **99** identidades aceptadas, **0 nuevas** |
| `amqp091-go v1.10.0`, 1 accionable | `amqp091-go v1.13.0`, **0** accionables |
| Imagen de tercero sin modificar | Derivado con manifiesto, SBOM canónico y procedencia |

El verificador exige que los **9 *layers* heredados**, sus *diff IDs*, el *entrypoint*, el
`cmd`, las variables y las etiquetas sean **los de la base oficial**, que haya exactamente
**10 *layers***, y que el último contenga **solo** `usr/bin/minio` con modo `0755` y
propietario `0:0`. El parche son **26 líneas** que tocan `go.mod` y `go.sum`, y nada más.

### Qué NO cambia

- **`postgres` y `traefik` siguen en tolerancia cero**, con `accepted_findings` vacío.
- **`accepted-baseline` NO se generaliza a las imágenes propias.** El atestado de identidad
  es **nominal**: `validar_baseline` lo **rechaza** en cualquier clave que no sea `minio`, y
  hay un control negativo que lo demuestra.
- **`R-018-3` sigue ABIERTO** con 99 identidades. Esta tarea lo reduce y lo ata a un
  manifiesto verificado; **no lo cierra**.
- **El stack `personal-blog-local` no se tocó, ni antes ni después de publicar.** Nunca se
  recreó ni se ejecutó `docker compose up`; sigue *healthy* y su MinIO sigue corriendo la
  imagen original, `quay.io/minio/minio:RELEASE.2025-09-07T16-13-09Z@sha256:14cea493…`.
- **`Task/027` conserva su aprobación** del 2026-09-17 y **`Task/028` no se inicia**:
  aprobar este mantenimiento no autoriza avanzar. El cierre histórico de los PR se fecha
  en la cabecera; no es una condición viva de la tarea siguiente.
- **La visibilidad del paquete de GHCR no cambia**: sigue **privado**.

### Publicación — HECHA y verificada el 2026-09-19

`sha256:84c67632f7e85d4cd86ea5f7f6fbb6b5b8263ecd20f08153c4cd1a42e3059129` es a la vez el
digest del **manifiesto OCI producido localmente** y el **RepoDigest real** de
`ghcr.io/jeffersondavila/personal-blog-minio`.

Se publicó **exactamente el OCI ya validado, sin reconstruir**, bajo una autorización humana
**acotada** que el usuario declaró **no equivalente** a aprobar la tarea. Lo verificado:

- el RepoDigest remoto, resuelto con `imagetools inspect` y `manifest inspect`, **coincide
  exactamente** con el manifiesto esperado;
- el manifiesto se descargó **en crudo** —2289 bytes— y su `sha256` **reproduce** ese digest;
- GHCR conservó `mediaType: application/vnd.oci.image.manifest.v1+json`, el `config`
  `sha256:25c832aa…` y los **10 layers** esperados;
- Trivy escaneó la **referencia remota exacta** (`--image-src remote`, tras borrar la copia
  local) y registró el `RepoDigests` **de forma nativa desde el registro**;
- aplicar el atestado **no modifica** `ArtifactName` ni `RepoDigests`;
- **S-09 remoto: `RESULTADO: CORRECTO`**, MinIO **99/99 exactas, 0 nuevas, 0 desaparecidas**,
  `amqp091-go v1.13.0` y **`CVE-2026-79921` ausente**;
- `.env.example` y el Compose resuelven **la misma** referencia publicada, comprobado con un
  *pull* aislado que devolvió el mismo digest y que después **se eliminó**.

**El stack principal nunca se recreó**: no se ejecutó `docker compose up` y
`personal-blog-local-minio` sigue sirviendo con la imagen original
`quay.io/minio/minio@sha256:14cea493…`, *healthy*.

*(Hasta el 2026-09-18 esta sección decía que la publicación estaba pendiente, que el digest
no era un RepoDigest remoto y que la referencia no era resoluble. Era cierto en esa fecha.)*

### Visibilidad y licencia — el paquete sigue PRIVADO

**La visibilidad NO se modificó y su cambio no está autorizado.** Mientras el paquete sea
privado no hay distribución pública, y eso es lo que acota hoy el alcance del requisito de
**AGPL-3.0**.

**Historia de distribución:** antes de la primera aprobación, esos archivos estaban
solo en local. El cierre del **2026-09-20** versionó y publicó `docker/minio/Dockerfile`,
el parche, `build-manifest.json`, `docker/minio/README.md` y `scripts/minio/artifact.py`.
**SBOM y procedencia junto a la imagen siguen pendientes** (DT-027.1-1). No se autoriza
cambiar la visibilidad del paquete.

### Sobre la reproducibilidad, sin exagerar

La construcción **no es hermética ni offline**: descarga por red el árbol de fuentes y los
módulos Go. Lo demostrado es que **cada identidad está fijada y verificada** —imagen
constructora por digest, tag y commit del release comprobados, `sha256` del árbol de
fuentes, `sha256` del parche, `go mod verify`, base del runtime por digest y
`SOURCE_DATE_EPOCH` fijo—, y que tres construcciones dieron la misma identidad OCI.

### Estado de validación

Gates locales de `CI Infra` sobre el estado final: **todos en verde**, ninguno parcial
presentado como completo. Terraform `1.16.2` preparado con el **lanzador fijado del
proyecto**, sin instalación global: `fmt -check`, `init -lockfile=readonly` y `validate` en
**exit 0**, con el lock **sin cambios**. **45** pruebas de `tests/security` y **162** de
`tests/laboratorio` en OK. Gate **S-09**: `RESULTADO: CORRECTO`, **194** accionables
comparados, **0 nuevos** en las seis imágenes. **Gitleaks 8.30.1**: **0 hallazgos** en el
historial completo y en el entregable sin *commit*. Recursos temporales `task0271-*`:
**0 residuos** en contenedores, volúmenes, imágenes y *builders*.

El gate **S-09 se repitió contra la referencia remota** tras publicar, con idéntico
resultado: `CORRECTO`, **194** comparados, MinIO **99/99**, **0 nuevas**.

Durante toda la fase previa a la aprobación hubo **cero commit, push de Git, merge y pull
request**. La **publicación de la imagen sí ocurrió** antes, el 2026-09-19, bajo autorización
humana acotada y separada, que el usuario declaró **no equivalente** a `approved:`.

**Con la aprobación del 2026-09-20** el cierre ejecutó el flujo completo: *commit*,
integración en `dev` con merge `--no-ff`, publicación de `dev` y de la rama Task, y creación
del pull request **`Task/027.1 → main`**, que **no se fusionó** —eso es responsabilidad
exclusiva del usuario—. Las decisiones **D-027.1-A** a **D-027.1-F** pasan a **Aceptadas y
Vigentes**, sin ADR nuevo.

**Efecto sobre la licencia:** el *push* deja el código correspondiente de AGPL
—`Dockerfile`, parche, `build-manifest.json`, `README.md` y `artifact.py`— **versionado y
publicado** en este repositorio, que es **público**. **SBOM y procedencia todavía no se
publican junto a la imagen**, y esa es la condición que queda antes de hacer público el
paquete.

---

## Última tarea aprobada — `Task/027-Configurar-Cuentas-y-Presupuestos`

**Aprobada por el usuario el 2026-09-17.** Avance **27/41 ≈ 66 %**; ETAPA 09
**En progreso, 1/3 ≈ 33 %**. Se conserva el alcance cloud original aprobado y D-13
resuelta. El reporte de Task/027.1 §15 identifica su evidencia original y la regla para
conservarla íntegra durante la futura consolidación, sin nuevas acciones AWS/Cloudflare.

## Registro histórico — `Task/026-Runbooks-de-Despliegue`

**Estado: Aprobada** el **2026-09-15** mediante
`approved: Task/026-Runbooks-de-Despliegue`. **Cuenta en las 41 tareas**: el avance pasa
de **25/41 ≈ 61 %** a **26/41 ≈ 63 %**, y la **ETAPA 08 queda Completada con 4 de 4
tareas aprobadas (100 %)** y sus **17 criterios de salida cumplidos**.

**Qué entrega.** Los procedimientos de operación del laboratorio AWS local, ejercitados
de verdad contra él:

- **Cinco runbooks**, ahora **Vigentes**:
  [crear](../runbooks/deployment-create.md),
  [validar](../runbooks/deployment-validate.md),
  [revertir](../runbooks/deployment-rollback.md),
  [destruir](../runbooks/deployment-destroy.md) y
  [recuperar](../runbooks/deployment-recovery.md).
- **Destino explícito y obligatorio.** `--modo` dejó de tener valor por omisión: omitirlo
  termina en **exit 2** y `--modo production` en **exit 1**, antes de leer el artefacto,
  de invocar Terraform y de cualquier salida a la red.
- **Perímetro efectivo, no declarado.** El binding publicado de Floci se inspecciona
  contra Docker y debe ser exactamente `4566/tcp -> 127.0.0.1:<puerto>`; `0.0.0.0`, `::`,
  una dirección de LAN o un binding auxiliar abortan.
- **Aprobación humana ligada al plan.** Una operación protegida solo aplica tras escribir
  `APLICAR <sha256 completo del plan>`. No existe `--force`, no se acepta una respuesta
  abreviada y una entrada no interactiva aborta.
- **Revalidación antes de cada operación Terraform.** Destino, perímetro e identidad se
  vuelven a comprobar antes de `init`, `plan`, `apply` y `destroy`; si el destino cambió
  desde la validación inicial, la operación se detiene.
- **Inspección por AWS SDK.** `boto3` se extrae temporalmente del ZIP canónico de
  `Task/024` —validando rutas, escape y enlaces— en lugar de instalarse o heredarse del
  host.
- ***Drift* controlado y estrecho.** Un único parámetro SSM ficticio se elimina por API y
  se reconcilia; el analizador rechaza cualquier cambio colateral.

**Ciclo real ejecutado.** `21 added, 0 changed, 0 destroyed`; `GET /health` = **200** por
API Gateway v2 → Lambda → *handler*; inventario con `boto3/1.43.82`; idempotencia con
exit 2 **únicamente** por la diferencia **H-025-1** ya aceptada; *drift* introducido y
reconciliado (`1 added, 3 changed`); **primer `destroy`** de 21 recursos con **ausencia
verificada por API**; **reconstrucción** `21 added` con segundo `/health` = **200**;
**segundo `destroy`** de 21; retirada con **0 contenedores, 0 redes y 0 volúmenes**.

**Validaciones.** **202/202** pruebas —162 del laboratorio y 40 del gate de seguridad—,
`terraform fmt -check -recursive` y `validate` correctos, Compose del laboratorio válido,
compilación de los 12 scripts Python sin escribir caché, **293 destinos Markdown sin
ningún enlace roto** y **Gitleaks 8.30.1 en 0 hallazgos**, tanto sobre el historial
completo como sobre los 213 archivos del entregable.

**Dos defectos propios, encontrados ejecutando de verdad y corregidos con regresión
permanente:**

- **DEF-026-1** — importar desde el ZIP cargaba el código de `boto3`, pero `botocore` no
  podía abrir físicamente `botocore/data/endpoints.json` y lanzaba `DataNotFoundError`.
  Se corrigió extrayendo el ZIP a un directorio temporal con validación de rutas y
  purgándolo al terminar; las pruebas rechazan *ZIP Slip*.
- **DEF-026-2** — al recrear el SSM eliminado, su ARN queda desconocido hasta el `apply` y
  Terraform mostraba también la política IAM como actualización dependiente. El analizador
  **abortó antes de aplicar**, que es la conducta correcta. Se admite exclusivamente esa
  dirección, tipo y atributo, y **solo** como desconocido.

**El rollback real NO se ejecutó, y no se fingió.** `Task/024` introdujo el primer
artefacto desplegable canónico y no versionó un ZIP histórico: entre `Task/023` y
`Task/024` solo se añadió el empaquetador, mientras `app/` y las dependencias
desplegables no cambiaron. Reconstruir ese *ref* produciría el mismo código, no una
versión operacional distinta, y el plan no actualizaría Lambda; el gate
`exigir_actualizacion_de_lambda` lo rechaza. El mecanismo está implementado y sus
controles negativos pasan: lo que falta es la **precondición**, no la capacidad. Queda
como **DT-026-1**, cuyo propietario es la primera tarea posterior a `Task/024` que cambie
`app/` o las dependencias desplegables.

**Decisiones.** **D-026-A** a **D-026-J** pasan de *Propuesta* a **Aceptadas y Vigentes**,
**sin ADR nuevo**: no hay decisión arquitectónica nueva, porque las dos correcciones de
código hacen cumplir controles que ya estaban aprobados.

**Lo que esta aprobación NO significa.** **Cero cuentas, credenciales y recursos AWS
reales.** El modo `production` permanece **bloqueado**; el bucket S3 del backend de estado
**no existe** y requiere un *bootstrap* posterior. Privacidad de S3, *enforcement* de IAM,
cifrado real de `SecureString`, alarmas, cuotas, latencia y costos siguen siendo
**AWS-only**: la lectura anónima del bucket devolvió 200 porque Floci no aplica esa
autorización, lo que demuestra configuración aceptada, **no** privacidad. **Nada de lo
observado en el emulador es hecho de AWS real**: sigue siendo hipótesis hasta la
**ETAPA 10** (ADR-006, límite 5).

**Deuda registrada:** **DT-026-1** (rollback sin precondición), **DT-026-2** (bucket de
estado inexistente), **DT-026-3** (modo `production` bloqueado por diseño), **DT-026-4**
(privacidad S3, IAM y cifrado sin validar), **DT-026-5** (**H-025-1** vigente) y
**DT-026-6** (`tmp/` conserva el *venv* de auditoría de `Task/018`).

[Ficha](../tasks/TASK-026-deployment-runbooks.md) ·
[Reporte](../task-reports/TASK-026-report.md)

---

## Registro de aprobación previo — `Task/024-Artefacto-ZIP-Lambda`

**Estado: Aprobada** el **2026-09-13** mediante
`approved: Task/024-Artefacto-ZIP-Lambda`. **Cuenta en las 41 tareas**: el avance pasa de
**23/41 ≈ 56 %** a **24/41 ≈ 59 %**, y la **ETAPA 08** queda **En progreso con 2 de 4
tareas aprobadas (50 %)**. **La etapa no está completada.**

**Qué entrega.** El **artefacto ZIP de despliegue** del backend para AWS Lambda, y las
herramientas que lo construyen y lo validan:

| Archivo | Qué es |
| --- | --- |
| `personal-blog-backend/scripts/empaquetar_lambda.py` | Construcción y validación del artefacto |
| `personal-blog-backend/scripts/arranque_aislado_lambda.py` | *Harness* de ejecución aislada dentro del runtime |
| `personal-blog-backend/tests/unit/test_empaquetado_lambda.py` | **49** pruebas del empaquetador |
| `personal-blog-backend/.github/workflows/ci-backend.yml` | **6** gates de artefacto añadidos; los **19** anteriores intactos |
| `personal-blog-backend/README.md` | §11.2, procedimiento de construcción |

**Por qué se construye dentro de Linux.** El backend se desarrolla en **Windows** y **13**
de sus **41** distribuciones de ejecución traen binarios nativos. Un `.venv` de Windows
copiado a un ZIP produce un paquete que **no arranca en Lambda**, y ese fallo no se ve
hasta la nube. Las dependencias se instalan **siempre** dentro de la **imagen oficial del
runtime de Lambda para Python 3.12, `linux/amd64`, fijada por digest**
`sha256:a89893d9…` —AL2023, glibc 2.34, Python 3.12.14, pip 25.0.1, zlib 1.2.11—, con
`--require-hashes`, `--only-binary=:all:` y `--no-compile`. Windows **orquesta** Docker;
Windows **nunca** aporta bytes al artefacto.

**Medición del 2026-09-13.**

| Magnitud | Valor | Cuota | Margen |
| --- | --- | --- | --- |
| Comprimido | **43 288 578** B (41,28 MiB) | 52 428 800 B | 9 140 222 B |
| Descomprimido | **114 086 988** B (108,80 MiB) | 262 144 000 B | 148 057 012 B |
| Entradas | **3 975** | — | — |
| Distribuciones | **41** de ejecución, **0** de desarrollo | — | — |

Mayores contribuciones: `botocore` 17,79 %, `pillow` 17,24 %, `psycopg-binary` 16,67 %,
`uvloop` 14,36 %, `sqlalchemy` 11,59 %. **`app/` pesa 725 838 B, el 0,64 %.**

**Reproducibilidad demostrada byte a byte.** Dos construcciones independientes, en
directorios distintos y en contenedores efímeros distintos, produjeron **los mismos
bytes**, el mismo manifiesto y el mismo SHA-256:
`6580410109207f330a329ee235e0424a6bb3f7d96d14f550c4605eb3d8a02841`. Una tercera
construcción, con **una línea añadida** a `app/main.py`, dio
`19907cafb8760bf8bafead2b6c1d09e65a3feff533408cb622300a88347aa306`; al revertir la línea,
el SHA volvió al original. **La comparación es de bytes y de SHA-256, nunca de listas de
archivos.**

**Alcance de la garantía.** Vale con las mismas fuentes, los mismos *locks*, los mismos
artefactos de dependencias, las mismas herramientas fijadas y el mismo entorno de
construcción controlado. **No** se promete que PyPI conserve los archivos indefinidamente
ni reproducibilidad universal en cualquier máquina o herramienta.

**El artefacto se ejecuta, no solo se mide.** El *handler* `app.lambda_handler.handler`
respondió **200** a un evento **HTTP API v2** `GET /health` ejecutado **desde el ZIP
extraído**, en un proceso Linux con `-I -S -W error` cuyo `sys.path` era exactamente
`['/extraido', <stdlib>, <lib-dynload>]`: sin árbol de fuentes, sin `site-packages`, sin
`.env`, sin credenciales y sin contacto con AWS. `isBase64Encoded` **false**, cuerpo
`{"status":"ok","service":"personal-blog-backend","version":"0.1.0"}`. Los **14** módulos
críticos resolvieron desde el artefacto. **Argon2** cifró y verificó (`argon2id`),
**Pillow** codificó y decodificó PNG y JPEG con `jpg`/`zlib`/`webp`, y el **driver binario
de PostgreSQL** informó `libpq` 180000 **sin conectar**. De las **28** extensiones
compiladas, **25** se importaron y **3** —`PIL._imagingtk` y las dos de `greenlet.tests`—
se cargaron por el **enlazador dinámico**, porque les falta un módulo externo
(`_tkinter`, `psutil`) que no es del artefacto.

**Tres controles negativos** demostraron que el aislamiento es real y no declarado: con
`mangum`, `boto3` o `app/` retirados del artefacto y una copia alcanzable fuera, la
ejecución **permeable funcionó** —la fuga existe— y la **aislada falló** en los tres casos.

**Qué NO entrega.** Terraform, despliegue en el laboratorio local, cuenta o credenciales
AWS, API Gateway real, ECR, imagen de contenedor de Lambda, *layers*, IAM productivo, ni
dimensionado de memoria, *timeout*, concurrencia o **arranque en frío real**.

**Estados que no cambia.** **T-04 Satisfecho y Vigente** —el empaquetador vive en
`scripts/`, nunca en `app/`—. **P-06 conservado.** **P-07:** evidencia del tramo de
artefacto registrada —tamaño, composición, reproducibilidad y ejecución del artefacto—;
**la validación del arranque real sigue pendiente de `Task/032`**. **D-12 ABIERTA**:
respetar las cuotas de empaquetado no es dimensionar la función. **H-023-3 abierto y no
diagnosticado**: no reapareció en la suite de esta tarea, y eso **no** es un diagnóstico.

**Sobre las cuotas.** 50 MB comprimido es el límite de **carga directa** por la API, la
SDK o la consola; un paquete mayor se despliega desde Amazon S3. **Este proyecto no
afirma que Lambda prohíba todo ZIP mayor de 50 MB.** Verificado en la documentación
oficial el 2026-09-13.

**Sin dependencias nuevas y sin poda.** `uvicorn`, `uvloop`, `watchfiles`, `websockets`,
`httptools` y `alembic` **siguen en el artefacto**: están declaradas en el lock de
ejecución y el paquete cabe con margen. `Task/024` **mide** qué pesa cada una; no se
convierte en una limpieza general de dependencias.

[Ficha](../tasks/TASK-024-lambda-zip-artifact.md) ·
[Reporte](../task-reports/TASK-024-report.md)

---

## Tarea aprobada anterior — `Task/023-Compatibilidad-FastAPI-Lambda`

**Estado: Aprobada** el **2026-09-13** mediante
`approved: Task/023-Compatibilidad-FastAPI-Lambda`. **Cuenta en las 41 tareas**: el avance
pasa de **22/41 ≈ 54 %** a **23/41 ≈ 56 %**. Abre la **ETAPA 08**, que queda **En progreso
con 1 de 4 tareas aprobadas (25 %)**. **La etapa no está completada.**

**Qué entrega.** El adaptador que permite ejecutar **la misma** aplicación FastAPI bajo AWS
Lambda con eventos de **API Gateway HTTP API v2** (*payload format* 2.0):
`personal-blog-backend/app/lambda_handler.py`, **un archivo** más una línea de
`pyproject.toml`. `app/main.py`, el `Dockerfile` y el Compose **no cambian**, y
`uvicorn app.main:app` sigue siendo el entrypoint local. **Una dependencia nueva
autorizada**, `mangum==0.22.0`, sin transitivas nuevas y sin mover `--exclude-newer`.

**Qué demostró.** *Observado el 2026-09-13:* **42 pruebas nuevas** —25 de contrato, 11
unitarias, 6 de integración— y suite completa en **1918 passed, 1 skipped** contra
PostgreSQL y MinIO reales, con el único *skip* estructural de Windows. El **flujo
administrativo auténtico** recorrido entero a través del *handler*: `login` → cookie en
`cookies[]` → `/me` en `200`, contra PostgreSQL real. `pip-audit --strict` sin
vulnerabilidades en ambos *locks*; imagen Docker construida con `--require-hashes`; y el
*handler* respondiendo `200` **dentro de la imagen Linux** con `-W error`.

**`lifespan="off"` no se eligió por intuición.** Se descargó la distribución de la versión
**fijada**, se comprobó su `sha256` contra PyPI —el mismo que quedó en los *locks*— y se
leyó su código: el ciclo de vida se ejecutaría **una vez por invocación**, y `"auto"` no
degradaría porque Starlette **sí** implementa el protocolo. La premisa que sostiene la
decisión queda protegida por **tres guardas independientes**.

**Lo que destapó.** Tres defectos del propio entregable, corregidos: una guarda inicial que
medía un detalle interno de FastAPI en lugar de la premisa (**H-023-0**); un
`DeprecationWarning` de `asyncio.get_event_loop()` en Python 3.12 que `-W error` convertía
en error, resuelto **sin silenciarlo** y con regresión permanente (**H-023-1**); y un
desajuste de tipos que `mypy --strict` destapó, resuelto **sin `type: ignore`**
(**H-023-2**).

**Lo que NO cierra.** **H-023-3** sigue **ABIERTO y NO DIAGNOSTICADO**: una ejecución
completa produjo un fallo en
`test_dos_publicaciones_simultaneas_solo_prosperan_una`, cuya traza no se conservó y que
**no se reprodujo** en ocho intentos posteriores. **La aprobación no lo convierte en
resuelto**, no se atribuye al adaptador —que no participa en el camino de código de ese
test— y **debe vigilarse en la CI**. **P-07** no se toca: es de `Task/024` y `Task/032`.

[Ficha](../tasks/TASK-023-fastapi-lambda-compatibility.md) ·
[Reporte](../task-reports/TASK-023-report.md).

## Tarea aprobada anterior — `Task/022-Validacion-Local-Production-Like`

**Estado: Aprobada** el **2026-09-12** mediante
`approved: Task/022-Validacion-Local-Production-Like`. **Cuenta en las 41 tareas**: el
avance pasa de **21/41 ≈ 51 %** a **22/41 ≈ 54 %**, y la **ETAPA 07 queda Completada**
con **1 de 1 tarea aprobada**.

**Qué entrega.** La **semilla local** (`personal-blog-backend/scripts/seed_local.py`): el
`Administrator` y el `Profile` que la base local **nunca había tenido**, porque `Task/012`
decidió (**D-012-U**) que el perfil no se crea por API. Escrita test-first, con matriz de
12 casos, RED demostrado y **21 pruebas nuevas** tras H-8 (20 previas y una regresión adicional de invocación). Crea el mínimo imprescindible: el
contenido de prueba lo generó el **recorrido administrativo real**.

**Qué demostró.** Los **ocho criterios de salida** de STAGE-07. *Observado el 2026-09-12:*
reconstrucción desde cero con **17 tablas** sobre base vacía; los cuatro verbos —crear,
editar, publicar, archivar— sobre los cuatro tipos publicables; imagen servida por enlace
firmado con los **mismos 4836 bytes**; persistencia intacta tras reiniciar sin tocar
volúmenes; restauración con **conteos iguales y huella `md5` idéntica fila a fila**; y una
**recuperación total real** que dejó el entorno **operativo**, con login administrativo
`200` y `/ready` en `200`. **T-07 satisfecho.** Portainer y el recorrido visual los
**confirmó el usuario**.

**Lo que destapó, que es el valor menos esperado.** **Siete defectos de los runbooks**, y
ninguno se habría visto sin reconstruir de verdad: el procedimiento no construía las
imágenes (**H-1**), confundía qué imágenes son de terceros (**H-6**), no creaba el bucket
de medios —lo que hacía terminar la provisión en **exit 1**— (**H-2**), no advertía de que
`down -v` destruye la base de pruebas (**H-4**), copiaba a `/tmp`, imposible desde el
endurecimiento de `Task/018` (**H-7**), y **la recuperación total devolvía los datos
dejando la aplicación sin permisos, en silencio** (**H-5**). Causa común: `Task/010` y
`Task/018` cambiaron el entorno y **nadie actualizó los procedimientos**. **H-3** fue un
defecto del propio entregable, corregido con regresión permanente. Los siete están
corregidos, y H-5 **revalidado punto por punto** con una recuperación real.

**H-8 — Resuelto durante la integración aprobada.** *Observado el 2026-09-13 UTC:*
CI Backend `34729289407` detectó que la invocación de la semilla dependía del `.env`
local: construía `Settings` antes de validar la entrada. El commit `772bbfb` corrigió
el orden sin relajar las pruebas; la ejecución posterior
[34730284072](https://github.com/jeffersondavila/personal-blog-backend/actions/runs/34730284072)
concluyó **GREEN, 25/25 pasos, 0 skipped**. Suite final local **Windows: 1875 passed,
1 skipped** por ausencia de `time.tzset`; **CI Linux: 1876 passed**. Es un defecto
adicional del entregable, distinto de los siete H-1…H-7; detalle en el reporte §14.

**Lo que NO cierra:** **D-21** (aporta la evidencia con contenido real que pedía, pero no
elige estrategia de *rendering*), **R-018-3**, **R-021-1** y **R-018-4** siguen **abiertos**.

[Ficha](../tasks/TASK-022-local-production-like-validation.md) ·
[Reporte](../task-reports/TASK-022-report.md).

## Mantenimiento aprobado anterior — `Task/020.3-Corregir-Registro-MinIO-CI-Backend`

**Estado: Aprobada** el **2026-09-12** por el usuario mediante
`approved: Task/020.3-Corregir-Registro-MinIO-CI-Backend`. No cuenta entre las
41 tareas: el avance quedó *en esa fecha* en **21/41 ≈ 51 %**. Con esta aprobación la
**ETAPA 06 queda Completada**, con **3/3 tareas aprobadas**. Task020 y Task021
no se reabren.

*Observado el 2026-09-12:* el run backend `34491446991`, mismo SHA `5fedcb3`
y evento `push` sobre `dev`, conserva **attempt 1: success, 2026-09-10** y
**attempt 2: failure, 2026-09-12**. El segundo falló al descargar el manifiesto
de MinIO desde Docker Hub, antes de los gates posteriores. La solución autorizada
cambió solo `IMAGEN_DE_MINIO` a Quay, con idéntico release y digest.

*Observado el 2026-09-12 UTC:* [CI Backend 34713222925](https://github.com/jeffersondavila/personal-blog-backend/actions/runs/34713222925),
push, `e8693eb`, attempt 1, **completed/failure**, 291 s. MinIO Quay success,
1855 tests, 0 skipped y 0 warnings de tests; ambos locks auditados sin
vulnerabilidades conocidas. Falló el gate final de imagen: **12 accionables,
9 HIGH y 3 CRITICAL**, exit 1. Logs: Gitleaks y patrones sensibles 0.
**B-020.3-C quedó abierto al cierre de esa ejecución.**

*Observado el 2026-09-12 UTC, tras autorizar la corrección:* [CI Backend 34719123905](https://github.com/jeffersondavila/personal-blog-backend/actions/runs/34719123905),
push, `32c3992`, attempt 1, **completed/success**, 296 s, **25 de 25 pasos en
success**. MinIO Quay success, migraciones 13 passed, 1855 tests con 0 skipped
y 0 warnings, ambos locks sin vulnerabilidades conocidas, build con
`12 upgraded, 0 newly installed, 0 to remove`, inventario **149** en Debian 13.7
con **CRITICAL 0** y gate accionable **0**, exit 0. **B-020.3-C — RESUELTO.**
**Cierre técnico de STAGE-06 demostrado, pendiente de la aprobación de este
mantenimiento.**

La causa medida: la información de vulnerabilidades disponible para el **mismo
artefacto** evolucionó entre ejecuciones. Diez CVE ya figuraban en el inventario
anterior pero no eran accionables bajo `--ignore-unfixed` por no tener
`FixedVersion` utilizable, y después adquirieron corrección publicada; además
aparecieron dos CVE adicionales de `libpcre2-8-0`. Con el mismo artefacto y la
misma versión de Trivy, el gate pasó de 0 a 12 accionables. **El repositorio no
introdujo esas vulnerabilidades**, y tampoco existía una reconstrucción
disponible aguas arriba. La corrección conserva Python 3.12.14, la distribución
base, el digest del `FROM`, los dos locks, el baseline y la política S-09.

**Preflight autorizado:** D-020.3-A (contador vigente obsoleto en ROADMAP) y
D-020.3-B (fecha obsoleta de esta cabecera), preexistentes en `main`, corregidos
con autorización explícita el 2026-09-12. Historia interna conservada.
**D-020.3-C**, cuatro presuntos enlaces rotos señalados durante el cierre, quedó
**RESUELTA sin modificar documentos**: eran código literal dentro de un bloque
*fenced*, no enlaces renderizados. El barrido final da **0 enlaces renderizados
rotos** sobre 1394 destinos en 129 archivos.
[Ficha](../tasks/TASK-020.3-fix-minio-registry-backend-ci.md) ·
[Reporte](../task-reports/TASK-020.3-report.md).

## Tarea aprobada anterior — `Task/021-CI-Infraestructura`

**Estado: Aprobada** el **2026-09-12** mediante
`approved: Task/021-CI-Infraestructura`. Cuenta en el avance: **21 de 41 —
51 %**. Al registrar esa aprobación la ETAPA 06 alcanzó **3 de 3 tareas
aprobadas**, sin declarar completado el cierre global. La evidencia posterior
y el mantenimiento de reproducibilidad se registran en
[STAGE-06](../stages/STAGE-06-continuous-integration.md) y Task020.3.

Las decisiones de implementación de la tarea quedan **vigentes** con esta
aprobación, incluida la política de S-09 de infraestructura —tolerancia cero en
las imágenes que construye el proyecto y baseline exacto de riesgo aceptado en
las de terceros fijadas por digest— y el registro de origen de MinIO en
**Quay** por el mismo digest. **No hay ADR nuevo.**

**Antecedente del estado previo.** Tras el bloqueo del run `34663425054` sobre `94c5e67`
—dos intentos en failure, acceso **anónimo** a **ese manifiesto** de MinIO
rechazado con **HTTP 401**, observado el 2026-09-11 Guatemala / 2026-09-12 UTC
y conservado en el reporte §AL— el usuario **autorizó explícitamente** tomar
MinIO desde **Quay**.

El cambio es mínimo: **tres** archivos funcionales, **una línea cada uno**,
solo el prefijo de registro. **Release y digest intactos**:
`RELEASE.2025-09-07T16-13-09Z@sha256:14cea…`. La OCI Registry API de Quay
respondió **HTTP 200 anónimo**; índice, manifiesto `amd64`, configuración,
**9** layers, **9** RootFS diff IDs, `Created`, `Entrypoint`, `Cmd` y labels
resultaron **idénticos** a la imagen ya almacenada localmente: mismo contenido
OCI, no un reempaquetado. El comparador estricto cuenta **100** aprobados,
**100** accionables, **100** coincidencias exactas, **0** nuevos y **0**
desaparecidos; el baseline **no se regeneró**. Detalle en el reporte §AM.

*Observado el 2026-09-12 UTC:* la CI del HEAD de esa revalidación,
[34669960835](https://github.com/jeffersondavila/personal-blog-infra/actions/runs/34669960835),
por `push` sobre `a6bd1ec`, concluyó **`completed/success`** en el primer
intento, **44 s** de run y **19 de 19** pasos en verde. MinIO se descargó de
`quay.io` **sin credenciales ni secretos de registro**. S-09 devolvió
**CORRECTO**: postgres **0**, traefik **0**, MinIO **100** exactas y **0**
nuevas, Portainer **16** exactas y **0** nuevas, **116** identidades
comparadas. Gitleaks: **48** commits y los **541 157** bytes de log, **0**
hallazgos en ambos.

*Observado el 2026-09-12 UTC:* la CI del HEAD documental que quedó aprobado,
[34670245277](https://github.com/jeffersondavila/personal-blog-infra/actions/runs/34670245277),
por `push` sobre `a3434eb`, concluyó **`completed/success`** en el primer
intento, **42 s** de run, **19 de 19** pasos y el mismo resultado del gate.

El residual **no se resolvió**: son los mismos **100** hallazgos de MinIO
aceptados temporalmente bajo **R-018-3**, que sigue **ABIERTO**. La aprobación
**no corrige** esas vulnerabilidades ni las hace desaparecer: acepta su riesgo
de forma explícita, enumerado y vigilado por la CI, que falla ante cualquier
hallazgo accionable nuevo.

**Antecedente histórico del 2026-09-11, anterior a ese bloqueo:** local GREEN y
[CI Infra 34636624843](https://github.com/jeffersondavila/personal-blog-infra/actions/runs/34636624843),
`push` sobre `43c1bf2`, `completed/success`, 19 pasos verdes, run 56 s. El gate estricto
rechazó tres reclasificaciones de CVE-2026-56854 de CRITICAL a HIGH. Tras
revisión humana explícita se sustituyeron únicamente esas tres severidades
del baseline, sin cambiar imágenes, digests ni otros findings. Comparador y
pruebas intactos: **13/13 GREEN**; scan nuevo con **0** fuera del baseline.
El residual permanece aceptado temporalmente. D-021-A/B y el defecto del
comparador Resueltos; ese gate histórico comparó 116 identidades exactas,
0 fuera del baseline y residual visible. No certifica la CI del HEAD final,
que quedó bloqueada antes de ejecutar S-09.
**No aprobada**, así que el
avance **no cambia**. Iniciada el 2026-09-10 (Guatemala); el preflight y la
creación desde `main` quedaron verificados antes de comenzar la lectura
canónica. La implementación se detuvo al encontrar dos contradicciones
documentales independientes de clase D en la ficha/reporte de Task020.1:

- **B-021-1:** D-020-H figura como vigente y como decisión abierta. La
  limitación Windows pendiente no equivale a una decisión aprobada pendiente.
- **B-021-2:** la ficha afirma omitir hechos sobre la creación de su propio
  PR, pero su tabla inicial registra esa creación como hecho fechado válido.

**Desbloqueo autorizado y aplicado el 2026-09-10:** B-021-1 y B-021-2
**Resueltos**, con autorización explícita del usuario dentro de Task021. Se
conservaron los hechos fechados y se corrigieron únicamente las formulaciones
autorizadas en ficha/reporte Task020.1 y reporte Task020. El preflight
documental se reanudó después de la detención exigida por el prompt.
[Reporte Task021](../task-reports/TASK-021-report.md). No se creó otra maintenance.

**Medición técnica completada el 2026-09-10.** Inventario exacto, baseline de
Compose, validación de las dos familias de scripts, auditoría histórica de los
tres repositorios y cinco controles negativos locales: **todo verde**. El
historial de infra da **0 hallazgos** de secretos en 42 commits; el del
frontend, **0**; el del backend, **2 falsos positivos demostrados** en tests de
redacción, que no obligan a tocar ese repositorio.

**B-021-3 — Resuelto el 2026-09-11 por decisión explícita del usuario.** El
gate de vulnerabilidades de infraestructura **no podía quedar verde** con la
política de Task020 aplicada tal cual. Las dos imágenes que el proyecto
construye —`postgres` y `traefik`— están en **0** hallazgos, pero
`minio/minio` acumula **100** HIGH/CRITICAL con corrección aguas arriba y
`portainer-ce` **16**. **MinIO no tiene salida por actualización:** la imagen
fijada **ya es la última publicada en Docker Hub** y el release posterior de
GitHub no existe como imagen. Portainer solo bajaría a **9** con un salto de
versión mayor. Además MinIO está fijado también en el CI del backend, que
Task021 no puede modificar.

**Política adoptada:** las imágenes que **construye el proyecto** mantienen
**tolerancia cero** y su baseline está **vacío a propósito**; las de **terceros
fijadas por digest** se comparan por **identidad exacta** —ámbito, CVE,
paquete, versión instalada, severidad y `FixedVersion`— contra
[`security/vulnerability-baseline.json`](../../security/vulnerability-baseline.json),
que enumera los **100** hallazgos de MinIO y los **16** de Portainer aceptados
el 2026-09-11. La CI **falla** ante un hallazgo accionable nuevo, un digest
distinto del revisado, cualquier campo de identidad cambiado, un informe ilegible o un baseline
inválido. **No se usó** `.trivyignore`, umbral por cantidad, `|| true`,
`continue-on-error` ni exclusión de ninguna imagen: **un conteo no sirve como
allowlist**, porque podrían desaparecer cinco CVE y entrar otras cinco sin que
el número cambie. Propietarios del residual: **R-018-3** para MinIO y
**R-021-1** para Portainer. Detalle en §M, §N y §Ñ del
[reporte](../task-reports/TASK-021-report.md).

**Evidencia histórica del 2026-09-11, anterior a detectar el defecto.** El workflow **`CI Infra`** valida el
Compose con los **7** servicios, las **26** variables, los **6** scripts
PowerShell, los **3** Python, el **historial completo** de secretos y la porción
de **S-09** de infraestructura. *Observado el 2026-09-11 UTC:* la ejecución
**34604423915**, por `push` sobre `4808d7c`, terminó en
**`success`** en **51 s** con los **15** pasos declarados en verde (**18** registrados por GitHub), **44** commits
escaneados sin hallazgos y **116** hallazgos de imagen comparados, **0** fuera
del baseline. Los **1 861** renglones de log se auditaron: **0** secretos.

**El gate probó su utilidad en la primera ejecución, que falló.** La
**34604012128** terminó en `failure` porque la base de datos del scanner
reclasificó una CVE conocida de CRITICAL a HIGH, y la regla trataba cualquier
cambio de severidad como hallazgo nuevo. La implementación posterior permitió rebajas de severidad. La revisión
del 2026-09-11 determinó que esa relajación era un defecto funcional:
la política aprobada exige identidad completa, también `FixedVersion`,
y un nuevo run conforme antes de acreditar S-09 infraestructura. Los
conteos eran idénticos a los aprobados, así que un umbral por cantidad no
habría detectado nada.

*Contadores registrados durante esa fase pre-aprobación:* avance **20/41 —
49 %** y ETAPA 06 **2/3 — 67 %**, En progreso. Con la aprobación del 2026-09-12
pasaron a **21/41 — 51 %** y **3/3** tareas de la etapa. *En esa fecha* Task022 estaba
**Pendiente**; se inició el 2026-09-12 y quedó **Lista para validación** el 2026-09-12,
sin alterar el avance.
[Ficha Task021](../tasks/TASK-021-ci-infraestructura.md).

---

## Mantenimiento aprobado anterior a `Task/020.3` — `Task/020.2`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/020.2-Corregir-Autodescripcion-Obsoleta-de-Task020.1` |
| **Tipo** | Mantenimiento de gobierno documental |
| **Estado** | **Aprobada** ✔ el 2026-09-10 por el usuario |
| **Expresión de aprobación** | `approved: Task/020.2-Corregir-Autodescripcion-Obsoleta-de-Task020.1` |
| **Alcance** | Una celda de la tabla de archivos de [TASK-020.1-report.md](../task-reports/TASK-020.1-report.md): registro durante la fase pre-aprobación y promoción durante el cierre como último mantenimiento aprobado |
| **Cuenta en las 41 tareas** | **No.** Avance **20/41 — 49 %** y ETAPA 06 **2/3 — 67 %** sin cambios |
| **Repositorios** | `personal-blog-infra` únicamente |
| **Rama** | `Task/020.2-Corregir-Autodescripcion-Obsoleta-de-Task020.1`, nacida de `main` (`ebd6428`) |
| **Ficha** | [TASK-020.2](../tasks/TASK-020.2-correct-stale-self-description.md) |
| **Reporte** | [TASK-020.2-report.md](../task-reports/TASK-020.2-report.md) |

### Qué corrige

`Task/020.1` promovió su propio registro en STATUS a **Aprobada** y a «Último mantenimiento
aprobado», pero la tabla de archivos de su reporte siguió describiendo únicamente la fase
anterior: *«`Task/020.1` registrada como mantenimiento en curso»*. Era una descripción final
sin ancla temporal, contradicha por el propio STATUS, donde «Mantenimiento en curso»
aparecía **0 veces**. La celda relata ahora la transición completa —registro durante la fase
pre-aprobación y promoción durante el cierre— y conserva los dos momentos históricos.

Es el mismo patrón que [WORKFLOW §6.1](WORKFLOW.md) describe, aplicado esta vez a la
**autodescripción** de una tarea de mantenimiento: el texto que una tarea escribe sobre sí
misma envejece en cuanto su cierre modifica lo que describía.

### Qué NO cambia

No se reabre `Task/020` ni `Task/020.1`, ambas **Aprobadas**. *En la fecha de esta
maintenance* el avance quedó en **20/41 — 49 %** y la ETAPA 06 en **2/3 — 67 %**, sin
completarse; `Task/021` seguía **Pendiente y no iniciada**. Su ejecución y aprobación
posteriores constan en «Última tarea aprobada». No se tocó backend, frontend, código, tests, workflows, `Dockerfile`,
Terraform, ADR, ROADMAP, STAGE-06 ni la ficha y el reporte de `Task/020`. Es el séptimo
mantenimiento documental, tras `Task/004.2`, `Task/006.1`, `Task/009.1`, `Task/013.1`,
`Task/019.1` y `Task/020.1`.

---

## Mantenimiento aprobado anterior — `Task/020.1`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/020.1-Corregir-Drift-Documental-Post-Merge` |
| **Tipo** | Mantenimiento de gobierno documental posterior a la fusión |
| **Estado** | **Aprobada** ✔ el 2026-09-10 por el usuario |
| **Expresión de aprobación** | `approved: Task/020.1-Corregir-Drift-Documental-Post-Merge` |
| **Cuenta en las 41 tareas** | **No.** Avance global y ETAPA 06 **sin cambios** |
| **Repositorios** | `personal-blog-infra` únicamente |
| **Rama** | `Task/020.1-Corregir-Drift-Documental-Post-Merge`, nacida de `main` (`68469dd`) |
| **Ficha** | [TASK-020.1](../tasks/TASK-020.1-correct-post-merge-documentation-drift.md) |
| **Reporte** | [TASK-020.1-report.md](../task-reports/TASK-020.1-report.md) |

### Qué corrige

`Task/020` documentó su cierre **antes** de que el usuario fusionara los pull request, así
que dejó escrito en presente lo que el paso siguiente del flujo volvió falso: que los PR
quedaban sin fusionar, que la rama remota se conservaba y que la normalización `main → dev`
estaba pendiente. Son **nueve** afirmaciones de clase **C**, ya convertidas en hechos
fechados. Es el mismo defecto estructural que [WORKFLOW §6.1](WORKFLOW.md) describe.

A eso se sumaron **ocho** contradicciones de clase **D**, dos de ellas ya detectadas y
declaradas fuera de alcance por `Task/020`: **B-020-4**, el contador vivo dentro del
registro histórico de `Task/002.1`, y **B-020-5**, los cinco encabezados «Última tarea
aprobada» simultáneos. Las otras seis son conteos internos del reporte de `Task/020` que no
cuadraban entre sí: ejecuciones de Actions, commits, documentos y alcance del barrido de
secretos.

### Qué NO cambia

No se reabre `Task/020`, que sigue **Aprobada**. **R-14** sigue **Cerrado** y **S-09
backend** satisfecho. *En la fecha de esta maintenance* la ETAPA 06 quedó en **2/3 —
67 %**, sin completarse, y el avance en **20/41 — 49 %**; `Task/021` seguía **Pendiente y
no iniciada**. Su ejecución y aprobación posteriores constan en «Última tarea aprobada». No se tocó
backend, frontend, código, tests, workflows, locks, `Dockerfile`, Terraform ni ningún ADR.
No se repitió la normalización de Git, ya completada y verificada. Es el sexto
mantenimiento de este tipo, tras `Task/004.2`, `Task/006.1`, `Task/009.1`, `Task/013.1` y
`Task/019.1`.

---

## Mantenimiento aprobado previo — `Task/019.1`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/019.1-Corregir-Drift-Documental-Post-Merge` |
| **Tipo** | Mantenimiento de gobierno documental |
| **Estado** | **Aprobada** ✔ el 2026-09-09 por el usuario |
| **Cuenta en las 41 tareas** | **No.** Avance global y ETAPA 06 **sin cambios** |
| **Repositorios** | `personal-blog-infra` únicamente |
| **Rama** | `Task/019.1-Corregir-Drift-Documental-Post-Merge`, nacida de `main` (`32474e5`) |
| **Ficha** | [TASK-019.1](../tasks/TASK-019.1-correct-post-merge-documentation-drift.md) |
| **Reporte** | [TASK-019.1-report.md](../task-reports/TASK-019.1-report.md) |

### Qué corrige

`Task/019` fue la **primera tarea cuya evidencia dependía de su propio cierre**: el trigger
`pull_request` del workflow no se ejecuta sin un pull request, y crear uno antes de aprobar
está prohibido. Su documentación se redactó cuando solo estaba acreditado el trigger `push`
y lo dejó escrito **en presente**. Minutos después el propio flujo aprobado produjo la
evidencia que faltaba, y esas afirmaciones pasaron a ser **falsas**.

Se encontraron **ocho** afirmaciones de clase **C** —dos en STAGE-06, dos en el reporte de
`Task/019`, tres en su ficha y una en este documento— y se convirtieron en hechos
históricos fechados, separando en cada caso los **dos momentos**: lo acreditado en el
bootstrap y lo acreditado durante el cierre.

Se corrigió además **una** contradicción de clase **D**: la tabla del criterio 12 del
reporte de `Task/019` seguía calificando sus decisiones técnicas de *Propuesta — pendiente
de aprobación*, cuando la aprobación del 2026-09-08 ya las había promovido a **vigentes**
en la ficha §12 y en STAGE-06.

### Qué NO cambia

No se tocó ningún archivo de `personal-blog-frontend` ni de `personal-blog-backend`, ni el
workflow, ni la configuración de Vite o TypeScript. No se reabrió `Task/019`, no se repitió
la normalización de Git —ya completada y verificada— y no se alteró ningún contador:
**19/41 — 46 %** y ETAPA 06 **1/3 — 33 %**. `DEFINITION_OF_DONE.md` y `WORKFLOW.md`
permanecen intactos. Es el quinto mantenimiento de este tipo, tras `Task/004.2`,
`Task/006.1`, `Task/009.1` y `Task/013.1`.

### Lección registrada para `Task/020` y `Task/021`

Ambas tendrán el mismo problema estructural. Conviene redactar desde el principio «al
momento de este reporte no se había observado X» en lugar de «la tarea no aporta evidencia
de X»: la primera forma envejece sin volverse falsa. **No modifica el WORKFLOW ni la
Definition of Done**; queda como observación en el [reporte](../task-reports/TASK-019.1-report.md) §8.

---

## Tarea aprobada anterior — `Task/020-CI-Backend`

**Aprobada el 2026-09-10** mediante `approved: Task/020-CI-Backend`, en
`personal-blog-backend` (funcional) e infra (gobierno documental). **El frontend
no participa.** Segunda tarea de la ETAPA 06. Avance: **20/41 — 49 %**,
ETAPA 06 **2/3 — 67 %**.

### Qué entrega

Un workflow de GitHub Actions, `CI Backend`, que ejecuta en cada `push` y
`pull_request` —sin filtros de ramas ni rutas— los gates canónicos del backend en
un único job de `ubuntu-24.04` con **Python 3.12.14**, el mismo parche que fija el
`Dockerfile` por digest: *lock* al día, instalación con `--require-hashes`,
`pip check`, formato, lint, tipos, migraciones sobre PostgreSQL real, la suite
completa con `-W error`, auditoría de dependencias, construcción de la imagen y
escaneo con Trivy. `contents: read`, `persist-credentials: false`, Actions
fijadas por SHA de commit, `uv` y Trivy por versión y digest verificado, y
`pip-audit` por versión exacta.

**PostgreSQL y MinIO son efímeros del propio runner**, con las dos bases que el
harness exige y la marca de seguridad `personal-blog:test-database` escrita
dentro de la base. No se usa ningún secreto del proyecto.

**Cierra R-14.** `requirements.lock` y `requirements-dev.lock` fijan el cierre
transitivo con `--hash=sha256:` para Linux x86_64 y CPython 3.12, generados desde
`pyproject.toml` —única fuente manual— con `uv` y una fecha de índice fija que
hace la resolución determinista. La CI regenera y exige `git diff --exit-code`.
`requirements.txt` y `requirements-dev.txt` se eliminaron.

Cierra la **porción backend de S-09**: la auditoría pasa a ser automática, sobre
los dos *locks*, sin umbral ni exclusiones.

### Qué NO entrega

**S-09 no queda cerrado globalmente:** infra es `Task/021`, que también cubre el
**escaneo de secretos de todo el historial**. No se habilita paralelismo de la
suite (**R-37**). El `.venv` de Windows **queda fuera** del árbol bloqueado, por
una razón medida: los *locks* exigen `uvloop`, que no publica distribución de
Windows. No se añaden cobertura mínima, E2E, despliegue, cloud, OIDC, secretos ni
configuración de GitHub.

### Evidencia del cierre

*Observado el 2026-09-10 (Guatemala) / UTC:* **cuatro** ejecuciones `push` en
**`success`**. La última, **34488083060**, concluyó en **295 s** con los **21**
pasos en verde, **1855** pruebas y **0** omitidas en 186,16 s, las dos auditorías
de dependencias sin hallazgos, **168** vulnerabilidades de inventario en la
imagen y **0** accionables, permisos `Contents: read` / `Metadata: read` y **0**
patrones de secreto real en el log. Los **siete** controles negativos de gates y
los **tres** del escáner son **locales** y están etiquetados como tales.

El baseline destapó **dos defectos reales y preexistentes**, invisibles hasta
resolver las dependencias en Linux, y los dos se corrigieron: `anyio` 4.15.0
marcó obsoleto un alias que `starlette.testclient` sigue usando, y `pytest -W
error` no llegaba a recolectar; y `pip-audit` devolvió **tres vulnerabilidades
con corrección publicada** en `httpx2` 2.10.0, una **HIGH**, que motivaron una
detención y la subida autorizada a 2.12.0. **0 dependencias nuevas.**

### Decisiones y riesgos

Las decisiones de implementación de la
[ficha §12](../tasks/TASK-020-ci-backend.md), **D-020-A** a **D-020-H**, quedan
**vigentes**. **No hay ADR nuevo**: son decisiones reversibles dentro del stack
aprobado.

**R-14 CERRADO.** **R-15** sigue **Abierto**, ahora *detectado* por la CI: hoy la
imagen no tiene ningún HIGH o CRITICAL con corrección publicada. **R-17** sigue
**Abierto y sin cambio**: Task020 **no** añadió refuerzo automático de la
evidencia RED → GREEN, y se registra para no dar por hecho un cierre que no
ocurrió. **R-37** sigue **Abierto**, sin paralelismo habilitado.

Siete hallazgos documentales se detectaron y resolvieron durante la tarea:
**B-020-1/2/3** en el preflight y **D-020-1/2/3** en la revisión previa a la
aprobación. El control negativo **remoto** sigue sin autorizar.

### Cierre y normalización

*Observado el 2026-09-10 UTC.* El cierre aprobado integró la rama en `dev` con
merge `--no-ff` en los dos repositorios y creó los pull request
**`Task/020-CI-Backend → main`**, dejados para revisión manual del usuario.
Después el usuario los fusionó y eliminó las dos ramas Task remotas, y la
normalización `main → dev` quedó completada. Hechos fechados; el estado operativo
vigente se consulta en Git y GitHub ([WORKFLOW §6.1](WORKFLOW.md)).

| Repositorio | PR | `mergedAt` | Merge commit | Normalización `dev` |
| --- | --- | --- | --- | --- |
| backend | `#15` | 2026-09-10T14:42:42Z | `8055878` | `5fedcb3` |
| infra | `#36` | 2026-09-10T14:42:24Z | `68469dd` | `122c90a` |

El cierre y la fusión produjeron además las dos ejecuciones de Actions que la
tarea no podía tener antes: **34489982595**, evento `pull_request` sobre
`22af3f1`, y **34491446991, attempt 1 (2026-09-10)**, evento `push` sobre `dev` con head en el merge de
normalización. Las dos en **`success`**, con sus **21** pasos en verde, **1855**
pruebas y **0** omitidas. El workflow del backend tiene así evidencia real de sus
dos triggers y un verde sobre `dev`; eso **no** completa la ETAPA 06, cuyos
criterios de salida exigen los tres repositorios.

Detalle completo en el [reporte](../task-reports/TASK-020-report.md).

---

## Tarea aprobada anterior — `Task/019-CI-Frontend`

**Aprobada el 2026-09-08** mediante `approved: Task/019-CI-Frontend`, en
`personal-blog-frontend` (funcional) e infra (gobierno documental). **El backend
no participa.** Primera tarea de la ETAPA 06. Avance: **19/41 — 46 %**,
ETAPA 06 **1/3 — 33 %**.

### Qué entrega

Un workflow de GitHub Actions, `CI Frontend`, que ejecuta en cada `push` y
`pull_request` —sin filtros de ramas ni rutas— los gates canónicos del frontend
en un único job de `ubuntu-24.04`: `npm ci`, `format:check`, `lint`, `typecheck`,
`build` y `test:run`, más `npm audit`. **El build precede a las pruebas** porque
las guardas de SEO y P-05 usan `describe.skipIf(!hayBuild)` y se omitirían en un
checkout limpio. Runtime **Node 22.23.2**, el mismo parche del builder del
Dockerfile. Instalación por lockfile, caché de npm derivada de
`package-lock.json`, `contents: read`, `persist-credentials: false`, acciones
oficiales fijadas por SHA de commit, concurrencia por workflow, evento y
referencia, y un límite de diez minutos por job.

Cierra la **porción frontend de S-09**: la auditoría puntual de `Task/018` pasa a
ser automática, sin umbral de tolerancia ni lista de exclusiones.

### Qué NO entrega

**S-09 no queda cerrado globalmente:** backend es `Task/020` e infra `Task/021`.
El **escaneo de secretos de todo el historial** sigue asignado a `Task/021` y al
cierre global de la etapa. Los checks de Terraform llegan con `Task/025`, cuando
exista IaC real. No se añaden matrix, cobertura mínima, E2E, Lighthouse, build de
Docker, despliegue, cloud, OIDC, secretos ni configuración de GitHub.

### Evidencia del cierre

*Observado el 2026-09-08 (Guatemala) / 2026-09-09 UTC:* la ejecución
**34305529115**, disparada por `push`, concluyó **`success`** en **79 s** —job de
**76 s**— con los once pasos declarados en verde, **704** pruebas en **75**
archivos y **0** vulnerabilidades. Los controles negativos de lint, tipos,
pruebas y build son **locales** y están etiquetados como tales: acreditan que
cada gate rechaza su defecto y vuelve a verde tras restaurar el archivo por
hash, **no** que GitHub haya rechazado un commit roto.

La advertencia heredada del futuro cargador nativo de Vite se reprodujo, se
corrigió con imports `.ts` explícitos y quedó protegida por una regresión
permanente, `vite.config.test.ts`. Los artefactos de `dist` coinciden byte a byte
con los del build previo. **0 dependencias nuevas.**

### Decisiones y riesgos

Las decisiones de implementación de la
[ficha §12](../tasks/TASK-019-ci-frontend.md) quedan **vigentes**. **No hay ADR
nuevo**: son decisiones reversibles dentro del stack aprobado.

**R-016-1 continúa Abierto.** El baseline lo reprodujo —702 de 703, timeout en
`formularios.test.tsx`— y el runner no, pero una ejecución remota verde aislada
no cierra un fallo por sensibilidad temporal. El **control negativo remoto**
sigue sin autorizar: publicar una mutación deliberadamente rota exige un permiso
adicional del usuario.

Detalle completo en el [reporte](../task-reports/TASK-019-report.md), §J y §R.

---

## Tarea aprobada anterior — `Task/018-Endurecimiento-de-Seguridad`

**Aprobada el 2026-09-08** mediante
`approved: Task/018-Endurecimiento-de-Seguridad`, en backend, frontend e infra.
Entrega controles locales de **S-01/03/04/05/07/08/10/11** y cierra **E-06** por
HTTP. Las decisiones de implementación de la [ficha §12](../tasks/TASK-018-security-hardening.md)
quedan **vigentes**. No hay ADR nuevo; **D-21** continúa **Abierta** y **ADR-009**
en **Propuesta**. Avance: **18/41 — 44 %**, ETAPA 05 **3/3 — 100 %**.

Los riesgos residuales, incluidos **R-09**, **R-12**, **R-018-1** a **R-018-4**,
**R-44** y **R-46**, conservan sus límites y propietarios. Evidencia y validaciones
del cierre en el [reporte](../task-reports/TASK-018-report.md), §R y §X.

---

## Tarea aprobada anterior — `Task/017-Observabilidad-Local`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/017-Observabilidad-Local` |
| **Etapa** | ETAPA 05 — Calidad y Seguridad |
| **Estado** | **Aprobada** el 2026-09-06 por jeffersondavila |
| **Repositorios** | `personal-blog-backend` (funcional) · `personal-blog-infra` (gobierno, Traefik, runbook). **El frontend no participa** |
| **Dependencias** | `Task/014`, `Task/015` y `Task/016`, todas **Aprobadas** |
| **Documentos** | [ficha](../tasks/TASK-017-local-observability.md) · [reporte](../task-reports/TASK-017-report.md) |
| **Pruebas** | **1808** en verde, **1** omitida (`time.tzset` no existe en Windows), `-W error`, con PostgreSQL y MinIO reales. Baseline previo: 1631 |
| **Dependencias nuevas** | **0** |

### Qué entrega

| Requisito | Alcance conseguido |
| --- | --- |
| **O-01** | Logs JSON por `stdout`, una línea por evento; el formato `text` conserva redacción y correlation ID |
| **O-02** | `X-Request-ID` fijada como contrato (api-contracts §9.1–§9.3): 8–64 caracteres de `[A-Za-z0-9_-]`, UUIDv4 al generar, y política *fail-safe* ante cabecera inválida o repetida |
| **O-03** | `/health` **verificado** como liveness: no consulta dependencias |
| **O-04** | `GET /ready` comprueba PostgreSQL y almacenamiento con **presupuesto total** —no una suma de timeouts—, y responde `503` sin nombrar el componente |
| **O-05** | *Participación*: el `AuditEvent` lleva el **mismo** `request_id` que la respuesta y los logs. El requisito lo cumplen `Task/011` y `Task/012` |
| **O-07** | Logs del backend legibles por Docker — **verificado por el agente**. La comprobación en la **interfaz** de Portainer la cubre la aprobación del usuario; no se registra como evidencia del agente porque no lo fue |
| **O-08** | Redacción automática e idempotente por nombre de campo y por forma del valor, aplicada también a la cadena de excepciones |

### Qué NO entrega

**O-06**, **O-09** y **O-10** siguen fuera: son observabilidad **cloud** y del VPS, con
propietarios `Task/029`, `Task/031`, `Task/040` y `Task/041`. El endurecimiento de la
política de redacción sigue siendo de `Task/018`. `Task/017` **no** crea recursos cloud ni
introduce Grafana, Prometheus, Loki, Alloy, CloudWatch ni OpenTelemetry.

### Aprobación

Aprobada con la expresión exacta `approved: Task/017-Observabilidad-Local`.

**Vigentes desde la aprobación:** la cabecera **`X-Request-ID`** y su formato; la política
*fail-safe* ante cabecera inválida o repetida; **no** exponer `request_id` en el DTO del
historial; `/ready` sin nombrar el componente que falló; la sonda por `ListObjectsV2` acotado;
el **presupuesto total** de `/ready` por debajo del `timeout` del proxy; la recomendación **C**
—Docker en `/health`, Traefik en `/ready`—; y el mecanismo de redacción. Detalle en la
[ficha](../tasks/TASK-017-local-observability.md) §26.

**Registro honesto del alcance.** El veredicto previo a la aprobación fue **NO LISTA** por un
único punto: la comprobación **visual** en la interfaz de Portainer, que la sesión de
implementación no pudo producir por no disponer de navegador. **La cubre la aprobación del
usuario**, no una evidencia del agente, y así consta en el [reporte](../task-reports/TASK-017-report.md) §22.

---

## Tarea aprobada anterior — `Task/016-SEO-Accesibilidad-y-Rendimiento`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/016-SEO-Accesibilidad-y-Rendimiento` |
| **Etapa** | ETAPA 05 — Calidad y Seguridad |
| **Estado** | **Aprobada** el 2026-09-06 por jeffersondavila |
| **Repositorios** | frontend, backend, infra (documentación + ***wiring* local mínimo**) |
| **Dependencias** | `Task/014` y `Task/015`, ambas **Aprobadas** el 2026-09-05 |
| **Documentos** | [ficha](../tasks/TASK-016-seo-accessibility-performance.md) · [reporte](../task-reports/TASK-016-report.md) · [ADR-009](../adr/ADR-009-rendering-strategy-for-crawlers.md) |
| **Avance** | Cuenta en el avance: **16 de 41 — 39 %**. Completa **1 de 3** de la ETAPA 05 |

### Qué entrega

| Requisito | Estado |
| --- | --- |
| **E-02**, **E-04**, **E-07** | **Cumplidos con JavaScript**; parciales sin él |
| **E-03** Open Graph | **NO cerrado** — motivo medido, abajo |
| **E-05** Sitemap | **Cumplido en ambos canales** |
| **E-06** `robots.txt` y `noindex` | **Parcial** — la garantía sin JavaScript es `Task/018` |
| **E-08** | **Cumplido por construcción**, fijado por prueba con PostgreSQL real |
| **A-01…A-08** | Auditados en navegador real. **A-04** bloqueado por falta de contenido |
| **P-01, P-03, P-04, P-05** | Umbrales **U-1 a U-9** fijados y medidos |

### El resultado central: volver a medir después de implementar

`Task/005.5` exigía **comprobar**, no suponer. Se midió en cuatro canales antes y después.

Con JavaScript, las 11 superficies públicas tienen `title`, `description`, `canonical`,
Open Graph y JSON-LD **propios y correctos por URL**. **Sin** JavaScript, un *crawler*
sigue recibiendo **cero** metadatos propios de la URL — igual que antes de escribir el
código.

> **El problema no era falta de código: es el modelo de *rendering*.** Y afecta a **E-03**
> en particular porque su propósito canónico son las redes sociales (`MVP_SCOPE.md` §2.2),
> cuyos *crawlers* no ejecutan JavaScript.

Por eso se abre **D-21** con **ADR-009** en estado **Propuesta**, **sin elegir** SSR, SSG
ni prerender. **ADR-005 sigue Aceptado** y el *stack* no cambia. Es exactamente lo que
`STAGE-05` manda hacer, y donde manda detenerse.

### Dos defectos medidos y corregidos

`GET /robots.txt` y `GET /sitemap.xml` devolvían **HTTP 200 con el `index.html` de la
SPA**. Ahora responden `text/plain` y `application/xml`. Un `200` con contenido no
analizable es peor que un `404`.

### Evidencia de accesibilidad

**139 paradas de teclado** en 10 superficies: **0** sin indicador de foco, **0** problemas
estáticos, **10/10** rutas sin trampa de foco. **40 mediciones** de desbordamiento
(10 superficies × 4 anchos): **0** elementos desbordados — absorbe la deuda 2 de
`Task/015`. **A-08** verificado provocando un error real.

**No se afirma WCAG 2.1 AA del producto:** un recorrido automático cubre una fracción de
los criterios, y **A-04** no puede observarse sin contenido.

### Decisiones tomadas, ninguna vigente todavía

| # | Decisión | Qué **no** decide |
| --- | --- | --- |
| **D-016-A** | `og:image` es un activo **estático** del sitio, versionado en `public/` | Nada de **D-08**: no crea URL estable de medios, ni caché, ni TTL, ni CDN |
| **D-016-B** | El **backend** genera `sitemap.xml` en *runtime* | No amplía el contrato más de lo necesario: `updated_at` no se expone |
| **D-21** | *(abierta, no resuelta)* Estrategia de *rendering* | No elige ninguna opción; ADR-009 queda en **Propuesta** |

### Bloqueos — cuatro, todos parciales

**B-016-1** `og:image` por contenido — **sigue ABIERTO** tras resolverse **D-08** para el MVP el 2026-09-28: su decisión 4 es que **no exista** URL estable por contenido, así que la limitación queda **aceptada como producto**, no desbloqueada (**D-08**, `Task/030`) · **B-016-2** Open Graph por
URL sin JavaScript (**D-21**) · **B-016-3** código HTTP `404` (`Task/034`) · **B-016-4**
evidencia con contenido real (`Task/022`). Ninguno impidió entregar.

La base local no tiene contenido **ni administrador**, y **no se fabricó ninguno** para
maquillar evidencia.

### Validaciones

| Repositorio | Resultado |
| --- | --- |
| frontend | `format:check`, `lint`, `typecheck` y `build` en **exit 0**; **688 / 688** pruebas en **72** archivos (desde 600/67); guardas SEO **15/15** y **P-05** **27/27** |
| backend | `ruff`, `ruff format` y `mypy` (strict, 295 archivos) en **exit 0**; **1631 passed, 1 skipped** con PostgreSQL y MinIO reales y `-W error` (desde 1572); imagen Docker construye |
| infra | `docker compose config` **válido** |

**Sin migración nueva:** ni el sitemap ni la miniatura tocan el esquema físico.

### Cero dependencias nuevas, verificado

`react-helmet` y `react-helmet-async` se descartaron **por medición**: React 19.2.8 iza
`<title>`, `<meta>` y `<link>` al `<head>` de forma nativa. `axe`, `lighthouse` y
`playwright` también: el arnés de Chrome *headless* por CDP de `Task/013` y `Task/014`
cubrió teclado, foco, semántica, LCP, CLS, red y responsive con **0** dependencias.

### Riesgo vivo registrado

**R-016-1** — la suite del frontend es sensible a la carga de la máquina. Ya fallaba de
forma intermitente **antes** de esta tarea. Mitigado calibrando el techo de espera de
Testing Library a 4000 ms, número **derivado de medir** la suite entera
(p50 = 5 ms, p95 = 494 ms, p99 = 1050 ms, máximo = 1879 ms), no elegido. Relevante para
`Task/019`.

### Aprobación — 2026-09-06

Aprobada con la expresión exacta `approved: Task/016-SEO-Accesibilidad-y-Rendimiento`.

**Vigentes desde la aprobación:** **D-016-A** (`og:image` estático), **D-016-B** (sitemap
en el backend), los umbrales **U-1 a U-9** de `non-functional-requirements.md` §2, el
contrato de `GET /sitemap.xml`, el campo `thumbnail_access_url` y la clasificación
`infra (documentación + wiring local mínimo)`.

**Lo que la aprobación NO decide.** Es la distinción más importante de esta tarea:

| Elemento | Estado | Por qué |
| --- | --- | --- |
| **D-21** | **Abierta** | Se aprobó **haber abierto** la reconsideración con evidencia, no haber elegido estrategia |
| **ADR-009** | **Propuesta** | Documenta una decisión **todavía no tomada**: no hay nada que aceptar |
| **ADR-005** | **Aceptado**, intacto | El Markdown se sigue renderizando en cliente |
| **E-03** | **No cerrado** | Por URL exige que el *crawler* ejecute JavaScript |
| **E-06** | **Parcial** | La garantía sin JavaScript es `X-Robots-Tag`, de `Task/018` |
| **D-08** | **Abierta** | Se respondió qué URL usa `og:image`; no se cerró la decisión |

### Excepciones autorizadas al rol de `infra`

`infra` entró como repositorio **documental**. El usuario autorizó expresamente **tres
líneas de *wiring* local**, cada una por separado y todas necesarias para que la tarea
funcionara en local:

| # | Archivo | Qué añade |
| --- | --- | --- |
| 1 | `docker-compose.yml` | `BLOG_PUBLIC_SITE_BASE_URL` en el servicio `backend` |
| 2 | `docker/traefik/dynamic/routes.yml` | El enrutado de `/sitemap.xml` hacia el backend |
| 3 | `docker-compose.yml` | `VITE_SITE_BASE_URL` en `build.args` del `frontend` |

Por eso la clasificación durable de la tarea es
**`infra (documentación + wiring local mínimo)`**, y no `infra (documentación)`. **No** la
convierte en una tarea de infraestructura funcional: Nginx y su compresión, CORS,
cabeceras, `X-Robots-Tag` y Cloudflare Pages siguen fuera, con su propietario.

La línea 2 no hace falta en producción: el `Sitemap:` apunta al dominio del API, servido
por API Gateway sin Traefik de por medio. La 3 evita que `canonical`, `og:url` y
`og:image` queden acoplados a un puerto fijo, y se verificó **sin tocar `.env`**: al
resolver la configuración con `TRAEFIK_HTTP_HOST_PORT=9317`, ambos argumentos de build
pasan a `http://localhost:9317`.

---

## Tarea aprobada anterior — `Task/015-Panel-Administrativo`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/015-Panel-Administrativo` |
| **Etapa** | ETAPA 04 — Experiencia del Usuario |
| **Tipo** | **Tarea oficial del roadmap.** Cuenta dentro de las **15 de 41 aprobadas** |
| **Estado** | **Aprobada** el 2026-09-05 por jeffersondavila mediante `approved: Task/015-Panel-Administrativo`. **Sin bloqueos canónicos** |
| **Repositorios** | `personal-blog-frontend` (funcional) · `personal-blog-infra` (gobierno documental). `personal-blog-backend` **sin rama y sin cambios** |
| **Rama** | `Task/015-Panel-Administrativo`, nacida de `main` con `HEAD == main` verificado y actualizada por avance rápido al `main` que incorpora `Task/012.1` |
| **Dependencias** | `Task/013` y `Task/014` — **Aprobadas** ✔; contratos de `Task/010`, `Task/011`, `Task/012` y `Task/012.1` — **Aprobados** ✔ |
| **Ficha** | [TASK-015](../tasks/TASK-015-admin-panel.md) |
| **Reporte** | [TASK-015-report.md](../task-reports/TASK-015-report.md) |

### Qué construye

Las **18 superficies** del panel administrativo —acceso, dashboard, listados y formularios de
los cuatro tipos publicables, etiquetas, biblioteca de medios, perfil y 404 del panel— sobre
las primitivas de `Task/013` y los **27 patrones de ruta / 39 operaciones HTTP** cerrados por
`Task/011`, `Task/012` y `Task/012.1`. Incluye sesión administrativa sobre la cookie
`HttpOnly`, editor Markdown con **vista previa por el mismo pipeline sanitizado** de
`Task/014`, carga y selección de imágenes, y las transiciones de publicación como
subrecursos.

### Qué asume y qué difiere

Asume **A-03** (labels asociadas), **A-08** (errores anunciados), **S-03** en la vista previa
y **P-05** (el panel no viaja en el código público). Continúa **A-01** y **A-02**; preserva
**A-04** a **A-07**. **No** hace auditoría de accesibilidad ni SEO (`Task/016`), ni CORS ni
cabeceras (`Task/018`), ni toca el backend.

### Dashboard mínimo — las tres piezas, ya construibles

`Task/012.1` cerró la laguna que impedía la tercera. `MVP_SCOPE.md` §3.3 queda completo
dentro de `Task/015`:

| Pieza | Fuente de datos |
| --- | --- |
| Conteo por tipo y estado | `GET /admin/{recurso}?status={estado}&page_size=1`, leyendo `total` |
| Últimos elementos modificados | `GET /admin/{recurso}?page_size=5`, ya ordenado `updated_at` desc |
| **Últimos eventos de auditoría** | **`GET /api/v1/admin/audit-events`** — `Task/012.1`, **Aprobada** |

### Decisiones vigentes

**D-015-A** a **D-015-H**, más **D-015-J** y **D-015-K**, **Vigentes** por la aprobación
del usuario del 2026-09-05. **D-04 queda resuelta**: `<textarea>` nativo más
`MarkdownContent`, con **cero dependencias nuevas**. Registro en
[open-decisions.md](../architecture/open-decisions.md#d-04--editor-markdown--resuelta).

**D-015-I quedó retirada** el 2026-09-05 y **no se restaura**. Proponía entregar dos de las
tres partes del dashboard y diferir los eventos de auditoría a `Task/017`, cuyos repositorios
son `backend, infra` —sin `frontend`— y que **depende de `Task/015`**. La resolución real fue
`Task/012.1`.

### Qué se validó (2026-09-05)

| Aspecto | Resultado |
| --- | --- |
| Pruebas | **600 / 600** en 67 archivos. Baseline heredado: **440**. **+160** nuevas (**+43** en la corrección auth) |
| Compuertas | `format:check`, `lint`, `typecheck` y `build` sin errores |
| Dependencias | **0 nuevas**: `package.json` y el lockfile **sin cambios** |
| **P-05** | Las cinco comprobaciones en verde sobre `dist/` real, con **mutación** que las pone rojas y se revierte |
| Dashboard | **17 peticiones** —12 + 4 + 1— fijadas por prueba, y las tres piezas de `MVP_SCOPE.md` §3.3 |
| A-03 / A-08 | Etiquetas asociadas y errores anunciados, con prueba por superficie |
| Backend | **Sin rama y sin cambios** |

**Limitación declarada:** no se ejecutó la validación visual a 320, 390, 768 y 1280 px —esta
sesión no dispone de automatización de navegador—, y sin administrador ni perfil en la base
local (`Task/022`) el recorrido funcional real no puede completarse. Detalle en el
[reporte](../task-reports/TASK-015-report.md) §14.

### Limitaciones declaradas

1. **No se pueden insertar imágenes dentro del cuerpo Markdown**: `access_url` caduca y no
   debe almacenarse (`api-contracts.md` §12). La URL estable es **D-08** (`Task/030`).
2. **No hay administrador ni perfil en la base local**: la semilla es de `Task/022`, así que
   el recorrido funcional en el navegador quedará parcialmente sin validar.
3. **El backend no tiene middleware CORS** (`Task/018`): en local el panel debe servirse en
   el mismo origen que el API.
4. **`request_id` no está en el DTO del historial** (`v1` de `Task/012.1`): el panel no puede
   mostrar el correlation ID de un evento hasta que `Task/017` fije su cabecera.

---

## Mantenimiento funcional anterior — `Task/012.1-Exponer-Auditoria-Para-Dashboard`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/012.1-Exponer-Auditoria-Para-Dashboard` |
| **Tipo** | **Mantenimiento funcional de la API administrativa.** **No cuenta** dentro de las 41 y **no altera el avance** |
| **Estado** | **Aprobada** ✔ el 2026-09-05 por jeffersondavila (definición e implementación el mismo día) |
| **Dependencia** | `Task/012-API-Administrativa` — **Aprobada** ✔ |
| **Repositorios** | `personal-blog-backend` (funcional) · `personal-blog-infra` (gobierno y contratos). `personal-blog-frontend` **sin rama y sin cambios** |
| **Rama** | `Task/012.1-Exponer-Auditoria-Para-Dashboard`, nacida de `main` en **worktrees dedicados**, con `HEAD == main` verificado: `ce166fb7…` (backend) · `5a8f4c8e…` (infra) |
| **Ficha** | [TASK-012.1](../tasks/TASK-012.1-audit-events-for-dashboard.md) |
| **Reporte** | [TASK-012.1-report.md](../task-reports/TASK-012.1-report.md) |

### Por qué existe

`MVP_SCOPE.md` §3.3 fija como **alcance mínimo** del dashboard tres cosas: conteo por tipo y
estado, últimos elementos modificados y **últimos eventos de auditoría**. Las dos primeras ya
se construían con el contrato de `Task/012`; la tercera **no**: ninguna de las **38
operaciones HTTP** administrativas de entonces leía `audit_events`. El módulo `audit` del
backend no tenía capa `presentation`, su puerto de dominio declaraba un solo método
—`registrar`— y no existía ninguna consulta. El frontend tampoco podía alcanzar la tabla:
`software-architecture.md` §5 lo prohíbe expresamente.

Con esta tarea el inventario administrativo pasa a **27 patrones de ruta / 39 operaciones
HTTP**, y la operación 39.ª es justamente la que faltaba.

Es una **laguna del contrato**, detectada al reconstruir el alcance del panel administrativo,
y bloquea que ese panel entregue su dashboard mínimo.

### Qué entrega

**Una** operación administrativa autenticada de solo lectura —`GET
/api/v1/admin/audit-events`—, paginada con la envoltura única del proyecto, ordenada por
`occurred_at` descendente con desempate por `id` ascendente, **sin filtros** y con un DTO de
**cinco** campos: `id`, `occurred_at`, `action`, `entity_type` y `entity_id`.

**No expone** `ip_address`, `actor_id`, `event_metadata` ni `request_id`. **No requiere
migración**: `ix_audit_events_occurred_at` ya existe desde la migración `0002`, creado
—según `data-model.md` §5— justamente para el *«listado cronológico del historial»*.

### Qué NO cambia

La inmutabilidad de `AuditEvent` sigue intacta: no hay `POST`, `PUT`, `PATCH` ni `DELETE`, y
las guardas de `Task/008` no se tocan. **Leer el historial no genera un evento nuevo**
(`CONTENT_MODEL.md` §3.9). No se modifica cómo, cuándo ni qué se audita.

### Hallazgo registrado antes de tocar nada

Dos afirmaciones vigentes se apoyan en la premisa *«ninguna fuente pide exponer el historial
por API en el MVP»*, que `MVP_SCOPE.md` §3.3 contradice: el test de contrato
`test_no_se_expone_ninguna_ruta_de_auditoria` y la regla **B-08** de
`security-boundaries.md` §12.1. Ambas se enmiendan **como entregable declarado**, con el
motivo canónico de `BACKEND_TESTING_STRATEGY.md` §9. La **invariante** de solo-creación que
motivaba B-08 se conserva palabra por palabra; lo que se corrige es el hecho de superficie.

### Qué se validó (2026-09-05)

| Aspecto | Resultado |
| --- | --- |
| Pruebas | **1572 / 1572** en verde, 1 `skip` de Windows. Baseline de `main`: 1527. **+45** nuevas: **38 de integración** y 7 de contrato |
| Ciclo | **RED** de 10 fallos de contrato registrado antes de escribir código productivo; **GREEN** tras los cuatro *slices*; refactor declarado **innecesario** con su razón |
| Anti-tautología | **Tres mutaciones** de la implementación produjeron el rojo esperado y se revirtieron: desempate invertido, DTO filtrando `ip_address` y lectura que audita |
| Compuertas | `ruff check`, `ruff format --check`, `mypy` y `docker build` sin errores ni *warnings* |
| Integración | PostgreSQL y MinIO **reales**. Nunca SQLite |
| Migraciones | **Ninguna nueva.** Siguen siendo tres y el ciclo upgrade/downgrade sigue en verde |
| Tests históricos | **Tres** enmendados —uno más de los dos previstos—, todos con motivo canónico de `BACKEND_TESTING_STRATEGY.md` §9 y con un assert **más restrictivo** que el original |

### Hallazgo registrado — anomalía preexistente del harness

Con ciertas combinaciones explícitas de archivos en la línea de comandos, pytest no carga
`tests/integration/conftest.py` para el último argumento. Se reprodujo **sin ningún archivo
de esta tarea** y **no ocurre** en la invocación canónica `pytest`. Se reporta y **no se
repara**: es ajeno a este mantenimiento.

### Efecto en el avance

**Ninguno.** **B-015-1 RESUELTO** por `Task/012.1`; la aprobación de `Task/015` del
2026-09-05 lleva el avance a **15 de 41 — 37 %** y ETAPA 04 a **3 de 3 — 100 %**.
**41 identificadores intactos.**

---

## Tarea aprobada anterior — `Task/014-Sitio-Publico`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/014-Sitio-Publico` |
| **Etapa** | ETAPA 04 — Experiencia del Usuario |
| **Tipo** | **Tarea oficial del roadmap.** Cuenta dentro de las 41: **14 de 41** |
| **Estado** | **Aprobada** ✔ el 2026-09-05 por jeffersondavila (definición el 2026-09-04, implementación el 2026-09-05) |
| **Repositorios** | `personal-blog-frontend` (funcional) · `personal-blog-infra` (gobierno documental). `personal-blog-backend` **sin rama y sin cambios** |
| **Rama** | `Task/014-Sitio-Publico`, nacida de `main` con `HEAD == main` verificado: `af242845…` (frontend) · `fec55bb8…` (infra) |
| **Dependencia** | `Task/013-Sistema-de-Diseno` — **Aprobada** ✔ |
| **Ficha** | [TASK-014](../tasks/TASK-014-public-site.md) |
| **Reporte** | [TASK-014-report.md](../task-reports/TASK-014-report.md) |

### Qué construye

Las doce rutas del sitio público —Inicio, Quién soy, Artículos y su detalle, Reviews y su
detalle, Videos, Proyectos y su detalle, Contacto, búsqueda y 404— sobre las cinco primitivas
de `Task/013` y los **diez** recursos públicos de `Task/009`/`Task/010`, con estados de carga,
vacío y error, paginación y filtro por etiqueta en la URL, imágenes por `access_url` con
`alt_text`, Markdown **sanitizado** (ADR-005) y enlaces externos seguros (S-12). Asume
**A-02** y **A-04**, continúa **A-01** y **cierra la lista de proveedores de video**
(api-contracts §14.9, data-model deuda 6). **No** hace SEO (`Task/016`), formularios ni
panel (`Task/015`).

### Qué se validó (2026-09-05)

| Aspecto | Resultado |
| --- | --- |
| Pruebas | **440 / 440** en 61 archivos (161 heredadas + 279 nuevas), RED → GREEN por *slice* |
| Cobertura | 99,78 % sentencias · 96,61 % ramas · 100 % funciones |
| Compuertas | `format:check`, `lint`, `typecheck` y `build` sin errores ni *warnings* |
| Dependencias | **Solo** `react-markdown@10.1.0` y `rehype-sanitize@6.0.0`, autorizadas por el usuario (D-014-F) |
| Favicon | SVG neutro provisional derivado de los tokens, autorizado por el usuario (D-014-E) |
| Visual | 14 superficies × 4 anchos (320, 390, 768, 1280) sin desbordamiento; 0 excepciones ni `console.error`; Tab recorre salto, navegación y buscador con el anillo de foco |
| Archivos protegidos | `src/services/http`, `vite.config.ts`, `tsconfig*.json`, `eslint.config.js`: **sin cambios** |
| Entorno local | Solo operaciones aditivas: `alembic upgrade head` en el backend (la base estaba en `0001` y el API respondía `500`) y reconstrucción de la imagen del frontend |

**Limitación declarada:** sin administrador ni perfil en la base local no se pudo publicar
contenido de prueba; en el navegador real se validaron los estados vacíos y los `404`, y los
estados con datos los cubre la suite. La semilla es de `Task/022`.

### Decisiones cerradas

Las decisiones de la ficha (**D-014-A** a **D-014-N**) quedaron **Vigentes** el 2026-09-05
con la aprobación del usuario. La más visible fuera del frontend: la **lista cerrada de
proveedores de video** —`youtube` y `vimeo`, *fail-closed*—, que `CONTENT_MODEL` §3.4
asignaba por nombre a esta tarea y que queda registrada en `api-contracts.md` §14.9,
`data-model.md` y `security-boundaries.md` §5 y §7.

**Ninguna decisión diferida (`D-xx`) cambia:** `Task/014` no era propietaria de ninguna.
**D-04** (editor Markdown) sigue abierta y es de `Task/015`; **D-08** sigue abierta y es de
`Task/030`.

### Deuda registrada

| # | Deuda | Tarea propietaria |
| --- | --- | --- |
| 1 | Restringir `provider` a la lista cerrada en el backend y ofrecer el selector en el panel. | Backend: sin propietario (candidata `Task/018`) · panel: `Task/015` |
| 2 | `noindex`, código HTTP `404` real de la SPA, `description`, Open Graph y canonical. | `Task/016`, `Task/034` |
| 3 | Auditoría de la configuración de sanitización del Markdown. | `Task/018` |
| 4 | `useAppConfig` queda sin consumidor productivo al retirar la pantalla provisional. | `Task/015` |
| 5 | Validación visual **con contenido publicado** en el navegador real: no hay semilla ni administrador local. | `Task/022` |

### Hallazgos independientes registrados, fuera del alcance

Tres *drifts* documentales **preexistentes en `main`**, ajenos a `Task/014`, que **no se
corrigen aquí** y quedan a la espera de que el usuario decida si ameritan un mantenimiento
propio:

1. El índice [`docs/task-reports/README.md`](../task-reports/README.md) **omite** las filas de
   `Task/010`, `Task/011`, `Task/012` y `Task/013`. Arrastrado desde los cierres de esas
   tareas; **excluido expresamente de `Task/013.1` por decisión del usuario**.
2. La tabla **«Resumen de etapas»** de [`ROADMAP.md`](ROADMAP.md) se detuvo en la aprobación
   de `Task/009`: declara ETAPA 03 «**2** de 5 — 40 % — En curso», ETAPA 04 «0 — Pendiente»
   y total «**9** de 41 — 22 %», mientras la cabecera del mismo documento, sus secciones por
   etapa, `STAGE-03`, `STAGE-04` y esta página registran **13 de 41 (32 %)**, ETAPA 03
   **completada** y ETAPA 04 **en curso (1 de 3)**. Los valores correctos son los de la
   cabecera y de `STATUS.md`. Detectado el 2026-09-04 al iniciar `Task/014`.
3. El [runbook local](../runbooks/local-environment.md) §6 declara como valor esperado de
   `alembic current` el `0001 (head)` de `Task/007`; la cabeza real es `0003` desde
   `Task/011`. Detectado el 2026-09-05 al diagnosticar el `500` del API local, cuya base
   seguía en `0001`.

---

## Mantenimiento aprobado anterior — `Task/004.2`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/004.2-Corregir-Drift-Documental-Post-Merge` |
| **Tipo** | Mantenimiento de gobierno documental |
| **Estado** | **Aprobada** ✔ el 2026-09-06 por jeffersondavila |
| **Cuenta en las 41 tareas** | **No.** Avance global y ETAPA 05 **sin cambios** |
| **Repositorios** | `personal-blog-infra` únicamente |
| **Rama** | `Task/004.2-Corregir-Drift-Documental-Post-Merge`, nacida de `main` (`a90cc55`) |
| **Ficha** | [TASK-004.2](../tasks/TASK-004.2-correct-post-merge-documentation-drift.md) |
| **Reporte** | [TASK-004.2-report.md](../task-reports/TASK-004.2-report.md) |

### Qué corrige

El cierre aprobado de `Task/004.1` se redactó cuando su pull request acababa de crearse, y
dejó escrito **en presente** que estaba «abierto, sin fusionar». Al fusionarlo el usuario,
esas afirmaciones pasaron a ser **falsas**: no imprecisas, incorrectas.

Se encontraron **cuatro** afirmaciones de clase **C** —tres en el reporte y una en la
ficha— y se convirtieron en hechos históricos fechados. En el caso del párrafo de cierre,
la corrección **separa** lo que estaba mezclado: la regla permanente de que aceptar un PR
es responsabilidad exclusiva del usuario, y el hecho fechado de que lo fusionó el
2026-09-07.

No se eliminó ninguna evidencia histórica. Se añadió la que faltaba y la regla sí permite
persistir: número de PR, dirección, fecha de fusión, merge commit y SHA de la normalización.

### Por qué volvió a pasar

La regla de [WORKFLOW §6.1](WORKFLOW.md) nació en `Task/005.6` precisamente para **dejar de
necesitar** una tarea de mantenimiento después de cada fusión. Existía y no se aplicó: el
punto de control es el **momento de redactar la cabecera del reporte de cierre**, y ahí es
donde falló. La regla no cambia; lo que se corrige es su aplicación.

El cierre de `Task/004.2` se redactó ya conforme a ella: no persiste el estado de su propio
pull request.

---

## Mantenimiento correctivo anterior — `Task/004.1`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/004.1-Corregir-Backup-Rutas-Literales` |
| **Tipo** | Mantenimiento correctivo de `Task/004` |
| **Estado** | **Aprobada** ✔ el 2026-09-06 por jeffersondavila |
| **Cuenta en las 41 tareas** | **No.** Avance global y ETAPA 05 **sin cambios** |
| **Repositorios** | `personal-blog-infra` únicamente |
| **Rama** | `Task/004.1-Corregir-Backup-Rutas-Literales`, nacida de `main` |
| **Ficha** | [TASK-004.1](../tasks/TASK-004.1-fix-backup-literal-paths.md) |
| **Reporte** | [TASK-004.1-report.md](../task-reports/TASK-004.1-report.md) |
| **Pull request** | `Task/004.1 → main` (**`#31`**). *Observado el 2026-09-07 con `gh pr view 31`:* **`MERGED`**, fusionado por el usuario; merge commit **`a90cc55`**, `mergedAt = 2026-09-07T02:23:11Z` UTC |
| **Normalización posterior** | **Completada.** *Observado el 2026-09-07:* `main` = `a90cc55`, integrada en `dev` con merge `--no-ff` y publicada — `dev` = `cc37bf8`. `git diff main dev` **vacío** y `main` **ancestro de `dev`** |

### Qué corrige

Un respaldo real abortó con `No se encuentra la propiedad 'Hash' en este objeto`. La causa
no era MinIO: los scripts pasaban rutas del sistema de archivos **ya resueltas** a
parámetros de PowerShell que interpretan comodines. Como `[...]` es una clase de
caracteres, una clave de objeto con corchetes dejaba de casar consigo misma, el cmdlet
devolvía `$null` y `Set-StrictMode` abortaba. Sin StrictMode el fallo habría sido
**silencioso**.

El defecto existía desde `Task/004` y se volvió alcanzable el 2026-08-31, cuando los tests
de integración dejaron en MinIO objetos con `[minio]` y `[s3]` en la clave. El último
respaldo correcto, del 2026-07-31, es anterior a esos objetos: por eso `Task/004` se validó
sin detectarlo.

La corrección consume como literal toda ruta ya resuelta (43 conversiones en cuatro
scripts), unifica en `Get-FileHashMap` el bucle que estaba **duplicado** en respaldo y
restauración, y añade `Assert-NoWildcardInPath` como guarda *fail-closed*, porque
`Compress-Archive` de Windows PowerShell 5.1 falla con `[` en su ruta **incluso con**
`-LiteralPath` y eso no se puede corregir desde el script.

**La restauración también estaba rota.** Contenía el defecto idéntico. La prueba de
restauración aislada se ejecutó por primera vez contra un conjunto con claves entre
corchetes y quedó verificada: 17 tablas, 64 objetos con SHA-256 coincidente y Portainer con
`InstanceID` correcto.

### Hallazgos abiertos que deja registrados

| # | Hallazgo | Estado |
| --- | --- | --- |
| 1 | Los tests de integración del backend dejan buckets `personal-blog-test-*` persistentes en el MinIO local. Hay dos, del 2026-08-31 y del 2026-09-02, con 64 objetos. **No se borran**: son el escenario real de regresión de esta corrección | **Abierto** — investigar por qué el *teardown* no los elimina |
| 2 | La restauración recrea los buckets a partir de sus objetos, así que **un bucket vacío no se restaura**. Detectado con `personal-blog-media`. Hueco **preexistente** de `Task/004`, sin relación con el defecto de rutas | **Abierto** — decidir aparte |

---

## Mantenimiento documental anterior — `Task/013.1`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/013.1-Corregir-Drift-Documental-Post-Merge` |
| **Tipo** | Mantenimiento de gobierno documental |
| **Estado** | **Aprobada** ✔ el 2026-09-04 por jeffersondavila |
| **Cuenta en las 41 tareas** | **No.** Avance global y ETAPA 04 **sin cambios** |
| **Repositorios** | `personal-blog-infra` únicamente |
| **Rama** | `Task/013.1-Corregir-Drift-Documental-Post-Merge`, nacida de `main` |
| **Ficha** | [TASK-013.1](../tasks/TASK-013.1-correct-post-merge-documentation-drift.md) |
| **Reporte** | [TASK-013.1-report.md](../task-reports/TASK-013.1-report.md) |

### Qué corrige

El barrido del criterio 12 posterior a la fusión de `Task/013` encontró **una** afirmación
de categoría C: la sección 24 de su reporte conservaba contadores de Git y GitHub
redactados en presente —«los cambios están sin commit, como corresponde a una tarea no
aprobada»— mientras la cabecera del mismo documento declara la tarea **Aprobada**.

La corrección **no borra ni actualiza** la instantánea: la marca como observación fechada
del 2026-09-03 y la redacta en pasado, conservando sus valores originales. Es la forma que
los reportes de `Task/008` y `Task/009` ya usaban y que el de `Task/013` no aplicó.

### Qué NO se corrige, y por qué

- La frase sobre el inicio de `Task/014` (sección 27 del reporte): es la **regla de orden**
  que [WORKFLOW §6.1](WORKFLOW.md) punto 4 avala. Categoría **B**.
- La sección 23 del reporte: el **estado de una tarea es duradero** por la tabla de §6.1,
  no transitorio. No es categoría C.
- El historial fechado de `Task/001`–`Task/012`. **El historial no se reescribe.**

---

## Tarea aprobada anterior — `Task/013-Sistema-de-Diseno`

**Estado:** **Aprobada** ✔ el 2026-09-04 por jeffersondavila. Cuenta en el avance: **13 de 41**.

Abre la **ETAPA 04**. Entrega la base visual y de componentes que `Task/014` y `Task/015`
consumirán, para que ninguna de las dos invente por su cuenta colores, espaciados,
tipografía, radios, foco, botones, superficies ni semántica de estado.

| Aspecto | Resultado |
| --- | --- |
| Repositorios | `personal-blog-frontend` (funcional) · `personal-blog-infra` (documentación) |
| Tokens | **50** CSS Custom Properties semánticas en `src/styles/tokens.css` |
| Primitivas | `Container`, `Stack`, `Button`, `Card`, `Badge` |
| Estrategia CSS | **CSS Modules + CSS Custom Properties**, **cero dependencias nuevas** |
| Accesibilidad asumida | **A-05**, **A-06**, **A-07**; **A-01** iniciada |
| Pruebas | 161 en verde (50 previas + **111 nuevas**), cobertura 100 % líneas |
| Build | Producción en verde, sin *warnings* |

### Qué asume y qué no

`Task/013` afirma que **la paleta y los pares de contraste que define y verifica** cumplen
WCAG 2.1 AA — 22 pares comprobados por prueba sobre los valores reales de `tokens.css`.
**No** afirma que el producto cumpla AA: esa auditoría es `Task/016`. **A-02**, **A-03**,
**A-04** y **A-08** siguen siendo de `Task/014` y `Task/015`.

### Decisión cerrada

**D-03 — biblioteca de componentes visuales.** **Resuelta** y **Vigente** desde el
2026-09-04: **no se adopta ninguna biblioteca de terceros**. CSS Modules más CSS Custom
Properties, con cero dependencias nuevas.

### Deuda registrada

| # | Deuda | Tarea propietaria |
| --- | --- | --- |
| 1 | Variantes `danger` y silenciosa de `Button`, y tamaños alternativos: sin consumidor todavía. | `Task/015` |
| 2 | Primitivas de formulario (`Input`, `FormField`, `ValidationMessage`) con **A-03** y **A-08**. | `Task/015` |
| 3 | `VisuallyHidden` e `IconButton`: se crearán con su primer consumidor real. | `Task/014`, `Task/015` |
| 4 | Icono real del sitio (favicon): es identidad visual del sitio público. | `Task/014` |
| 5 | La validación visual **integral** requiere páginas reales. | `Task/014`, `Task/015` |

---

## Tarea aprobada anterior — `Task/012-API-Administrativa`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/012-API-Administrativa` |
| **Etapa** | ETAPA 03 — Dominio y Backend |
| **Tipo** | **Tarea oficial del roadmap.** Cuenta dentro de las 41 |
| **Estado** | **Aprobada** ✔ el 2026-09-03 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/012-API-Administrativa` |
| **Fecha de inicio** | 2026-09-01 |
| **Depende de** | `Task/009`, `Task/010` y `Task/011` — **las tres Aprobadas** |
| **Repositorios modificados** | `personal-blog-backend` · `personal-blog-infra` (gobierno, arquitectura y contratos) |
| **Repositorio no modificado** | `personal-blog-frontend` — **sin rama y sin cambios** |
| **Ramas base** | **`main`** en ambos: `561128b5…` (backend) y `eceb5b35…` (infra). `HEAD == main` verificado inmediatamente tras crearlas |
| **Alcance entregado** | Las **23 rutas administrativas** del contrato: perfil singleton, CRUD y ciclo de vida de artículos, reviews, vídeos y proyectos, gestión de etiquetas y biblioteca de medios. Validación de publicación por tipo, generación y estabilidad del *slug*, asociaciones M:N transaccionales, transiciones seguras ante concurrencia, **exigencia del texto alternativo donde se usa la imagen** (requisito A-04) y auditoría de **once** acciones nuevas |
| **Decisiones que cierra** | **D-012-A** a **D-012-AA** en la ficha, y con ellas cinco materias que las fuentes canónicas asignaban por nombre: forma de las transiciones (`api-contracts.md` §4), campos mínimos para publicar (invariante 18), formato y generación del *slug* (invariante 8, deuda 7), **exigencia del texto alternativo donde se usa la imagen** (`data-model.md` §4.1) y catálogo de auditoría del CRUD (`CONTENT_MODEL.md` §3.9) |
| **Decisiones que NO cierra** | Proveedores de vídeo permitidos (`Task/014`); modificar el `alt_text` de una imagen ya cargada (`Task/014`/`Task/018`); CORS efectivo y cabeceras (`Task/018`); privilegio mínimo sobre `audit_events` (`Task/018`); correlation ID de extremo a extremo (`Task/017`); **D-08** (`Task/030`) |
| **Test-first** | **12 *slices* totales: `SLICE 0` contract-first —sin código productivo, y por tanto sin RED— más **11** *slices* de implementación y validación, cada uno con su RED registrado y su motivo textual.** Las pruebas que pasaron al escribirse se declaran **regresión, no evidencia RED**, y se enumeran una a una en el reporte §S. **No se usó mutation testing** en ninguna forma |
| **PostgreSQL real** | `personal_blog_test`, con la guarda *fail-closed* activa. **SQLite no se usó.** `personal_blog` **no se tocó**: no se creó ningún administrador ni perfil en ella |
| **Esquema físico** | **No se modifica.** No hay migración nueva; `0003` sigue siendo `head` y `0001`–`0003` quedan intactas |
| **Dependencias** | **Una nueva**: `python-multipart==0.0.32`, que FastAPI exige para leer un archivo subido. Python puro, ~164 KB, sin dependencias transitivas |
| **Docker** | Imagen del backend **reconstruida y contenedor recreado** durante la integración, justificado: sin la dependencia nueva FastAPI falla al definir la ruta de carga y el contenedor no arrancaría. En el endurecimiento de concurrencia se usó además `docker exec` **de solo lectura** para consultar `SHOW default_transaction_isolation` y `pg_constraint`. **No** se ejecutó `down`, `down -v`, `restart` ni ningún `prune`; PostgreSQL y MinIO no se tocaron |
| **AWS** | **Ninguno.** Sin cuenta, sin credenciales, sin recursos |
| **Fuera del alcance** | Panel React y dashboard (`Task/015`), render de Markdown (`Task/014`, `Task/015`), semilla local (`Task/022`), perfil y administrador de producción (`Task/036`) |
| **Suite completa** | **1527 pasan, 1 omitida** (`time.tzset` en Windows, preexistente), **0 advertencias** con `-W error`. Cobertura de `app/`: **100 %** |
| **Efecto en el avance** | Avance global **12 de 41 (29 %)**; ETAPA 03 en **5 de 5 (100 %)** — **etapa completada** |
| **Ficha** | [TASK-012](../tasks/TASK-012-administrative-api.md) |
| **Reporte** | [TASK-012-report](../task-reports/TASK-012-report.md) |

### Defectos encontrados durante la integración

| # | Defecto | Cómo se detectó |
| --- | --- | --- |
| 1 | Reemplazar los enlaces sociales del perfil violaba `uq_profile_social_links_profile_id_display_order`: la unidad de trabajo emite los `INSERT` antes que los `DELETE` de los huérfanos | Prueba de integración contra PostgreSQL real. Ningún doble lo habría mostrado |
| 2 | La primera versión de la prueba de orden de la biblioteca de medios era **inestable**: `created_at` es la hora de inicio de la transacción, así que dos cargas de la misma prueba la comparten y decidía el desempate. Fallaba 4 de cada 6 ejecuciones | Se ejecutó seis veces seguidas antes de darla por buena |
| 3 | **Borrar un medio podía dejar la fila apuntando a objetos inexistentes.** `EliminarMedio` borra la fila con `flush` y después los objetos; si la auditoría fallaba justo después, la transacción devolvía la fila y los objetos ya no volvían — la *«imagen rota en el blog publicado»* que **D-010-P** eligió su orden para evitar. Corregido auditando **antes** de borrar (**D-012-X**), en la frontera de composición y sin tocar `Task/010` | Inyección de fallo en la auditoría, contra PostgreSQL y MinIO reales (revisión correctiva) |
| 4 | **`alt_text` no se exigía en ninguna parte**, y la deuda se había trasladado a `Task/014`/`Task/018` sin base: las fuentes anteriores a `Task/012` le asignan a **ella** *exigirlo donde se usa*, y `Task/018` nunca fue propietaria. Corregido: se exige al publicar y, en el perfil, al editar | Relectura de las fuentes **desde `main`**, no del árbol de trabajo (revisión correctiva) |
| 5 | **Exigir el texto no era escribirlo.** Las fuentes dicen que `alt_text` *«se escribe al usar la imagen, no al cargarla»*, y no existía ningún momento posterior a la carga en el que pudiera escribirse: en la práctica obligaba a anticiparlo al subir, justo lo contrario. Corregido: el **primer uso** lo escribe (D-012-Y), sin ampliar `/admin/media` | Segunda revisión externa |
| 6 | **La escritura en el primer uso tenía una carrera.** Es una lectura-decisión-escritura, y se demostró con dos transacciones reales que **ambas** terminaban en éxito con textos distintos: *last-write-wins*, y con ello **D-012-Z era falsa bajo concurrencia**. Corregido: la decisión se serializa sobre la fila `MediaAsset` con `SELECT … FOR UPDATE` (**D-012-AA**), en los cinco consumidores y sin bloquear ninguna lectura pública | Tercera revisión externa |

### Deuda registrada

| # | Deuda | Propietario |
| --- | --- | --- |
| 1 | Sin semilla, `GET`/`PUT /admin/profile` responden `404`: el perfil **no se crea por API** (D-012-U) | `Task/022` (local) · `Task/036` (producción) |
| 2 | **Corregir a propósito** un `alt_text` ya escrito y compartido. Fijarlo por primera vez **ya funciona** (D-012-Y), y **D-012-Z** —rechazar un texto distinto— está **aceptada para el MVP**: la revisión externa la aceptó. Relajarla sería una mejora deliberada, no una contradicción | **mejora futura**, sin propietario ni plazo |
| 3 | La edición concurrente no tiene cerrojo optimista (*last-write-wins*) | revisión futura |

---

## Tarea aprobada previa — `Task/011-Autenticacion-Administrativa`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/011-Autenticacion-Administrativa` |
| **Etapa** | ETAPA 03 — Dominio y Backend |
| **Tipo** | **Tarea oficial del roadmap.** Cuenta dentro de las 41 |
| **Estado** | **Aprobada** ✔ el 2026-09-01 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/011-Autenticacion-Administrativa` |
| **Fecha de inicio** | 2026-08-30 |
| **Depende de** | `Task/008-Modelo-de-Datos` (**Aprobada**) |
| **Repositorios modificados** | `personal-blog-backend` · `personal-blog-infra` (gobierno, arquitectura y documentación) |
| **Repositorio no modificado** | `personal-blog-frontend` — **sin rama y sin cambios** |
| **Ramas base** | **`main`** en ambos: `c1bc0c8b…` (backend) y `90469ecf…` (infra). `HEAD == main` verificado inmediatamente tras crearlas |
| **Alcance entregado** | Los **tres** endpoints de autenticación del contrato; **Argon2id**; sesión opaca con credencial CSPRNG de 256 bits y huella SHA-256; bloqueo de cuenta seguro ante concurrencia; límite de tasa compartido en PostgreSQL; auditoría de cuatro acciones sin secretos; cookie `HttpOnly` con política completa; defensa CSRF en dos capas; y la protección reutilizable `AdministradorRequerido` para `Task/012` |
| **Decisiones que cierra** | **D-15** (topología lógica: mismo *site*, API en subdominio), **D-02** (sesión opaca *server-side* con cookie `HttpOnly`) y **D-09** (contador de ventana fija en PostgreSQL, por IP), más **D-011-A** a **D-011-R** en la ficha. Todas **Vigentes** desde el 2026-09-01 |
| **Decisiones que NO cierra** | **D-07** (dominio real y DNS) sigue en `Task/035`; **D-08**, en `Task/030`; el CORS efectivo y las cabeceras de seguridad, en `Task/018`; el *throttling* del borde, en `Task/033` |
| **Test-first** | **Demostrado, con su clasificación exacta.** Doce *slices*, cada uno con su RED registrado antes de existir la implementación y su motivo textual. **Quince pruebas pasaron al escribirse y se declaran regresión, no evidencia RED**, enumeradas una a una en el reporte §S. **No se usó mutation testing** en ninguna forma |
| **PostgreSQL real** | `personal_blog_test`, con la guarda *fail-closed* activa. **SQLite no se usó.** `personal_blog` **no se tocó** |
| **Esquema físico** | **Modificado**: migración **`0003`** con `administrator_sessions` y `login_rate_limits`. `upgrade` → `downgrade` → `upgrade` y `compare_metadata` verificados. `0001` y `0002` **intactas** |
| **Docker** | **No se recreó nada.** Ni `down`, ni `up --build`, ni `prune`. La imagen del backend **no se reconstruyó**: se verificó en su lugar que existe rueda `manylinux` de `argon2-cffi` para el destino Linux/Lambda |
| **AWS** | **Ninguno.** Sin cuenta, sin credenciales, sin recursos |
| **Fuera del alcance** | CRUD administrativo (`Task/012`), panel React (`Task/015`), CORS efectivo y cabeceras (`Task/018`), dominio real (`Task/035`), administrador de producción (`Task/036`), semilla local (`Task/022`), SSM (`Task/032`) |
| **Suite completa** | **1046 pasan, 1 omitida** (`time.tzset` en Windows, preexistente), **0 advertencias** con `-W error`. Cobertura de `app/`: **100 %** |
| **Efecto en el avance** | Avance global **11 de 41 (27 %)**; ETAPA 03 en **4 de 5 (80 %)** |
| **Ficha** | [TASK-011](../tasks/TASK-011-administrative-authentication.md) |
| **Reporte** | [TASK-011-report](../task-reports/TASK-011-report.md) |

### Por qué la decisión de D-02 no fue «lo más simple»

El contrato vigente —USER_FLOWS.md B.12— exige que cerrar sesión **invalide en el
servidor**. Un JWT no puede hacerlo por construcción: es una afirmación autocontenida y
válida hasta su expiración. Cumplirlo con JWT obliga a consultar una lista de revocación
en cada petición, y en ese momento el JWT **ha perdido su única ventaja** —no consultar
estado compartido— y **conserva todos sus costes**: un secreto de firma que custodiar y
rotar, y *claims* que este proyecto no necesita porque hay **un solo administrador sin
roles**.

### Defectos encontrados durante la integración

| # | Defecto | Resolución |
| --- | --- | --- |
| 1 | **Contaminación entre pruebas.** La primera suite completa dio **48 fallos que no aparecían al ejecutar los módulos por separado**: la limpieza borraba el administrador **antes** que sus eventos de auditoría, la clave foránea `ON DELETE RESTRICT` de `Task/008` lo rechazaba dentro de un `finally`, y la fila superviviente bloqueaba —por el `UNIQUE` del *singleton*— a todas las pruebas posteriores | Helper `limpiar_autenticacion`, que borra en orden de dependencias. **Es un defecto del andamiaje, no del código productivo**, y lo que demuestra es que el `RESTRICT` funciona |
| 2 | **Un nombre de cookie configurable habría hecho mentir a OpenAPI**: FastAPI construye el esquema de seguridad al definir las rutas, así que un despliegue que cambiara la variable publicaría una especificación que declara una cookie distinta de la que el servidor usa | El nombre pasó a **constante** y la variable se retiró |
| 3 | **Una prueba de partición del límite de tasa mezclaba los dos alcances** de protección y no medía lo que decía medir | El atacante usa un correo inexistente, aislando la partición del bloqueo de cuenta |
| 4 | **Dos aserciones afirmaban cosas que el almacenamiento no garantiza**: el orden de dos eventos de la misma transacción y una IP que en realidad no es una IP | Sustituidas por comprobaciones de lo que sí está garantizado |

### Deuda registrada

| # | Deuda | Propietario |
| --- | --- | --- |
| 1 | **Las tablas de estado de autenticación no se purgan** (**R-44**). `login_rate_limits` crece por **dirección IP observada** y es la fuente de crecimiento potencialmente mayor; `administrator_sessions` crece por **inicio de sesión con éxito**, y las filas caducadas o revocadas permanecen. No hay procesos residentes que las limpien; el volumen es despreciable con un único administrador, pero el crecimiento es monótono | `Task/018` o `Task/029` |
| 2 | **La imagen Docker no se reconstruyó** tras añadir `argon2-cffi`, que es una dependencia binaria. La rueda `manylinux_2_17_x86_64` **existe y se verificó descargándola**; falta la construcción real | Comprobación del usuario · `Task/024`/`Task/032` |
| 3 | **El inicio de sesión desde navegador en local exige DOS variables, todavía no cableadas en el Compose local.** (A) **`BLOG_ADMIN_ALLOWED_ORIGINS`** con el origen real del panel: es *fail-closed*, y sin él la validación de `Origin` rechaza los `POST` del navegador. (B) **`BLOG_AUTH_COOKIE_SECURE=false`**, porque el entorno local actual sirve por **HTTP** y una cookie `Secure` no se conserva ni se reenvía sobre HTTP. **Hacen falta las dos**: con una sola, el inicio de sesión desde navegador sigue sin funcionar. No se añaden aquí porque el consumidor real del contrato todavía no existe | `Task/015` |
| 4 | **La resistencia al análisis temporal no está medida.** Se garantiza que no queda ningún camino que evite el trabajo criptográfico; nada más se afirma | `Task/018`, si algún día se mide |
| 5 | **Los saltos de proxy de confianza no están fijados** para Traefik ni para API Gateway. El mecanismo existe, con el valor seguro por defecto (`0`, que ignora `X-Forwarded-For`) | Runbook local · `Task/033` |

---

## Tarea aprobada de la ETAPA 03 — `Task/010-Almacenamiento-Compatible-S3`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/010-Almacenamiento-Compatible-S3` |
| **Etapa** | ETAPA 03 — Dominio y Backend |
| **Tipo** | **Tarea oficial del roadmap.** Cuenta dentro de las 41 |
| **Estado** | **Aprobada** ✔ el 2026-08-28 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/010-Almacenamiento-Compatible-S3` |
| **Fecha de inicio** | 2026-08-28 |
| **Depende de** | `Task/008-Modelo-de-Datos` (**Aprobada**) |
| **Repositorios modificados** | `personal-blog-backend` · `personal-blog-infra` (gobierno, documentación y `docker-compose.yml`) |
| **Repositorio no modificado** | `personal-blog-frontend` — **sin rama y sin cambios** |
| **Ramas base** | **`main`** en ambos: `81347758…` (backend) y `64e237cd…` (infra). `HEAD == main` verificado inmediatamente tras crearlas |
| **Alcance entregado** | Interfaz `ObjectStorage` con cinco operaciones; `MinIOStorage` y `S3Storage` **ambas con código real**; suite de contrato **común** de 13 casos ejecutada contra las dos; configuración y selector por entorno; claves de objeto no predecibles; validación de imagen por **decodificación**; miniaturas WebP derivadas; caso de uso de subida con **compensación**; caso de uso de borrado con comprobación de uso; campo público `access_url` |
| **Test-first** | **Demostrado, con su clasificación exacta.** Diez *slices*, cada uno con RED registrado antes de existir la implementación; el defecto corregido tras la revisión llevó su propio ciclo RED → GREEN → REFACTOR. En los *slices* 2/3, **siete** guardas produjeron RED propio y **cinco** guardas de ausencia se añadieron después y pasaron al escribirse: esas cinco se declaran **regresión, no evidencia RED**. **Seis comprobaciones de mutación** son evidencia **complementaria** de sensibilidad; **nunca** sustituto del RED |
| **PostgreSQL real** | `personal_blog_test`, con la guarda *fail-closed* de `Task/005.6`/`005.7` activa. **SQLite no se usó** |
| **MinIO real** | Entorno local de `Task/007`, con una guarda *fail-closed* **nueva**: solo anfitriones locales, bucket creado por la suite con prefijo `personal-blog-test-`, y borrado que vuelve a comprobar el prefijo |
| **Docker verificado** | El backend se **reconstruyó y recreó** con la configuración nueva (`up -d --build backend`, sin `down -v`) y quedó `healthy`. Un *smoke* desde el contenedor emite un enlace que el **host descarga con `200`** y bytes idénticos |
| **AWS** | **Ninguno.** Sin cuenta, sin credenciales, sin recursos. `S3Storage` se ejerce contra el endpoint S3-compatible local |
| **Esquema físico** | **No se modifica.** Sin migración nueva; `0002` sigue siendo `head` |
| **Decisiones que cierra** | **D-010-A** a **D-010-R** (ficha §12), todas **Vigentes** desde el 2026-08-28. Cierra **D-009-O** en la parte que le corresponde y precisa la **invariante 9** de CONTENT_MODEL.md |
| **Decisiones que NO cierra** | **D-08** (política cloud, caché, TTL productivo y CDN) sigue en `Task/030`; el *wiring* en Lambda, en `Task/032`; los endpoints administrativos de medios, en `Task/012`; el endurecimiento de la subida, en `Task/018` |
| **Fuera del alcance** | Recursos AWS, Terraform, SSM, Lambda, frontend, autenticación, API administrativa |
| **Suite completa** | **792 pasan, 1 omitida** (`time.tzset` en Windows, preexistente), **0 advertencias** con `-W error`. Cobertura de `app/`: **100 %** |
| **Efecto en el avance** | Avance global **10 de 41 (24 %)**; ETAPA 03 en **3 de 5 (60 %)** |
| **Ficha** | [TASK-010](../tasks/TASK-010-s3-compatible-storage.md) |
| **Reporte** | [TASK-010-report](../task-reports/TASK-010-report.md) |

### Hallazgo resuelto dentro de la tarea

| # | Hallazgo | Resolución |
| --- | --- | --- |
| 2 | **El `access_url` local no era consumible.** Se firmaba contra `http://minio:9000` —correcto para el backend, inalcanzable para el navegador del host— y el anfitrión forma parte de la firma SigV4, así que reescribirlo produce `403`. Detectado por la **revisión externa** antes de aprobar | Se separaron el endpoint **operativo** y el **de acceso** (decisión **D-010-R**), con ciclo RED → GREEN → REFACTOR completo. El enlace se firma contra el externo **desde el principio**, sin reescrituras. Verificado con un `GET` real desde el host: `200` y bytes idénticos, más un control negativo que devuelve `403` al reescribir el anfitrión |
| 1 | **Una URL prefirmada contiene `object_key` en su ruta.** La prueba de `Task/009` `test_la_portada_no_expone_la_clave_del_objeto` afirmaba que la clave no aparecía en el cuerpo, y esa afirmación deja de poder sostenerse en cuanto existe el campo de acceso que **la propia `Task/009` encargó a `Task/010`** | Se detuvo el trabajo y se contrastó con las fuentes canónicas antes de tocar ninguna expectativa. `CONTENT_MODEL.md` §3.7 y `security-boundaries.md` **imponen** la URL prefirmada, y no existe variante del mecanismo que omita la clave. La invariante 9 prohíbe exponerla *«sin control»*, y una URL firmada y con caducidad **es** la exposición controlada. Se precisó la invariante (decisión **D-010-Q**), se reescribió la prueba para afirmar la garantía real —ningún **campo** del contrato la transporta, y fuera del enlace firmado no aparece— y se documentó en `api-contracts.md` §12 |

### Deuda registrada

| # | Deuda | Propietario |
| --- | --- | --- |
| 1 | La limpieza del bucket de pruebas vive en un `finally` y **no sobrevive a un `SIGKILL`**: un corte por tiempo de espera deja el bucket. Observado durante la propia tarea. No corrompe nada y el prefijo `personal-blog-test-` lo hace inequívocamente descartable; purgarlo es una línea, documentada en el harness | Aceptado y documentado |
| ~~2~~ | ~~La URL prefirmada local no es alcanzable desde el host~~ — **CERRADA dentro de `Task/010`**: era un defecto, no deuda. No se traslada a `Task/015` ni a `Task/016` | — |
| 3 | La miniatura se almacena pero **no se expone** en la API pública: `Task/009` dejó pendiente **un** campo de acceso y añadir más sería ampliar el contrato por encima de lo que ninguna fuente vigente pide. Su clave se deriva de `object_key`, así que exponerla después es compatible | `Task/016` (rendimiento de listados) |

---

## Tarea aprobada anterior de la ETAPA 03 — `Task/009-API-Publica`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/009-API-Publica` |
| **Etapa** | ETAPA 03 — Dominio y Backend |
| **Tipo** | **Tarea oficial del roadmap.** Cuenta dentro de las 41 |
| **Estado** | **Aprobada** el 2026-08-27 |
| **Fecha de inicio** | 2026-08-26 |
| **Expresión de aprobación** | `approved: Task/009-API-Publica` |
| **Depende de** | `Task/008-Modelo-de-Datos` (**Aprobada**) |
| **Repositorios modificados** | `personal-blog-backend` · `personal-blog-infra` (gobierno y documentación) |
| **Repositorio no modificado** | `personal-blog-frontend` — **sin rama y sin cambios** |
| **Ramas base** | **`main`** en ambos: `0ada6a73…` (backend) y `71f56da2…` (infra). `HEAD == main` verificado inmediatamente tras crearlas |
| **Alcance entregado** | Los **diez** endpoints públicos del contrato: perfil, artículos, reviews, videos, proyectos, etiquetas y búsqueda. Paginación compartida, filtros `tag`/`featured`/`sort` con lista cerrada, orden determinista y búsqueda básica sobre contenido publicado |
| **Test-first** | **Cumplido para la implementación aprobada.** En la primera ejecución seis *slices* tuvieron sus pruebas escritas **después** del código; la desviación se detectó **pre-approval**, la tarea **no** se aprobó, y esos seis *slices* se **reconstruyeron test-first** —RED real sobre código inexistente— en un laboratorio limpio nacido del mismo SHA base, antes de cualquier *commit*. Lo aprobado es la implementación reconstruida. Detalle en el reporte §I.2, §I.5 y §I.6 |
| **PostgreSQL real** | `personal_blog_test`, con la guarda *fail-closed* de `Task/005.6`/`005.7` activa. **SQLite no se usó** |
| **Esquema físico** | **No se modifica.** Sin migración nueva; `0002` sigue siendo `head` |
| **Decisiones que cierra** | **D-009-A** a **D-009-R**, todas **Vigentes** desde el 2026-08-27: `page_size` (12 / 50), política de parámetros desconocidos (**se rechazan**), lista cerrada de `sort` y su dirección, desempate por `slug`, semántica de `featured`, `tag` inexistente, visibilidad de `/tags`, forma y campos de `/search`, mecanismo de búsqueda e índices, respuesta de `/profile` sin perfil, y representación pública de una referencia a `MediaAsset` |
| **Decisiones que NO cierra** | Acceso a medios (`Task/010`); autenticación y D-15 (`Task/011`); CRUD y transiciones (`Task/012`); render de Markdown (`Task/014`, `Task/015`); correlation ID de extremo a extremo (`Task/017`) |
| **Fuera del alcance** | API administrativa, autenticación, `ObjectStorage`, frontend, cloud |
| **Suite completa** | **597 pasan, 1 omitida** (`time.tzset` en Windows, preexistente), **0 advertencias** con `-W error`. Cobertura de `app/`: **100 %** |
| **Efecto en el avance** | Avance global **9 de 41 (22 %)**; ETAPA 03 en **2 de 5 (40 %)** |
| **Ficha** | [TASK-009](../tasks/TASK-009-public-api.md) |
| **Reporte** | [TASK-009-report](../task-reports/TASK-009-report.md) |

---

## Primera tarea aprobada de la ETAPA 03 — `Task/008-Modelo-de-Datos`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/008-Modelo-de-Datos` |
| **Etapa** | ETAPA 03 — Dominio y Backend |
| **Tipo** | **Tarea oficial del roadmap.** Cuenta dentro de las 41 |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-25 |
| **Fecha de aprobación** | 2026-08-25 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/008-Modelo-de-Datos` |
| **Depende de** | `Task/007-Integracion-Local` (**Aprobada**) |
| **Repositorios modificados** | `personal-blog-backend` · `personal-blog-infra` (gobierno y documentación) |
| **Repositorio no modificado** | `personal-blog-frontend` — **sin rama y sin cambios**: la tarea no le afecta |
| **Ramas base** | **`main`** en ambos: `2290a9fb…` (backend) y `b23ad66d…` (infra). `HEAD == main` verificado inmediatamente tras crearlas |
| **Alcance entregado** | Modelo físico completo del MVP: **14 tablas** para los nueve tipos conceptuales; entidades de dominio del ciclo de vida de publicación; escala de valoración; restricciones e índices reales; migración Alembic `0002` reversible |
| **Test-first** | **Demostrado.** Matriz de casos previa en la ficha; RED registrado por *slice*; GREEN; refactor. Suite completa: **250 pasan, 1 omitida** (`time.tzset` no existe en Windows, preexistente), **0 advertencias** con `-W error` |
| **PostgreSQL real** | `personal_blog_test`, con la guarda *fail-closed* de `Task/005.6`/`005.7` activa. **SQLite no se usó** |
| **Decisiones que cierra** | Escala de `rating` (**1..5**), estrategia de clave primaria (**UUID**), semántica final de `published_at`, representación de estados, `social_links`, `technologies`, política de borrado de medios y cascadas de etiquetado. Todas **Vigentes** desde el 2026-08-25 |
| **Decisiones que NO cierra** | Retención de `AuditEvent`; formato y generación del *slug* (`Task/012`); proveedores de vídeo permitidos (`Task/014`); mecanismo de búsqueda y sus índices (`Task/009`) |
| **Fuera del alcance** | API pública (`Task/009`), `ObjectStorage` (`Task/010`), autenticación y auditoría operativa (`Task/011`), CRUD administrativo (`Task/012`), frontend, cloud |
| **Datos sembrados** | **Ninguno.** La migración no contiene `INSERT`: el perfil y el administrador llevan datos personales y una credencial, que no se versionan |
| **Efecto en el avance** | Avance global **8 de 41 (20 %)**; **ETAPA 03 abierta** con 1 de 5 |
| **Ficha** | [TASK-008](../tasks/TASK-008-data-model.md) |
| **Reporte** | [TASK-008-report](../task-reports/TASK-008-report.md) |
| **Modelo físico** | [data-model.md](../architecture/data-model.md) — **Vigente** ✔ |

### Hallazgos corregidos dentro de la tarea

Cuatro defectos reales que la propia práctica test-first sacó a la luz. Ninguno era
funcionalidad nueva; los cuatro dejan su prueba de regresión en la suite.

| # | Hallazgo | Corrección |
| --- | --- | --- |
| 1 | `app/shared/errors/__init__.py` reexportaba los manejadores HTTP, así que **importar una excepción desde el dominio cargaba FastAPI**: la regla de dependencias de ADR-004 se rompía sin que ningún import lo delatara | El paquete exporta solo excepciones; los manejadores se importan de su módulo. Regresión: `tests/unit/test_independencia_del_dominio.py` |
| 2 | `alembic/script.py.mako` no emitía los imports de dialecto de `--autogenerate`: la primera migración con un tipo `JSONB` habría fallado con `NameError` | Se añadió el marcador `${imports}` a la plantilla |
| 3 | `tests/test_database.py` afirmaba `Base.metadata.tables == {}` — "el proyecto no tiene tablas de negocio" —, condenado a caducar exactamente igual que la prueba de migraciones que `Task/005.6` ya tuvo que rehacer | Sustituida por una afirmación que no caduca |
| 4 | El descubrimiento de fixtures del harness usaba `hasattr`, y **`sqlalchemy.func` responde a cualquier atributo**: importarlo en un módulo de integración lo convertía en una "fixture" que no pasaba por la guarda | Se exige además que la marca provenga de pytest. La guarda anti-tautología existente sigue impidiendo que la condición deje fuera fixtures reales |

### Hallazgos de la revisión correctiva pre-approval

Cuatro más, encontrados **después** de la primera declaración `Lista para validación`. La
cronología se deja escrita: es trazabilidad, no un demérito.

| # | Hallazgo | Gravedad | Corrección |
| --- | --- | --- | --- |
| 5 | **El esquema contradecía USER_FLOWS.md B.2.** `book_title`, `book_author`, `provider` y `video_url` eran `NOT NULL`, así que crear un borrador de review o de vídeo obligaba a inventar datos | **Bloqueante** | Las cuatro admiten nulo, con RED → GREEN contra PostgreSQL real y una guarda estructural que recorre las columnas reales |
| 6 | **Estado transitorio persistido como vigente** (WORKFLOW §6.1): `Task/009` aparecía condicionada a que el PR estuviera *"fusionado y normalizado"* | **Bloqueante** | Redacción durable: `Task/009` depende de que `Task/008` esté **Aprobada**; el estado de Git se consulta en vivo |
| 7 | **La garantía de inmutabilidad de `AuditEvent` prometía de más**: el DML masivo del ORM la sortea | Precisión | Garantía reformulada al perímetro real y fijada por prueba en las dos direcciones. El endurecimiento restante es de **`Task/018`** |
| 8 | El *owner* del *bootstrap* de `Profile`/`Administrator` estaba atribuido de forma vaga a *"`Task/012` o posterior"* | Precisión | El ROADMAP ya lo asigna: **`Task/036`** en producción y **`Task/022`** para la semilla local |

---

## Tarea aprobada de la ETAPA 02 — `Task/007-Integracion-Local`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/007-Integracion-Local` |
| **Etapa** | ETAPA 02 — Fundaciones de las Aplicaciones |
| **Tipo** | **Tarea oficial del roadmap.** Cuenta dentro de las 41 |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-23 |
| **Fecha de aprobación** | 2026-08-23 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/007-Integracion-Local` |
| **Repositorios modificados** | `personal-blog-infra` · `personal-blog-frontend` |
| **Repositorio leído y NO modificado** | `personal-blog-backend` — la integración se resuelve **solo con configuración**; su `Dockerfile`, su configuración por entorno y `GET /health` sirven sin cambios |
| **Ramas base** | **`main`** en ambos: `a6412f3…` (infra) y `c4af3617…` (frontend) |
| **Alcance entregado** | Compose completo con **Traefik v3**, **frontend** y **backend** sobre la infraestructura existente; enrutado explícito **sin socket de Docker**; red de borde `blog-edge` separada de `blog-data`; arranque encadenado por *healthchecks*; **consumo real de `GET /health`** desde el frontend con el cliente HTTP oficial; runbook y gobierno actualizados |
| **Sitio y API** | **Mismo origen** (`http://localhost:8081`): el navegador no exige CORS y **no se configura ninguno** |
| **Datos** | **3 volúmenes antes y después, 0 eliminados.** `postgres`, `minio` y `portainer` no se recrearon |
| **Backups de `Task/004`** | **Compatibles.** Nombres de contenedor y de volumen intactos; integridad del conjunto existente verificada |
| **Fuera del alcance** | `ObjectStorage` y uso aplicativo de MinIO (`Task/010`), modelo de datos (`Task/008`), API pública (`Task/009`), autenticación (`Task/011`), diseño (`Task/013`+), CI y cualquier recurso cloud |
| **Riesgos nuevos** | **Ninguno.** **R-09 no se agrava**: Traefik **no** recibe el socket de Docker |
| **Efecto en el avance** | Avance global **7 de 41 (17 %)**; **ETAPA 02 completada** (3 de 3) |
| **Ficha** | [TASK-007](../tasks/TASK-007-local-integration.md) |
| **Reporte** | [TASK-007-report](../task-reports/TASK-007-report.md) |

> **Aprobada** por el usuario el 2026-08-23. Con ella **la ETAPA 02 queda completada** y el
> avance pasa a **7 de 41 (17 %)**.
>
> **Comprobación visual de Portainer: completada.** *Observado el 2026-08-25:* el usuario
> validó en la interfaz autenticada de Portainer que los seis contenedores del entorno son
> visibles y están sanos (`backend`, `frontend`, `traefik`, `postgres` y `minio` en
> `healthy`; `portainer` en `running`).
>
> El reporte de `Task/007` sigue diciendo que estaba pendiente, y **eso no se corrige**:
> era un hecho cierto en el momento en que se escribió. Lo que se actualiza aquí es el
> estado **vivo**, con su fecha de observación ([WORKFLOW §6.1](WORKFLOW.md), regla 2).

`Task/008-Modelo-de-Datos` fue **aprobada el 2026-08-25**: es la primera tarea de la
ETAPA 03 y la primera sujeta a la **BACKEND TEST-FIRST LAW**.

---

## Mantenimiento aprobado anterior — `Task/009.1`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/009.1-Corregir-Drift-Documental-Post-Merge` |
| **Tipo** | **Mantenimiento de gobierno documental** |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-27 |
| **Fecha de aprobación** | 2026-08-27 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/009.1-Corregir-Drift-Documental-Post-Merge` |
| **Repositorios afectados** | `personal-blog-infra` (**únicamente**) |
| **Rama** | `Task/009.1-Corregir-Drift-Documental-Post-Merge` |
| **Rama base** | **`main`**. SHA base: `e034e75`. Verificado `HEAD == main` inmediatamente después de crearla |
| **Origen** | Auditoría focalizada del cierre post-merge de `Task/009`: **6 afirmaciones** presentaban como estado vigente un trámite de pull request y una normalización ya consumados, y **1 más** conservaba un estado durable obsoleto. Incumplimiento de [WORKFLOW §6.1](WORKFLOW.md), vigente desde `Task/005.6` |
| **Alcance entregado** | Las 6 afirmaciones reescritas en forma **duradera** en `STATUS.md` (3), el reporte de `Task/009` (2) y su ficha (1); además, el estado de `Task/009` corregido a **Aprobada** en la tabla completa de tareas. Barrido posterior sobre los 8 documentos que `Task/009` modificó: **0 apariciones** de estado transitorio presentado como vigente |
| **Prevención** | **Criterio 12** añadido a la [Definition of Done](DEFINITION_OF_DONE.md) §1: el cierre comprueba que la documentación no persista estado transitorio de Git o GitHub. Sigue el patrón del criterio 11 —comprobar el hecho y apuntar a la regla—, sin duplicar [WORKFLOW §6.1](WORKFLOW.md). `TASK_TEMPLATE.md` **no se toca** |
| **Historia preservada** | La desviación TDD de `Task/009`, su remediación, el criterio 29 y las observaciones fechadas **no se reescriben**: son registros históricos válidos |
| **Implementación** | **0 funcionalidad.** 0 código, 0 pruebas, 0 Compose, 0 Terraform, 0 ADR, 0 recursos cloud. `ROADMAP.md` y `STAGE-03` **sin cambios** |
| **Roadmap** | **No cuenta** dentro de las 41 tareas. Avance global **9 de 41 (22 %)** y ETAPA 03 **2 de 5 (40 %)** **sin cambios** |
| **Ficha** | [TASK-009.1](../tasks/TASK-009.1-correct-post-merge-documentation-drift.md) |
| **Reporte** | [TASK-009.1-report](../task-reports/TASK-009.1-report.md) |

`Task/010-Almacenamiento-Compatible-S3` sigue **Pendiente y no iniciada**, y **nacerá desde
`main`**, como toda rama Task.

---

## Mantenimiento aprobado previo — `Task/006.2`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/006.2-Formalizar-Arquitectura-Objetivo-Produccion` |
| **Tipo** | **Mantenimiento transversal de arquitectura y planificación** |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-23 |
| **Fecha de aprobación** | 2026-08-23 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/006.2-Formalizar-Arquitectura-Objetivo-Produccion` |
| **Repositorios afectados** | `personal-blog-infra` (**únicamente**) |
| **Rama** | `Task/006.2-Formalizar-Arquitectura-Objetivo-Produccion` |
| **Rama base** | **`main`** — única base permitida. SHA base: `d08fe27711866eabe091a2d139387e2022c95b70`. Verificado `HEAD == main` inmediatamente después de crearla |
| **Origen** | El usuario actualizó manualmente `images/Infraestructura.png` en `main` y normalizó `main → dev`. La documentación textual no describía la arquitectura que la imagen ya mostraba |
| **Alcance entregado** | Documento canónico [target-production-architecture.md](../architecture/target-production-architecture.md) (26 secciones) — **Vigente**; [ADR-008](../adr/ADR-008-observability-grafana-cloud-and-alloy.md) — **Aceptada** ✔; alineación de `overview`, `local-to-cloud-mapping`, `security-boundaries` (**C-16**, **C-17**, §10), `production-postgresql-vps` (§11.1.1, §15.3.1), `non-functional-requirements` (**O-09**, **O-10**), `open-decisions` (**D-17**–**D-20**), `ROADMAP`, `STATUS`, `README` y las fichas de las ETAPAS 02, 05, 09, 10 y 12 |
| **Decisiones que cierra** | Secretos del VPS **cifrados** (herramienta abierta), **CloudWatch mínimo**, **Grafana Cloud** como plano central, **Grafana Alloy** en el VPS, **Terraform no configura el sistema operativo**, **Docker no es runtime de producción** |
| **Decisiones que abre** | **D-17** (herramienta de secretos del VPS, `Task/029`) · **D-18** (configuración del SO, `Task/029`) · **D-19** (plan y costo de Grafana Cloud, `Task/041`) · **D-20** (integración CloudWatch → Grafana, `Task/031`) |
| **Riesgos nuevos** | **R-38** a **R-42**, los cinco **abiertos** |
| **Imagen** | `images/Infraestructura.png` **no modificada**. Sigue siendo el commit `d08fe27` del usuario |
| **Implementación** | **0 funcionalidad.** 0 código, 0 pruebas, 0 Compose, 0 Terraform, 0 recursos cloud, 0 cuentas contratadas |
| **Roadmap** | **No cuenta** dentro de las 41 tareas. **41 identificadores intactos, sin renumerar.** Avance global **6 de 41 (15 %)** y ETAPA 02 **2 de 3** **sin cambios** |
| **Ficha** | [TASK-006.2](../tasks/TASK-006.2-formalize-target-production-architecture.md) |
| **Reporte** | [TASK-006.2-report](../task-reports/TASK-006.2-report.md) |

> **Aprobada** por el usuario el 2026-08-23. **ADR-008** queda **Aceptada** y el documento
> canónico **Vigente**. Lo aceptado antes —ADR-001 a ADR-007— sigue vigente y **no se
> reabre**.
>
> **Aprobar no autoriza a implementar.** Contratar Grafana Cloud, provisionar el VPS,
> instalar Alloy o crear cualquier recurso cloud sigue exigiendo su tarea propietaria y la
> autorización explícita del usuario.

> **Reconciliación previa, ajena a esta tarea.** El 2026-08-23, **antes** de crear la rama,
> se verificó que la normalización `main → dev` del hotfix de la imagen —ejecutada
> manualmente por el usuario— estaba completa. Esa reconciliación **no forma parte del
> alcance de `Task/006.2`**.
>
> El estado vivo de ramas y pull request se consulta en Git y GitHub, no aquí
> ([WORKFLOW §6.1](WORKFLOW.md)).

`Task/007-Integracion-Local` sigue **Pendiente y no iniciada**, y **nacerá desde `main`**,
como toda rama Task.

---

## Mantenimiento aprobado tras `Task/006` — `Task/006.1`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/006.1-Corregir-Drift-Documental-Post-Merge` |
| **Tipo** | **Mantenimiento de gobierno documental** |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-19 |
| **Fecha de aprobación** | 2026-08-21 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/006.1-Corregir-Drift-Documental-Post-Merge` |
| **Repositorios afectados** | `personal-blog-infra` (**únicamente**) |
| **Rama** | `Task/006.1-Corregir-Drift-Documental-Post-Merge` |
| **Rama base** | **`main`**. SHA base: `f434666`. Verificado `HEAD == main` inmediatamente después de crearla |
| **Origen** | Auditoría focalizada del cierre post-merge de `Task/006`: **6 afirmaciones** presentaban como estado vigente un trámite de pull request ya consumado. Incumplimiento de [WORKFLOW §6.1](WORKFLOW.md), vigente desde `Task/005.6` |
| **Alcance entregado** | Las 6 afirmaciones reescritas en forma **duradera** en `STATUS.md` (4), `STAGE-02` (1) y la ficha `TASK-006` (1). Verificación dirigida posterior: **0 apariciones** de estado transitorio presentado como vigente |
| **Historia preservada** | El reporte de `Task/006` y las secciones de `Task/001`–`Task/005.7` **no se reescriben**: son registros fechados |
| **Implementación** | **0 funcionalidad.** 0 código, 0 pruebas, 0 Compose, 0 Terraform, 0 ADR, 0 recursos cloud. `ROADMAP.md` **sin cambios** |
| **Roadmap** | **No cuenta** dentro de las 41 tareas. Avance global **6 de 41 (15 %)** y ETAPA 02 **2 de 3** **sin cambios** |
| **Ficha** | [TASK-006.1](../tasks/TASK-006.1-correct-post-merge-documentation-drift.md) |
| **Reporte** | [TASK-006.1-report](../task-reports/TASK-006.1-report.md) |

`Task/007-Integracion-Local` sigue **Pendiente y no iniciada**, y **nacerá desde `main`**,
como toda rama Task.

---

## Tarea aprobada anterior — `Task/006-Fundacion-Frontend-React`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/006-Fundacion-Frontend-React` |
| **Etapa** | ETAPA 02 — Fundaciones de las Aplicaciones |
| **Estado** | **Aprobada** ✔ |
| **Repositorios** | `personal-blog-frontend` (implementación) · `personal-blog-infra` (gobierno documental) |
| **Rama base** | `main` en ambos: `21cb51d8…` (frontend) y `ccc19473…` (infra) |
| **Fecha de inicio** | 2026-08-18 |
| **Fecha de aprobación** | 2026-08-18 |
| **Ficha** | [TASK-006](../tasks/TASK-006-react-frontend-foundation.md) |
| **Reporte** | [TASK-006-report](../task-reports/TASK-006-report.md) |
| **Efecto en el avance** | Avance global **6 de 41 (15 %)**; ETAPA 02 **2 de 3** |

Qué entrega: la fundación del frontend —React 19, TypeScript 5.9 estricto, Vite 8, router
con *fallback* 404, configuración de entorno validada al arrancar, cliente HTTP común con
modelo de error, suite de 31 pruebas, lint, formato y build de producción reproducible—.

Validaciones, con **códigos de salida reales**: `lint`, `typecheck`, `format:check`,
`test:coverage` y `build` terminan en **0**, tanto en el repositorio como desde una
instalación limpia con `npm ci`, cuyo `dist/` resulta **byte a byte idéntico**. La consola
del navegador queda **sin errores** en la ruta inicial y en una ruta 404, comprobado con
Chrome *headless*.

Su alcance excluye deliberadamente el sistema de diseño (`Task/013`), las páginas del sitio
público (`Task/014`), el panel administrativo (`Task/015`), la autenticación (`Task/011`) y
el consumo real del API (`Task/007`).

> **Cierre completado.** La aprobación quedó registrada, la tarea se integró en `dev`, el
> usuario fusionó los pull request `Task/006 → main` en ambos repositorios y la
> normalización `main → dev` se ejecutó después. `Task/007` sigue **Pendiente y no
> iniciada**, y **nacerá desde `main`**, como toda rama Task.
>
> El estado vivo de ramas y pull request se consulta en Git y GitHub, no aquí
> ([WORKFLOW §6.1](WORKFLOW.md)).

---

## Tarea aprobada anterior — `Task/005-Fundacion-Backend-FastAPI`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/005-Fundacion-Backend-FastAPI` |
| **Etapa** | ETAPA 02 — Fundaciones de las Aplicaciones |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-01 |
| **Fecha de aprobación** | 2026-08-12 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/005-Fundacion-Backend-FastAPI` |
| **Repositorios afectados** | `personal-blog-backend` (implementación) · `personal-blog-infra` (gobierno documental) |
| **Ramas** | `Task/005-Fundacion-Backend-FastAPI` en ambos repositorios, creadas desde `dev`. **Publicadas en el cierre.** |
| **Alcance entregado** | Proyecto FastAPI con Python 3.12; estructura de monolito modular; configuración tipada fail-fast; log JSON **con marcas de tiempo UTC explícitas**; manejo centralizado de errores; `GET /health`; OpenAPI; SQLAlchemy 2 con psycopg 3; Alembic con migración fundacional; 69 pruebas; `ruff`, `mypy` *strict*; `Dockerfile` construido **sin cache** y ejecutado |
| **Primer código de aplicación** | Sí: es el primer código ejecutable de `personal-blog-backend` |
| **Validaciones** | 38 ejecutadas. 69 pruebas superadas y 1 omitida con motivo, **`pytest -W error` con 0 warnings y sin filtros**, cobertura 99 %, lint, formato y tipado sin errores, imagen construida con `--no-cache`, contenedor `healthy`, ciclo `upgrade`/`downgrade`/reaplicación verificado contra PostgreSQL real, logs UTC comprobados en Windows y en Docker |
| **Correcciones del 2026-08-11** | Revisión previa a la aprobación: **UTC real** en el log (antes dependía del sistema operativo), **advertencia de `TestClient` resuelta** sustituyendo `httpx` por `httpx2` en desarrollo, **rectificada** la afirmación errónea sobre la rotación de la contraseña de PostgreSQL en **R-16**, y confirmada la coherencia del `Dockerfile` con **R-14** |
| **Entorno local** | **Intacto.** No se ejecutó ninguna operación destructiva; los 3 volúmenes principales siguen presentes |
| **Integración en `dev`** | Merge `--no-ff` en ambos repositorios, publicado |
| **Pull request** | `Task/005 → main`: **`#2`** en backend (merge `db6ab18`) y **`#6`** en infra (merge `af8a04c`) — **fusionados por el usuario** el 2026-08-13 |
| **Normalización posterior** | Completada el 2026-08-13: `main` integrada en `dev` con merge `--no-ff` en ambos repositorios y publicada. `dev` = `ce4f1bc` (backend) y `5efd5e0` (infra) |
| **Rama Task** | Eliminada **local y remotamente**. La local con `git branch -d`; la remota, por el usuario desde GitHub |
| **Riesgos nuevos** | **R-14**, **R-15** y **R-16**, los tres **abiertos** |
| **Ficha** | [TASK-005](../tasks/TASK-005-fastapi-backend-foundation.md) |
| **Reporte** | [TASK-005-report](../task-reports/TASK-005-report.md) |

Con esta aprobación el avance global pasa a **5 de 41 (12 %)** y la **ETAPA 02** queda en
**1 de 3** tareas aprobadas.

---

## Tarea aprobada previa — `Task/004-Backups-y-Recuperacion-Local`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/004-Backups-y-Recuperacion-Local` |
| **Etapa** | ETAPA 01 — Infraestructura Local |
| **Estado** | **Aprobada** |
| **Fecha de inicio** | 2026-07-31 |
| **Fecha de aprobación** | 2026-07-31 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/004-Backups-y-Recuperacion-Local` |
| **Repositorios afectados** | `personal-blog-infra` (únicamente) |
| **Rama de cierre** | `Task/004-Backups-y-Recuperacion-Local`, creada desde `dev` |
| **Alcance entregado** | 5 scripts PowerShell de backup, verificación, restauración aislada y limpieza; conjunto de respaldo con manifiesto y checksums SHA-256; inventario de **metadatos y tags** de MinIO y de **configuración de buckets**; runbook de backup y recuperación; `local-backups/` ignorado por Git |
| **Prueba de restauración** | **Ejecutada y superada** en entorno temporal aislado: PostgreSQL, MinIO (contenido, metadatos y tags) y Portainer |
| **Alcance en MinIO** | Versión **actual** de cada objeto: contenido, metadatos y tags. El **historial de versiones** queda fuera del alcance y la **configuración de los buckets** se registra pero no se reaplica; el script lo detecta y aborta salvo `-AllowPartial` |
| **Integración en `dev`** | Merge `--no-ff`, publicado |
| **Pull request** | `Task/004-Backups-y-Recuperacion-Local → main` (`#5`) — **fusionado** por el usuario el 2026-07-31, commit `c86d47e` |
| **Normalización posterior** | `main` integrada en `dev` mediante el merge `5f09e22` el 2026-08-01, al iniciar `Task/005` |
| **Rama Task** | Eliminada **local y remotamente** |
| **Riesgo cerrado** | **R-08** — el entorno local ya tiene copia externa a los volúmenes, verificada y restaurable |
| **Ficha** | [TASK-004](../tasks/TASK-004-local-backups-and-recovery.md) |
| **Reporte** | [TASK-004-report](../task-reports/TASK-004-report.md) |
| **Runbook producido** | [local-backup-and-recovery.md](../runbooks/local-backup-and-recovery.md) — **Vigente** |

Con esta aprobación **la ETAPA 01 queda completada** (2 de 2 tareas).

El PR `#5` fue fusionado por el usuario y la normalización `main → dev` se completó el
2026-08-01, lo que habilitó el inicio de `Task/005`.

---

## Tareas aprobadas previas

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/003-Crear-Infraestructura-Local` |
| **Estado** | **Aprobada y cerrada** |
| **Fecha de aprobación** | 2026-07-29 |
| **Pull request** | `Task/003-Crear-Infraestructura-Local → main` (`#4`) — **fusionado** el 2026-07-31, commit `966db01` |
| **Normalización posterior** | `main` integrada en `dev` mediante el merge `708a71e` |
| **Rama Task** | Eliminada local y remotamente |
| **Decisión promovida** | **D-05 → Resuelta**: Traefik v3 como reverse proxy local, a implementar en `Task/007` |
| **Runbook producido** | [local-environment.md](../runbooks/local-environment.md) — **Vigente** |

---

## Mantenimiento anterior aprobado — `Task/005.5`

> *(Título corregido en `Task/005.7`: esta sección y la de `Task/005.6` se llamaban
> ambas «Último mantenimiento aprobado». El contenido histórico no se altera.)*

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/005.5-Alinear-Planificacion-Tras-Auditoria` |
| **Tipo** | **Mantenimiento de gobierno, planificación y arquitectura documental** |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-16 |
| **Fecha de aprobación** | 2026-08-16 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/005.5-Alinear-Planificacion-Tras-Auditoria` |
| **Repositorios afectados** | `personal-blog-infra`, `personal-blog-backend`, `personal-blog-frontend` — **solo documentación** |
| **Rama** | `Task/005.5-Alinear-Planificacion-Tras-Auditoria` en los tres repositorios |
| **Rama base** | **`main`** en los tres. SHA base: infra `cc90b96` · backend `db6ab18` · frontend `144a401`. Verificado `HEAD == main` en los tres |
| **Origen** | Dos auditorías independientes del proyecto. **Sus hallazgos no se aceptaron como autoridad automática**: cada uno se reprodujo contra el repositorio antes de decidir |
| **Objetivo** | Eliminar contradicciones entre repositorios, corregir dependencias invertidas, asignar propietarios ausentes y propagar decisiones ya aprobadas |
| **Corrección principal de workflow** | Backend y frontend seguían ordenando crear ramas Task **desde `dev`**, contradiciendo el invariante de `Task/005.4`. **6 reglas operativas corregidas** |
| **Correcciones de secuencia** | `Task/025` pasa a depender también de **`Task/024`** · `Task/029` deja de exigir evidencia que solo existe tras `Task/030`/`Task/032` · `Task/021` deja de prometer Terraform inexistente · la topología de dominios deja de depender de `Task/035` |
| **Propietarios asignados** | `S3Storage` · backup productivo · identidad del VPS hacia AWS · certificado TLS · observabilidad del VPS · migraciones en producción · medios públicos · credenciales CI multi-provider |
| **Decisiones nuevas** | **D-15** (topología lógica de dominios, `Task/011`) y **D-16** (identidad del VPS hacia AWS, `Task/029`). *Observado el 2026-08-16: ambas abiertas.* **D-15 quedó resuelta en `Task/011`** (2026-09-01); **D-16 sigue abierta** |
| **ADR** | **Ninguno nuevo.** No apareció ninguna decisión arquitectónica independiente: se corrigieron *ownership* y secuencia, no arquitectura |
| **Arquitectura** | **Sin cambios.** Cloudflare Pages, API Gateway, Lambda, S3, SSM, IAM, CloudWatch, PgBouncer, PostgreSQL en VPS, Terraform, Floci y `ObjectStorage` siguen exactamente igual |
| **Implementación** | **Ninguna.** 0 código funcional, 0 Terraform, 0 Compose, 0 recursos cloud, 0 VPS, 0 GitHub Actions |
| **Roadmap** | **No cuenta** dentro de las 41 tareas. **41 identificadores intactos**, sin renumerar. Avance global y ETAPA 02 **sin cambios** |
| **Imagen de arquitectura** | `images/Infraestructura.png` **intacta**. Se corrigieron los textos que aún la trataban como autoridad canónica de producción |
| **Integración en `dev`** | Merge `--no-ff` en los **tres** repositorios, publicado |
| **Pull request** | `Task/005.5 → main` en los tres repositorios. *Observado el 2026-08-16 con `gh pr list`:* **`#11` infra, `#3` backend y `#2` frontend — `MERGED`**, fusionados por el usuario |
| **Normalización posterior** | **Completada.** *Observado el 2026-08-16:* `main` = `bd0aaf5` (infra), `72c8adc` (backend), `4132a65` (frontend); `main` integrada en `dev` y publicada — `dev` = `2819f6c` · `1e20839` · `7e89d2a`. `git diff main dev` **vacío** y `main` **ancestro de `dev`** en los tres |
| **Rama Task** | Eliminada **local y remotamente** en los tres. *Observado el 2026-08-16:* `git ls-remote --heads origin "Task/*"` **no devuelve nada** |
| **Ficha** | [TASK-005.5](../tasks/TASK-005.5-align-planning-after-audit.md) |
| **Reporte** | [TASK-005.5-report](../task-reports/TASK-005.5-report.md) |

La aprobación de este mantenimiento **no modifica el conteo del roadmap**: el avance global
permanece en **5 de 41 (12 %)** y la ETAPA 02 en **1 de 3** tareas aprobadas.

Con ella quedan **vigentes**: el invariante de ramas aplicado a **los tres repositorios**,
el **mapa de responsabilidades transversales** del ROADMAP, la dependencia
`Task/025 → Task/024`, la separación entre lo que `Task/029` **define** y lo que solo puede
**validarse** más tarde, y las decisiones **D-15** y **D-16**, ambas **abiertas**.
`Task/006` sigue **Pendiente y no iniciada**.

---

## Mantenimiento aprobado anterior — `Task/005.7`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/005.7-Cerrar-Hallazgos-Finales-de-Certificacion` |
| **Tipo** | **Mantenimiento transversal**: hermeticidad del harness de pruebas y *fail-closed* real de la integración |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-16 |
| **Fecha de aprobación** | 2026-08-16 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/005.7-Cerrar-Hallazgos-Finales-de-Certificacion` |
| **Repositorios afectados** | `personal-blog-backend`, `personal-blog-infra`, `personal-blog-frontend` |
| **Rama** | `Task/005.7-Cerrar-Hallazgos-Finales-de-Certificacion` en los tres |
| **Rama base** | **`main`** en los tres. SHA base: infra `7c98f59` · backend `c36cd44` · frontend `5d2bef1`. Verificado `HEAD == main` inmediatamente después de crearlas |
| **Origen** | Mega auditoría final independiente (Claude y Codex). Ambos reprodujeron los **mismos dos defectos**; discreparon en severidad (Claude: MEDIO, diferir · Codex: ALTO, baseline no certificada). Se adopta **deliberadamente el criterio más estricto**: corregir ahora |
| **CERT-AUD-001** | **Cerrado.** El arranque de la suite ya no consume el `.env` del desarrollador, tampoco durante la *collection*. Dos capas independientes en `tests/` |
| **CERT-AUD-002** | **Cerrado.** Un único resolutor verificado (`destino_de_integracion_verificado`) alimenta todas las fixtures de integración. No queda ruta oficial sin guarda |
| **Comprobación estructural** | Los módulos del harness se **descubren** del directorio `tests/integration/`, no se enumeran a mano: añadir un módulo nuevo no exige recordar registrarlo. *(Corregido durante la validación del usuario: la lista manual fallaba **abierta** y ya omitía dos módulos existentes.)* |
| **CERT-AUD-009** | **Diferido con propietario explícito**: `Task/020-CI-Backend`. Riesgo **R-37**. No se implementa paralelismo ahora |
| **Implementación** | **0 funcionalidad de negocio.** `app/` **sin cambios**. 0 código frontend, 0 Terraform, 0 recursos cloud |
| **Roadmap** | **No cuenta** dentro de las 41 tareas. Avance global y ETAPA 02 **sin cambios** |
| **Ficha** | [TASK-005.7](../tasks/TASK-005.7-close-final-certification-findings.md) |
| **Reporte** | [TASK-005.7-report](../task-reports/TASK-005.7-report.md) |

Este mantenimiento **no modifica el conteo del roadmap**: el avance global permanece en
**5 de 41 (12 %)** y la ETAPA 02 en **1 de 3** tareas aprobadas. `Task/006` sigue
**Pendiente y no iniciada**.

Con esta aprobación quedan **vigentes**: el **arranque hermético** del harness de pruebas
—la suite no consume el `.env` del desarrollador ni durante la *collection*—, la garantía
***fail-closed*** del harness de integración con un **único resolutor verificado**, el
**descubrimiento automático** de los módulos del harness en la comprobación estructural, la
coherencia entre `.gitattributes` y `.editorconfig` en los tres repositorios y las secciones
§8.3.5 – §8.3.7 de [BACKEND_TESTING_STRATEGY](BACKEND_TESTING_STRATEGY.md).

El alcance de la garantía es el **harness oficial**, no Python arbitrario: la documentación
no promete más protección de la que existe.

---

## Mantenimiento anterior aprobado — `Task/005.6`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/005.6-Cerrar-Fundaciones-Tras-Mega-Auditoria` |
| **Tipo** | **Mantenimiento transversal de fundaciones**: reproducibilidad, aislamiento de pruebas y estado documental |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-16 |
| **Fecha de aprobación** | 2026-08-16 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/005.6-Cerrar-Fundaciones-Tras-Mega-Auditoria` |
| **Repositorios afectados** | `personal-blog-infra`, `personal-blog-backend`, `personal-blog-frontend` |
| **Rama** | `Task/005.6-Cerrar-Fundaciones-Tras-Mega-Auditoria` en los tres |
| **Rama base** | **`main`** en los tres. SHA base: infra `bd0aaf5` · backend `72c8adc` · frontend `4132a65`. Verificado `HEAD == main` inmediatamente después de crearlas |
| **Origen** | Conciliación de **dos mega auditorías independientes** (Claude y Codex). Ninguna se aceptó como autoridad: cada hallazgo se **reprodujo** contra el repositorio antes de decidir |
| **Conclusión de ambas auditorías** | **No existe defecto arquitectónico.** Arquitectura, Git, roadmap, PostgreSQL, FastAPI, Docker, Alembic y las *boundaries* son reutilizables |
| **Política EOL** | `.gitattributes` en los **tres** repositorios. Causa raíz: `core.autocrlf=true` de nivel *system* convertía el árbol de trabajo a CRLF y `ruff format --check .` fallaba en los 31 archivos Python. **El índice ya era LF**: la corrección produce **0 líneas de diff de contenido** |
| **Aislamiento de pruebas** | `settings_factory` construye con `_env_file=None`: la suite ya no lee el `.env` del desarrollador. Con regresión y guarda anti-tautología |
| **Base de datos de pruebas** | `personal_blog_test`, **dedicada**. Guarda *fail-closed* de dos barreras: sufijo `_test` **y** marca `personal-blog:test-database` **dentro** de la base. `personal_blog` **no se toca** |
| **Skip frente a fail** | Sin variable de entorno → `SKIP`. Con variable y PostgreSQL roto → **`FAIL`**. Ningún error se degrada ya a `skip` |
| **Tests semánticos** | `commit` y `rollback` demuestran **efecto persistente observado desde otra sesión**. Verificados por **mutación**: con `session_scope` roto, ambos se ponen rojos |
| **Migraciones** | Contrato durable: el esquema tras `upgrade` + `downgrade` debe ser idéntico al de antes. Sustituye a la aserción que habría caducado en `Task/008` |
| **Implementación** | **0 funcionalidad de negocio.** `app/` **sin cambios**: `git diff -- app/` vacío. 0 código frontend, 0 Terraform, 0 recursos cloud, 0 cambios en Docker Compose |
| **Roadmap** | **No cuenta** dentro de las 41 tareas. Avance global y ETAPA 02 **sin cambios** |
| **Regla de gobierno nueva** | [WORKFLOW §6.1](WORKFLOW.md): los documentos versionados registran **estado duradero**; el estado transitorio de Git/GitHub se consulta **en vivo**. Elimina la necesidad estructural de una tarea de mantenimiento tras cada fusión |
| **ADR** | **Ninguno nuevo.** No apareció ninguna decisión arquitectónica: se corrigieron reproducibilidad, aislamiento de pruebas y precisión documental. **`ADR-001` no cambia su decisión**, solo una cifra frágil por una referencia por etapas |
| **Arquitectura** | **Sin cambios.** Monolito modular, FastAPI, PostgreSQL, MinIO/S3, Cloudflare Pages, API Gateway, Lambda, Terraform, Floci y PgBouncer siguen exactamente igual |
| **Riesgo nuevo** | **R-36** — el log no redacta secretos de forma automática. **Abierto** cuando `Task/005.6` lo registró, con propietario `Task/017` y `Task/018`. Su plano local queda **cerrado por `Task/017`**, **Aprobada** el 2026-09-06; ver el registro de riesgos |
| **Integración en `dev`** | Merge `--no-ff` en los **tres** repositorios, publicado |
| **Pull request** | `Task/005.6 → main` en los tres. Base `main`, head la rama Task. **Ninguno es `dev → main`** y **ninguno lo fusiona Claude** |
| **Ficha** | [TASK-005.6](../tasks/TASK-005.6-close-foundations-after-mega-audit.md) |
| **Reporte** | [TASK-005.6-report](../task-reports/TASK-005.6-report.md) |

Este mantenimiento **no modifica el conteo del roadmap**: el avance global permanece en
**5 de 41 (12 %)** y la ETAPA 02 en **1 de 3** tareas aprobadas. `Task/006` sigue
**Pendiente y no iniciada**.

Con esta aprobación quedan **vigentes**: la política de finales de línea de los tres
repositorios, la **base de datos de pruebas dedicada** con sus guardas *fail-closed*, la
distinción **skip / fail** de la integración, la verificación **semántica** de
`commit`/`rollback`, el contrato durable de migraciones y la regla de gobierno de
[WORKFLOW §6.1](WORKFLOW.md). El **invariante de ramas no cambia**: toda Task nace de `main`.

---

## Mantenimiento aprobado anterior — `Task/005.4`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/005.4-Corregir-Base-Ramas-Task-Main` |
| **Tipo** | **Mantenimiento de gobierno y workflow Git** |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-15 |
| **Fecha de aprobación** | 2026-08-15 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/005.4-Corregir-Base-Ramas-Task-Main` |
| **Repositorios afectados** | `personal-blog-infra` **únicamente**, más el `CLAUDE.md` raíz del workspace |
| **Rama** | `Task/005.4-Corregir-Base-Ramas-Task-Main` |
| **Rama base** | **`main`** — **primera tarea del proyecto creada desde `main`** |
| **SHA base** | **`181c634`** (`= main = origin/main` en el momento de crearla). Verificado: `HEAD == main`, distinto de `dev` (`9dfbc10`) |
| **Problema corregido** | La documentación indicaba que las ramas Task debían crearse **desde `dev`**, e incluso prohibía explícitamente partir de `main`. Es incorrecto: `dev` acumula commits de integración que contaminan la ascendencia de una tarea nueva y pueden filtrarse al PR `Task → main` |
| **Invariante establecido** | **Toda rama `Task/<...>` nace desde `main` actualizado y limpio. `dev` NUNCA es base de una Task**; es exclusivamente rama de integración |
| **Qué NO cambia** | La palabra de aprobación, la integración `Task → dev`, el push de `dev`, la publicación de la rama Task, el PR `Task → main`, el merge manual del usuario y la normalización `main → dev`. **Solo cambia de dónde nace la rama** |
| **Alcance** | Gobierno y workflow **exclusivamente**. 0 cambios de arquitectura, 0 implementación |
| **Roadmap** | **No cuenta** dentro de las 41 tareas. Avance global y ETAPA 02 **sin cambios** |
| **Historial de tareas anteriores** | **No se reescribe.** `Task/002`–`Task/005.3` nacieron de `dev` por la regla incorrecta; sus fichas y reportes se conservan como registro histórico |
| **Integración en `dev`** | Merge `--no-ff`, publicado |
| **Pull request** | `Task/005.4-Corregir-Base-Ramas-Task-Main → main` (**`#10`**) — **FUSIONADO** por el usuario. Merge commit **`cc90b96`**, `mergedAt = 2026-08-16T04:20:19Z` (UTC) |
| **Normalización posterior** | **Completada.** `main` = `cc90b96`; `main` integrada en `dev` (`f2eb330`, `Merge branch 'main' into dev`), publicado. `git diff main dev` **vacío** y `main` es **ancestro de `dev`**. Verificado el 2026-08-16 al iniciar `Task/005.5` |
| **Rama Task** | Eliminada **local y remotamente**. `git ls-remote --heads origin "Task/*"` **no devuelve nada** |
| **Ficha** | [TASK-005.4](../tasks/TASK-005.4-correct-task-branch-base-main.md) |
| **Reporte** | [TASK-005.4-report](../task-reports/TASK-005.4-report.md) |

La aprobación de este mantenimiento **no modifica el conteo del roadmap**: el avance global
permanece en **5 de 41 (12 %)** y la ETAPA 02 en **1 de 3** tareas aprobadas.

Con ella, el **invariante de ramas** queda **vigente y de cumplimiento obligatorio**:
**toda rama `Task/<...>` nace desde `main` actualizado y limpio; `dev` nunca es base de una
Task.** `Task/006` sigue **Pendiente y no iniciada**, y **nacerá desde `main`**.

> **Corrección de alcance registrada en `Task/005.5`.** `Task/005.4` corrigió el invariante
> **solo en `personal-blog-infra` y en el `CLAUDE.md` raíz**. `personal-blog-backend` y
> `personal-blog-frontend` conservaban en su `README.md` y su `CONTRIBUTING.md` la regla
> antigua —*«creado desde `dev`»*—, que seguía siendo **instrucción operativa vigente** en
> esos repositorios. `Task/005.5` cierra ese hueco: **0 reglas operativas** ordenan ya crear
> una Task desde `dev` en ninguno de los tres repositorios.

---

## Mantenimiento aprobado anterior — `Task/005.3`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/005.3-Definir-PostgreSQL-Produccion-en-VPS` |
| **Tipo** | **Mantenimiento de arquitectura y gobierno documental** |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-15 |
| **Fecha de aprobación** | 2026-08-15 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/005.3-Definir-PostgreSQL-Produccion-en-VPS` |
| **Repositorios afectados** | `personal-blog-infra` **únicamente** |
| **Rama** | `Task/005.3-Definir-PostgreSQL-Produccion-en-VPS`, creada desde `dev` (`a563de6`). **Publicada en el cierre** |
| **Objetivo** | Cambiar el destino de la capa de datos de producción: de **PostgreSQL administrado** a **PostgreSQL autogestionado en un VPS externo**, con **PgBouncer** delante, manteniendo FastAPI en **AWS Lambda** |
| **Motivación** | **Costo** —evitar que la base de datos domine la factura de una arquitectura que escala a cero— más aprendizaje operacional real y mayor control |
| **Alcance entregado** | Documento canónico [production-postgresql-vps.md](../architecture/production-postgresql-vps.md) (**Vigente**); [ADR-007](../adr/ADR-007-production-postgresql-on-vps.md) (**Aceptada**); **D-01 Resuelta** en cuanto al modelo; `Task/029` redefinida conservando su ID; nueva §9 y componentes **C-13**, **C-14**, **C-15** en límites de seguridad; **PRODUCTION DATABASE LAW** en `PROJECT_INSTRUCTIONS.md` §16; actualización de ETAPA 08, ETAPA 09, mapping, paridad AWS y README |
| **Qué NO cambia** | FastAPI sigue en **Lambda**; API Gateway, S3, SSM, CloudWatch, IAM, Terraform, Floci y Cloudflare Pages **sin cambios**; el entorno local **sin cambios** |
| **Implementación** | **Ninguna.** 0 VPS contratados, 0 PostgreSQL instalado, 0 PgBouncer instalado, 0 archivos Terraform, 0 recursos AWS, 0 RDS, 0 NAT Gateway, 0 cambios en backend, frontend y Docker Compose |
| **Roadmap** | **No cuenta** dentro de las 41 tareas. Avance global y ETAPA 02 **sin cambios** |
| **Decisiones que NO resuelve** | Proveedor, región y tamaño del VPS (`Task/029`); **D-06** (backend de estado de Terraform, `Task/025`); tamaños de pool y `max_connections`; frecuencia y retención de backups (**D-10**); si se adopta mTLS; si se implementa PITR |
| **Riesgos nuevos** | **R-29** a **R-35**, los siete **abiertos** |
| **Imagen de arquitectura** | `images/Infraestructura.png` **intacta**: no modificada, no regenerada, no movida, no reemplazada. Pasa a tratarse como *arquitectura objetivo inicial, anterior a esta decisión* |
| **Integración en `dev`** | Merge `--no-ff`, publicado |
| **Pull request** | `Task/005.3-Definir-PostgreSQL-Produccion-en-VPS → main` (**`#9`**) — **FUSIONADO** por el usuario. Merge commit **`181c634`**, `mergedAt = 2026-08-16T03:56:08Z` (UTC) |
| **Rama Task** | Eliminada **local y remotamente**. La local con `git branch -d` en el cierre; la remota, por el usuario desde GitHub |
| **Normalización posterior** | **Completada el 2026-08-15.** `main` = `181c634`; `main` integrada en `dev` con merge `--no-ff` **`9dfbc10`**, publicado. `git diff main dev` vacío y `main` es ancestro de `dev` |
| **Ficha** | [TASK-005.3](../tasks/TASK-005.3-define-production-postgresql-vps.md) |
| **Reporte** | [TASK-005.3-report](../task-reports/TASK-005.3-report.md) |

La aprobación de este mantenimiento **no modifica el conteo del roadmap**: el avance global
permanece en **5 de 41 (12 %)** y la ETAPA 02 en **1 de 3** tareas aprobadas.

Con ella, `ADR-007` pasa a **Aceptada**, **D-01** a **Resuelta** en cuanto al **modelo**
—el proveedor sigue en `Task/029`—, `production-postgresql-vps.md` y la **PRODUCTION
DATABASE LAW** pasan a **vigentes**, y los riesgos **R-29** a **R-35** a **Abiertos**.
`Task/006` sigue **Pendiente y no iniciada**.

---

## Mantenimiento aprobado previo — `Task/005.2`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/005.2-Documentar-Estrategia-Floci-IaC-Local` |
| **Tipo** | **Mantenimiento de arquitectura y gobierno documental** |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-15 |
| **Fecha de aprobación** | 2026-08-15 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/005.2-Documentar-Estrategia-Floci-IaC-Local` |
| **Repositorios afectados** | `personal-blog-infra` **únicamente** |
| **Rama** | `Task/005.2-Documentar-Estrategia-Floci-IaC-Local`, creada desde `dev` normalizado (`4e6bfaa`). **Publicada en el cierre** |
| **Objetivo** | Formalizar que la infraestructura AWS pueda desarrollarse, aprenderse, provisionarse y destruirse **localmente** antes de gastar en AWS real, con **una sola definición de Terraform** para ambos destinos |
| **Alcance entregado** | Documento canónico [aws-local-parity.md](../architecture/aws-local-parity.md) (**Vigente**); [ADR-006](../adr/ADR-006-local-aws-parity-with-floci.md) (**Aceptada**); matriz de paridad inicial (entera en `No evaluada`); decisión **D-14 Resuelta**; ampliación del alcance futuro de la ETAPA 08 y de `Task/023`–`Task/026`; reutilización de módulos en la ETAPA 10; encaje del laboratorio en `Task/039`; componente **C-12** y §8 en límites de seguridad; ley compacta en `PROJECT_INSTRUCTIONS.md` §15 |
| **Verificación de Floci** | 2026-08-15, **solo fuentes oficiales** (repositorio y documentación del proyecto). Sin blogs ni terceros |
| **Implementación** | **Ninguna.** 0 archivos Terraform, 0 cambios en Docker Compose, Floci **no instalado**, sin imágenes descargadas, sin contenedores, sin recursos AWS, sin cuentas |
| **Roadmap** | **No cuenta** dentro de las 41 tareas. Avance global y ETAPA 02 **sin cambios** |
| **Decisiones que NO resuelve** | **D-01** (PostgreSQL administrado, `Task/029`) y **D-06** (backend de estado de Terraform, `Task/025`), ambas **siguen abiertas** |
| **Riesgos nuevos** | **R-19** a **R-28**, los diez **abiertos** |
| **Imagen de arquitectura** | `images/Infraestructura.png` **intacta**: no modificada, no regenerada, no movida, no reemplazada |
| **Integración en `dev`** | Merge `--no-ff` **`a61ecbf`**, publicado |
| **Pull request** | `Task/005.2-Documentar-Estrategia-Floci-IaC-Local → main` (**`#8`**) — **FUSIONADO** por el usuario. Merge commit **`5583947`**, `mergedAt = 2026-08-16T01:23:02Z` (UTC) |
| **Rama Task** | Eliminada **local y remotamente**. La local con `git branch -d` durante el cierre; la remota, por el usuario desde GitHub |
| **Normalización posterior** | **Completada por el usuario.** `main` = `5583947`; `dev` = `a563de6` (`Merge branch 'main' into dev`), publicado. `git diff main dev` vacío y `main` contenida en `dev`. Verificado el 2026-08-15 al iniciar `Task/005.3` |
| **Ficha** | [TASK-005.2](../tasks/TASK-005.2-document-floci-local-iac-strategy.md) |
| **Reporte** | [TASK-005.2-report](../task-reports/TASK-005.2-report.md) |

La aprobación de este mantenimiento **no modifica el conteo del roadmap**: el avance global
permanece en **5 de 41 (12 %)** y la ETAPA 02 en **1 de 3** tareas aprobadas.

Con aquella aprobación del **2026-08-15**, `ADR-006` pasó a **Aceptada**, **D-14** a
**Resuelta** y los riesgos **R-19** a **R-28** a **Abiertos**. En esa fase Task/006 aún no
se había iniciado; el cierre y la normalización de Task/005.2 constan en la tabla histórica.
No es una condición vigente para iniciar una tarea.

---

## Mantenimiento aprobado previo — `Task/005.1`

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/005.1-Formalizar-TDD-Backend` |
| **Tipo** | Mantenimiento de gobierno documental |
| **Estado** | **Aprobada** ✔ |
| **Fecha de inicio** | 2026-08-13 |
| **Fecha de aprobación** | 2026-08-13 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/005.1-Formalizar-TDD-Backend` |
| **Repositorios afectados** | `personal-blog-infra` **únicamente** |
| **Rama** | `Task/005.1-Formalizar-TDD-Backend`, creada desde `dev`. **Publicada en el cierre** |
| **Alcance entregado** | Práctica **test-first** obligatoria del backend: documento canónico [BACKEND_TESTING_STRATEGY](BACKEND_TESTING_STRATEGY.md); ley compacta en `PROJECT_INSTRUCTIONS.md` §14; criterios **B-1 a B-12** en la Definition of Done; sección *TDD / Plan test-first* en la plantilla de tareas; política reflejada en ROADMAP y ETAPA 03 para `Task/008`–`Task/012` |
| **Regla central** | **RED → GREEN → REFACTOR**, con matriz de casos previa y evidencia de RED y GREEN en el reporte de cada tarea de backend funcional |
| **Código modificado** | **Ninguno.** 0 cambios en backend y frontend, 0 dependencias nuevas |
| **Roadmap** | **No cuenta** dentro de las 41 tareas. Avance global y ETAPA 02 **sin cambios** |
| **Riesgos nuevos** | **R-17** y **R-18** |
| **Asset versionado en el cierre** | `images/Infraestructura.png` — diagrama de la arquitectura objetivo inicial, **preexistente**, agregado por el usuario el 2026-07-26 y autorizado explícitamente para versionarse en este cierre. **No es un entregable de la tarea** y no se modificó |
| **Integración en `dev`** | Merge `--no-ff`, publicado |
| **Pull request** | `Task/005.1-Formalizar-TDD-Backend → main` (**`#7`**) — **FUSIONADO** por el usuario. Merge commit **`2f56a13`**, `mergedAt = 2026-08-16T00:25:21Z` (UTC) |
| **Rama Task** | Eliminada **local y remotamente**. La local con `git branch -d` durante el cierre; la remota, por el usuario desde GitHub. Verificado: `git ls-remote --heads origin "Task/*"` no devuelve nada |
| **Normalización posterior** | **Completada el 2026-08-15.** `main` = `2f56a13`; `main` integrada en `dev` con merge `--no-ff` **`4e6bfaa`**, publicado. `git diff main dev` vacío y `2f56a13` es ancestro de `dev` |
| **Ficha** | [TASK-005.1](../tasks/TASK-005.1-formalize-backend-tdd.md) |
| **Reporte** | [TASK-005.1-report](../task-reports/TASK-005.1-report.md) |

La aprobación de este mantenimiento **no modifica el conteo del roadmap**: el avance global
permanece en **5 de 41 (12 %)** y la ETAPA 02 en **1 de 3** tareas aprobadas.

---

## Mantenimiento de gobierno anterior

| Campo | Valor |
| --- | --- |
| **Tarea** | `Task/002.1-Configurar-Claude-Code` |
| **Tipo** | Mantenimiento de gobierno |
| **Estado** | **Aprobada y cerrada** |
| **Fecha de aprobación** | 2026-07-26 |
| **Aprobado por** | jeffersondavila (usuario) |
| **Expresión de aprobación** | `approved: Task/002.1-Configurar-Claude-Code` |
| **Rama de cierre** | `Task/002.1-Configurar-Claude-Code` |
| **Pull request** | `Task/002.1-Configurar-Claude-Code → main` — **fusionado** por el usuario (commit `dbb41aa`) |
| **Normalización posterior** | `main` integrada en `dev` mediante el merge `cca847c`; ambas ramas con contenido idéntico |
| **Rama Task** | Eliminada local y remotamente |
| **Roadmap** | No cuenta dentro de las 41 tareas |
| **Avance global en su fecha** | **2 de 41 — ≈5 %**, el valor vigente el 2026-07-26. Este mantenimiento no cuenta dentro de las 41 tareas y su aprobación no alteró el avance canónico |
| **Bloqueos activos** | Ninguno |

La aprobación de este mantenimiento no modificó el conteo del roadmap. La
normalización `main → dev` se completó, lo que habilitó el inicio de `Task/003`.

> **Corrección de `Task/020.1` (B-020-4), 2026-09-10.** Esta fila decía
> **«44 % — 18 de 41»**, un contador que no era cierto en 2026-07-26 ni después.
> El valor histórico real está **probado en el propio historial**: el commit
> `700be94`, que es el del cierre de `Task/002.1`, registraba aquí
> «Permanece en **2 de 41**, aproximadamente **5 %**», coherente con la tabla de
> avance de ese mismo commit —Total **41 · 2 aprobadas · 5 %**—. El valor
> correcto se restaura y queda **fechado**. El defecto entró el 2026-09-08 con
> el commit `83cffe4`, del cierre de `Task/018`, que actualizó el contador
> global y alcanzó también este registro histórico.

---

## Resumen del avance

> **Corrección de `Task/025` (D-025-1), 2026-09-14.** Estas dos tablas son un **resumen
> vigente**, no un registro fechado, y llevaban tiempo desactualizadas: declaraban
> **21 aprobadas — 51 %**, la ETAPA 06 con *«cierre de etapa pendiente»*, la ETAPA 07 en
> **0 %** y la ETAPA 08 con su **nombre anterior** y **0 %**. Nada de eso era cierto:
> `Task/020.3` cerró la ETAPA 06 el 2026-09-12, `Task/022` completó la ETAPA 07 ese mismo
> día, y `Task/023` y `Task/024` dejaron la ETAPA 08 en **2 de 4**. El avance real **en aquella revisión previa a aprobar Task/025** era
> **24/41 ≈ 59 %**. El avance vigente se muestra en las tablas siguientes. Los
> valores se corrigen aquí; **los registros históricos fechados de más abajo NO se tocan**,
> porque eran correctos en su fecha.

| Etapa | Tareas | Aprobadas | Avance |
| --- | --- | --- | --- |
| 00 — Fundación y Gobierno | 2 | 2 | **100 %** — **completada** |
| 01 — Infraestructura Local | 2 | 2 | **100 %** — **completada** |
| 02 — Fundaciones de las Aplicaciones | 3 | 3 | **100 %** — **completada** |
| 03 — Dominio y Backend | 5 | **5** | **100 %** — **completada** |
| 04 — Experiencia del Usuario | 3 | **3** | **100 %** — **completada** |
| 05 — Calidad y Seguridad | 3 | 3 | **100 %** — **completada** |
| 06 — Integración Continua | 3 | **3** | **100 %** — **completada** el 2026-09-12 (`Task/020.3`) |
| 07 — Validación Local | 1 | **1** | **100 %** — **completada** el 2026-09-12 (`Task/022`) |
| 08 — Preparación Cloud + AWS Local Parity | 4 | **4** | **100 %** — **completada** el 2026-09-15 (`Task/026`) |
| 09 — Cuentas y Seguridad Cloud | 3 | **3** | **100 %** — **completada** el 2026-09-27 (`Task/029`) |
| 10 — Despliegue Cloud | 7 | **4** | **≈ 57 %** — **En progreso**, con `Task/030` a `Task/033` aprobadas |
| 11 — Automatización de Despliegues | 3 | 0 | 0 % |
| 12 — Lanzamiento y Operación | 2 | 0 | 0 % |
| **Total** | **41** | **33** | **≈ 80 %** |

Distribución por estado:

| Estado | Tareas |
| --- | --- |
| Pendiente | **7** — Task/035–Task/041 |
| En progreso | **1** — Task/034 |
| Lista para validación | **0** |
| **Aprobada** | **33** |
| Bloqueada | 0 |
| Descartada | 0 |
| **Total** | **41** |

> `Lista para validación` **no suma avance**: el porcentaje solo cuenta tareas
> `Aprobada`, y solo el usuario aprueba.

> `Lista para validación` **no** suma al avance: el recuento de la tabla de
> arriba solo cuenta tareas `Aprobada`, y quien aprueba es el usuario.

> Esta distribución incluye únicamente las 41 tareas del roadmap. La tarea de
> mantenimiento `Task/027.1`, como las demás tareas con sufijo, se registra por separado.

---

## Bloqueos

*Ninguno activo.*

| # | Tarea afectada | Motivo | Resolución | Estado |
| --- | --- | --- | --- | --- |
| B-01 | `Task/001` — pasos de publicación del cierre | No había credenciales de GitHub en el entorno y la sesión no podía abrir un diálogo de autenticación, por lo que no se pudo hacer push ni abrir el pull request. | El usuario instaló y autenticó **GitHub CLI** (cuenta `jeffersondavila`, HTTPS, `gh` como proveedor de credenciales de Git). Se completaron los push, se crearon y aceptaron los pull requests (`#1` en cada repositorio) y se eliminaron las ramas `Task/001` local y remotamente. | **Cerrado** (2026-07-26) |

> Todo bloqueo debe registrarse aquí indicando: tarea afectada, motivo del bloqueo y
> acción concreta necesaria para desbloquear.

---

## Riesgos

| # | Riesgo | Impacto | Mitigación prevista | Estado |
| --- | --- | --- | --- | --- |
| R-01 | Los tres repositorios no tenían commit inicial, por lo que `dev` y las ramas `Task/*` no podían existir como referencias Git. | Medio | **Resuelto** el 2026-07-26 durante la aprobación de `Task/001`: commit inicial vacío en `main`, `dev` creada desde `main` y `Task/001` creada desde `dev` en los tres repositorios. | **Cerrado** |
| R-02 | Costo cloud imprevisto al llegar a la Etapa 10. | Alto | Presupuestos y alarmas obligatorios en `Task/027`, antes de cualquier despliegue; refuerzo en `Task/041`. **Actualización aprobada en `Task/028.2` el 2026-09-27:** con RDS, el costo fijo existe aunque no haya tráfico y los **créditos AWS** pueden agotarse o caducar. **D-13** no cambia; `Task/029` estima costo bruto, crédito, desembolso y escenario poscrédito, y exige una decisión explícita **antes del primer `apply` de aplicación** si no cabe; `Task/041` hace el seguimiento. | Abierto |
| R-03 | La elección de la base de datos de producción condiciona el diseño de conexiones desde Lambda (pooling, límites). | Medio | Evaluar en `Task/029` y considerar el patrón de conexión desde `Task/005`. **Actualización vigente desde el 2026-08-15 (`Task/005.3`, aprobada):** con PostgreSQL en un VPS, la mitigación concreta es **PgBouncer** con pool limitado más *Reserved Concurrency* de Lambda, aplicada en `Task/032`; ver **R-33**.  **Actualización aprobada en `Task/028.2` el 2026-09-27:** con RDS privado, PgBouncer pierde objeto. La mitigación es un pool por proceso **derivado** (`Task/029`, **D-12**) y **medido** (`Task/032`), con *Reserved Concurrency* y reserva para migraciones, administración y sondas. RDS Proxy solo con evidencia; saturación y recuperación probadas en `Task/040`. | Abierto |
| R-04 | El roadmap de 41 tareas puede quedar desactualizado si el alcance cambia. | Bajo | `STATUS.md` y `ROADMAP.md` se actualizan en cada cambio de estado, como parte de la Definition of Done. | Abierto |
| R-05 | Los enlaces cruzados entre repositorios asumen que los tres están clonados como carpetas hermanas. | Bajo | Suposición documentada en los README de frontend y backend; alternativa futura: enlazar a las URL de GitHub. | Abierto |
| R-06 | El alcance del MVP puede crecer durante la implementación. | Medio | [MVP_SCOPE.md](../product/MVP_SCOPE.md) §6 lista explícitamente lo excluido; toda incorporación exige un ADR que reemplace la decisión vigente. | Abierto |
| R-07 | El render de Markdown en el cliente puede resultar insuficiente para SEO. | Medio | Metadatos, Open Graph, canonical, sitemap y datos estructurados en `Task/016`; si no basta, se reconsidera [ADR-005](../adr/ADR-005-markdown-content.md). | Abierto |
| R-08 | El entorno local no tiene copia de seguridad: `docker compose down -v` destruye la base de datos y los objetos de MinIO sin recuperación posible. | Alto | **Resuelto** por `Task/004`, aprobada el 2026-07-31: existe un procedimiento de respaldo con integridad verificada por SHA-256 y **restauración demostrada** en entorno aislado para los tres servicios, incluidos metadatos y tags de MinIO. Ver [runbook de backup](../runbooks/local-backup-and-recovery.md). Queda el riesgo residual **R-11**. | **Cerrado** (2026-07-31) |
| R-11 | El backup es **manual**: si nadie lo ejecuta, se pierde todo lo hecho desde la última copia. | Medio | Política de retención en el [runbook](../runbooks/local-backup-and-recovery.md) §11, que exige backup antes de toda operación destructiva. La automatización programada queda fuera del alcance de `Task/004`. | Abierto |
| R-12 | Los artefactos de respaldo son sensibles —incluyen los hashes de autenticación de Portainer— y se guardan **sin cifrar** en el equipo. | Medio | `local-backups/` ignorado por Git y documentado como sensible en el runbook, en `scripts/backup/README.md` y en el `.gitignore`. El cifrado queda fuera del alcance; se revisará en `Task/018`. **`Task/031` (2026-10-16), por decisión del usuario:** sigue abierto, con seguimiento en `Task/040`. Demostrado: ignorado por Git, ausente del historial y fuera de OneDrive. Pendiente: BitLocker con verificación elevada y la custodia de otras copias. Regla manual: comprobar el cifrado antes de generar o trasladar un respaldo ([runbook §3.2](../runbooks/local-backup-and-recovery.md#32-custodia-y-estado-de-r-12)). | Abierto |
| R-13 | La copia de Portainer exige detener su contenedor: una interrupción anómala podría dejarlo parado. | Bajo | El arranque está dentro de un bloque `finally`: se ejecuta aunque la copia falle. Si aun así quedara parado, `docker start personal-blog-local-portainer` lo resuelve. | Abierto |
| R-09 | Portainer tiene acceso al socket del daemon de Docker y conserva **capacidad administrativa sobre el host**: puede crear, detener, eliminar y modificar contenedores, redes y volúmenes de este y de cualquier otro proyecto de la máquina. El montaje `:ro` protege el **archivo** del socket pero **no** convierte la Docker API en solo lectura, y la separación de redes **no** limita las acciones enviadas por el daemon. Agravante: conviven dos instancias de Portainer sobre el mismo daemon. | **Medio** | El riesgo se acepta únicamente porque Portainer es **local**, se publica en **`127.0.0.1`** y exige **autenticación propia**. **Regla vigente: no exponerlo nunca** a la red local ni a internet. Un control real de solo lectura exigiría un **socket proxy** o una política de autorización adicional, fuera del alcance de `Task/003`; se propone evaluarlo en `Task/018`. Detalle: [runbook §2.1](../runbooks/local-environment.md). | Abierto |
| R-10 | Las etiquetas de imagen fijadas envejecen y acumulan vulnerabilidades sin corregir. | Medio | Escaneo de imágenes en `Task/018-Endurecimiento-de-Seguridad`; validación del Compose en cada cambio en `Task/021-CI-Infraestructura`. | Abierto |
| R-14 | Las dependencias **transitivas** del backend no están bloqueadas: dos instalaciones en fechas distintas pueden traer versiones indirectas distintas. **Comprobado el 2026-08-11:** la imagen resolvió `starlette 1.6.0` y el entorno de Windows, instalado el 2026-08-01, tiene `starlette 1.3.1`. | Medio | Las dependencias directas están fijadas con `==` en `pyproject.toml` y `requirements.txt`, y `pip check` forma parte de las validaciones. Mientras el riesgo siga abierto, el `Dockerfile` instala con `pip install -r requirements.txt`, **sin `--require-hashes` ni `--no-deps`**, que serían incoherentes con un archivo sin hashes y sin transitivas. El bloqueo completo con hashes, resuelto en Linux, se añade en `Task/020-CI-Backend`.  **Cerrado por `Task/020`, aprobada el 2026-09-10:** `requirements.lock` y `requirements-dev.lock` fijan las transitivas con `--hash=sha256:` para Linux x86_64 y CPython 3.12; el `Dockerfile` instala con `--require-hashes`; la CI regenera los locks y exige `git diff --exit-code`. El baseline volvio a reproducir el riesgo en vivo: sin lock, Linux resolvio `starlette` 1.6.0 y `anyio` 4.15.1 frente a 1.3.1 y 4.14.2 del entorno de Windows, y esa deriva rompia `pytest -W error`. **Alcance declarado:** el arbol bloqueado cubre la imagen, la CI y el desarrollo sobre Linux, WSL o contenedor; el `.venv` de Windows queda deliberadamente fuera, porque los locks exigen `uvloop`, que no publica distribucion de Windows. Corregido el 2026-09-10 como **D-020-1** durante la revision previa a la aprobacion. | **CERRADO** el 2026-09-10 (`Task/020`) |
| R-15 | La imagen base del backend (`python:3.12.14-slim` desde `Task/018`; `3.12.13-slim` cuando se abrió el riesgo) envejece y acumula vulnerabilidades sin corregir. | Medio | Misma naturaleza que R-10. Escaneo de la imagen en `Task/018` y verificación en CI en `Task/020`.  Verificacion en CI **implementada** en `Task/020`: un paso bloqueante falla ante cualquier HIGH o CRITICAL con correccion publicada. Medicion del 2026-09-10 sobre la imagen: 173 vulnerabilidades de la base Debian 13.6 —3 CRITICAL, 51 HIGH, 57 MEDIUM, 57 LOW, 5 UNKNOWN— y **ninguna con version corregida disponible**; 0 en los paquetes Python. | Abierto (`Task/005`) — ahora **detectado** por la CI |
| R-17 | Una práctica escrita puede no aplicarse: el ciclo **RED → GREEN** es fácil de saltarse si nadie exige la evidencia, y las pruebas acabarían escribiéndose después del código. | Medio | La evidencia de RED y GREEN es un **criterio de la Definition of Done** (B-2 y B-3), no una recomendación: sin ella la tarea no puede marcarse `Lista para validación`. `Task/020-CI-Backend` podrá reforzarlo automáticamente. Detectado en `Task/005.1`.  **`Task/020` NO lo reforzo automaticamente:** la CI comprueba que la suite pasa, no que las pruebas se escribieran antes que el codigo. El refuerzo automatico sigue sin propietario. | Abierto |
| R-18 | El coste de escribir primero la prueba puede empujar a **matrices superficiales** que aparenten cumplimiento sin cubrir edge cases ni casos negativos. | Bajo | La matriz obligatoria exige explícitamente edge cases, errores y seguridad ([BACKEND_TESTING_STRATEGY](BACKEND_TESTING_STRATEGY.md) §6), y la revisión del usuario es el control final. Detectado en `Task/005.1`. | Abierto |
| R-16 | El `.env` real del entorno local **conserva las contraseñas de ejemplo** `change-me-local-postgres` y `change-me-local-minio`, publicadas en `.env.example` desde `Task/003`: las credenciales locales de PostgreSQL y MinIO son, de hecho, públicas. | **Bajo** | Acotado porque los tres servicios se publican solo en `127.0.0.1` y no son alcanzables desde la red. Rotar la contraseña de PostgreSQL **no exige recrear el volumen ni la base**: se cambia la del rol existente con `ALTER ROLE` y se actualiza el `.env` de forma coordinada — procedimiento completo en el [reporte de `Task/005`](../task-reports/TASK-005-report.md) §6.1. **MinIO se trata por separado:** su credencial raíz procede de variables de entorno del contenedor, no de un rol almacenado, por lo que su rotación **no** sigue el mismo procedimiento. La rotación **queda a decisión del usuario** y no se ejecutó en `Task/005`. Detectado en `Task/005`. | Abierto |

### Riesgos introducidos por `Task/011` — autenticación administrativa

> **Abiertos** desde la aprobación de `Task/011`, el 2026-09-01.

| # | Riesgo | Impacto | Mitigación prevista | Tarea que lo valida | Estado |
| --- | --- | --- | --- | --- | --- |
| R-43 | **El bloqueo de cuenta puede dejar fuera al único administrador.** Cinco fallos consecutivos bloquean la cuenta quince minutos, y durante ese tiempo la API responde **exactamente igual** que ante unas credenciales inválidas —decisión deliberada, porque distinguirlo permitiría averiguar que ese correo existe—. El propietario que se equivoque cinco veces verá «credenciales inválidas» sin saber por qué. | Medio | El bloqueo es **temporal y no se alarga**: un intento durante el bloqueo no desplaza `locked_until`, así que nadie puede mantenerlo indefinidamente. Umbral y duración son configurables. El motivo real queda en la auditoría (`authentication.account_locked`) y en el log, que es donde el operador puede consultarlo. | `Task/018` (endurecimiento) · `Task/022` (validación local *production-like*) | **Abierto** |
| R-44 | **Las tablas de estado de autenticación crecen de forma monótona.** **Ninguna** tiene purga productiva: no hay procesos residentes, porque el backend debe funcionar igual en Lambda (software-architecture.md §6). (a) **`login_rate_limits`** —**la fuente de crecimiento potencialmente mayor**— escribe una fila por dirección IP observada, así que con tráfico hostil sostenido acumula filas indefinidamente. (b) **`administrator_sessions`** escribe una fila por **inicio de sesión con éxito**, y las caducadas o revocadas **no desaparecen**: `RepositorioSqlDeSesiones` solo crea, busca la vigente y revoca. | Bajo | El volumen es despreciable en un blog personal —una dirección por fila en (a); con un único administrador, la tasa de (b) es pequeña— y ninguna de las dos tablas alimenta un listado. La purga es una sentencia periódica sobre filas caducadas o revocadas; corresponde a operación, no a la aplicación. | `Task/018` o `Task/029` (operación) | **Abierto** |
| R-45 | **La imagen de despliegue incorpora una dependencia binaria nueva.** `argon2-cffi` no es Python puro: necesita una rueda compilada para el destino Linux/Lambda. Un empaquetado en una plataforma equivocada produciría un artefacto que **no arranca en producción**, y el fallo aparecería en el despliegue, no en el desarrollo. | Medio | Verificado en `Task/011` que **existe rueda `manylinux_2_17_x86_64`** para Python 3.12 —`argon2_cffi_bindings-…-cp36-abi3-manylinux…whl`, 86 KB, `abi3`, por tanto independiente de la versión concreta de CPython—, descargándola explícitamente con `--platform`. **La imagen no se reconstruyó** en esta tarea. | Comprobación del usuario · `Task/024` y `Task/032` al empaquetar | **Abierto** |
| R-46 | **La confianza en proxies no está fijada para ningún despliegue real.** `BLOG_TRUSTED_PROXY_HOP_COUNT` vale `0` por defecto, lo que **ignora `X-Forwarded-For`** y usa la dirección del par TCP. Detrás de Traefik o de API Gateway esa dirección es la del proxy, así que **todo el tráfico caería en una única partición** del límite de tasa y la auditoría registraría siempre la misma IP. | Medio | El valor por defecto es el **seguro**: creerse la cabecera sin proxy de confianza permitiría falsificar una dirección por intento y anular el límite. El mecanismo existe y está probado en ambos sentidos; lo que falta es **decidir el número de saltos** de cada despliegue. *(Precisión de `Task/033`, 2026-12-27: con API Gateway y Mangum el backend recibe la dirección del cliente, no la de un proxy. Aprobados **0 saltos**, demostrados con pruebas: [diseño §7](../architecture/task033-api-gateway-design.md#7-r-46--saltos-de-proxy-de-confianza). Desde el 2026-12-29 la Lambda desplegada los fija. Falta comprobarlo en AWS con accesos fallidos, que necesita las tablas de `Task/036`.)* | `Task/036` (comprobación en AWS) | **Abierto** |

---

### Riesgo introducido por `Task/029` — ciclo de vida del plan de la cuenta

**Añadido el 2026-09-27**, cuando `Task/029` estaba **Lista para validación**; la tarea quedó
**aprobada** ese mismo día y **R-47 sigue Abierto**. Se crea un ID nuevo
porque **ningún existente lo cubre**: no es costo imprevisto (**R-02**) ni error humano de
operación (**R-35**), sino el **cierre programado de la cuenta** por el plan contratado. Los
IDs no se reutilizan; el recuento de riesgos abiertos pasa de 47 a **48**.

**Reformulado el mismo día**, tras la decisión **H-4** del usuario: se conserva el plan
gratuito y el Paid Plan **no** es prerrequisito de `Task/031`. El riesgo **no baja de
severidad** —sigue **Alto**— pero su mitigación cambia de naturaleza: de «cambiar de plan» a
**«decidir a tiempo, con la vía de salida probada»**, con la fecha **2027-03-15** como gate
operativo. La formulación original se conserva abajo como historia.

| # | Riesgo | Impacto | Mitigación propuesta | Tarea que lo valida | Estado |
| --- | --- | --- | --- | --- | --- |
| R-47 | **La cuenta AWS se cierra sola y se lleva los datos.** `Task/027` observó **Free Plan** activo. La documentación de AWS consultada el 2026-09-27 establece que el Free Plan otorga hasta **USD 200** en créditos y **«ends after six months or when your credits are fully used — whichever occurs first»**, y que **«after your free account plan expires, your account closes automatically, and you lose access to your resources and data»**, con 90 días de retención antes del borrado definitivo. **Ningún *backup* administrado de RDS sobrevive al cierre de la cuenta que lo contiene**: la estrategia de **D-10** protege de fallos de AZ, de error humano y de corrupción, **no** de la pérdida de la cuenta. El usuario verificó el 2026-09-27 un saldo de **USD 120.00** con límite **2027-03-15**. Hipótesis **no verificada**, por coincidencia aritmética: si la cuenta se abrió hacia el 2026-09-15, esa fecha es también el final de los seis meses del plan gratuito, y entonces no sería solo el vencimiento del crédito sino el **cierre de la cuenta**. | **Alto** | **Reformulado el 2026-09-27 por la decisión H-4 del usuario**, que resolvió **no** pasar a Paid Plan y que **no** sea prerrequisito de `Task/031`. La mitigación deja de ser «cambiar de plan» y pasa a ser **decidir a tiempo con la salida probada**: (a) **gate fechado** —antes del agotamiento del crédito o del **2027-03-15**, lo que ocurra primero, decisión explícita entre **A** pagar y continuar o **B** desmontar, migrar o preservar—; (b) **vía de salida obligatoria fuera de la cuenta** añadida a **D-10** por `Task/029`, porque sin ella la opción B no es ejecutable; (c) **recordatorio operativo con ~30 días de antelación**, para que la decisión no se tome el mismo día; (d) **ningún runbook depende de una renovación automática ni de una decisión implícita** —si nadie decide, el resultado por defecto es la pérdida, así que **el silencio no es una opción neutra**—. **Parar RDS no mitiga nada**: el máximo son 7 días consecutivos y el almacenamiento se sigue cobrando. Dato opcional que afinaría el gate: la fecha de finalización del plan gratuito, si AWS la muestra ([decisiones §11.5](../architecture/production-postgresql-rds-decisions.md#115-un-dato-por-verificar-sin-efecto-bloqueante)). | **`Task/040`** prueba la vía de salida · **`Task/041`** es el gate fechado · el usuario decide antes del vencimiento | **Abierto** |

<details>
<summary>Formulación original de R-47 — vigente solo unas horas del 2026-09-27, antes de H-4</summary>

> **Mitigación propuesta entonces:** «**Pasar a Paid Plan es prerrequisito de `Task/031`**, y
> por tanto anterior a la creación de RDS: poner la base de datos de producción en una cuenta
> que se cierra sola no es una configuración válida. Es **decisión exclusiva del usuario**.
> Efecto favorable: el Paid Plan **sí** es elegible para otros créditos.» · **Tarea que lo
> valida:** «Usuario **antes** de `Task/031`; seguimiento en `Task/041`».
>
> **Por qué cambió.** El usuario decidió el 2026-09-27 (**H-4**) no pasar a Paid Plan y no
> hacerlo prerrequisito, porque el propósito de esta etapa es experimentar con los créditos
> disponibles y decidir la continuidad al final. La decisión se acata. Lo que el agente
> **añadió en consecuencia**, y que la formulación original no contemplaba, es que la opción
> «no continuar» **no era ejecutable**: los *backups* administrados mueren con la cuenta. De
> ahí la vía de salida obligatoria de **D-10** y el gate fechado.

</details>

---

### Riesgo introducido por `Task/005.6` — redacción de secretos en el log

| # | Riesgo | Impacto | Mitigación prevista | Tarea que lo valida | Estado |
| --- | --- | --- | --- | --- | --- |
| R-36 | **El log no tiene redacción automática de secretos.** `JsonLogFormatter` emite en `context` **todo** atributo propio del `LogRecord` y serializa las excepciones completas. La regla S-08 —«los logs no contienen contraseñas, tokens ni cadenas de conexión»— existe y se cumple hoy, pero depende de que **quien registra el evento** no pase un valor sensible: no hay ningún mecanismo que lo impida. Una excepción de driver o un `extra` descuidado pueden filtrar una credencial. Reproducido en `Task/005.6` por inspección del formateador. | Medio | **Deliberadamente NO se corrige en `Task/005.6`**: construir una política de redacción completa —lista de claves sensibles, patrones de token y URL, redacción en mensaje, contexto y traza— es trabajo de observabilidad y endurecimiento, no de cierre de fundaciones. Mitigación vigente: `database_url` está excluida de `repr` y solo se expone por `database_url_safe`, verificado en el contenedor real (`blog_local:***@`); `ConfigurationError` nombra campos, nunca valores. | `Task/017` (observabilidad, correlation ID y política de log) y `Task/018` (endurecimiento de seguridad) | **Cerrado en el plano local** por `Task/017`, **Aprobada** el 2026-09-06. El mecanismo existe y está probado: redacción por **nombre de campo** y por **forma del valor**, aplicada al mensaje, al contexto y a la **cadena de excepciones**, en `json` y en `text`, idempotente y sin destruir el diagnóstico —la DSN conserva esquema, anfitrión, puerto y base; la excepción conserva su tipo—. Las pruebas siembran un señuelo y exigen que no aparezca en la salida. La causa que abrió el riesgo —*«depende de que quien registra el evento no pase un valor sensible»*— **deja de sostenerse en el plano local**. **Endurecimiento local completado** con la aprobación de `Task/018` del 2026-09-08: cabeceras completas, URLs autenticadas y campos con guion, verificados con señuelos. **Sigue abierto** únicamente el plano de telemetría **exportada** (**O-09**, `Task/029`, `Task/040`), según la tabla de efecto de `Task/018` | **Abierto** — residuo de telemetría exportada |

### Efecto de `Task/018` sobre los riesgos vivos — 2026-09-07

> **`Task/018` aprobada el 2026-09-08.** Se conserva la medición del 2026-09-07
> de cada riesgo y su residuo declarado; la aprobación no equivale a cerrar
> los riesgos que esta tabla mantiene abiertos.

| # | Baseline antes de `Task/018` | Qué hizo `Task/018` | Evidencia | Estado final | Propietario del residuo |
| --- | --- | --- | --- | --- | --- |
| **R-09** | Portainer con socket de Docker: capacidad administrativa sobre el host. `:ro` protege el archivo, no la API | **Nada que cambie sus capacidades, deliberadamente.** Se le retiraron capacidades del kernel y se le puso la raíz en solo lectura, lo que **no** toca el socket. Introducir un *socket proxy* sería un cambio de capacidades y exige decisión propia | Contenedor con `cap_drop: [ALL]`, `no-new-privileges`, `read_only`; mismo volumen `personal-blog-local_portainer_data`; autenticación administrativa **HTTP 200** contra `2.39.7` | **Abierto, sin agravar.** Mitigación intacta: solo local, `127.0.0.1`, autenticación propia | Decisión pendiente; `Task/025` lo reevalúa junto a **R-22** |
| **R-10** | Etiquetas fijadas que envejecen | Auditoría **puntual y fechada** de las siete imágenes y actualización de las que tenían parche; todas fijadas además **por digest** | Escaneo del 2026-09-07 de cada imagen final; recuento por severidad en el reporte §F | **Abierto.** Una auditoría puntual caduca; la garantía duradera es CI | `Task/019`–`Task/021` (**S-09**) |
| **R-12** | Respaldos locales sin cifrar, con *hashes* de Portainer dentro | **No los cifra, y no finge hacerlo.** Verificó integridad de los cinco conjuntos y probó la **restauración real** del conjunto posterior al endurecimiento | 5 conjuntos íntegros; restauración aislada con PostgreSQL, MinIO (64 objetos, SHA-256 y `Content-Type`) y Portainer **CORRECTAS** | **Abierto.** Siguen sin cifrar, ignorados por Git y limitados a la máquina | **D-17** / `Task/029` |
| **R-15** | Imagen base del backend envejecida | Actualizada a `python:3.12.14-slim` fijada por digest, y `pip` retirado de la imagen final | Escaneo del 2026-09-07: los `CRITICAL` y `HIGH` restantes son paquetes de Debian **sin versión corregida publicada** | **Abierto.** Sin parche aguas arriba no hay acción posible hoy | `Task/020` (CI) para detectarlo cuando lo haya |
| **R-36** | Redacción del log cerrada en el plano local por `Task/017`; quedaba el endurecimiento | Cabeceras `Authorization`, `Cookie` y `Set-Cookie` completas, contraseña **y usuario** de una URL autenticada, y claves con guion o guion bajo | Señuelos en mensaje, contexto y **cadena de excepciones**, en `json` y `text`; idempotencia comprobada; el diagnóstico y el `request_id` sobreviven | **Cerrado en el plano local.** Sigue abierto solo para la telemetría **exportada**, que es **O-09** | `Task/029`, `Task/040` |
| **R-43** | Bloqueo temporal puede dejar fuera al único administrador | **No se reescribió nada.** Se auditó y se registró la evidencia existente | 14 pruebas unitarias y 11 de integración: umbral, el bloqueo **no se alarga** con fallos durante el bloqueo, vencimiento, concurrencia y respuesta **indistinguible** de credenciales inválidas | **Abierto.** Es una propiedad asumida del diseño, no un defecto | Recuperación operativa; `Task/029` |
| **R-44** | Tablas de estado de autenticación que crecen sin purga | **No se introdujo ningún proceso residente**, por decisión: contradiría el destino Lambda | Búsqueda dirigida: no hay *scheduler*, ni tarea de fondo, ni `cron` en el backend | **Abierto y diferido a propósito** | `Task/029` (operación) |
| **R-46** | Confianza en proxies sin fijar para ningún despliegue | El Compose local fija `BLOG_TRUSTED_PROXY_HOP_COUNT=0`, el valor **fail-closed** | Pruebas de `Task/011` en ambos sentidos: cabecera falsificada **no** evade el límite; con proxy declarado **sí** se atiende | **Abierto.** Lo que falta es decidir los saltos de cada despliegue real. Aprobados **0** para API Gateway el 2026-12-27 y fijados en la Lambda desplegada el 2026-12-29; falta comprobarlo en AWS con las tablas de `Task/036` | `Task/036` |

**Riesgos nuevos que `Task/018` descubre**, y que **no existían antes de la tarea**:

| # | Riesgo | Impacto | Mitigación aplicada | Estado |
| --- | --- | --- | --- | --- |
| **R-018-1** | **Una migración que añada tablas deja al runtime sin permiso sobre ellas.** Los `GRANT` se conceden tabla a tabla: una tabla nueva nace sin conceder | Medio | Es el comportamiento **seguro** —nada se concede solo—. Documentado en el runbook §2.2: tras migrar, repetir `runtime_privileges.py --apply` | **Abierto**, mitigado por procedimiento |
| **R-018-2** | **Las identidades runtime no viajan en el respaldo.** `pg_dump` de una base no exporta `CREATE ROLE` y la copia de MinIO no incluye su IAM | Medio | Deliberado: un respaldo con sus propias credenciales dentro no protegería nada. Se añadió `--reissue-runtime-credentials`, que reemite sin conocer el secreto anterior y sin destruir contenido. **Probado de extremo a extremo** | **Abierto**, mitigado por procedimiento reproducible |
| **R-018-3** | **La imagen de MinIO es el mayor residuo de vulnerabilidades del conjunto.** *(Hasta `Task/027.1` esta celda añadía «y es la única que **no** se actualizó», cierto mientras la imagen fue un tercero sin modificar.)* | Medio | Servicio **solo local**, publicado en loopback y **fuera de la arquitectura de producción**, donde el destino es Amazon S3 vía `ObjectStorage`. Subir un año de *releases* de un servicio de datos exige compatibilidad de IAM y consola comprobadas, y no se hace persiguiendo un recuento. **Desde `Task/021` (2026-09-11) el residuo está bajo control automático:** `CI Infra` compara cada ejecución contra un **baseline exacto** ligado al digest y falla ante cualquiera nuevo; entonces eran **100** identidades. **`Task/021` midió además que no existía actualización posible** como imagen: la fijada ya era la última publicada del release. **Desde el alcance MinIO de `Task/027.1` (primera aprobación del 2026-09-20) el conjunto baja a 99:** una de las cien sí era corregible aguas arriba del **binario**, no de la imagen, y se corrigió reconstruyendo `/usr/bin/minio` desde el commit exacto del mismo release con `amqp091-go v1.10.0 → v1.13.0`. La imagen pasa a ser un **derivado reproducible de upstream**, con el resto del runtime oficial intacto y la identidad atada a `docker/minio/build-manifest.json`, verificada *layer* a *layer*. El derivado quedó **publicado en GHCR el 2026-09-19** —paquete **privado**— y el gate se repitió contra la **referencia remota**: **99/99 exactas, 0 nuevas**. **Esto NO generaliza `accepted-baseline` a las imágenes propias:** el atestado es **nominal** para la clave `minio` y cualquier otra es rechazada | **Abierto.** Quedan **10** identidades aceptadas desde `Task/028` (2026-09-26) —6 en `usr/bin/minio`, 2 en `usr/bin/mc` y 2 de paquetes del sistema, `libcap` y `libacl`; las 10 HIGH—. `Task/031` (mantenimiento de CI, 2026-10-26) corrigió dentro del derivado las 18 identidades nuevas sin aceptar ninguna. *(Historia: tras `Task/027.1` quedaban 99 —52 en `usr/bin/minio`, 45 en `usr/bin/mc` y 2 de paquetes del sistema; 95 HIGH y 4 CRITICAL—; tampoco aquella tarea lo cerró.)* Recuento inicial en el reporte de `Task/018` §F; baseline vivo en [`security/vulnerability-baseline.json`](../../security/vulnerability-baseline.json); gobernanza del derivado en [`docker/minio/README.md`](../../docker/minio/README.md) |
| **R-018-4** | **Quedan dos *buckets* residuales de pruebas** (`personal-blog-test-*`) de ejecuciones interrumpidas, y entran en cada respaldo | Bajo | Límite ya conocido y documentado del *harness* (la limpieza no sobrevive a un `SIGKILL`). Procedimiento de borrado en el runbook §10.4. **No se borran aquí**: es una operación destructiva sobre datos que el usuario no autorizó | **Abierto** |

### Riesgo introducido por `Task/021` — residual de la imagen de Portainer

> **Abierto y vigente** desde el 2026-09-11. **No** lo cubre **R-09**, que trata
> la capacidad administrativa del socket de Docker, ni **R-12**, que trata los
> respaldos sin cifrar. Es un riesgo distinto: las vulnerabilidades de la propia
> imagen.

| # | Riesgo | Impacto | Mitigación aplicada | Estado |
| --- | --- | --- | --- | --- |
| **R-021-1** | **La imagen de Portainer conserva vulnerabilidades accionables.** Medido el 2026-09-11 sobre `2.39.7`: **1 CRITICAL** y **17 HIGH**, de los que **16** tienen corrección publicada aguas arriba | Medio | Servicio **solo local**, publicado en loopback, con autenticación propia y **fuera de la arquitectura de producción**. El residuo **no se oculta**: `CI Infra` lo compara contra un **baseline exacto** ligado al digest y **falla ante cualquier hallazgo nuevo**. La mejor versión disponible, `2.45.0`, **reduce el residuo de 16 a 9 pero no lo elimina**, y saltar de la línea `2.39` a la `2.45` afecta a un componente con **volumen persistente**: no se actualiza dentro de `Task/021` | **Abierto**, con baseline vivo en [`security/vulnerability-baseline.json`](../../security/vulnerability-baseline.json) |


### Riesgo introducido por `Task/005.7` — concurrencia de la suite de integración

> **Abierto y vigente** desde la aprobación de `Task/005.7` el 2026-08-16.

| # | Riesgo | Impacto | Mitigación prevista | Tarea que lo valida | Estado |
| --- | --- | --- | --- | --- | --- |
| R-37 | **La suite de integración no es segura para ejecución concurrente sobre la misma base de datos** (`CERT-AUD-009`). Tres causas concretas, reproducidas por inspección en `Task/005.7`: (1) `tabla_de_pruebas` usa un **nombre fijo** —`prueba_transaccional_005_6`—, así que dos procesos se pisan la tabla y el `DROP` de uno rompe al otro; (2) `test_migrations` ejecuta **`alembic downgrade base` sobre el esquema compartido**, que revierte el esquema entero por debajo de cualquier otro test en vuelo; (3) las fixtures **mutan estado de proceso** —`os.environ["BLOG_DATABASE_URL"]`, `get_settings.cache_clear()`, `dispose_engine()`—, que es seguro entre procesos pero no entre hilos. | Medio | **Deliberadamente NO se corrige en `Task/005.7`.** Hoy no hay ejecución paralela oficial: `pytest-xdist` **no está instalado** y el único flujo de integración esperado es secuencial, así que el riesgo **no es explotable en el estado actual**. Construir aislamiento por trabajador —esquema o base por *worker*, nombres de tabla derivados del `worker_id`, aislamiento del estado de proceso— es diseño de CI, no cierre de fundaciones, y hacerlo ahora sería sobrediseñar sin un consumidor real. **Debe revisarse antes de habilitar cualquier ejecución paralela**, y la decisión de habilitarla es lo que activa este riesgo. | `Task/020-CI-Backend` — propietaria de la concurrencia de CI del backend  **Decidido en `Task/020` el 2026-09-10 (D-020-G):** la CI del backend ejecuta la suite **secuencial**, sin `pytest-xdist`, sin `matrix` y sin particiones, asi que el riesgo sigue sin ser explotable. El `concurrency` del workflow es otra cosa: cancela ejecuciones superadas de la misma referencia, cada una con su propio PostgreSQL efimero. | **Abierto** — sin paralelismo habilitado |

### Riesgos introducidos por `Task/005.2` — AWS Local Parity

> **Abiertos y vigentes** desde la aprobación de `Task/005.2` el 2026-08-15. Ninguno está
> cerrado. Detalle completo:
> [aws-local-parity.md](../architecture/aws-local-parity.md) §14.

| # | Riesgo | Impacto | Mitigación prevista | Tarea que lo valida | Estado |
| --- | --- | --- | --- | --- | --- |
| R-19 | El comportamiento del emulador AWS local difiere del de AWS real en detalles que solo aparecerían en producción. | Medio | La matriz de paridad nace entera en `No evaluada`; toda diferencia observada se registra; **AWS real es la autoridad final**. | `Task/025` → ETAPA 10 | **Abierto** |
| R-20 | **Falsa sensación de paridad:** un laboratorio en verde convence de que la nube funcionará, y la ETAPA 10 se aborda con exceso de confianza. | **Alto** | El estado «paridad completa» **no existe** en la matriz, a propósito. Vocabulario obligatorio que distingue *emulado* de *validado*. La pregunta «¿qué diferencia hay respecto a AWS real?» es obligatoria en cada bloque de infraestructura. | ETAPA 10 | **Abierto** |
| R-21 | Una actualización del emulador rompe la compatibilidad ya validada. | Medio | Versión **fijada**, nunca `latest` ni `nightly`. Actualizar se trata como cambio de infraestructura: revisar CHANGELOG y revalidar la matriz. | `Task/025`, `Task/026` | **Abierto** |
| R-22 | El emulador necesita **acceso al socket de Docker** para ejecutar Lambda: privilegio de nivel host, junto a Portainer. **Agrava R-09.** | **Alto** | Mismo tratamiento que **R-09**: solo local, nunca expuesto, compromiso = incidente de nivel **host**. Revisión del *networking* de Docker antes de implementar. Componente **C-12** en [security-boundaries](../architecture/security-boundaries.md) §8. | `Task/025`, `Task/018` | **Abierto** |
| R-23 | El endpoint local (puerto 4566 y rangos auxiliares) queda expuesto a la LAN o a internet por descuido. | **Alto** | Publicación restringida a `127.0.0.1`; prohibición explícita de exponerlo; verificación incluida en los runbooks de `Task/026`. | `Task/025`, `Task/026` | **Abierto** |
| R-24 | Un comando pensado para el laboratorio acaba ejecutándose **contra AWS real** por faltar el endpoint, o se usan credenciales AWS reales contra el emulador. Un `destroy` en ese estado sería el fallo más caro posible. | **Alto** | Guardas ***fail-closed*** obligatorias antes del primer `apply`: entorno explícito, endpoint explícito, verificación de *account id*, rechazo de credenciales reales y validación bloqueante del destino. Prohibido usar credenciales AWS reales contra el emulador. | `Task/025`, `Task/026` | **Abierto** |
| R-25 | El **camino crítico del proyecto** —Terraform + API Gateway v2 + Lambda + CloudWatch Logs— **no está cubierto por la suite oficial de compatibilidad Terraform del emulador**, verificado el 2026-08-15. Los servicios están documentados por separado; su combinación con Terraform no está demostrada upstream. | **Alto** | Es el objetivo explícito de `Task/025`. Si no se logra con fidelidad suficiente, esos recursos pasan a `AWS-only` en la matriz y se documenta la limitación, **sin fabricar sustitutos locales**. | `Task/025` | **Abierto** |
| R-26 | Acumular condicionales por entorno acaba creando **dos IaC distintas** disfrazadas de una sola. | Medio | Tabla **cerrada** de diferencias legítimas ([aws-local-parity](../architecture/aws-local-parity.md) §4.4). Cualquier diferencia fuera de ella se trata como defecto de diseño, no como configuración. | `Task/025`, revisión del usuario | **Abierto** |
| R-27 | Dependencia excesiva del emulador: se aplaza indefinidamente la validación contra AWS real. | Medio | El laboratorio es una **puerta**, no un destino. La ETAPA 10 sigue siendo obligatoria y sus criterios de salida no se relajan. | ETAPA 10 | **Abierto** |
| R-28 | **El emulador no aplica políticas IAM por omisión**: acepta cualquier credencial y deja pasar toda petición. Un rol puede validarse en local y ser incorrecto —insuficiente o excesivo— en AWS. | **Alto** | El laboratorio valida que un rol **se crea y se adjunta**, nunca que **autoriza**. La verificación de **mínimo privilegio** queda declarada **AWS-only**. | `Task/028`, `Task/032` | **Abierto** |

### Reconciliación de riesgos — Task/028.2, aprobada el 2026-09-27

**Vigente desde el 2026-09-27.** Ningún riesgo se declara mitigado por este
mantenimiento: es documental. Las reformulaciones y el cierre por no aplicabilidad de
**R-41** son efectivos desde la aprobación de `Task/028.2`; las formulaciones originales se
conservan en el bloque plegable como historia. Los IDs se conservan y **no se
reutilizan**. **No se crean IDs nuevos**, porque los riesgos del cambio caben en los
existentes con controles explícitos:

- **Exposición pública accidental y security groups excesivos** → **R-30**.
- **Límites de capacidad** —almacenamiento, IOPS, CPU, memoria, *burst*— → **R-32**.
- **Borrado de RDS, migraciones erróneas y pérdida de la clave KMS** → **R-35**.
- **Credenciales, KMS y SSM** → **R-40**.
- **Costo fijo y créditos que caducan** → **R-02**.
- **Ejecutar contra AWS real por error** → **R-24**, sin cambios. La custodia del *state*
  sigue en **D-06** y en los riesgos vivos de `Task/028`; su migración es de `Task/030`.

**R-36** y **R-37** no se reabren: sus controles de logs y datos siguen aplicando.

| ID | Riesgo reformulado | Mitigación / evidencia | Owners Task | Estado |
| --- | --- | --- | --- | --- |
| R-29 | Disponibilidad/interrupción RDS; Single-AZ no elimina SPOF. | D-22 decide disponibilidad; backups/restore, mantenimiento y DR. | 029/031/040 | Abierto; reformulado el 2026-09-27 |
| R-30 | La formulación SSH/SO/PgBouncer pierde objeto; permanece exposición accidental RDS/SG/SQL/IAM. | DB privada, SG mínimo, TLS y casos negativos. | 029/031/032/040 | Abierto; formulación de host sustituida el 2026-09-27 |
| R-31 | Backup corrupto/incompleto o no restaurable; se mantiene. | Restore sintético y PITR en 031; reciente con app en 040, integridad y RPO/RTO. | 029/031/036/040 | Abierto |
| R-32 | Capacidad RDS: storage, CPU, memoria, IOPS, throughput y burst credits si aplica. | Dimensionamiento, crecimiento limitado, alarmas y pruebas de carga. | 029/031/032/040 | Abierto; reformulado el 2026-09-27 |
| R-33 | Agotamiento de conexiones Lambda/PostgreSQL; se mantiene. | D-12 pool por proceso + reserva + concurrencia; Proxy evaluable con costo/pinning. | 029/032/040 | Abierto |
| R-34 | RTT hacia host externo pierde objeto; latencia intra-AWS y consultas siguen. | Medir Lambda/RDS real en 032 y carga en 040; no exigir RTT real en 029. | 029/032/040 | Abierto; reformulado el 2026-09-27 |
| R-35 | Error humano en Terraform, borrado RDS, migración, restore, KMS o SG. | State protegido, planes revisados, identidades separadas, snapshot final, DR y no destroy automático. | 030/031/036/038/039/040 | Abierto; reformulado el 2026-09-27 |
| R-38 | Dependencia de límites/precio de Grafana Cloud; se mantiene. | D-19 verificar antes de integrar/contratar y periódicamente; bajo D-13. | 029/031/041 | Abierto. `GetMetricData` se cobra siempre, sin *free tier*: D-19 debe fijar consultas bajo demanda ([Task/031 §46](../task-reports/TASK-031-report.md#46-remainder--h-031-6-a-h-031-9-preparados-offline-aws-bloqueado-por-la-cuota-de-lambda-2026-10-07)). D-19 verificado para integrar el 2026-10-08: trial sin método de pago, política de uso bajo demanda, comprobación al terminar el trial y revisión de `Task/041` ([Task/031 §47](../task-reports/TASK-031-report.md#47-h-031-8-y-h-031-9--alarmas-de-d-11-y-rol-de-d-20-aplicados-y-convergentes-2026-10-08-a-2026-10-15)) |
| R-39 | Telemetría CloudWatch/RDS/app exportada a tercero con secretos/PII. | Fuentes mínimas, redacción, IAM lectura, muestreo real y costo/retención. | 031/032/040 | Abierto; reformulado el 2026-09-27. El log de PostgreSQL lleva verificadores SCRAM por `log_statement = ddl`: el rol de D-20 se propone sin `logs:*` ([Task/031 §46](../task-reports/TASK-031-report.md#46-remainder--h-031-6-a-h-031-9-preparados-offline-aws-bloqueado-por-la-cuota-de-lambda-2026-10-07)). Aplicado el 2026-10-15 sin `logs:*`: la simulación IAM deniega `GetLogEvents`, `StartQuery` y `FilterLogEvents`, y el «Save & test» de Grafana del 2026-10-16 recibió `AccessDeniedException` en `logs:DescribeLogGroups` ([Task/031 §47](../task-reports/TASK-031-report.md#47-h-031-8-y-h-031-9--alarmas-de-d-11-y-rol-de-d-20-aplicados-y-convergentes-2026-10-08-a-2026-10-15)) |
| R-40 | Secretos de host pierden objeto; exposición/rotación fallida de credenciales DB/KMS/SSM persiste. | D-23: almacenamiento/custodia/rotación, SQL mínimo, state seguro y prueba sin mostrar valores. | 029/031/032/040 | Abierto; reformulado el 2026-09-27 |
| R-41 | Competencia del agente Alloy del host con PostgreSQL pierde objeto. | Sin agente instalado en RDS; costo/overhead de observabilidad se cubre en R-32/R-38 y D-11. | 028.2 | **Cerrado** por no aplicabilidad el 2026-09-27 |
| R-42 | Drift SO host pierde objeto; drift de parameter group, SG y recursos administrados persiste. | Terraform común, detección/revisión de drift y runbooks/reconstrucción. | 031/039/040 | Abierto; reformulado el 2026-09-27 |

**Owners que cambian** en riesgos anteriores a `Task/005.3`. La tabla fechada «Efecto de
`Task/018`», del 2026-09-07, conserva los owners de su fecha:

| ID | Owner anterior | Owner vigente | Motivo |
| --- | --- | --- | --- |
| R-12 | **D-17** / `Task/029` | `Task/029` prepara el contrato de custodia de los respaldos **locales** → `Task/031` revisión y runbook → `Task/040` | El cierre N/A de D-17 **no** cifra estos respaldos; el riesgo sigue abierto. `Task/031`: la propuesta de cierre de [§46](../task-reports/TASK-031-report.md#46-remainder--h-031-6-a-h-031-9-preparados-offline-aws-bloqueado-por-la-cuota-de-lambda-2026-10-07) quedó **sustituida por la decisión del usuario del 2026-10-16**: R-12 sigue **abierto**, con seguimiento en `Task/040`. El indicador de BitLocker sin elevación **no** es evidencia suficiente: falta la verificación elevada y la custodia de otras copias ([runbook §3.2](../runbooks/local-backup-and-recovery.md#32-custodia-y-estado-de-r-12)) |
| R-36 (telemetría exportada, O-09) | `Task/029`, `Task/040` | `Task/031`, `Task/040` | Sin agente de host, la telemetría sale por **D-20** |
| R-43 | `Task/029` (recuperación operativa) | `Task/029` diseña → `Task/036` implementa la recuperación del administrador → `Task/040` | Sin host, la recuperación va por el canal privado **D-24** |
| R-44 | `Task/029` (operación) | `Task/029` diseña → `Task/036` implementa purga y retención → `Task/038`/`Task/040` | Sin host ni procesos residentes; mecanismo sin servicios excluidos |

> **Aporte de `Task/029`, aprobada el 2026-09-27.** Ninguno de estos
> riesgos se cierra: todos siguen **abiertos** y su evidencia sigue en las tareas asignadas.
> Lo que cambia es que **su tramo de diseño ya está entregado**, con dato y no con intención.
>
> | Riesgo | Qué entrega `Task/029` |
> | --- | --- |
> | **R-29** | Single-AZ elegido con la **contrapartida escrita**: SPOF aceptado, RTO ≤ 4 h, PITR activo, `deletion_protection`, *snapshot* final y runbook antes de operar. Multi-AZ costaría **+13.98/mes** |
> | **R-30** | `publicly_accessible = false`, 3 security groups **por referencia de grupo** y nunca por CIDR, sin IGW ni NAT, `rds.force_ssl = 1` y `verify-full`. Casos negativos asignados a `Task/040` |
> | **R-31** | Retención **7 días**, PITR, *snapshot* antes de cada migración y **restore demostrado** en tres tramos: sintético en `Task/031`, previo a migración en `Task/036`, reciente con esquema real en `Task/040` |
> | **R-32** | `db.t4g.micro` con **gp3 20 GiB** y *autoscaling* con techo de **50 GiB** para evitar `storage_full` sin abrir crecimiento ilimitado; alarmas de espacio, memoria y `CPUCreditBalance`. El *burst* de las clases T **no es cero garantizado**: 0.09 USD/vCPU-hora |
> | **R-33** | Presupuesto derivado: `max_connections` **112**, aplicación **89**, candidato **40** con `pool_size=1`, `overflow=1` y RC=20. **El default local de 5+5 solo admite 8 entornos**: por eso no se traslada. RDS Proxy descartado con criterio objetivo |
> | **R-34** | Latencia **intra-región**; no se exige RTT real aquí. Medición asignada a `Task/032` y carga a `Task/040`. Región elegida por precio y disponibilidad, no por cercanía al autor |
> | **R-35** | `deletion_protection`, *snapshot* final, **clave KMS gestionada por AWS** para no añadir una forma irreversible de perder los datos, identidades separadas y prohibición de deshabilitar o programar el borrado de una clave en pruebas |
> | **R-38** / **R-39** | Tier gratuito declarado preferencia, no dependencia; **8 alarmas** dentro del *free tier*; *parameter group* que **no** activa `log_statement = all` ni `log_min_duration_statement = 0`, para no exportar sentencias con parámetros a un tercero |
> | **R-40** | Tres identidades SQL separadas, `blog_app` **sin DDL**, SSM `SecureString` como almacén, entrega en despliegue y regla explícita de que **`sensitive` no saca un valor del *state*** |
> | **R-42** | *Parameter group* **propio y explícito** en Terraform en lugar de defaults, y minor automático activado precisamente para no crear un proceso manual que derive en *drift* |
> | **R-12** | **Contrato de custodia entregado** sin cifrar nada: `local-backups/` sigue ignorado y marcado como sensible —verificado—, los respaldos locales **no** son el mecanismo de recuperación de producción y **no se monta un trabajo desde el equipo hacia S3**. El cifrado sigue **fuera del alcance** y el riesgo **abierto** |
> | **R-43** | Procedimiento diseñado por el canal privado: diagnosticar con `authentication.account_locked`, esperar por defecto, y solo si hace falta desbloquear **una fila** con `blog_migrate`. **No** se añade un *endpoint* de recuperación a la API pública |
> | **R-44** | Retenciones propuestas: `login_rate_limits` 7 días, `administrator_sessions` 30 días, ejecutadas por la **misma Lambda ejecutora en modo purga** con `blog_migrate`, nunca con `blog_app` |
>
> Hallazgos nuevos que `Task/029` añade y que no estaban previstos: **Lambda reclama la
> Hyperplane ENI tras 14 días de inactividad** y la siguiente invocación falla —relevante en
> un blog de tráfico bajo, owner `Task/032`— y el **cierre automático de la cuenta en el Free
> Plan**, registrado como **R-47**. Detalle:
> [paquete de decisiones](../architecture/production-postgresql-rds-decisions.md).

<details>
<summary>Formulaciones aprobadas de R-29 a R-35 (Task/005.3) y R-38 a R-42 (Task/006.2) — vigentes hasta el 2026-09-27</summary>

### Riesgos introducidos por `Task/005.3` — PostgreSQL de producción en VPS

> **Abiertos y vigentes** desde la aprobación de `Task/005.3` el 2026-08-15. **Ninguno está
> cerrado**: son consecuencia asumida de la decisión, no defectos pendientes. Detalle
> completo:
> [production-postgresql-vps.md](../architecture/production-postgresql-vps.md) §16.

| # | Riesgo | Impacto | Mitigación prevista | Tarea que lo valida | Estado |
| --- | --- | --- | --- | --- | --- |
| R-29 | ***Single point of failure*.** Un solo VPS: si cae el host, el blog pierde su base de datos y queda sin contenido dinámico hasta la recuperación manual. | Medio | **Aceptado conscientemente.** Mitigado con backups fuera del host, restore probado, infraestructura reproducible y runbook de recuperación. **No se introduce alta disponibilidad**: su costo y complejidad no se justifican para un blog personal. | `Task/029`, `Task/026` | **Abierto** |
| R-30 | **Nueva superficie de ataque expuesta a Internet:** PgBouncer publicado y SSH en el host, más software —SO, PostgreSQL, PgBouncer— que envejece y acumula vulnerabilidades sin parchear. **El compromiso del VPS implica exposición de todos los datos del blog.** | **Alto** | Firewall *deny-by-default*; SSH solo por llave; servicios mínimos; **PostgreSQL nunca público**; TLS obligatorio con validación de certificado y **SCRAM-SHA-256**; política de parcheo definida en `Task/029`. Prohibido apoyarse en *security through obscurity*. Ver [security-boundaries](../architecture/security-boundaries.md) §9. | `Task/029`, `Task/018` | **Abierto** |
| R-31 | **Backup inexistente, corrupto o no restaurable.** El fallo silencioso clásico: existe un archivo, nadie lo ha restaurado nunca y el día del incidente no sirve. | **Alto** | Regla obligatoria: **un backup no está validado hasta haberse restaurado**. Verificación de integridad, restore en entorno controlado y procedimiento documentado — mismo estándar que `Task/004` alcanzó en local. | `Task/029`, `Task/026` | **Abierto** |
| R-32 | **Pérdida del VPS o del disco**, o **agotamiento de recursos**: un disco lleno detiene PostgreSQL y puede impedir el propio backup. | **Alto** | Backups **fuera del host** — una copia que solo vive en el VPS no protege de esto. Monitoreo de espacio y de recursos con alertas; dimensionamiento y política de crecimiento en `Task/029`. **Owner corregido en `Task/005.5`:** `Task/017` es observabilidad **local** y no cubre el VPS; el *baseline* lo construye `Task/029` y lo verifica `Task/040`. | `Task/029`, `Task/040` | **Abierto** |
| R-33 | **Agotamiento de conexiones**: una ráfaga de concurrencia de Lambda supera `max_connections` de PostgreSQL. Es la materialización de **R-03** en esta topología. | Medio | **PgBouncer** con pool limitado más ***Reserved Concurrency*** de Lambda aguas arriba. Los tres números —concurrencia, pool y `max_connections`— se derivan de **pruebas**, no de intuición. | `Task/029`, `Task/032` | **Abierto** |
| R-34 | **Latencia `Lambda ↔ VPS`.** La base de datos deja de estar en la misma región que el cómputo; cada consulta paga el RTT y una petición HTTP suele hacer varias. | Medio | Selección de región del VPS teniendo en cuenta la región AWS, con **RTT medido**, no estimado. Regla explícita: no elegir un VPS lejano por ahorrar poco al mes. | `Task/029`, `Task/040` | **Abierto** |
| R-35 | **Error humano de operación.** Sin consola administrada que ponga barreras, un comando equivocado puede borrar datos, exponer un puerto o dejar el servicio caído. | Medio | Infraestructura reproducible con Terraform; runbooks escritos para cada operación; backups fuera del host como red de seguridad; regla vigente de no ejecutar operaciones destructivas sin autorización explícita. | `Task/026`, `Task/029` | **Abierto** |

### Riesgos introducidos por `Task/006.2` — arquitectura objetivo de producción

> **Abiertos y vigentes** desde la aprobación de `Task/006.2` el 2026-08-23. **Ninguno está
> cerrado**: son consecuencia asumida de las decisiones de observabilidad y de operación del
> VPS, no defectos pendientes. Detalle:
> [target-production-architecture.md](../architecture/target-production-architecture.md) —
> **Vigente** ·
> [ADR-008](../adr/ADR-008-observability-grafana-cloud-and-alloy.md) — **Aceptada**.

| # | Riesgo | Impacto | Mitigación prevista | Tarea que lo valida | Estado |
| --- | --- | --- | --- | --- | --- |
| R-38 | **Dependencia de un tier gratuito de terceros.** El plano central de observabilidad es **Grafana Cloud**, y el objetivo inicial es su tier gratuito. Los límites y precios de un plan gratuito **cambian**, y pueden dejar de ser suficientes justo cuando el sistema ya depende de ellos para diagnosticar incidentes. | Medio | **Declarado explícitamente como preferencia presupuestaria, no como dependencia arquitectónica**: si deja de servir, se paga, se reduce el volumen de telemetría o se cambia de destino, **sin romper la arquitectura**. **Ninguna cifra comercial se persiste** en la documentación; las que se registren se marcan *«verificar en `Task/041` / antes de contratar»*. **D-19**. | `Task/041`, con aporte de `Task/027` | **Abierto** |
| R-39 | **La telemetría sale del perímetro del proyecto y puede llevar lo que no debe.** Alloy recolecta logs del host y de PostgreSQL y los envía a un tercero. Un log de driver, una consulta con parámetros o un volcado de error pueden contener credenciales o datos personales. **Es la misma familia que R-36, en otro plano y con destino externo.** | **Alto** | **Qué se recolecta es parte del diseño, no configuración** (**O-09**). Selección explícita de fuentes, sin recolección indiscriminada; regla **O-08** aplicada también aquí; verificación por muestreo en `Task/040`. La redacción en el log de aplicación sigue siendo de `Task/017` y `Task/018` (**R-36**). | `Task/029`, `Task/018`, `Task/040` | **Abierto** |
| R-40 | **Secretos del VPS mal gestionados.** El host necesita sus propios secretos —contraseñas de PostgreSQL y PgBouncer, clave privada del certificado, credencial de backup y credencial de Alloy— y **la herramienta todavía no está elegida** (**D-17**). Sin cifrado, custodia y rotación definidos, el compromiso del VPS entrega todo de golpe. | **Alto** | Modelo **ya cerrado**: cifrados, **clave fuera del repositorio**, descifrado local seguro, **nada versionado en claro** (regla V-08). La herramienta y la rotación se deciden en `Task/029`. **Mientras D-17 siga abierta no se instala nada ni se generan claves.** | `Task/029`, `Task/018` | **Abierto** |
| R-41 | **El agente de observabilidad compite por los recursos de PostgreSQL.** Alloy consume RAM, CPU y disco en la misma máquina que la base de datos, que es el componente que no puede degradarse (**R-32**). | Bajo | **Agente, no *stack***: se descarta autohospedar Grafana, Prometheus o Loki en el VPS. El dimensionamiento de `Task/029` contempla el consumo del agente, y `Task/040` verifica que el host sigue holgado. | `Task/029`, `Task/040` | **Abierto** |
| R-42 | ***Drift* de configuración del VPS.** Terraform **no configura el sistema operativo** por decisión (**D-18**), así que lo que hay dentro del host puede alejarse en silencio de lo documentado. Un cambio manual «temporal» sobrevive hasta el día de la reconstrucción, cuando ya nadie recuerda que existía. | Medio | Mecanismo **idempotente y reproducible** decidido en `Task/029` —Ansible, cloud-init o scripts—, runbooks escritos (`Task/026`), y verificación de que el host reconstruido coincide con lo documentado (`Task/040`). Refuerza la mitigación de **R-35**. | `Task/029`, `Task/026`, `Task/040` | **Abierto** |

---

</details>

## Tabla completa de tareas

| Tarea | Etapa | Repos | Estado |
| --- | --- | --- | --- |
| `Task/001-Inicializar-Workspace-y-Roadmap` | 00 | infra, frontend, backend | **Aprobada** |
| `Task/002-Definir-MVP-y-Arquitectura` | 00 | infra | **Aprobada** |
| `Task/003-Crear-Infraestructura-Local` | 01 | infra | **Aprobada** |
| `Task/004-Backups-y-Recuperacion-Local` | 01 | infra | **Aprobada** |
| `Task/005-Fundacion-Backend-FastAPI` | 02 | backend, infra (documentación) | **Aprobada** |
| `Task/006-Fundacion-Frontend-React` | 02 | frontend, infra (documentación) | **Aprobada** |
| `Task/007-Integracion-Local` | 02 | infra, frontend | **Aprobada** |
| `Task/008-Modelo-de-Datos` | 03 | backend, infra (documentación) | **Aprobada** |
| `Task/009-API-Publica` | 03 | backend, infra (documentación) | **Aprobada** |
| `Task/010-Almacenamiento-Compatible-S3` | 03 | backend, infra (documentación) | **Aprobada** |
| `Task/011-Autenticacion-Administrativa` | 03 | backend, infra | **Aprobada** |
| `Task/012-API-Administrativa` | 03 | backend, infra | **Aprobada** (2026-09-03) |
| `Task/013-Sistema-de-Diseno` | 04 | frontend, infra (documentación) | **Aprobada** (2026-09-04) |
| `Task/014-Sitio-Publico` | 04 | frontend, infra (documentación) | **Aprobada** (2026-09-05) |
| `Task/015-Panel-Administrativo` | 04 | frontend, infra (documentación) | **Aprobada** (2026-09-05) |
| `Task/016-SEO-Accesibilidad-y-Rendimiento` | 05 | frontend, backend, infra (documentación + wiring local mínimo) | **Aprobada** (2026-09-06) |
| `Task/017-Observabilidad-Local` | 05 | backend, infra | **Aprobada** (2026-09-06) |
| `Task/018-Endurecimiento-de-Seguridad` | 05 | infra, frontend, backend | **Aprobada** (2026-09-08) |
| `Task/019-CI-Frontend` | 06 | frontend, infra (documentación) | **Aprobada** (2026-09-08) |
| `Task/020-CI-Backend` | 06 | backend, infra (documentación) | **Aprobada** (2026-09-10) |
| `Task/021-CI-Infraestructura` | 06 | infra | **Aprobada** (2026-09-12) |
| `Task/022-Validacion-Local-Production-Like` | 07 | backend, infra (frontend en solo lectura) | **Aprobada** (2026-09-12) |
| `Task/023-Compatibilidad-FastAPI-Lambda` | 08 | backend, infra (documentación) | **Aprobada** (2026-09-13) |
| `Task/024-Artefacto-ZIP-Lambda` | 08 | backend | **Aprobada** (2026-09-13) |
| `Task/025-Terraform-Cloud` | 08 | infra | **Aprobada** (2026-09-14) |
| `Task/026-Runbooks-de-Despliegue` | 08 | infra | **Aprobada** (2026-09-15) |
| `Task/027-Configurar-Cuentas-y-Presupuestos` | 09 | infra | **Aprobada** (2026-09-17) — Gates A–E y DoD completos; D-13 resuelta |
| `Task/028-GitHub-OIDC-AWS` | 09 | infra | **Aprobada** (2026-09-26) |
| `Task/029-Preparar-PostgreSQL-Produccion-en-RDS` | 09 | infra | **Aprobada** (2026-09-27) |
| `Task/030-Desplegar-Amazon-S3` | 10 | infra, backend (DEF-030-1) | **Aprobada** (2026-09-29) |
| `Task/031-Desplegar-Red-RDS-SSM-y-CloudWatch` | 10 | infra | **Aprobada** (2026-10-21) |
| `Task/032-Desplegar-AWS-Lambda` | 10 | infra y backend (ZIP, SSM y guardas) | **Aprobada** (2026-12-27) |
| `Task/033-Desplegar-API-Gateway` | 10 | infra, backend, frontend | **Aprobada** (2026-12-29) |
| `Task/034-Desplegar-Cloudflare-Pages` | 10 | infra, frontend | En progreso |
| `Task/035-Configurar-DNS` | 10 | infra | Pendiente |
| `Task/036-Publicar-Primer-Contenido` | 10 | backend, frontend (+ infra si **D-24**/**R-44** lo requieren) | Pendiente |
| `Task/037-Deploy-Automatico-Frontend` | 11 | frontend | Pendiente |
| `Task/038-Deploy-Automatico-Backend` | 11 | backend | Pendiente |
| `Task/039-Automatizar-Terraform` | 11 | infra | Pendiente |
| `Task/040-Validacion-Final-Produccion` | 12 | infra, frontend, backend | Pendiente |
| `Task/041-Proteccion-de-Costos` | 12 | infra | Pendiente |

---

## Estado de los repositorios

> **Cómo leer esta sección** (regla de [WORKFLOW §6.1](WORKFLOW.md), vigente desde
> `Task/005.6`). Lo de abajo es una **observación fechada**, no una afirmación permanente.
> El estado vivo de ramas y PR se consulta en Git y GitHub —`git fetch --prune`,
> `git ls-remote --heads origin "Task/*"`, `gh pr list`—, nunca leyendo este documento.

**Observado el 2026-09-21, antes del cierre aprobado:** `HEAD` y la referencia remota de
Task/027.1 coincidían en `df3ba33777058f6cbad1747e3d695c09e7a74fee`; había tres commits
publicados sobre el `main` de origen (`7e7d56e`, `6890ded`, `df3ba33`). El addendum estaba
local, sin commit y con staging vacío. La aprobación de Task/027 ya contaba en el avance.
El cierre sin merge de #47/#48 se registra en la cabecera, con sus marcas UTC.

**Ejecutado el 2026-09-21, tras la aprobación del addendum:** los cambios del addendum se
*commitearon* sobre `df3ba33` en la rama `Task/027.1-Corregir-Regresion-S09-MinIO` y esa
rama —**solo esa**— se publicó en `origin`. **No** se creó pull request, **no** se integró
en `dev`, **no** se cambió a `Task/027` y **no** se tocó `main`. `personal-blog-backend` y
`personal-blog-frontend` siguen en `main`, limpios y **sin rama Task**. El SHA remoto
resultante consta en el
[reporte §16](../task-reports/TASK-027.1-report.md#16-segunda-aprobación-y-publicación-del-addendum--2026-09-21);
el estado vivo se consulta en Git y GitHub, nunca leyendo este documento.

**Observado el 2026-09-20**, durante la fase previa a la **primera** aprobación de
`Task/027.1-Corregir-Regresion-S09-MinIO`:

- `personal-blog-infra` está en la rama **`Task/027.1-Corregir-Regresion-S09-MinIO`**,
  nacida **desde `main`**, con `HEAD == main == origin/main` (`67c1904`) y
  `git rev-list --count main..HEAD` en **0**: la rama **no tiene commits propios**.
- Los cambios de la tarea permanecen **sin *commit*** y el *staging* está **vacío**, según
  la sección 6 de las instrucciones del proyecto.
- `personal-blog-backend` y `personal-blog-frontend` están en `main`, **limpios y sin rama
  Task**: la tarea no los modifica.
- **Ni push de Git, ni merge, ni pull request.** La **imagen sí se publicó** en `ghcr.io` el
  2026-09-19, bajo autorización acotada e independiente de la aprobación de la tarea; el
  paquete quedó **privado** y su visibilidad **no se modificó**.
- **Regla permanente:** el estado vivo de `Task/027`, de su pull request y de cualquier otra
  rama se consulta en Git y GitHub, nunca leyendo este documento.

**Observado el 2026-09-10**, al ejecutar el cierre aprobado de `Task/020`:

- Las dos ramas `Task/020-CI-Backend` —backend e infra— nacieron **desde `main`**, con
  `HEAD == main` verificado inmediatamente después de crearlas: `8762bbad…` (backend) y
  `c5b16070…` (infra).
- El backend llevaba **4 commits** propios sobre `main` —`557ca7e`, `f2b3d85`, `81ce14c` y
  `22af3f1`—, publicados antes de la aprobación bajo la **autorización excepcional de
  bootstrap** concedida solo a ese repositorio, para poder validar CI real. Infra llegó al
  cierre con **0 commits** propios y nada en *staging*; sus siete documentos se commitearon
  en el propio cierre como **`6bc80e8`**.
- `personal-blog-frontend` **no participó**: en `main`, worktree limpio, sin rama Task.
- El cierre integró cada rama en `dev` con merge `--no-ff`, publicó `dev` y la rama Task, y
  abrió el pull request **`Task/020-CI-Backend → main`** en cada repositorio: **`#15`** en
  backend y **`#36`** en infra. **Ningún PR usó `dev` como *head*** y **ninguno lo fusionó
  Claude**. Las ramas Task **locales** se eliminaron con `git branch -d`.
- **Regla permanente:** aceptar o rechazar un pull request hacia `main`, y decidir si se
  elimina la rama remota, es **responsabilidad exclusiva del usuario**.

**Observado el 2026-09-10 UTC**, tras la fusión manual de los dos PR por el usuario y la
normalización posterior:

- **PR `#15`** (backend) fusionado, `mergedAt = 2026-09-10T14:42:42Z`, merge commit
  **`8055878`**. **PR `#36`** (infra) fusionado, `mergedAt = 2026-09-10T14:42:24Z`, merge
  commit **`68469dd`**. El usuario eliminó las dos ramas Task remotas.
- La normalización `main → dev` se ejecutó con merge `--no-ff` en ambos repositorios:
  `dev` = **`5fedcb3`** (backend) y **`122c90a`** (infra), publicados.
- El workflow del backend registró sus dos triggers en verde: **34489982595**
  (`pull_request`, PR `#15`) y **34491446991, attempt 1 (2026-09-10)** (`push` sobre `dev`), las dos con **21**
  pasos en verde, **1855** pruebas y **0** omitidas.
- **El estado vivo** —si un PR sigue abierto o ya se fusionó, si la rama remota existe, los
  SHA actuales— **no se escribe aquí**: se consulta con `git fetch --prune`,
  `git ls-remote --heads origin "Task/*"` y `gh pr list`
  ([WORKFLOW §6.1](WORKFLOW.md)).

**Observado el 2026-09-08**, al ejecutar el cierre aprobado de `Task/019`:

- Las dos ramas `Task/019-CI-Frontend` —frontend e infra— nacieron **desde `main`**,
  con `HEAD == main` verificado inmediatamente después de crearlas: `2ee15342…`
  (frontend) y `4ca82210…` (infra).
- El frontend llevaba **1 commit** propio sobre `main`, `6f3a292`, publicado antes de la
  aprobación bajo la **autorización excepcional de bootstrap del 2026-09-08**, para poder
  validar CI real. Esa autorización cubría **solo** eso y **ya fue utilizada**. Infra llegó
  al cierre con **0 commits** propios y nada en *staging*.
- `personal-blog-backend` **no participó**: en `main`, worktree limpio, sin rama Task.
- El cierre integró cada rama en `dev` con merge `--no-ff`, publicó `dev` y la rama Task, y
  abrió el pull request **`Task/019-CI-Frontend → main`** en cada repositorio: **`#12`** en
  frontend y **`#34`** en infra. **Ningún PR usó `dev` como *head*** y **ninguno lo fusionó
  Claude**. Las ramas Task **locales** se eliminaron con `git branch -d`.
- **Regla permanente:** aceptar o rechazar un pull request hacia `main`, y decidir si se
  elimina la rama remota, es **responsabilidad exclusiva del usuario**.

**Observado el 2026-09-09 UTC**, tras la fusión manual de los dos PR por el usuario y la
normalización posterior:

- **PR `#12`** (frontend) fusionado, `mergedAt = 2026-09-09T03:50:31Z`, merge commit
  **`7dce98a`**. **PR `#34`** (infra) fusionado, `mergedAt = 2026-09-09T03:50:13Z`, merge
  commit **`32474e5`**. El usuario eliminó las dos ramas Task remotas.
- La normalización `main → dev` se ejecutó con merge `--no-ff` en ambos repositorios:
  `dev` = **`b261e65`** (frontend) y **`efeb6b8`** (infra), publicados. `git diff main dev`
  **vacío** y `main` **ancestro de `dev`** en los dos.
- El workflow del frontend registró sus dos triggers en verde: **34308296565**
  (`pull_request`, PR `#12`) y **34308234554** (`push` sobre `dev`).
- **El estado vivo** —si un PR sigue abierto o ya se fusionó, si la rama remota existe, los
  SHA actuales— **no se escribe aquí**: se consulta con `git fetch --prune`,
  `git ls-remote --heads origin "Task/*"` y `gh pr list`
  ([WORKFLOW §6.1](WORKFLOW.md)).

**Observado el 2026-09-07**, tras la fusión del PR `#31` de `Task/004.1` y su normalización:

- `Task/004.1-Corregir-Backup-Rutas-Literales` nació **desde `main`** (`0ec1231`), **solo en
  `personal-blog-infra`**: es mantenimiento correctivo de `Task/004` y **no cuenta** en las
  41 tareas. Fue **aprobada** el 2026-09-06; su cierre creó el commit `27f1696`, la integró
  en `dev` con merge `--no-ff` (`7abe590`), publicó `dev` y la rama Task, y abrió el pull
  request `Task/004.1 → main` (**`#31`**). La rama Task local se eliminó con `git branch -d`.
- **PR `#31` fusionado y normalización completada (2026-09-07), por el usuario.** Merge commit
  **`a90cc55`**, `mergedAt = 2026-09-07T02:23:11Z` UTC; el usuario eliminó la rama remota.
  `main` se integró en `dev` con el merge `cc37bf8` y se publicó. **Verificado el 2026-09-07:**
  `gh pr view 31` devuelve `MERGED`, `git ls-remote --heads origin "Task/004.1*"` **no devuelve
  nada**, `dev..main` está **vacío**, `git diff main dev` está **vacío** y `main` es **ancestro
  de `dev`**.
- `personal-blog-backend` y `personal-blog-frontend` **no participaron**: en `main`, árboles
  limpios, sin rama Task.

**Observado el 2026-09-03**, al ejecutar el cierre aprobado de `Task/012`:

- Las dos ramas `Task/012-API-Administrativa` —backend e infra— nacieron **desde `main`**,
  con `HEAD == main` verificado inmediatamente después de crearlas: `561128b5…` (backend) y
  `eceb5b35…` (infra).
- Antes del commit de cierre, ninguna de las dos tenía commits propios sobre `main`
  (`git rev-list --count main..HEAD` = **0**) ni nada en *staging*.
- `personal-blog-frontend` **no participó**: en `main`, worktree limpio, sin rama Task.
- El cierre integra cada rama en `dev` con merge `--no-ff`, publica `dev` y la rama Task, y
  abre el pull request **`Task/012-API-Administrativa → main`**. **Ningún PR usa `dev` como
  *head*** y **ninguno lo fusiona Claude**.
- **El estado vivo** —si el PR sigue abierto o ya se fusionó, si la rama remota existe, los
  SHA concretos— **no se escribe aquí**: se consulta con `git fetch --prune`,
  `git ls-remote --heads origin "Task/*"` y `gh pr list`
  ([WORKFLOW §6.1](WORKFLOW.md)).

**Observado el 2026-08-18**, tras el cierre aprobado de `Task/006`:

- Las dos ramas `Task/006` —frontend e infra— nacieron **desde `main`**, con `HEAD == main`
  verificado inmediatamente después de crearlas.
- Ambas se integraron en `dev` con merge `--no-ff` y se publicaron en `origin`.
- Los pull request son **`Task/006-Fundacion-Frontend-React → main`** en los dos
  repositorios. **Ninguno usa `dev` como *head*** y **ninguno lo fusionó Claude**.
- Las ramas Task **locales** se eliminaron con `git branch -d`; las **remotas se conservan**:
  eliminarlas es decisión del usuario.
- `personal-blog-backend` **no participó**: sin rama Task, worktree limpio, en `main`.

Los SHA y las URL concretas se consultan en vivo con `git fetch --prune`,
`git ls-remote --heads origin "Task/*"` y `gh pr list`, según
[WORKFLOW §6.1](WORKFLOW.md).

**Observado el 2026-08-16**, tras la fusión de los PR de `Task/005.5` y su normalización, y
al crear las ramas de `Task/005.6`:

| Repositorio | Ramas locales | Ramas remotas | `main` | `dev` | `main` y `dev` |
| --- | --- | --- | --- | --- | --- |
| `personal-blog-infra` | `main`, `dev`, `Task/005.6-...` | `main`, `dev` — **ninguna rama `Task/*`** | `bd0aaf5` | `2819f6c` | **Sincronizadas** — `git diff main dev` vacío |
| `personal-blog-backend` | `main`, `dev`, `Task/005.6-...` | `main`, `dev` — **ninguna rama `Task/*`** | `72c8adc` | `1e20839` | **Sincronizadas** — `git diff main dev` vacío |
| `personal-blog-frontend` | `main`, `dev`, `Task/005.6-...` | `main`, `dev` — **ninguna rama `Task/*`** | `4132a65` | `7e89d2a` | **Sincronizadas** — `git diff main dev` vacío |

Las tres ramas `Task/005.5` se crearon **desde `main`**, con `HEAD == main` verificado
inmediatamente después. Los tres pull request fueron **`Task/005.5 → main`**; **ninguno fue
`dev → main`** y **ninguno lo fusionó Claude**. Las tres ramas `Task/005.6` se crearon
igualmente **desde `main`**, con `HEAD == main` verificado.

- `main` y `dev` están **publicadas** en GitHub en los tres repositorios y
  contienen el mismo contenido.
- Las ramas `Task/001-Inicializar-Workspace-y-Roadmap` fueron **eliminadas** local y
  remotamente tras integrarse mediante los pull requests `#1`.
- Los PR de `Task/001` se integraron desde la rama `Task/001` directamente hacia `main`,
  lo que dejó `main` y `dev` con el mismo contenido pero distintos commits de merge. Esa
  divergencia formal se **normalizó al inicio de `Task/002`** con un merge `--no-ff` de
  `origin/main` dentro de `dev`, publicado en los tres repositorios.
- `Task/002` se ejecutó **solo en `personal-blog-infra`**. Tras su aprobación se
  integró en `dev`; el PR `#2` histórico usó `dev → main`, fue fusionado por el
  usuario y después se normalizó `dev`.
- A partir de `Task/002.1`, el flujo vigente cambia: cada PR de cierre debe usar
  `Task/<nombre> → main`; `dev → main` deja de ser el flujo ordinario.
- `Task/002.1-Configurar-Claude-Code` fue aprobada explícitamente por el usuario.
  Su PR `#3` fue **fusionado** por el usuario (commit `dbb41aa`) y la rama Task se
  eliminó local y remotamente. La normalización posterior integró `main` en `dev`
  mediante el merge `cca847c`.
- `Task/003-Crear-Infraestructura-Local` se creó desde `dev` **solo en
  `personal-blog-infra`**: la tarea no modifica frontend ni backend.
- `Task/003` fue **aprobada** el 2026-07-29. Su PR `#4` fue **fusionado** por el usuario el
  2026-07-31 (commit `966db01`), la rama Task se eliminó local y remotamente, y la
  normalización posterior integró `main` en `dev` mediante el merge `708a71e`.
- `Task/004-Backups-y-Recuperacion-Local` se creó desde `dev` **solo en
  `personal-blog-infra`**: la tarea no modifica frontend ni backend. Fue **aprobada** el
  2026-07-31; su cierre la integró en `dev` con merge `--no-ff`, publicó la rama Task y
  abrió el PR `Task/004 → main`. El usuario **fusionó** ese PR (`#5`, commit `c86d47e`) y
  eliminó la rama remota. La rama Task ya no existe ni local ni remotamente.
- La **normalización posterior** se ejecutó el 2026-08-01: `main` se integró en `dev` con el
  merge `5f09e22` y se publicó. `dev` y `main` tienen ahora el mismo contenido y el commit
  de `main` forma parte del historial de `dev`.
- `Task/005-Fundacion-Backend-FastAPI` se creó el 2026-08-01 desde `dev` en
  **`personal-blog-backend`** (implementación) y en **`personal-blog-infra`** (solo
  documentación de gobierno). Fue **aprobada** el 2026-08-12; su cierre creó los commits,
  integró la rama en `dev` con merge `--no-ff`, publicó `dev` y la rama Task, y abrió el
  pull request `Task/005 → main` en cada repositorio. La rama Task local se eliminó con
  `git branch -d`. *(Corregido en `Task/005.6`: esta viñeta afirmaba «**Los PR siguen
  abiertos**», contradiciendo a la viñeta siguiente y a la tabla de `Task/005`, que
  registran su fusión el 2026-08-13. Se elimina la contradicción, no la historia: el
  desenlace real está en la viñeta siguiente.)*
- **No se creó rama `Task/005` en `personal-blog-frontend`**: la tarea no lo modifica. El
  frontend permanece en `main`, con el árbol limpio.
- **Normalización completada el 2026-08-13.** El usuario fusionó los PR `#2` (backend, merge
  `db6ab18`) y `#6` (infra, merge `af8a04c`) y eliminó las ramas remotas. Después se integró
  `main` en `dev` con merge `--no-ff` en ambos repositorios y se publicó: `main` y `dev`
  tienen el mismo contenido y el commit de merge de `main` forma parte del historial de `dev`.
- `Task/005.1-Formalizar-TDD-Backend` se creó el 2026-08-13 desde `dev` **solo en
  `personal-blog-infra`**. Es mantenimiento documental, **no cuenta** en las 41 tareas y no
  modifica ningún otro repositorio. Fue **aprobada** el 2026-08-13; su cierre creó el commit,
  integró la rama en `dev` con merge `--no-ff`, publicó `dev` y la rama Task, y abrió el
  pull request `Task/005.1 → main`. La rama Task local se eliminó con `git branch -d`.
- El diagrama `images/Infraestructura.png`, **preexistente y agregado por el usuario**, se
  versionó durante ese cierre con su autorización explícita. No es un entregable de
  `Task/005.1` y no se modificó. **Versionar un diagrama no crea ningún recurso cloud.**
- **PR `#7` fusionado y normalización completada (2026-08-15).** El usuario fusionó
  `Task/005.1 → main` (merge commit **`2f56a13`**, `mergedAt = 2026-08-16T00:25:21Z` UTC) y
  eliminó la rama remota. Verificado con `gh pr view 7` y con
  `git ls-remote --heads origin "Task/*"`, que **no devuelve ninguna rama**. Después se
  integró `main` en `dev` con el merge `--no-ff` **`4e6bfaa`** y se publicó: `git diff main dev`
  está **vacío** y `2f56a13` es **ancestro de `dev`**.
- **Backend y frontend verificados el 2026-08-15**, sin modificarlos: `fetch --prune`,
  `main` y `dev` ya al día, `dev..main` **vacío** en ambos, `git diff main dev` **vacío**,
  árboles limpios y rama activa `main`. **No se creó rama `Task/005.2` en ninguno de los
  dos:** la tarea no los modifica.
- `Task/005.2-Documentar-Estrategia-Floci-IaC-Local` se creó el 2026-08-15 desde `dev`
  normalizado (`4e6bfaa`), **solo en `personal-blog-infra`**. Es mantenimiento de
  arquitectura y gobierno documental: **no cuenta** en las 41 tareas y **no altera el
  avance**. Fue **aprobada** el 2026-08-15; su cierre creó el commit, integró la rama en
  `dev` con merge `--no-ff` (`a61ecbf`), publicó `dev` y la rama Task, y abrió el pull
  request `Task/005.2 → main` (**`#8`**). La rama Task local se eliminó con `git branch -d`.
- **PR `#8` fusionado y normalización completada (2026-08-15), por el usuario.** Merge commit
  **`5583947`**, `mergedAt = 2026-08-16T01:23:02Z` UTC; rama remota eliminada. El usuario
  sincronizó `main` y `dev` y publicó `dev` (`a563de6`, `Merge branch 'main' into dev`).
  **Verificado el 2026-08-15 al iniciar `Task/005.3`:** `gh pr view 8` devuelve `MERGED`,
  `git ls-remote --heads origin "Task/*"` **no devuelve nada**, `dev..main` está **vacío** y
  `git diff main dev` está **vacío**.
- **Backend y frontend verificados de nuevo el 2026-08-15**, sin modificarlos: `fetch --prune`,
  `main` y `dev` al día, `dev..main` **vacío** en ambos, `git diff main dev` **vacío**, árboles
  limpios y rama activa `main`. **No se creó rama `Task/005.3` en ninguno de los dos.**
- `Task/005.3-Definir-PostgreSQL-Produccion-en-VPS` se creó el 2026-08-15 desde `dev`
  normalizado (**`a563de6`**), **solo en `personal-blog-infra`**. Es mantenimiento de
  arquitectura y gobierno documental: **no cuenta** en las 41 tareas y **no altera el
  avance**. Fue **aprobada** el 2026-08-15; su cierre creó el commit, integró la rama en
  `dev` con merge `--no-ff` (`bf31ebc`), publicó `dev` y la rama Task, y abrió el pull
  request `Task/005.3 → main` (**`#9`**). La rama Task local se eliminó con `git branch -d`.
- **PR `#9` fusionado y normalización completada (2026-08-15).** El usuario fusionó
  `Task/005.3 → main` (merge commit **`181c634`**, `mergedAt = 2026-08-16T03:56:08Z` UTC) y
  eliminó la rama remota. Verificado con `gh pr view 9` y `git ls-remote --heads origin
  "Task/*"`, que **no devuelve ninguna rama**. Como el merge del PR existía **solo en
  `main`**, se integró `main` en `dev` con el merge `--no-ff` **`9dfbc10`** y se publicó:
  `main` es **ancestro de `dev`** y `git diff main dev` está **vacío**.
- `Task/005.4-Corregir-Base-Ramas-Task-Main` se creó el 2026-08-15 **desde `main`**
  (**`181c634`**), **solo en `personal-blog-infra`**. Es **la primera rama Task del
  proyecto creada desde `main`** y la evidencia del invariante que ella misma establece:
  al crearla, `HEAD == main == 181c634`, distinto de `dev` (`9dfbc10`). Es mantenimiento de
  gobierno: **no cuenta** en las 41 tareas y **no altera el avance**. Fue **aprobada** el
  2026-08-15; su cierre creó el commit, integró la rama en `dev` con merge `--no-ff`, publicó
  `dev` y la rama Task, y abrió el pull request `Task/005.4 → main` (**`#10`**).
- **PR `#10` fusionado y normalización completada (2026-08-16).** El usuario fusionó
  `Task/005.4 → main` (merge commit **`cc90b96`**, `mergedAt = 2026-08-16T04:20:19Z` UTC) y
  eliminó la rama remota. Verificado con `gh pr view 10` —devuelve `MERGED`— y con
  `git ls-remote --heads origin "Task/*"`, que **no devuelve ninguna rama**. `main` está
  integrada en `dev` (`f2eb330`): `git diff main dev` **vacío** y `main` **ancestro de
  `dev`**.
- `Task/005.5-Alinear-Planificacion-Tras-Auditoria` se creó el 2026-08-16 **desde `main`**
  en **los tres repositorios** —infra (`cc90b96`), backend (`db6ab18`) y frontend
  (`144a401`)—, con `HEAD == main` verificado en cada uno. Es la **segunda tarea creada
  desde `main`** y la primera que aplica el invariante en los tres repositorios a la vez.
  Es mantenimiento de gobierno y planificación: **no cuenta** en las 41 tareas y **no altera
  el avance**. Fue **aprobada** el 2026-08-16; su cierre creó el commit en cada repositorio,
  integró la rama en `dev` con merge `--no-ff`, publicó `dev` y la rama Task, y abrió el
  pull request `Task/005.5 → main` en los tres. La rama Task local se eliminó con
  `git branch -d`.
- **Los tres PR de `Task/005.5` fueron fusionados por el usuario.** *Observado el
  2026-08-16 con `gh pr list`:* `#11` (infra), `#3` (backend) y `#2` (frontend), los tres
  `MERGED`. `main` quedó en `bd0aaf5` · `72c8adc` · `4132a65`, se integró en `dev` y se
  publicó (`2819f6c` · `1e20839` · `7e89d2a`). `git ls-remote --heads origin "Task/*"` **no
  devuelve ninguna rama**, `git diff main dev` está **vacío** y `main` es **ancestro de
  `dev`** en los tres repositorios.
- `Task/005.6-Cerrar-Fundaciones-Tras-Mega-Auditoria` se creó el 2026-08-16 **desde `main`**
  en **los tres repositorios** —infra (`bd0aaf5`), backend (`72c8adc`) y frontend
  (`4132a65`)—, con `HEAD == main` verificado en cada uno. Es la **tercera tarea creada
  desde `main`**. Es mantenimiento transversal de fundaciones: **no cuenta** en las 41
  tareas y **no altera el avance**. Fue **aprobada** el 2026-08-16; su cierre creó el commit
  en cada repositorio, integró la rama en `dev` con merge `--no-ff`, publicó `dev` y la rama
  Task, y abrió el pull request `Task/005.6 → main` en los tres. La rama Task local se
  eliminó con `git branch -d`.

---

## Notas de estado

> *Nota de `Task/028.2`, 2026-09-27.* Las notas siguientes son **registro histórico**, con
> las fechas de su tarea. Las menciones al VPS, PgBouncer, Alloy y a los owners de entonces
> no son instrucciones actuales: el estado vigente está en la Vista rápida, la tabla
> completa de tareas, la reconciliación de riesgos de este documento y el
> [índice de decisiones](../architecture/open-decisions.md).


**Notas históricas de las tareas y fechas citadas.** Los recuentos y tareas siguientes
de cada nota corresponden a aquel momento; el estado vigente se encuentra en la cabecera,
la Vista rápida y las tablas de avance. Las reglas permanentes conservan su autoridad.

- **`Task/014-Sitio-Publico` quedó `Aprobada` el 2026-09-05.** La sesión del 2026-09-04 fue
  de **definición** (preflight, ramas desde `main`, ficha con matriz funcional) y la del
  2026-09-05 de **implementación**: doce superficies del sitio público, capa
  `services/public`, Markdown sanitizado con las dos dependencias autorizadas, videos con
  lista cerrada, favicon provisional, guardas extendidas y 440 pruebas. El avance sube a
  **14 de 41** y la ETAPA 04 a **2 de 3**. Los hallazgos independientes —índice de reportes,
  tabla resumen del ROADMAP y valor esperado de `alembic current` en el runbook— quedan
  registrados en su sección **sin corregirse aquí**.
- **`Task/005` produce el primer código de aplicación del proyecto:** `personal-blog-backend`
  ya contiene una aplicación FastAPI que arranca, expone `/health` y OpenAPI, se conecta al
  PostgreSQL local y gestiona su esquema con Alembic. Está **`Aprobada`** desde el
  2026-08-12. *(El código React llegó después, con `Task/006`; ver la nota siguiente.)*
- **Correcciones del 2026-08-11, en la misma rama y sin commit:** el log emite ahora UTC
  explícito —antes el formato dependía del sistema operativo— con 9 pruebas deterministas
  comprobadas en Windows y en Docker; la advertencia de `starlette.testclient` se resolvió
  cambiando `httpx` por `httpx2` en las dependencias de desarrollo, sin silenciar nada en
  `pyproject.toml`, de modo que `pytest -W error` termina con **0 warnings y sin ningún
  filtro** en los dos entornos; se rectificó la afirmación errónea de que rotar la contraseña de
  PostgreSQL obliga a recrear su volumen; y se verificó que el `Dockerfile` es coherente con
  **R-14**. **El avance global no cambia.**
- **`Task/006` produce el primer código de interfaz del proyecto:**
  `personal-blog-frontend` ya contiene una aplicación React que monta, enruta, valida su
  configuración de entorno al arrancar y dispone de un cliente HTTP común con modelo de
  error. Está **`Aprobada`** desde el 2026-08-18, lo que lleva el avance a **6 de 41 (15 %)**
  y la ETAPA 02 a **2 de 3**. Su alcance **no** incluye sistema de diseño, páginas del sitio
  público, panel administrativo, autenticación ni consumo real del API.
- **Defecto corregido durante la revisión de `Task/006`:** el cliente HTTP declaraba `304`
  entre los estados exitosos sin cuerpo, pero el flujo evalúa `!response.ok` antes de
  consultarlos, así que `304` —que no es 2xx— jamás llegaba allí. La entrada era
  inalcanzable y describía un comportamiento inexistente. `304` no figura en
  [api-contracts.md](../architecture/api-contracts.md) §8 y el proyecto no hace peticiones
  condicionales: se retiró del conjunto y quedó **prueba de regresión permanente**.
- **`Task/011` cierra la autenticación administrativa del backend:** `personal-blog-backend`
  tiene los tres endpoints del contrato, **Argon2id**, sesión opaca *server-side* con cookie
  `HttpOnly`, bloqueo de cuenta seguro ante concurrencia, límite de tasa compartido en
  PostgreSQL y auditoría sin secretos, más la protección reutilizable `AdministradorRequerido`
  que consumirá `Task/012`. Está **`Aprobada`** desde el 2026-09-01, lo que lleva el avance a
  **11 de 41 (27 %)** y la ETAPA 03 a **4 de 5 (80 %)**. Resuelve **D-15**, **D-02** y **D-09**.
  Su alcance **no** incluye CRUD administrativo, panel React, CORS efectivo ni dominio real.
- **La funcionalidad del blog ya no está sin empezar.** *(Corregido al aprobar `Task/011`:
  esta nota afirmaba «no hay modelo de datos, ni endpoints de contenido, ni autenticación»,
  lo que dejó de ser cierto con `Task/008`, `Task/009` y `Task/011`.)* Existen el modelo de
  datos (`Task/008`), los diez endpoints públicos (`Task/009`), el almacenamiento de objetos
  (`Task/010`) y la autenticación administrativa (`Task/011`). **Sigue faltando** el CRUD
  administrativo, que es `Task/012`.
- **`Task/003` produjo el primer artefacto ejecutable del proyecto:** un
  `docker-compose.yml` con PostgreSQL, MinIO y Portainer CE, **aprobado** y fusionado en
  `main`.
- **`Task/004` añade el respaldo y la recuperación local:** 5 scripts PowerShell y un
  runbook, **aprobados**. La restauración se **probó realmente** en un entorno temporal
  aislado y los tres servicios se recuperaron con sus datos íntegros. En MinIO se
  verifican **contenido, metadatos y tags** de la versión actual de cada objeto; el
  historial de versiones queda fuera del alcance y se detecta explícitamente.
- Con `Task/004`, la **ETAPA 01 queda completada** (2 de 2 tareas) y el avance global
  pasa a **4 de 41 (10 %)**.
- **Ningún backup real se versiona:** `local-backups/` está ignorado por Git.
- **No existe Terraform** en ningún repositorio. Ni `Task/005.2` ni `Task/005.3` crearon
  ningún archivo `.tf`: solo documentan cómo se escribirá en `Task/025` y `Task/029`.
- **No se ha creado ningún recurso cloud** ni ninguna cuenta en proveedores. **`Task/005.3`
  no contrató ningún VPS**, no instaló PostgreSQL ni PgBouncer, no creó certificados, claves,
  usuarios SSH ni reglas de firewall, y no ejecutó `pg_dump`.
- **`Task/006.2` tampoco crea nada.** Es documental: **0 recursos AWS, 0 recursos Cloudflare,
  0 cuentas de Grafana Cloud, 0 VPS, 0 buckets, 0 parámetros SSM, 0 roles IAM, 0 Terraform**.
  **No se instaló Grafana Alloy, ni Ansible, ni SOPS, ni age**, y **no se generó ninguna
  clave de cifrado**. La imagen `images/Infraestructura.png` **no se modificó**: sigue siendo
  la que el usuario publicó en el commit `d08fe27`.
- **`ADR-008` está `Aceptada`** desde el 2026-08-23, al aprobarse `Task/006.2`. Es el
  **octavo ADR** del proyecto. Registra la observabilidad de producción —**CloudWatch
  mínimo** + **Grafana Cloud** con **Grafana Alloy** en el VPS— y modifica **una sola fila**
  de `ADR-003`, la de «Logs y métricas»; el resto de ADR-003 permanece **íntegro y
  vigente**, incluida la exclusión de **ECR** y el empaquetado de Lambda por **ZIP**.
- **Aceptar ADR-008 no autoriza a implementarlo.** No existe cuenta de Grafana Cloud, ni
  Alloy instalado, ni integración con CloudWatch: cada pieza es de su tarea propietaria
  —`Task/029`, `Task/031`, `Task/040`, `Task/041`— y exige autorización explícita del
  usuario.
- **Floci no está instalado.** `Task/005.2` y `Task/005.3` son documentales: no se descargó
  ninguna imagen, no se levantó ningún contenedor, no se modificó `docker-compose.yml` y no
  se ejecutó ningún comando de Terraform ni de AWS CLI.
- **El backend y el frontend no se han tocado en ninguno de los dos mantenimientos.**
  `Task/005.3` **no modifica** `DATABASE_URL`, SQLAlchemy ni psycopg: la abstracción ya
  existente es precisamente lo que permite cambiar el destino de la base de datos **sin tocar
  código**.
- `Task/002` definió el **alcance del MVP y la arquitectura**, y fue **aprobada**. Con
  ella, la **ETAPA 00 queda completada** (2 de 2 tareas).
- ADR-001 a ADR-005 están todos en estado **Aceptada**. Ni `Task/003` ni `Task/004`
  crearon ADR nuevos: sus decisiones son de implementación local y reversibles. D-05
  quedó **Resuelta** con **Traefik v3** al aprobarse `Task/003`.
- **`ADR-007` está `Aceptada`** desde el 2026-08-15, al aprobarse `Task/005.3`. Es el
  séptimo ADR del proyecto. Cambia el destino de la **capa de datos de producción**: de
  PostgreSQL administrado a **PostgreSQL autogestionado en un VPS externo**, con
  **PgBouncer** delante y **PostgreSQL nunca expuesto a Internet**. **FastAPI permanece en
  AWS Lambda** y toda la arquitectura AWS sigue igual. Motivo principal: **costo**. Ver
  [production-postgresql-vps.md](../architecture/production-postgresql-vps.md) —
  **Vigente**.
- **`ADR-007` modifica parcialmente a `ADR-003`**, solo su fila «Base de datos». ADR-003
  sigue **Aceptado y vigente**, y ADR-007 **refuerza** su exclusión de NAT Gateway. **Amazon
  RDS queda excluido** como destino de producción. Precisión registrada con documentación
  oficial de AWS: **NAT Gateway no es una consecuencia inherente de RDS** — aparece solo si
  una Lambda ya dentro de una VPC necesita salida IPv4 a Internet.
- **`ADR-006` está `Aceptada`** desde el 2026-08-15, al aprobarse `Task/005.2`. Es el sexto
  ADR del proyecto y el primero sobre estrategia de infraestructura.
- **Decisiones diferidas: 13 abiertas** desde `Task/005.5`, que añadió **D-15** —topología
  lógica de dominios, `Task/011`— y **D-16** —identidad del VPS hacia AWS, `Task/029`—.
  Resueltas: **D-05** (2026-07-29, Traefik v3),
  **D-14** (2026-08-15, **Floci** como laboratorio AWS local) y **D-01** (2026-08-15,
  PostgreSQL **autogestionado en VPS externo**). **D-01 se resolvió solo en cuanto al
  *modelo***: la selección de **proveedor, región y tamaño sigue pendiente** en `Task/029`.
  **D-06 sigue abierta:** `Task/005.3` no la toca. **D-10** amplía su alcance: el proyecto
  asume backup y restore completos.
- `Task/002.1-Configurar-Claude-Code` es mantenimiento de gobierno, está **Aprobada** y
  cerrada, y no forma parte de las 41 tareas del roadmap.
- **La ETAPA 08 amplía su alcance sin añadir tareas.** `Task/005.2`, **aprobada**, la reformula de
  *«Preparación Cloud sin Cuentas»* a **«Preparación Cloud + AWS Local Parity»**: la IaC
  pasará a ejecutarse de verdad contra un emulador AWS local en lugar de quedarse en
  `terraform fmt` + `validate`. **Los 4 identificadores y nombres de `Task/023`–`Task/026`
  no cambian**, el roadmap sigue teniendo **41 tareas** y **ninguna se renumeró**.
  Estrategia: [aws-local-parity](../architecture/aws-local-parity.md).
- La **ETAPA 01 está completada** (2 de 2 tareas aprobadas). La **ETAPA 02 — Fundaciones de
  las Aplicaciones** está **en curso**: **1 de 3** tareas aprobadas, tras la aprobación de
  `Task/005`.
- **`Task/029` cambia de alcance, no de número** (`Task/005.3`, aprobada). Pasa de
  `Task/029-Seleccionar-PostgreSQL-Administrado` a
  **`Task/029-Preparar-PostgreSQL-Produccion-en-VPS`**: selección del VPS con precios
  actuales, región y **RTT medido**, PgBouncer, TLS y SCRAM, firewall y SSH, backups fuera
  del host y restore probado. **El identificador `029` no cambia**, el roadmap sigue teniendo
  **41 tareas** y **ninguna se renumeró**.
- **Invariante Git corregido y VIGENTE desde el 2026-08-15 (`Task/005.4`, aprobada).** La documentación indicaba que
  las ramas Task debían crearse **desde `dev`**, e incluso prohibía partir de `main`. La
  regla vigente es la contraria: **toda rama `Task/<...>` nace desde `main` actualizado y
  limpio; `dev` NUNCA es base de una Task**, solo rama de integración. Motivo: `dev` acumula
  commits de integración que contaminarían la ascendencia de una tarea nueva y podrían
  filtrarse al PR `Task → main`. **El resto del workflow no cambia.** El historial de las
  tareas anteriores **no se reescribe**. Detalle:
  [WORKFLOW.md](WORKFLOW.md) §2.1.
- **`Task/006` está `Aprobada`** desde el 2026-08-18; `Task/007` sigue **Pendiente** y
  **no se ha iniciado**. `Task/005.1`, `Task/005.2`, `Task/005.3`,
  **`Task/005.4`** y **`Task/005.5`** están aprobadas, fusionadas y normalizadas.
  **`Task/005.6`** y **`Task/005.7`** están **aprobadas**. Las ramas `Task/006` de frontend
  e infra nacieron **desde `main`**, con `HEAD == main` verificado inmediatamente.
- **Cierre de fundaciones (`Task/005.6`, 2026-08-16, aprobada).** Se
  conciliaron **dos mega auditorías independientes** y se reprodujo cada hallazgo antes de
  decidir. Corregido: la política de finales de línea de los tres repositorios
  (`.gitattributes`, causa raíz `core.autocrlf=true` de nivel *system*); el aislamiento de
  la suite frente al `.env` del desarrollador; una **base de datos de pruebas dedicada** con
  guarda *fail-closed* de dos barreras; la distinción **skip / fail** de la integración; la
  verificación **semántica** de `commit` y `rollback`; el test de migraciones que habría
  caducado en `Task/008`; la cobertura de una configuración `production` **válida**; y el
  estado documental posterior a `Task/005.5`. **Ningún defecto arquitectónico**, **0
  funcionalidad nueva** y **`app/` sin cambios**. Deuda diferida con propietario:
  **R-36**.
- **Regla de gobierno nueva ([WORKFLOW §6.1](WORKFLOW.md), `Task/005.6`).** Los documentos
  versionados registran **estado duradero**; el estado transitorio de Git y GitHub —PR
  abierto o fusionado, rama remota, sincronización actual— se **consulta en vivo** y solo se
  archiva como **observación fechada**. Corrige la causa estructural por la que `STATUS.md`
  quedaba obsoleto tras cada fusión y evita tener que crear una tarea de mantenimiento
  (`006.1`, `007.1`, …) después de cada PR. **El invariante de ramas y el flujo de
  aprobación manual no cambian.**
- **Alineación posterior a la auditoría (`Task/005.5`, 2026-08-16, aprobada).**
  Se reprodujeron los hallazgos de dos auditorías independientes contra el repositorio, y se
  corrigieron los que se sostuvieron: la regla de ramas en backend y frontend, el estado
  documental de ADR-006 y ADR-007, el conteo de decisiones, la dependencia de `Task/025`
  respecto a `Task/024`, los *gates* de `Task/029` que exigían recursos futuros, el
  Terraform prometido en `Task/021`, la topología de dominios diferida hasta `Task/035`, y
  los propietarios ausentes de `S3Storage`, backup, identidad del VPS, certificado TLS,
  observabilidad del VPS, migraciones productivas, medios públicos y credenciales CI
  multi-provider. **No se creó ningún ADR nuevo, no se renumeró ninguna tarea y la
  arquitectura no cambió.** Decisiones nuevas: **D-15** y **D-16**, ambas **abiertas**.
- **El backend se desarrollará test-first a partir de `Task/008`.** `Task/005.1` formaliza la
  regla **RED → GREEN → REFACTOR** en
  [BACKEND_TESTING_STRATEGY](BACKEND_TESTING_STRATEGY.md), con matriz de casos previa,
  evidencia obligatoria y protección explícita de los tests frente a implementaciones
  incorrectas. Es mantenimiento: **no altera el avance**.
- **Ningún secreto nuevo se ha versionado.** Se detectó, en cambio, que el `.env` local
  conserva las contraseñas de ejemplo publicadas: riesgo **R-16**, a decisión del usuario.
  Rotar la contraseña de PostgreSQL **no destruye datos**: se hace con `ALTER ROLE` sobre el
  rol existente, sin recrear el volumen. La rotación **no se ejecutó** en `Task/005`.

Detalle completo: [ROADMAP.md](ROADMAP.md) ·
[TASK-001](../tasks/TASK-001-initial-workspace-and-roadmap.md) ·
[Reporte TASK-001](../task-reports/TASK-001-report.md) ·
[TASK-002](../tasks/TASK-002-define-mvp-and-architecture.md) ·
[Reporte TASK-002](../task-reports/TASK-002-report.md) ·
[TASK-003](../tasks/TASK-003-create-local-infrastructure.md) ·
[Reporte TASK-003](../task-reports/TASK-003-report.md) ·
[TASK-004](../tasks/TASK-004-local-backups-and-recovery.md) ·
[Reporte TASK-004](../task-reports/TASK-004-report.md) ·
[TASK-005](../tasks/TASK-005-fastapi-backend-foundation.md) ·
[Reporte TASK-005](../task-reports/TASK-005-report.md) ·
[TASK-005.1](../tasks/TASK-005.1-formalize-backend-tdd.md) ·
[Reporte TASK-005.1](../task-reports/TASK-005.1-report.md) ·
[TASK-005.2](../tasks/TASK-005.2-document-floci-local-iac-strategy.md) ·
[Reporte TASK-005.2](../task-reports/TASK-005.2-report.md) ·
[TASK-005.3](../tasks/TASK-005.3-define-production-postgresql-vps.md) ·
[Reporte TASK-005.3](../task-reports/TASK-005.3-report.md) ·
[TASK-005.4](../tasks/TASK-005.4-correct-task-branch-base-main.md) ·
[Reporte TASK-005.4](../task-reports/TASK-005.4-report.md) ·
[TASK-005.5](../tasks/TASK-005.5-align-planning-after-audit.md) ·
[Reporte TASK-005.5](../task-reports/TASK-005.5-report.md)

Estrategia de infraestructura local aprobada en `Task/005.2`:
[aws-local-parity](../architecture/aws-local-parity.md) (**Vigente**) ·
[ADR-006](../adr/ADR-006-local-aws-parity-with-floci.md) (**Aceptada**)

Capa de datos de producción aprobada en `Task/005.3`:
[production-postgresql-vps](../architecture/production-postgresql-vps.md) (**Vigente**) ·
[ADR-007](../adr/ADR-007-production-postgresql-on-vps.md) (**Aceptada**)

Documentos de producto y arquitectura producidos por `Task/002`:
[MVP_SCOPE](../product/MVP_SCOPE.md) · [USER_FLOWS](../product/USER_FLOWS.md) ·
[CONTENT_MODEL](../product/CONTENT_MODEL.md) ·
[software-architecture](../architecture/software-architecture.md) ·
[api-contracts](../architecture/api-contracts.md) ·
[non-functional-requirements](../architecture/non-functional-requirements.md) ·
[security-boundaries](../architecture/security-boundaries.md) ·
[open-decisions](../architecture/open-decisions.md)
