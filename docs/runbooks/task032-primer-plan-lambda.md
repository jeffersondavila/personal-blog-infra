# Task032 — Primera revisión de Lambda en AWS

**Preparación offline del 26 de noviembre de 2026.** DH-032-2 y el techo bruto de
USD 35/mes están aprobados. Esta edición registra el expediente que necesitará la
primera autorización de lectura. Cada plan y cada apply requieren su revisión
posterior por root.

## 1. Autoridades y lecturas previas

| Alcance | Lectura autorizable y resultado |
| --- | --- |
| Identidad | STS `GetCallerIdentity` con la sesión humana confirmada privadamente. Cotejar cuenta, partición comercial y Ohio (`us-east-2`). Para operar el root de datos, comprobar la sesión federada de `PersonalBlogAdministrator` exigida por su guarda heredada. La lectura inicial puede usar un principal de solo lectura. |
| Permisos | Leer metadatos y políticas IAM de la sesión de plan y verificar sus permisos y límites. Para un futuro apply comprobar también creación de la red acotada y uso de `iam:PassRole` únicamente para el rol de ejecución de Lambda. El rol de ejecución esperado es `blog-prod-lambda`. La ejecutora SQL conserva su rol propio. |
| Estado y medios | Leer el inventario, linaje y serial de los states autorizados mediante la ruta D-06. Verificar aislamiento y locking. Cotejar nombre y ARN del bucket privado de medios, región y políticas. La lectura de producción del state, incluidos sus archivos temporales, queda en custodia restringida del operador. |
| Red y datos | Leer VPC, subredes y AZ, tablas y asociaciones de rutas, grupo Lambda, grupo RDS, grupo admin, gateway S3 y prefix list. Verificar IPv4 privada, DNS de VPC, ausencia de salida pública y RDS privado. Confirmar endpoint RDS, puerto, DB, CA efectiva, parámetros TLS, motor, gp3 y backups. |
| SSM y KMS | Leer metadatos de `/blog-prod/datos/blog_app` con `DescribeParameters`: nombre, tier, tipo, clave y versión. Resolver el ARN exacto de `alias/aws/ssm` en Ohio con KMS y cotejarlo con el parámetro. Revisar disponibilidad regional y elegibilidad del endpoint `com.amazonaws.us-east-2.ssm`. La revisión inicial excluye valores de SSM, descifrados e invocaciones. |
| Lambda | Confirmar ausencia del despliegue de aplicación en el state y en AWS, identidad del nombre, cuota regional y concurrencia libre para la envolvente D-12. Cualquier Lambda o state que ya tenga recursos administrados exige revisión del alcance. |
| Cuenta y costo | Verificar plan de cuenta, elegibilidad de PrivateLink, fechas/créditos, consumos y reservas reales, alarmas presupuestarias y partidas externas. Mantener por separado bruto, créditos, desembolso y escenario poscrédito. Una cuenta Free que no admita el endpoint requiere decisión específica antes de cambiar de plan. |

La lectura autorizable excluye escrituras, lecturas de valores SSM, cambios de
planes de cuenta, generación del plan y pruebas contra RDS. Registrar evidencias
acotadas con permisos, identidad, fecha y hashes. No guardar los secretos,
configuraciones completas ni contenido de state en reportes públicos.

## 2. Contratos y orden de despliegue

1. **`terraform-medios`.** Fuente de nombre y ARN del bucket. Comprobar la
   configuración y ownership. Este alcance no requiere un plan de cambio.
2. **`terraform-datos`.** Dueño de la VPC, subredes, SG, gateway S3, RDS y
   custodia SQL existentes. El plan DH-032-2 propone solo cuatro altas bajo
   `module.red`: SG del endpoint, ingreso TCP/443 desde sg-lambda, egreso
   TCP/443 desde sg-lambda, y endpoint SSM de interfaz IPv4 en dos AZ privadas.
   El endpoint habilita DNS privado y limita `GetParameter` al ARN de
   `blog_app` y al rol de aplicación por `aws:PrincipalArn`.
3. **`terraform/`.** Dueño de Lambda, rol, política y grupo de logs. Usa
   el contrato verificado de medios y datos. Tras crear y leer el endpoint,
   pasa su ID, el ARN del parámetro y de la clave, host RDS, puerto y DB.
   Produce una URL de `blog_app` sin contraseña y la referencia SSM.
   La aplicación limita `GetParameter` al endpoint via `aws:SourceVpce`.
   La política de KMS usa la clave exacta, vía SSM y con contexto
   `PARAMETER_ARN`. Sus denegaciones explícitas cierran otros usos de
   `kms:Decrypt` con la clave administrada.
4. **`terraform-api`.** La entrada HTTP permanece en Task033.

Los valores del runtime quedan en su memoria con TTL de 60 s. El pool invalida
conexiones cuando observa una versión nueva. `/health` conserva su alcance de
proceso. `/ready` usa PostgreSQL con NullPool y sonda S3. El SDK usa DNS regional
de SSM y reintentos acotados. PostgreSQL recibe `sslmode=verify-full`, la CA
regional del ZIP y la contraseña solo en la llamada al driver.

**Límites iniciales propuestos.** Python 3.12 x86_64, **512 MiB**, **30 s**,
**20** de concurrencia reservada, **14 días** de retención, pool **1 + 1**.
Confirmar cuota y colchón de conexiones antes del plan. Las 40 conexiones
teóricas del pool y las hasta 20 sondas adicionales son una envolvente de ensayo.
Medir sesiones inactivas, coexistencia de versiones y tiempos en AWS antes de
cerrar D-12.

## 3. Presupuesto D-13

Estimación en USD por mes de 730 horas, **antes de créditos y franquicias**.
El almacenamiento incluido de backups RDS se trata como tarifa de servicio.
El escenario usa 100 000 invocaciones de 0.5 s y 512 MiB, 100 000 descifrados
como cota operativa del modelo, y 5 GiB de descarga. Los importes se redondean
para revisión, nunca para aprobar un costo superior al techo.

| Partida | Supuesto | USD |
| --- | --- | ---: |
| RDS PostgreSQL | db.t4g.micro Single-AZ a 0.016/h | 11.680 |
| RDS almacenamiento | gp3 20 GiB a 0.115 | 2.300 |
| Backups, IOPS y CPU | Sin excedente en el escenario base. Releer tamaño, crecimiento, saldo de CPU y retenciones | 0.000 |
| Endpoint SSM | Dos ENI por 730 h a 0.01/h | 14.600 |
| Datos PrivateLink y transferencia entre AZ | 1 GiB procesado más reserva de 10 GiB facturables entre AZ | 0.210 |
| SSM Standard y KMS | Parámetro estándar, throughput estándar, 100 000 descifrados a 0.03/10 000. Claves gestionadas por AWS | 0.300 |
| Lambda | 25 000 GB-s a 0.0000166667 y 100 000 invocaciones. Sin provisioned concurrency | 0.437 |
| CloudWatch | 8 alarmas a 0.10, 1 GiB de ingesta a 0.50 y 1 GiB-mes de logs a 0.03 | 1.330 |
| S3 | 2 GiB, 5 000 PUT, 100 000 GET, 5 GiB de egreso y reserva de 0.10 para state, versiones y pequeñas lecturas auxiliares | 0.661 |
| Dominio | Prorrateo de referencia de D-13. Verificar renovación y DNS del proyecto | 1.000 |
| API HTTP del proyecto | Reserva de 100 000 peticiones a 1 USD/millón para presupuesto global. Task033 conserva su fase propia | 0.100 |
| Hosting, observabilidad externa y paquetes | Referencia de planes gratuitos del proyecto. Confirmar contratos, uso, tarifas e impuestos antes del apply | 0.000 |
| **Total bruto modelado** | **Mes base** | **32.618** |
| **Margen frente a USD 35** | **Mes base** | **2.382** |

En 744 h, el fijo sube USD 0.504, para un total aproximado de **USD 33.12**
y margen de **USD 1.88**. Un excedente de logs, egreso, backups, alarmas, CPU
o más invocaciones puede consumir ese margen. Antes de cada primer apply
comparar el mes esperado y al menos un mes alto con el consumo actual. Detener
si faltan partidas o se supera **USD 35 brutos**. EX-029-D13 conserva alcance y
vencimiento. El nuevo techo global no es autorización de gasto ni de cambio al
plan de cuenta. [RDS](https://aws.amazon.com/rds/postgresql/pricing/) ·
[PrivateLink](https://aws.amazon.com/privatelink/pricing/) ·
[Lambda](https://aws.amazon.com/lambda/pricing/) ·
[SSM](https://aws.amazon.com/systems-manager/pricing/) ·
[KMS](https://aws.amazon.com/kms/pricing/) · [S3](https://aws.amazon.com/s3/pricing/) ·
[CloudWatch](https://aws.amazon.com/cloudwatch/pricing/) ·
[API Gateway](https://aws.amazon.com/api-gateway/pricing/).

## 4. Guardas, validación y rollback

- Con lecturas verificadas, fijar ZIP y expediente de artefactos. Renovar
  Trivy y la auditoría del lock definitivo al preparar la ventana de
  preplan. Ejecutar el gate independiente con `--preplan`. S-09 global
  sigue cubriendo las imágenes locales en su propio flujo.
- Solicitar primero el **plan de red**, sin apply, `-target` ni
  `-refresh-only`. Conservar las versiones write-only actuales de Task031.
  El root exige sus tres entradas efímeras preexistentes. Para el plan de
  red usar valores sintéticos válidos en memoria. La revisión requiere
  cuatro altas y **cero** cambios preexistentes, especialmente RDS,
  parámetros y versiones de credenciales. Si el proveedor propone cambios
  en custodia, rechazar el plan. Revisar el binario con el expediente
  `--fase red --revision`. La guarda admite la copia v4 del state de datos
  escrito por Terraform 1.16.2 en Task031, además de 1.16.7 y 1.17.1, y comprueba
  los atributos de custodia en el state crudo. Tras aprobación separada de apply, realizar
  readback de DNS, las dos ENI, VPC, SG, política y costo.
- Generar el plan de **aplicación** después de cotejar los resultados de
  datos. Exigir estado administrado inicial vacío y exactamente función,
  rol, política y logs. Validar con `--fase aplicacion --revision`.
  `revision.json` fija `fase`, `zip_sha256` y hashes de plan, estado y
  contrato. Conservar hash por separado, serial, fecha y actor. Rechazar
  drift, outputs inesperados, API, URL de función y datos secretos.
- La fase `reparacion-iam` se usó para corregir la denegación del cifrado
  administrado de Lambda observada tras el primer despliegue. Exige el
  state con cuatro recursos y la política inicial exacta. La única
  modificación admitida es la política inline de esa Lambda. La misma
  revisión comprueba ZIP, VPC, SSM, KMS, outputs y ausencia de secretos.
  [Evidencia de la corrección](../task-reports/TASK-032-report.md#21-ejecución-productiva-de-task032).
- **Tras un apply autorizado**, invocar `/health` y `/ready` directamente.
  Comprobar conexión TLS, SAN/CA, identidad DML y rechazo de DDL. Probar
  política fuera del parámetro y del endpoint sin leer valores de
  blogadmin ni blog_migrate. Revisar logs y trazas sin secretos con permiso
  acotado. Verificar S3 por prefijo, límites D-12 y costos. La evidencia
  sintética no acredita ejecución IAM, DNS privado, TLS ni costos reales.
- **Rollback.** Antes de una primera alta fallida, suspender tráfico mediante
  operación revisada y preservar plan, state y logs. Restaurar un ZIP
  anterior que ya cumpla DH-032-2, si existe. Si no existe, preparar un plan
  explícito de retirada solo del root de aplicación, con autorización
  separada. Verificar inmovilización, ausencia de tráfico y limpieza de ENI
  antes de evaluar un plan inverso separado de las cuatro altas de datos.
  Conservar RDS, medios, backups, custodia y state. No restaurar state a
  ciegas ni revertir versiones de parámetros desde un plan de red.

## 5. Rotación y recuperación de blog_app

Preparar una ventana de drenaje y confirmar las tres identidades de Task031.
Bajo autorización específica y desde la custodia administrativa, generar el
valor nuevo en memoria. Preparar el cambio SQL usando el verificador SCRAM
mediante la ejecutora privada existente. Coordinar `ALTER ROLE blog_app` y
la publicación de la nueva versión write-only del SecureString mediante el
procedimiento aprobado de Task031. La ventana evita peticiones mientras están
desalineados. Registrar únicamente nombres, versiones, timestamps y resultados.
Comprobar `/ready` después de la renovación, tráfico DML y reciclado del
pool antes de reanudar. Mantener migraciones y administración en su canal.

Si falla SQL o SSM, mantener el servicio drenado. Determinar con metadatos qué
lado cambió y restaurar una credencial coincidente mediante una nueva operación
autorizada. Si no se confirma la custodia del valor anterior, generar un valor
nuevo y coordinar ambos lados. Evitar disminuir la versión declarada. Verificar
SSL, acceso mínimo y ausencia de valores en plan, state, entorno y logs antes
de liberar el tráfico. [Procedimiento de custodia de Task031](rds-private-administration.md) ·
[Decisiones D-13 y D-23](../architecture/open-decisions.md).
