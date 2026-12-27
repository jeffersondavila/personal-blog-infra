# Task032 — DH-032-2: entrega de credenciales de `blog_app`

**Comparación histórica anterior a la aprobación de DH-032-2.** El 2026-11-26
el usuario aprobó SSM directo por endpoint privado en dos AZ y elevó el techo
a USD 35 brutos, sujeto a comprobar el costo antes de apply. El
[runbook vigente](../runbooks/task032-primer-plan-lambda.md) describe la
implementación, fases y estimación actual. [Diseño de Lambda](task032-lambda-design.md) ·
[Reporte de Task032](../task-reports/TASK-032-report.md).

## 1. Recomendación y conflicto que exige decisión

**Recomiendo SSM directo desde Lambda por un endpoint de interfaz en dos AZ**, sujeto a
aprobar una enmienda a D-23 y el presupuesto. Conserva SSM como única custodia y la
invocación directa de una función. Terraform recibe referencias y configuración pública
de la aplicación. El adaptador Lambda lee el valor en memoria para construir la conexión
privada de `blog_app` con `verify-full` y la CA regional. Se conserva el rol SQL DML
de Task031 y quedan separados `blog_migrate` y el administrador.

La red agrega USD 14.60/mes fijos a 730 horas, más datos y descifrados según uso.
Sobre la base histórica de USD 16.48 resulta **USD 31.08/mes antes de variables**.
El escenario de consumo de §4.1 llega a USD 31.33–31.39/mes. Una AZ llega a
USD 23.78/mes antes de variables y concentra la dependencia en una zona. **La
restricción que hay que reconsiderar es el techo de USD 20**. El total viable debe
verificarse con costos y carga actuales en la fase autorizada.
[Precios de PrivateLink](https://aws.amazon.com/privatelink/pricing/).

`terraform-datos` administraría el endpoint SSM con DNS privado, una ENI por AZ,
egress 443 desde `sg-lambda` y un endpoint policy restringido al parámetro y rol
de aplicación. El rol recibiría solo `ssm:GetParameter` para `blog_app` y el
descifrado estrictamente necesario para su clave vía SSM. El lector del backend
limitaría reintentos y duración, mantendría una caché acotada por versión y
reciclaría el pool cuando cambie. El ZIP, los eventos, Terraform y la telemetría
quedan fuera de la custodia del valor. Rotación coordinada mediante el flujo de
Task031, con una ventana de drenaje, control de cambio SQL/SSM y recuperación
ensayada con credenciales sintéticas. Una desalineación falla cerrada.
[Endpoints de Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/setup-create-vpc.html).

El intermediario puede caber a bajo volumen, con una segunda función en el camino
HTTP, acceso adicional a la contraseña y exposición potencial en eventos y errores.
IAM DB auth evita el endpoint y el password estático, pero cambia Task031 y necesita
demostrar 300–1000 MiB adicionales en RDS. Sin aprobar el presupuesto o reconsiderar
explícitamente esas garantías, las opciones analizadas dejan DH-032-2 bloqueada.
[Limitaciones de IAM DB auth](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html).

## 2. Qué ya está aprobado y qué no se debe degradar

El [paquete de decisiones RDS §5.3](production-postgresql-rds-decisions.md#53-credenciales-y-almacén-de-secretos)
fijó entrega en despliegue y aceptaba que `sensitive` no eliminaba la contraseña del state.
Posteriormente, Task031 H-031-6 creó las contraseñas de `blog_app`/`blog_migrate` en memoria,
las custodió con `value_wo` y verificó su ausencia también de planes, state y archivos.
Ese contrato más estricto quedó aceptado con Task031; véanse
[su verificación SQL y custodia](../task-reports/TASK-031-report.md#51-h-031-6-aplicada-y-verificada-y-h-031-7-completa-2026-10-20-y-2026-10-21).

La evidencia local de Task032 con AWS providers **6.70.0 y 6.72.0** demuestra que
`aws_lambda_function.environment.variables` carece de atributo write-only y rechaza un
valor `ephemeral`. Resolver SSM en Terraform y marcarlo `sensitive` no satisface la ausencia.
La API de Lambda devuelve la configuración de environment a los principales autorizados;
el cifrado de Lambda en reposo no equivale a omitir ese valor del state.
[Documentación de environment](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html).

Se conservan tres identidades distintas: `blog_app` solo DML, `blog_migrate` para DDL y
`blogadmin` para el canal administrativo. El runtime no debe recibir las dos últimas,
escribir parámetros ni administrar credenciales. El endpoint S3 actual tampoco transporta
peticiones SSM: son servicios diferentes.

## 3. Comparación de alternativas

Los importes son **incrementales**, brutos y en USD/mes; se detallan sus supuestos en §4.
"Ausencia" se refiere a contraseña/DSN en claro en Terraform, no a que desaparezca de
la memoria del proceso que necesita autenticar SQL.

| Alternativa | Plan/state y mínimo privilegio | Red y rotación | Costo incremental / impacto en contratos |
| --- | --- | --- | --- |
| Environment administrado por Terraform, incluso `sensitive` | **No cumple ausencia**. Resolver SSM expone el valor al grafo/state; amplía quién lo puede leer | Funciona sin endpoint; cada rotación exige despliegue | Sin fijo de red nuevo, pero incompatible con la custodia aceptada en Task031 |
| Inyección CLI posterior y `ignore_changes` | **No garantiza ausencia**: el refresh del recurso puede leer environment; deja dos canales propietarios de su configuración | Sin endpoint; rotación y reconciliación externas a Terraform | Sin fijo nuevo; `ignore_changes` no es write-only ni solución al conflicto |
| Intermediario Lambda con `Invoke` síncrono | Puede cumplir ausencia en Terraform. Añade un proceso con acceso al valor y transporta la contraseña en un payload interno. Dos superficies de logs, errores y trazas | APIs regionales desde Lambda sin conexión a la VPC del proyecto. RDS y aplicación privados. Entrega por invocación, caché acotada y rotación SQL/SSM | **Variable**, sin fijo de red nuevo. **Estudio pendiente**, requiere enmendar entrega de D-23, asumir otra operación y revisar el futuro destino de Task033 |
| SDK SSM en runtime, endpoint en dos AZ | Puede cumplir ausencia, con `GetParameter` exacto y referencias en Terraform. La contraseña queda fuera del payload | Red privada sin NAT. Conserva un solo runtime de aplicación, caché acotada y coordinación SQL/SSM | **14.60 + datos/KMS**. Menor carga operativa. **Fuera del techo** |
| SDK SSM, endpoint en una AZ | Misma garantía potencial que dos AZ | Ambas subredes pueden acceder, pero la lectura depende de una AZ y puede cruzar AZ; nuevas conexiones fallan si esa ENI/AZ no está disponible | **7.30 + datos/KMS y posible transferencia entre AZ**. Sobre base histórica ya excede USD 20; el ahorro no resuelve el presupuesto |
| Extension Parameters and Secrets con SSM | Mismo permiso de lectura y la misma dependencia del servicio | Su caché local no sustituye conectividad privada; añade layer y operación/versionado de la extensión | **Mismo endpoint de 7.30/14.60** más uso. No resuelve costo ni elimina la enmienda de D-23 |
| Secrets Manager en runtime | Puede mantener ausencia, con permiso exacto GetSecretValue | Endpoint privado de Secrets Manager; rotación gestionada requiere integrar y autorizar SQL | **15.00** fijos con un secreto y dos AZ, más API/datos/KMS/rotación. Cambia la custodia SSM de Task031 y no aporta una ventaja requerida hoy |
| IAM DB authentication | Evita contraseña estática de la aplicación; requiere `rds-db:connect` exacto y tokens en memoria | Token SigV4 generado localmente; no exige endpoint SSM ni NAT. Debe renovarse al abrir conexiones, con TLS | Sin fijo nuevo del endpoint; **no es sustitución equivalente aprobada**. Cambia RDS y el rol SQL de Task031; D-23 la descartó por memoria en `db.t4g.micro` |
| Copia del secreto en un bucket S3 dedicado, leído por gateway | Puede evitar texto claro en Terraform si la copia la hace otro proceso. Añade un lugar donde el valor persiste | Sin endpoint de pago. Exige autorizar el bucket dedicado en la política del gateway y coordinar SQL, SSM y S3 | **≈0.04/100 000 GET**, más almacenamiento/PUT y posible KMS. Económicamente viable en principio. **Cambia la custodia única y el perímetro de Task031** (§6) |

La extensión no detecta una rotación antes de vencer su TTL: el proceso debe manejar
credenciales antiguas y renovar el pool de todos modos.
[Funcionamiento de la extensión](https://docs.aws.amazon.com/systems-manager/latest/userguide/ps-integration-lambda-extensions.html).
Secrets Manager tiene tarifa por secreto y API; requiere conectividad privada para este
perímetro. [Precios](https://aws.amazon.com/secrets-manager/pricing/),
[endpoint privado](https://docs.aws.amazon.com/secretsmanager/latest/userguide/vpc-endpoint-overview.html).

IAM DB auth merece una decisión propia si el presupuesto prevalece: AWS exige entre
**300 y 1000 MiB adicionales** de memoria para conectividad fiable y, en PostgreSQL,
`rds_iam` toma precedencia sobre password. No se presume viable en la micro de 1 GiB.
Si obligara a pasar a `t4g.small`, la estimación histórica de Task029 añadiría otros
USD 11.68/mes; ese dimensionamiento necesitaría evidencia real nueva.
[Requisitos de IAM DB auth](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.html).
La generación local del token se deriva del
[firmador oficial de botocore](https://github.com/boto/botocore/blob/develop/botocore/signers.py):
construye una URL prefirmada `rds-db`, sin enviar una petición RDS para generarla.

Otras vías evaluadas: cifrar un blob y descifrarlo desde KMS requeriría conectividad KMS
privada o cambiar el egress, sin eliminar el costo de un endpoint. Copiar plaintext al ZIP
crea un artefacto secreto. CloudFormation `ssm-secure` no ofrece un atajo para environment:
su [lista de propiedades compatibles](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/dynamic-references-ssm-secure-strings.html)
no incluye `AWS::Lambda::Function.Environment`. Sustituir el owner Lambda por CloudFormation
o usar custom resources abriría otro diseño, sin demostrar el contrato actual.

SSM público por IPv6 podría evitar NAT y el fijo del endpoint, pero exigiría dual-stack,
rutas y egress nuevos de D-22. Es una modificación del perímetro aprobado, no un ajuste del
lector. No se propone como equivalente al tráfico privado: un
[egress-only gateway](https://docs.aws.amazon.com/vpc/latest/userguide/egress-only-internet-gateway.html)
no tiene cargo propio, pero habilita salida a Internet y puede generar transferencia.
Lambda exige habilitar expresamente IPv6 y que todas sus subredes sean dual-stack;
[requisitos de Lambda en VPC](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html).

## 4. Costos verificados y modelo reproducible

Consulta de listas públicas regionales, actualizada el **2026-11-09** sin identidad AWS.
La lista estática de AmazonVPC, publicada **2026-11-05T18:19:45Z**, efectiva desde
2026-11-01, declara para **US East (Ohio), us-east-2**:

- SKU `P2Q7Y6KZKKFAHEVG`, `USE2-VpcEndpoint-Hours`: **0.01 USD/ENI-hora**.
- SKU `7FYQG974DNVUNVKW`, `USE2-VpcEndpoint-Bytes`, primer PB: **0.01 USD/GB**.

Fuente: [lista pública VPC us-east-2](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonVPC/current/us-east-2/index.csv).
Se factura mientras está provisionado, aunque el tráfico sea cero; fracciones de hora
cuentan como hora completa. [Modelo PrivateLink](https://aws.amazon.com/privatelink/pricing/).

| Escenario de lectura SSM | Fijo incremental, 730 h | Total usando únicamente la base histórica 16.48 | Exceso mínimo sobre 20 |
| --- | --- | --- | --- |
| Una ENI / una AZ | 730 × 0.01 = **7.30** | **23.78 + uso** | **3.78 + uso** |
| Dos ENI / dos AZ | 730 × 2 × 0.01 = **14.60** | **31.08 + uso** | **11.08 + uso** |

El mes de noviembre tiene 720 horas: dos ENI todo ese mes serían **14.40**, total
histórico **30.88 + uso**. 730 horas es la convención mensual usada en Task029, no una
tarifa fija mensual. El total actual, saldo de créditos y descuentos **no se consultaron**.
La base de 16.48 ya incluía una estimación de Lambda/API/S3/CloudWatch y dominio; no se suma
ese mismo consumo otra vez. Variaciones reales frente a esa base sí deben sumarse después.

Parámetro estándar con throughput estándar: **0 por almacenamiento y API SSM**. Si se
habilitara higher throughput, las interacciones estándar costarían **0.05/10 000**; no se
propone hacerlo. [Precios de Parameter Store](https://aws.amazon.com/systems-manager/pricing/).
KMS con `alias/aws/ssm` no añade cuota de almacenamiento de clave, pero sus operaciones
sí cuentan: **0.03/10 000** solicitudes simétricas, con franquicia compartida de
20 000/mes entre regiones, cuando sea aplicable. No se presume íntegramente libre para
esta aplicación. [KMS](https://aws.amazon.com/kms/pricing/),
[lista regional KMS](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/awskms/current/us-east-2/index.csv).

### 4.1 Lector directo con endpoint

Modelo del incremento del lector directo:
`0.01 × horas × ENI + 0.01 × GB + 0.03 × max(0, D − F) / 10000`,
donde `D` son descifrados y `F` la franquicia KMS disponible. Añadir transferencia que
corresponda, cambios de consumo Lambda/logs y operación de rotación. Por ejemplo, con
100 000 descifrados y 1 GB, el incremento en dos AZ/730 h sería **14.85** si quedan
20 000 operaciones KMS libres, o **14.91** si no queda franquicia; total de referencia
**31.33–31.39**. Es un escenario de cálculo, no volumen medido.

Secrets Manager para un secreto: **0.40/mes + 0.05/10 000 API**, confirmado en la
[lista regional](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSSecretsManager/current/us-east-2/index.csv).
El ejemplo S3 usa S3 Standard en Ohio: 0.004/10 000 GET, 0.005/1000 PUT y
0.023/GB-mes, [lista regional S3](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/us-east-2/index.csv).
No incluye otra copia/versiones ni posible KMS: esos costos dependen del diseño descartado.

Las listas del 2026-11-04, filas seleccionadas y SHA-256 quedan como evidencia local en
`tmp/task032/iteration3/dh2-pricing-evidence.json` y `dh2-*-us-east-2.csv`. No son una lectura
de Billing. Créditos y desembolso no se usan para ocultar el costo bruto; EX-029-D13 solo
suspende el sublímite AWS de 5 y conserva el techo global de 20.

### 4.2 Intermediario por invocación síncrona

En la lista Lambda us-east-2 publicada el **2026-10-30T23:42:55Z**, primer tramo x86,
`USE2-Lambda-GB-Second` (SKU `3BYZH4NKJN8TJUQ6`) cuesta **0.0000166667 USD/GB-s** y
`USE2-Request` (SKU `ZEA64MMVK5QRB5TC`) cuesta **0.20 USD por millón**. El tiempo facturado
del intermediario incluye su espera por la aplicación. La memoria y la duración se
muestran como supuestos, pendientes de medir con el ZIP, SDK y carga que se aprueben.
[Lista regional Lambda](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSLambda/current/us-east-2/index.csv) ·
[Precios Lambda](https://aws.amazon.com/lambda/pricing/).

Para `N` solicitudes mensuales al intermediario, memoria `M` en GiB, duración facturada
promedio `T` en segundos y `D` descifrados, el incremento modelado es
`0.20 × N / 1000000 + 0.0000166667 × N × M × T + 0.03 × D / 10000`.
Se usa Lambda estándar bajo demanda, SSM estándar y ninguna franquicia disponible.
Cada fallo de caché que devuelve un `SecureString` descifrado implica una solicitud KMS.
Las siguientes cifras excluyen el incremento de logs, auditoría, transferencia aplicable y
las variaciones del resto del proyecto frente al modelo histórico. [Descifrado de SSM](https://docs.aws.amazon.com/systems-manager/latest/userguide/secure-string-parameter-kms-encryption.html).

| Escenario ilustrativo, memoria 128 MiB | Lambda adicional | KMS adicional | Incremento modelado | Base histórica + incremento | Margen frente a 20 |
| --- | --- | --- | --- | --- | --- |
| 100 000 solicitudes, 0.5 s, 10 000 descifrados | 0.124 | 0.030 | **0.154** | **16.63** | **3.37** |
| 100 000 solicitudes, 0.5 s, un descifrado por solicitud | 0.124 | 0.300 | **0.424** | **16.90** | **3.10** |
| 1 000 000 solicitudes, 1 s, un descifrado por solicitud | 2.283 | 3.000 | **5.283** | **21.76** | **−1.76** |

Los márgenes son el remanente del modelo histórico, antes de sumar logs de la segunda
función, trazas, eventos de datos de CloudTrail, transferencia aplicable y diferencias
de consumo del resto del proyecto. La base de USD 16.48 incluye una estimación previa
de Lambda de aplicación y HTTP. Para decidir se debe rehacer el total con un volumen
coherente de invocaciones, duración facturada, descifrados, RDS, API, S3, dominio y
observabilidad. Comparar un mes esperado y uno con picos o fallos de caché. Verificar
que quede margen bajo USD 20 también con la telemetría que exige operar el intermediario.
El costo de operar dos funciones, conciliar un timeout ambiguo y recuperar una rotación
se evalúa aparte de la factura. No hay mediciones ni consumo de cuenta para aprobar esos
supuestos. [Precios CloudWatch](https://aws.amazon.com/cloudwatch/pricing/) ·
[Precios CloudTrail](https://aws.amazon.com/cloudtrail/pricing/).

## 5. Carga operativa del intermediario

El flujo propuesto comienza en un invocador autorizado. El intermediario, una función
Lambda estándar sin conexión a la VPC del proyecto, lee el `SecureString` por HTTPS con
`GetParameter` y `WithDecryption`. Entrega el evento de aplicación y la credencial en un
envoltorio interno mediante `Invoke` síncrono (`RequestResponse`). La Lambda privada
compone el DSN en memoria y abre PostgreSQL con `verify-full`. El salto a la aplicación
entra por el plano de servicio de Lambda. Su código conserva las rutas privadas a RDS y
S3 de D-22. El intermediario agrega una frontera de confianza con egress de la red
gestionada por Lambda y con acceso a la contraseña de aplicación. Ese cambio necesita
aprobación expresa. [Red de Lambda](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html#configuration-vpc-internet) ·
[Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html).

### 5.1 Custodia, permisos y telemetría

`terraform-datos` conservaría SSM estándar, `value_wo`, `alias/aws/ssm` y las identidades SQL
de Task031. Terraform recibiría únicamente referencias y datos no secretos. El lector
directo necesita un rol de aplicación con acceso a SSM y un endpoint privado. El
intermediario traslada ese permiso a un rol propio, suma `lambda:InvokeFunction` y entrega
el valor a otro proceso. La política IAM restringe operaciones AWS del intermediario.
Su egress gestionado sigue ampliando la frontera de confianza frente al lector directo.

Autorizar `ssm:GetParameter` para el ARN exacto de `blog_app` e `InvokeFunction` para el ARN
exacto del destino. Verificar los permisos efectivos de descifrado de la clave administrada
y el acceso a logs propios. Probar que el intermediario carece de lectura de master/migrate,
acceso por ruta o historial, escritura y administración. La aplicación carecería de acceso
SSM. Revisar quién puede invocarla en la cuenta, incluidos permisos IAM y políticas de
recurso. Los ARNs se fijan en configuración y un campo del evento jamás acredita quién
invocó la función. [Permisos Lambda](https://docs.aws.amazon.com/lambda/latest/dg/lambda-permissions.html) ·
[Permisos Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-setting-up.html).

El payload interno sería sensible aun bajo TLS. Restringir los registros a metadatos
permitidos, como identificador de correlación, duración y categoría del fallo. Excluir
cuerpos y trazas de cable del SDK, DSN, credencial y envoltorio de la telemetría. CloudTrail
puede registrar `Invoke` como evento de datos. Esa documentación no garantiza por sí sola
la ausencia del valor en la captura efectiva. X-Ray admite metadatos y excepciones en sus
segmentos. La instrumentación tampoco debe copiar el payload a atributos o causas de error.
Comprobar los registros y trazas activos con un canario sintético, incluidas codificaciones,
fallos y respuestas HTTP. La auditoría que se requiera para operar debe permanecer activa
durante el ensayo. Una copia persistida o reflejada al cliente impide aprobar el candidato.
[Registro SDK](https://docs.aws.amazon.com/boto3/latest/reference/core/boto3.html#boto3.set_stream_logger) ·
[Eventos CloudTrail](https://docs.aws.amazon.com/lambda/latest/dg/logging-using-cloudtrail.html) ·
[Segmentos X-Ray](https://docs.aws.amazon.com/xray/latest/devguide/xray-api-segmentdocuments.html).

### 5.2 Camino HTTP, errores y reintentos

El intermediario generaría el envoltorio a partir del evento HTTP v2. La aplicación tomaría
la credencial del contrato interno, separada de cuerpo, cabeceras y parámetros del cliente.
Task033 tendría que cambiar el destino de la integración al intermediario y revisar su
permiso de invocación. El proxy tendría que conservar `statusCode`, cuerpo, cabeceras,
cookies e `isBase64Encoded`, y sanear fallos internos antes de responder. El ensayo de
invocación interna es separable de esa revisión de API. [Integración HTTP API v2](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-lambda.html) ·
[Contrato actual del root API](../../terraform-api/main.tf).

| Fallo | Tratamiento requerido |
| --- | --- |
| SSM devuelve acceso denegado, dato inválido o falla antes de `Invoke` | Cerrar el intento antes de llamar a la aplicación. Acotar eventuales reintentos de lectura a errores transitorios y al tiempo disponible. La caché expirada no sirve de respaldo |
| `Invoke` entrega un error de función | Diferenciar `FunctionError` del estado HTTP de transporte, que puede ser 200. Entregar un error saneado y conservar correlación para diagnóstico |
| Expira el timeout o se pierde la respuesta después de invocar | El resultado SQL puede ser incierto. Evitar el reenvío automático de escrituras. Probar la política del SDK además de la del intermediario. Si el contrato promete reintentos seguros, definir y probar idempotencia del efecto, incluidas escrituras combinadas con S3 |
| La aplicación devuelve una respuesta HTTP v2 válida | Mantener su semántica, incluidas las respuestas de error de negocio. Rechazar salidas mal formadas y evitar que un error del transporte se interprete como éxito HTTP |

El diseño usaría `RequestResponse` en funciones estándar. Las invocaciones asíncronas, las
colas, los destinos y las ejecuciones durables podrían retener o reenviar el evento y no
son parte de este flujo. AWS no reintenta por su cuenta errores del código en una
invocación directa. El SDK y el cliente HTTP todavía pueden reintentar. La correlación de
un intento no demuestra idempotencia de sus efectos. [Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html) ·
[Reintentos Lambda](https://docs.aws.amazon.com/lambda/latest/dg/invocation-retries.html).

### 5.3 Rotación y recuperación

Ambos diseños requieren coordinar el cambio de contraseña SQL y la versión de SSM por
D-24. El intermediario añade caché en sus entornos calientes y un contrato que propaga la
versión a la aplicación. Acotar TTL, confirmar la versión efectiva y desechar los pools
anteriores al recibir una nueva, incluido el uso desde `/ready`. Ensayar arranque en frío,
rotación con entornos calientes, valor desfasado y fallo parcial entre SQL y SSM. El
intermediario y la aplicación conservan permisos operativos sin capacidad de rotación.

El runbook debe indicar cómo limitar tráfico, reconciliar SQL y SSM y verificar una conexión
con `verify-full` antes de restablecer el servicio. Volver a una versión de código no cambia
el password aceptado por PostgreSQL. Volver solo a una versión anterior de SSM tampoco
restaura la conexión si SQL ya cambió. El cambio de credencial se revierte por D-24, con
publicación y verificación coherentes en ambos lados. El intermediario añade el rollback
del contrato entre las dos funciones. Hay que ensayar la compatibilidad de versiones
durante el cambio o prever una ventana de corte. El lector directo evita coordinar
versiones de dos runtimes en el camino HTTP.

### 5.4 Capacidad, tamaño y decisión

El límite de una invocación síncrona estándar es 6 MB tanto de entrada como de salida.
Validar los bytes serializados con el envoltorio y base64. La cuota de 10 MB de HTTP API
no eleva ese límite. La integración tiene un máximo de 30 s. Repartir el tiempo entre
lectura SSM, espera de `Invoke`, trabajo de aplicación y margen para devolver el resultado.
Medir p95/p99 con arranque frío de ambas funciones y picos de tráfico. Cada solicitud
puede consumir dos cupos de concurrencia simultáneos. Incluir la duración facturada de
la espera, cuota regional, RC, pool y sondas de `/ready` en D-12. [Cuotas Lambda](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) ·
[Cuotas HTTP API](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-quotas.html).

Solo vale la pena reconsiderar el intermediario si la necesidad de operar dentro de USD 20
justifica mantener la segunda función y existe un responsable para los fallos de §5.2 y
la recuperación de §5.3. La comparación necesitaría evidencia de IAM, canarios de
`PRODUCTION_SECRET_ABSENT`, compatibilidad HTTP, rotación y carga. Antes de una aprobación
productiva, validar costo total y la telemetría efectiva en una fase AWS autorizada.
El escenario barato de §4.2 por sí solo no satisface esas condiciones. DH-032-2 sigue
pendiente y la recomendación vigente es posponer la entrega productiva.

## 6. Por qué una copia S3 cambia el contrato de custodia

El gateway S3 ya existe y el precio de operaciones permite un candidato económico. El
bucket tendría que ser privado, dedicado y cifrado. La escritura necesitaría un operador
autorizado separado de la lectura de la aplicación. Se acotaría `s3:GetObject` a un ARN
de objeto exacto y se revisaría acceso por el VPC endpoint. La política vigente del gateway
solo permite el bucket de medios, como exige la prueba de DH-4. Habría que añadir el recurso
dedicado y revisar su política sin ampliar acceso al bucket de medios. La rotación tendría
que coordinar SQL, SSM y el objeto S3, incluidas versiones anteriores, copias y recuperación.
[Gateway endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html) ·
[Contrato Terraform de datos](../../terraform-datos/main.tf) ·
[Prueba de alcance del endpoint](../../terraform-datos/tests/datos.tftest.hcl).

Mantener el valor en SSM y S3 agrega otra custodia persistente. Trasladarlo solo a S3
cambiaría el almacén de `blog_app` que se aprobó en Task031. Bajo la prioridad de preservar
Task031, ambos escenarios quedan fuera de la recomendación aunque el costo de S3 sea bajo.
