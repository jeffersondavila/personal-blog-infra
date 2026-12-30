# AWS Local Parity — estrategia de IaC local con Floci

| Campo | Valor |
| --- | --- |
| **Estado** | **Vigente** ✔ — aprobado en `Task/005.2-Documentar-Estrategia-Floci-IaC-Local` (2026-08-15) |
| **Fecha** | 2026-08-15 |
| **Tipo** | Documento canónico de estrategia de infraestructura |
| **Repositorio** | `personal-blog-infra` |
| **ADR asociado** | [ADR-006 — Paridad AWS local con Floci](../adr/ADR-006-local-aws-parity-with-floci.md) — **Aceptada** ✔ |
| **Se implementa en** | ETAPA 08 (`Task/023`–`Task/026`), se valida contra AWS real en ETAPA 10 |
| **Verificación de Floci** | Investigación histórica 2026-08-15 (§5–§6); ejecución 2.0.1 en Task/025; revalidación 2.1.0 en el addendum Task/027.1 (§7), **aprobado el 2026-09-21**; revalidación 2.3.0 en el mantenimiento de CI de Task/031 (2026-10-26) |

> Este documento es la **fuente única** de la estrategia de paridad AWS local. Los demás
> documentos —roadmap, fichas de etapa, correspondencia local → nube, límites de
> seguridad, instrucciones de Claude— **lo referencian y no lo duplican**.

Relacionados: [overview.md](overview.md) ·
[local-to-cloud-mapping.md](local-to-cloud-mapping.md) ·
[security-boundaries.md](security-boundaries.md) ·
[open-decisions.md](open-decisions.md) ·
[ADR-001 — Local-first](../adr/ADR-001-local-first.md) ·
[ADR-003 — Nube serverless de bajo costo](../adr/ADR-003-serverless-low-cost-cloud.md)

---

**Alcance de la actualización del 2026-09-21:** la estrategia ADR-006 permanece Vigente.
La primera aprobación de Task/027.1 del 2026-09-20 cubrió MinIO, publicado y verificado,
con commits publicados anteriores. El addendum Floci posterior quedó **Aprobado el
2026-09-21**; su evidencia actualiza §7 como resultado vigente del laboratorio local.
**Sigue siendo local:** nada de esto es hecho de AWS real ni declara paridad completa.
Observado el 2026-09-21: cierres sin merge de #47/#48 decididos por el usuario para
consolidar en Task/027, consolidación que ese mismo día quedó autorizada y ejecutada
mediante `merge --no-ff`, con el historial de Task/027.1 íntegro.
[Historia fechada y estrategia por fases](../task-reports/TASK-027.1-report.md#15-reconciliación-documental-y-estrategia-de-cierre--2026-09-21).
GitHub es la fuente viva. No reabrir esos PR ni crear otro de 027.1.

Task/027 **Aprobada**; avance vigente **27/41 ≈ 66 %**, ETAPA 09 **1/3 ≈ 33 %**.
Task/027.1 no cuenta entre las 41; Task/028 no iniciada. Esta revisión no ejecuta
acciones AWS/Cloudflare ni altera la arquitectura o el grafo Terraform.

## 1. Objetivo

> **La infraestructura AWS del proyecto debe poder desarrollarse, aprenderse,
> provisionarse y destruirse localmente con la mayor fidelidad razonable antes de gastar
> en AWS real.**

Esa frase es la meta completa. Se descompone en cuatro propósitos concretos:

| # | Propósito | Por qué importa en este proyecto |
| --- | --- | --- |
| 1 | **Aprender** AWS y Terraform de verdad, no en abstracto. | El proyecto es también un ejercicio de formación. Aprender sobre recursos reales cuesta dinero y castiga los errores. |
| 2 | **Validar** la IaC antes del primer `apply` real. | Al formular la estrategia el 2026-08-15, la ETAPA 08 solo exigía `fmt`/`validate`. Task/025 y Task/026 ejecutaron después el ciclo local; §7 conserva la evidencia. |
| 3 | **Ejercitar el ciclo completo** `apply` → inspección → *drift* → `destroy` → `apply`. | Es la única forma de saber que la infraestructura es realmente reproducible y destruible. |
| 4 | **Proteger el costo**, que es la restricción principal del proyecto ([ADR-003](../adr/ADR-003-serverless-low-cost-cloud.md)). | Cada error descubierto en local es un error que no se paga en la factura. |

## 2. Qué NO es este documento

- **No** implementa Floci, ni Terraform, ni ningún recurso.
- La estrategia fija la **regla de selección** (§5.4); §7 registra las versiones
  concretas que se ejecutaron y su estado de aprobación.
- **No** resuelve **D-01** (modelo y proveedor de PostgreSQL de producción). El **modelo** lo
  **resolvió** `Task/005.3`, **aprobada** el 2026-08-15 — **VPS externo autogestionado**, ver
  §8 —; el **proveedor** sigue en `Task/029`. *(Enmienda de `Task/028.2`:
  [ADR-010](../adr/ADR-010-production-postgresql-on-rds.md) —**Aceptada** el 2026-09-27— fija **RDS privado**;
  `Task/029` diseña y `Task/031` incorpora red y RDS al grafo. Ver §8.4.)*
- La estrategia original no decidió **D-06**; la resolvió Task/025, aprobada el
  2026-09-14. Su decisión vigente se resume en §4.5.
- **No** sustituye la arquitectura objetivo de producción, que es la de
  [ADR-003](../adr/ADR-003-serverless-low-cost-cloud.md) **modificada en su capa de datos
  por** [ADR-007](../adr/ADR-007-production-postgresql-on-vps.md), y cuya representación
  canónica vigente es el diagrama de §3.3 de este documento. *(Enmienda: desde el
  2026-09-27, ADR-010 sustituye esa modificación; §3.3 muestra ambos diagramas.)*
- **No** promete paridad completa con AWS. La matriz nació *No evaluada* el 2026-08-15;
  §7 distingue la evidencia local obtenida después de la validación pendiente en AWS.

---

## 3. Las tres vistas de la arquitectura

El proyecto pasa a tener **tres** vistas, no dos. No son tres arquitecturas: son tres
materializaciones de la misma arquitectura lógica.

### 3.1 Modo A — Entorno local de desarrollo de aplicación

Es el entorno vigente desde `Task/003`. **No se elimina, no se sustituye y no se degrada.**

```mermaid
flowchart TD
    NAV["Navegador"] --> RP["Reverse proxy local<br/>Traefik v3 · Task/007"]
    RP --> FE["Frontend<br/>React + Vite"]
    RP --> BE["Backend<br/>FastAPI (proceso ASGI)"]
    BE --> PG[("PostgreSQL<br/>Docker")]
    BE --> MINIO[("MinIO<br/>API S3")]
    PORT["Portainer CE<br/>supervisión"] -.observa.-> BE
    PORT -.observa.-> PG
    PORT -.observa.-> MINIO
```

**Para qué sirve:** desarrollo rápido, TDD del backend
([BACKEND_TESTING_STRATEGY](../project-management/BACKEND_TESTING_STRATEGY.md)), lógica de
negocio, integración ordinaria. Es donde se pasa la mayor parte del tiempo.

**Qué NO hace:** no enseña AWS, no valida Terraform, no ejercita IAM ni el empaquetado
Lambda.

### 3.2 Modo B — AWS Local Parity Lab

Es el laboratorio implementado en Task/025, originalmente propuesto por este documento. Se levanta cuando hace falta trabajar
infraestructura; **no** es el entorno de trabajo diario.

```mermaid
flowchart TD
    TF["Terraform<br/>provider oficial hashicorp/aws"] -->|"endpoint local"| FLOCI["Floci<br/>emulador AWS local · :4566"]
    FLOCI --> APIGW["API Gateway v2<br/>HTTP API"]
    APIGW --> LMB["Lambda<br/>contenedor Docker"]
    LMB --> APP["FastAPI<br/>mismo código del backend"]
    LMB --> S3[("S3")]
    LMB --> SSM[("SSM<br/>Parameter Store")]
    LMB --> CWL[("CloudWatch Logs")]
    IAM["IAM<br/>roles y políticas"] -.-> LMB
    CLI["AWS CLI / boto3<br/>--endpoint-url"] --> FLOCI
```

**Para qué sirve:** aprender AWS y Terraform, validar la IaC de verdad, ejercitar
`plan`/`apply`/`destroy`, provocar *drift* controlado y observar la reconciliación, probar
el artefacto Lambda, y hacerlo todo **sin cuenta AWS y sin costo**.

**Qué NO hace:** no reemplaza al Modo A y **no es la autoridad final** sobre el
comportamiento de AWS.

### 3.3 Modo C — AWS real (arquitectura objetivo de producción)

Es la arquitectura que ya está acordada. **La representación canónica vigente es el
diagrama Mermaid de este apartado**, que incorpora
[ADR-007](../adr/ADR-007-production-postgresql-on-vps.md) (**Aceptada** el 2026-08-15).

> **Sobre el diagrama versionado.**
> [`images/Infraestructura.png`](../../images/Infraestructura.png) es la **vista visual
> vigente** de la arquitectura objetivo, actualizada manualmente por el usuario. **No se
> modifica, no se regenera, no se mueve y no se reemplaza** desde este proyecto. Su
> contraparte **textual** —la que hay que leer para razonar sin analizar la imagen— es
> [target-production-architecture.md](target-production-architecture.md); para la capa de
> datos, [production-postgresql-vps.md](production-postgresql-vps.md) §3.
>
> *Hasta `Task/006.2` (2026-08-23) esta nota decía que la PNG representaba «la
> arquitectura objetivo inicial, anterior a `Task/005.3`» y se conservaba como registro
> histórico. Fue cierto hasta que el usuario la actualizó en el commit `d08fe27`; dejó de
> serlo entonces. `Task/006.2` corrigió `overview.md` y el `README.md`, pero no esta nota
> ni la de `production-postgresql-vps.md`: el residual se corrige en `Task/024`.*

Floci **no sustituye** ninguna de las dos: añade la vista del Modo B, que es un
*laboratorio*, no un destino.

> **Enmienda de `Task/028.2`, aprobada el 2026-09-27.** Con
> [ADR-010](../adr/ADR-010-production-postgresql-on-rds.md), el Modo C es el siguiente; el
> diagrama de después es **historia**, vigente hasta el 2026-09-27. La PNG diverge en la capa de
> datos hasta que el usuario la actualice
> ([target-production-architecture.md](target-production-architecture.md) §2).
>
> ```mermaid
> flowchart TD
>     NAV["Navegador"] --> CF["Cloudflare DNS"]
>     CF --> PAGES["Cloudflare Pages<br/>React estático"]
>     CF --> AGW["API Gateway HTTP API"]
>     AGW --> LMB["AWS Lambda<br/>FastAPI · en VPC"]
>     LMB -->|"TLS verificado · SG a SG"| DB[("RDS for PostgreSQL<br/>privado · ADR-010")]
>     LMB --> S3[("Amazon S3")]
>     LMB --> SSM[("SSM Parameter Store")]
>     LMB --> CW[("CloudWatch<br/>retención limitada")]
>     TFC["Terraform"] -.provisiona.-> AGW
>     GHA["GitHub Actions<br/>OIDC"] -.despliega.-> LMB
> ```

```mermaid
flowchart TD
    NAV["Navegador"] --> CF["Cloudflare DNS"]
    CF --> PAGES["Cloudflare Pages<br/>React estático"]
    CF --> AGW["API Gateway HTTP API"]
    AGW --> LMB["AWS Lambda<br/>FastAPI"]
    LMB -->|"TLS"| PGB["PgBouncer<br/>VPS externo · ADR-007"]
    PGB --> DB[("PostgreSQL<br/>autogestionado · fuera de AWS")]
    LMB --> S3[("Amazon S3")]
    LMB --> SSM[("SSM Parameter Store")]
    LMB --> CW[("CloudWatch<br/>retención limitada")]
    TFC["Terraform"] -.provisiona.-> AGW
    GHA["GitHub Actions<br/>OIDC"] -.despliega.-> LMB
```

### 3.4 Relación entre los tres modos

| | Modo A — Desarrollo | Modo B — Parity Lab | Modo C — AWS real |
| --- | --- | --- | --- |
| **Orquestación** | Docker Compose | Floci + Terraform | Terraform |
| **Entrada HTTP** | Traefik v3 | API Gateway v2 emulado | API Gateway HTTP API |
| **Cómputo** | Proceso ASGI / contenedor | Lambda emulada (Docker) | AWS Lambda |
| **Objetos** | MinIO | S3 emulado | Amazon S3 |
| **Configuración** | `.env` | SSM emulado | SSM Parameter Store |
| **Base de datos** | PostgreSQL Docker | Local cuando la prueba lo requiera; **no se emula** (§8) | **PgBouncer → PostgreSQL en VPS externo**, fuera de AWS. *(Enmienda `Task/028.2`: **RDS privado** en AWS; en el Modo B, **No evaluado**, §8.4)* |
| **Costo** | 0 | 0 | Variable, con presupuesto |
| **Autoridad sobre el comportamiento** | Ninguna sobre la nube | **Ninguna sobre AWS** | **Final** |
| **Se usa cuando** | Se desarrolla el producto | Se desarrolla o se aprende la infraestructura | Se despliega de verdad |

Regla: **AWS real es siempre la autoridad final.** Un comportamiento observado en Floci es
una hipótesis hasta que la ETAPA 10 lo confirma.

En el Modo A, Task032 I11 fija el PostgreSQL local por digest del OCI verificado
y documenta el arranque del blog con Portainer en pausa. La reproducción y el
ensayo de Compose corresponden al desarrollo local. RDS privado y el ciclo
Floci conservan sus propias evidencias y pendientes.
[PostgreSQL local](../../docker/postgres/README.md) ·
[Iteración 11](../task-reports/TASK-032-report.md#15-iteración-11--adopción-postgresql-y-pausa-portainer-2026-11-24).

---

## 4. Portabilidad de Terraform

### 4.1 El principio

> **Una sola definición de infraestructura. Un solo grafo de recursos. La diferencia entre
> local y nube vive en la configuración, no en el diseño.**

Lo que **no** queremos:

```
terraform/
  local/     ← recursos inventados para Floci
  aws/       ← otra infraestructura distinta para AWS
```

Eso son dos infraestructuras que divergen en cuanto una cambia, y la validación local deja
de significar nada.

Lo que **sí** queremos, conceptualmente:

```
terraform/
  modules/          ← módulos compartidos por ambos destinos
  main.tf
  providers.tf
  variables.tf
  outputs.tf
  environments/
    local/          ← configuración del destino local
    production/     ← configuración del destino AWS real
```

> La estructura concreta la fija `Task/025`. Aquí se fija el **principio**, no el árbol de
> archivos. **En `Task/005.2` no se crea ningún archivo `.tf`.**

### 4.1.1 Enmienda de `Task/030` — qué prohíbe exactamente el principio

> **Vigente** desde el 2026-09-28, autorizada como `Task/030 H-030-4-root-medios`.
> **No debilita la regla: la hace precisa.** Lo que el principio prohíbe es la
> **divergencia**, no la separación de *state ownership*.

El texto de §4.1 —«un solo grafo de recursos»— se leyó al principio como «un solo **root**
de Terraform», y `Task/025` lo materializó así: un único root con todo el grafo de
aplicación y un único state. Esa lectura resultó **demasiado estrecha**, y `Task/030` la
encontró al intentar desplegar solo el bucket de medios: con un root monolítico, planificar
el almacenamiento arrastraba Lambda, API Gateway, SSM y CloudWatch, que pertenecen a
`Task/031`–`Task/033`, y la única vía que ofrece Terraform para evitarlo —`-target`— está
prohibida por los runbooks.

La regla queda redactada así, y estas seis frases son las que se aplican:

1. **Una sola definición** de cada recurso y de cada módulo. Nada se copia ni se reimplementa.
2. **La misma topología de roots en local y en AWS real.** Está prohibido que un componente
   viva dentro del grafo de aplicación en un destino y en un root aparte en el otro: eso es
   exactamente la divergencia que la regla existe para impedir.
3. **Varios roots son legítimos** cuando representan *lifecycles* y *state ownership*
   distintos. Lo ilegítimo es duplicar definiciones o bifurcar el diseño por destino.
4. **Ningún recurso queda administrado por dos states.** Cada recurso tiene exactamente un
   root propietario.
5. **El almacenamiento es el primer *lifecycle* extraído.** El bucket de medios es
   persistente: sobrevive a cada despliegue de la función, de la API y de los parámetros, y
   su destrucción accidental pierde datos que ningún `apply` reconstruye. Compartir state con
   recursos que se recrean en cada ciclo acoplaba dos ciclos de vida ajenos.
6. **El grafo de aplicación consume lo que no administra por contrato explícito.** Recibe
   `nombre_del_bucket_de_medios` y `arn_del_bucket_de_medios` como variables. **No** se usa
   `terraform_remote_state`: acoplaría un root a la ubicación y al formato del state del otro
   y le exigiría permiso de lectura sobre él, cuando dos variables resuelven la dependencia
   sin ninguna de esas dos cosas.

Estructura resultante, con **un solo** módulo de almacenamiento compartido:

```
terraform/                       ← root de APLICACION (state propio)
  modulos/almacenamiento/        ← definicion UNICA del bucket de medios
  modulos/{identidad,computo,api_http,parametros,registro}/
  main.tf                        ← NO instancia almacenamiento
terraform-medios/                ← root de ALMACENAMIENTO (state propio)
  main.tf                        ← source = ../terraform/modulos/almacenamiento
  entornos/{local,produccion}/
```

El módulo sigue viviendo bajo `terraform/` por continuidad con `Task/025`; que esté ahí
**no** lo instancia. Terraform solo crea los módulos que un root llama, y el root de
aplicación ya no lo llama: su manifiesto de módulos, tras un `init` limpio, lista
`api_http`, `computo`, `identidad`, `parametros` y `registro`, y **no** `almacenamiento`.

**Historia que no se reescribe.** `Task/025` decidió deliberadamente un único root y un
único state, y su razonamiento era correcto para lo que entonces existía: evitar dos IaC
divergentes. Esa decisión, su `main.tf` original y su reporte se conservan intactos. Lo que
cambia es el alcance de la regla, no el juicio de quien la escribió.

**R-26 no se relaja.** Sigue vigilando lo mismo: acumular condicionales por entorno hasta
tener dos IaC disfrazadas de una. Separar *state ownership* no introduce ningún condicional
por destino —los dos roots existen en los dos destinos, con los mismos módulos— y por tanto
no es lo que R-26 vigila.

#### 4.1.1.1 Segundo *lifecycle* extraído — red y base de datos (`Task/031`)

> **Vigente** — aprobada con `Task/031` el 2026-10-21; diseño aprobado en
> `H-031-1` (DH-1, 2026-10-03).

La red privada y RDS pasan a un root propio, **`terraform-datos`**, con su propio state
(`application/data/terraform.tfstate`). Aplica exactamente la misma regla que a medios: son
infraestructura **persistente** —la base lleva *deletion protection* y sus datos no los
reconstruye ningún `apply`—, y planearlas dentro del grafo de aplicación arrastraría la
Lambda y la API de `Task/032`/`Task/033`, con `-target` prohibido. Es la enmienda a §12.2 del
[paquete de decisiones de `Task/029`](production-postgresql-rds-decisions.md#12-contratos-de-terraform-que-task031-implementará),
que preveía añadir los módulos a `terraform/main.tf` antes de que existiera esta sección.

```
terraform/modulos/red/             <- definicion UNICA de la red privada
terraform/modulos/base_de_datos/   <- definicion UNICA de RDS y su custodia
terraform-medios/                  <- root de ALMACENAMIENTO (1.º al crear)
terraform-datos/                   <- root de DATOS (2.º): recibe el ARN de medios por variable
terraform/                         <- root de APLICACION (3.º): no administra red ni RDS
```

Las seis frases de §4.1.1 se cumplen sin excepción: una sola definición, la misma topología
en el laboratorio —que orquesta ahora los **tres** roots— y en AWS real, ningún recurso en dos
states —el lanzador lo comprueba sobre los states reales—, contrato solo por variables y
salidas, sin `terraform_remote_state`. **R-26 tampoco se relaja aquí**: la diferencia del
laboratorio es de valores (`proteccion_contra_borrado = false`, ID de zona del emulador), no
de módulos, y el root rechaza esos valores fuera del laboratorio.

H-031-1A fija **21 recursos** en datos: el SG por omisión no se gestiona ni usa. RDS lleva
solo `sg-rds`; Task/032 debe adjuntar `sg-lambda` y H-031-5, `sg-admin`, explícitamente.
El endpoint S3 Gateway no lleva SG ni `subnet_ids`. **Historia:** un primer ciclo de
H-031-1A quedó **rechazado**: el segundo plan mostró `domain_dns_ips: null → []` en
`resource_drift`, sin declaración previa, y la guarda solo inspeccionaba `resource_changes`
([punto de detención](../task-reports/TASK-031-report.md#145-ciclo-final-y-punto-de-detención)).
No se amplió ninguna tolerancia en ese momento: primero se diagnosticó. La causa es la
**representación del SDKv2 del provider** —el apply conserva el `null` planificado y el
refresh devuelve la lista vacía que Read escribe en toda instancia sin AD—, **no** el
emulador, así que **no es una diferencia de paridad** y se espera también en AWS, donde el
gate productivo la rechaza y rige DN-2. Desde entonces el verificador del laboratorio juzga
`resource_drift` con una lista **cerrada** por dirección, acciones, atributos exactos y forma
de la transición ([reporte §15](../task-reports/TASK-031-report.md#15-h-031-1a--resolución-del-bloqueo-de-domain_dns_ips-2026-10-03)).

#### 4.1.1.2 Separación de Lambda y API — Task032

**2026-11-04 — DH-032-1 autorizada para implementación offline.** Task032 extrae
`api_http` del root de aplicación a **`terraform-api`**, que llama al módulo original
`terraform/modulos/api_http`. La definición de sus recursos no se duplica. La topología
de cuatro roots es idéntica en laboratorio y producción; no introduce condiciones por
entorno ni necesita `-target` o `terraform_remote_state`.

| Orden de creación / reconciliación | Root | Ownership y contrato |
| --- | --- | --- |
| 1 | `terraform-medios` | Bucket de medios; publica su nombre y ARN |
| 2 | `terraform-datos` | Red, RDS y recursos de datos existentes; consume el ARN del bucket |
| 3 | `terraform` | Lambda de aplicación, rol, logs y parámetros de configuración; consume medios y publica nombre, invoke ARN y timeout de Lambda |
| 4 | `terraform-api` | HTTP API, integración, rutas, stage y permiso de invocación; desde `Task/033`, también el registro de acceso y dos alarmas; desde `Task/034`, el tópico de su aviso. Recibe el contrato público de Lambda por variables explícitas |

La destrucción recorre **API → aplicación → datos → medios**. Cada root conserva su
propio backend, plan y state; cada recurso tiene un solo propietario. Los comandos de
validación, rollback y recuperación deben respetar los mismos límites. El rollback de
un artefacto actualiza aplicación y conserva API en modo lectura.

Un state anterior de aplicación que todavía administre API o su permiso de invocación
**se rechaza**: se conserva para revisión, sin borrado, importación ni migración automática.
Las topologías de dos y tres roots descritas antes son las de sus iteraciones históricas.
Los ensayos nuevos de Task032 usan estados y backends aislados; no reutilizan esos estados
ni modifican la custodia productiva de Task031.

La separación permite planificar Lambda sin recursos de API Gateway y comprobar una
invocación directa antes de crear API en el ensayo local. Validar después el camino HTTP
existente es regresión del laboratorio de esta separación; **no inicia Task033 ni autoriza
desplegar API en AWS**. DH-032-2 sigue pendiente: no cambia D-23 ni incorpora un lector SSM.
Estado y evidencia del ciclo de cuatro roots en [§7.1](#71-evidencia-de-task032--dh-032-1),
la [ficha](../tasks/TASK-032-deploy-aws-lambda.md), el
[diseño](task032-lambda-design.md) y el [reporte](../task-reports/TASK-032-report.md).

### 4.2 La aplicación no depende de Floci

Regla dura, sin excepciones:

- El backend habla con **AWS SDK / boto3**, nunca con una API propia de Floci.
- Las herramientas usan **AWS CLI** y el **provider oficial `hashicorp/aws`** de Terraform.
- Floci es un **destino** de esas interfaces estándar, igual que AWS lo es.
- El acceso a objetos sigue pasando por la interfaz `ObjectStorage` (`Task/010`), como ya
  establece [software-architecture.md](software-architecture.md).

Si algo solo funciona hablando con Floci de una forma que AWS no entiende, ese algo está
mal diseñado y no entra en el proyecto.

### 4.3 No se promete «cero cambios»

Decir *«solo hay que cambiar un `tfvars`»* es una aspiración demasiado estricta y sería
falso comprometerse con ella. El backend de estado, por ejemplo, **no se configura con
variables**: se configura en `terraform init`.

La meta correcta, y la que este documento adopta, es:

> **No cambiar el diseño esencial ni duplicar el grafo principal de recursos Terraform al
> pasar de Floci a AWS.**

### 4.4 Diferencias legítimas y dónde se confinan

| # | Diferencia | Dónde vive | Estado |
| --- | --- | --- | --- |
| 1 | Endpoints del provider (bloque `endpoints`) | `providers.tf` + variable de entorno | Legítima |
| 2 | Flags locales del provider (`skip_credentials_validation`, `skip_metadata_api_check`, `skip_requesting_account_id`, `s3_use_path_style`) | `providers.tf`, condicionadas por entorno | Legítima |
| 3 | Credenciales: ficticias en local · OIDC/SSO real en AWS | Fuera de Git, siempre | Legítima |
| 4 | **Backend de estado de Terraform** | `terraform init -backend-config=...` | Legítima — **D-06 resuelta** por Task/025 (2026-09-14) |
| 5 | Región | `tfvars` | Legítima |
| 6 | Nombres y prefijos por ambiente | `tfvars` | Legítima |
| 7 | Dominios y DNS | Solo existen en AWS real (`Task/035`) | Legítima |
| 8 | Capacidad: memoria, timeout, concurrencia, retención | `tfvars` (**D-11**, **D-12**) | Legítima |
| 9 | Recursos sin fidelidad suficiente en Floci | Aislados y anotados en la matriz de §7 | Legítima, **con registro obligatorio** |
| 10 | Restricciones propias de AWS (cuotas, límites de cuenta, validaciones del servicio) | Se descubren en ETAPA 10 | Legítima |

Cualquier diferencia que **no** encaje en esta tabla es una señal de que se están creando
dos infraestructuras. Se trata como defecto de diseño, no como configuración.

### 4.5 Backend de estado — D-06 resuelta

**Aceptada con Task/025 el 2026-09-14.** El tipo de backend no cambia con un `tfvars`
ni con `-backend-config`: el lanzador genera únicamente `backend.generado.tf`, ignorado
por Git, antes de `init`. El grafo de recursos sigue siendo fuente versionada común.

En local se usa backend `local`, fuera de Git y del emulador, con cerrojo de una sola
escritora. Para AWS, la decisión es S3 privado dedicado con `use_lockfile=true`, sin
DynamoDB nueva y con bootstrap separado; esa decisión no crea el bucket ni autoriza
operaciones cloud. Detalle en [D-06](open-decisions.md) y
[reporte Task/025 §4.3](../task-reports/TASK-025-report.md#43-d-06--el-backend-de-estado).

La propuesta conceptual de Task/005.2 (2026-08-15) dejaba D-06 abierta y mostraba rutas
ilustrativas `environments/local/backend.hcl`; esas rutas no son comandos vigentes del
lanzador implementado.

---

## 5. Floci — verificación en fuentes oficiales

### 5.1 Alcance y método de la verificación

| Campo | Valor |
| --- | --- |
| **Fecha de verificación** | **2026-08-15** |
| **Fuentes** | Únicamente el repositorio y la documentación oficiales |
| **Repositorio** | `https://github.com/floci-io/floci` |
| **Sitio de documentación** | `https://floci.io/floci/` |
| **Documentos consultados** | `README.md`, `docs/services/*`, `docs/configuration/*`, `CHANGELOG.md`, `docker-compose.yml`, `compatibility-tests/compat-terraform/*`, listado de *releases* |
| **Fuentes de terceros** | **Ninguna.** No se usaron blogs, artículos ni comparativas |
| **Licencia** | MIT |
| **Ejecución de Floci** | **Ninguna.** No se instaló, no se descargó imagen y no se levantó ningún contenedor |

### 5.2 Estado del proyecto observado

| Dato | Valor observado el 2026-08-15 |
| --- | --- |
| Descripción oficial | *«Light, fluffy, and always free — The AWS Local Emulator alternative»* |
| Creación del repositorio | 2026-02-18 |
| Última *release* estable | **1.6.0**, publicada el 2026-08-06 |
| Cadencia de *releases* observada | Publicaciones cada **3–4 días** en los meses previos (1.5.16 → 1.6.0) |
| Páginas de servicio en `docs/services/` | **74**, sin contar `index.md` |
| Puerto por omisión | **4566** (mismo que LocalStack; migración documentada) |
| Imágenes publicadas | `floci/floci:latest`, `:latest-compat` (incluye AWS CLI y boto3), `:x.y.z` fijada, `:nightly` |
| Modos de almacenamiento | `memory` (por omisión), `persistent`, `hybrid`, `wal` — vía `FLOCI_STORAGE_MODE` |
| IaC declarada como compatible | Terraform, OpenTofu y AWS CDK, con suites de compatibilidad versionadas |

### 5.3 Configuración estándar del cliente

Verificada en el README y en `compatibility-tests/compat-terraform/run.sh`:

```bash
export AWS_ENDPOINT_URL=http://localhost:4566
export AWS_DEFAULT_REGION=us-east-1
export AWS_ACCESS_KEY_ID=test
export AWS_SECRET_ACCESS_KEY=test
```

Y el `provider "aws"` de la suite oficial de compatibilidad Terraform usa el provider
**oficial** `hashicorp/aws ~> 6.0` con un bloque `endpoints` y los flags
`skip_credentials_validation`, `skip_metadata_api_check`, `skip_requesting_account_id` y
`s3_use_path_style`. Es exactamente el patrón de portabilidad descrito en §4: **mismos
recursos, distinto destino.**

### 5.4 Regla de versión — nunca `latest`

Floci evoluciona muy rápido: la cadencia observada es de una *release* cada pocos días.
Por eso la estrategia estableció el 2026-08-15 la siguiente regla de selección
—aplicada después en Task/025 y en el addendum de Task/027.1, con evidencia en §7—:

> Cuando llegue la tarea de implementación (`Task/025`), se seleccionará una **release
> estable concreta**, se verificará su compatibilidad con los servicios que el proyecto
> necesita, y se fijará explícitamente. **`latest` y `nightly` nunca son la versión
> reproducible del proyecto.**

Esta regla es coherente con **R-10** y **R-15**, ya vigentes: las etiquetas móviles
envejecen y hacen irreproducible el entorno.

---

## 6. Capacidades que interesan a este proyecto

Todo lo siguiente procede de la documentación oficial consultada el **2026-08-15**.
**En aquella fecha aún no se había probado en este proyecto.** Estas capacidades son
la investigación histórica de la 1.6.0; la evidencia ejecutada posterior está en §7.
El vocabulario es deliberadamente
prudente: *soporte declarado*, *emulado*, *paridad parcial*, *requiere validación en AWS
real*. En ningún punto se afirma que algo sea «idéntico a AWS».

### 6.1 API Gateway v2 (HTTP API)

| Campo | Detalle |
| --- | --- |
| **Soporte declarado** | v1 REST, **v2 HTTP API** y v2 WebSocket |
| **Mecanismo** | Implementación propia del plano de control y del plano de datos |
| **Qué necesitamos** | HTTP API, rutas, integración `AWS_PROXY` hacia Lambda, formato de *payload* 2.0 y *stages*. El CORS que figuraba aquí lo aplica solo el backend (`Task/033`, DH-033-3) |
| **Declarado disponible** | `AWS_PROXY` descrito como completamente implementado; `HTTP_PROXY` y `MOCK` en v2; autorizadores `REQUEST`; URL local `http://{apiId}.execute-api.localhost.floci.io:4566/{stage}/{path}`; el tag `floci:override-id` permite fijar identificadores estables |
| **Declarado ausente** | Dominios personalizados, VPC Links y certificados de cliente |
| **Riesgo de diferencia** | **Alto en red y DNS.** El direccionamiento local depende de un dominio comodín resuelto por un DNS embebido; AWS usa `execute-api` real con TLS gestionado. Sin dominios personalizados, `Task/035` no tiene ensayo local posible |
| **Quién lo valida de verdad** | `Task/025` (local) · **`Task/033` (AWS real)** |

### 6.2 Lambda

| Campo | Detalle |
| --- | --- |
| **Soporte declarado** | Sí, con ejecución en **contenedores Docker reales** basados en las imágenes oficiales de runtime de AWS Lambda |
| **Mecanismo** | Floci lanza contenedores; **requiere el socket de Docker montado** (`/var/run/docker.sock`) |
| **Qué necesitamos** | Empaquetado **ZIP** (ADR-003 excluye ECR), invocación síncrona, rol de ejecución, variables de entorno, memoria y timeout |
| **Declarado disponible** | Tipos de paquete ZIP e imagen; invocación síncrona y asíncrona; *function URLs*; versiones, alias, políticas de recurso, tags; concurrencia reservada; *event source mappings* (SQS, Kinesis, DynamoDB Streams); recarga en caliente para desarrollo |
| **Declarado ausente** | **Layers** (operaciones devuelven listas vacías), concurrencia aprovisionada, *response streaming*, *code signing* y *account settings* |
| **Riesgo de diferencia** | **Medio-alto.** El contenedor local no reproduce el arranque en frío real de AWS, ni sus límites de cuenta, ni su comportamiento de reciclado de entornos de ejecución. Las mediciones de latencia hechas en Floci **no son válidas** para dimensionar la Lambda |
| **Quién lo valida de verdad** | `Task/023`, `Task/024` (artefacto) · `Task/025` (despliegue local) · **`Task/032` (AWS real)** |

### 6.3 Amazon S3

| Campo | Detalle |
| --- | --- |
| **Soporte declarado** | Amplio |
| **Mecanismo** | Implementación propia, con almacenamiento según `FLOCI_STORAGE_MODE` |
| **Qué necesitamos** | Bucket privado, CORS, política de bucket, **URLs prefirmadas**, *lifecycle*, versionado |
| **Declarado disponible** | Multipart, versionado, tags, políticas, CORS, *lifecycle*, ACL, cifrado, *object lock*, *website hosting*, **URLs prefirmadas**, S3 Select, lecturas por rango; direccionamiento *path-style* y *virtual-hosted* |
| **Declarado ausente** | Replicación, *access logging*, *request payment*, *intelligent-tiering*, *inventory* y configuraciones de métricas. `RestoreObject` aceptado pero *stub* |
| **Riesgo de diferencia** | **Bajo-medio.** Es el servicio con paridad esperable más alta —el proyecto ya usa MinIO con la misma API—. Las diferencias probables están en el direccionamiento (DNS comodín dentro de Docker) y en el **bloqueo de acceso público a nivel de cuenta**, que es un control de AWS, no un rasgo del protocolo |
| **Quién lo valida de verdad** | `Task/010` (contrato) · `Task/025` (local) · **`Task/030` (AWS real)** |

### 6.4 SSM Parameter Store

| Campo | Detalle |
| --- | --- |
| **Soporte declarado** | Sí |
| **Mecanismo** | Implementación propia |
| **Qué necesitamos** | `String` y `SecureString`, lectura por ruta desde la Lambda, versionado |
| **Declarado disponible** | `PutParameter`, `GetParameter`, `GetParameters`, `GetParametersByPath`, versionado con historial, etiquetas de versión, tags, y los tres tipos de parámetro |
| **Declarado ausente / degradado** | **`SecureString` conserva el tipo pero el valor NO se cifra en reposo.** No hay protección equivalente a KMS |
| **Riesgo de diferencia** | **Alto en seguridad, bajo en funcionalidad.** El código no notará la diferencia; la protección real sí. Consecuencia operativa directa: **nunca se guarda un secreto real en el SSM emulado** (§9) |
| **Quién lo valida de verdad** | `Task/025` (local) · **`Task/031` (AWS real)** |

### 6.5 IAM

| Campo | Detalle |
| --- | --- |
| **Soporte declarado** | API de gestión amplia: usuarios, grupos, roles, políticas gestionadas y en línea, *attachments*, perfiles de instancia, claves de acceso, proveedores OIDC, simulación de políticas |
| **Mecanismo** | Implementación propia. Catálogo de ~50 políticas gestionadas de AWS pre-cargadas, **todas con comodines permisivos** |
| **Qué necesitamos** | Rol de ejecución de la Lambda con **mínimo privilegio**, y el rol OIDC de GitHub Actions (`Task/028`) |
| **Declarado disponible** | Creación y gestión de roles, políticas de confianza, adjuntar políticas, tags |
| **Declarado ausente / degradado** | **La aplicación de políticas está DESACTIVADA por omisión.** La documentación oficial es explícita: por defecto se aceptan cualesquiera credenciales y **todas las peticiones pasan, independientemente de las políticas adjuntas**. Existe un modo opcional de *enforcement* que evalúa políticas con las reglas de precedencia de AWS, pero con exenciones (la clave `test`, credenciales desconocidas, peticiones no autenticadas y acciones no mapeadas) |
| **Riesgo de diferencia** | **El más alto de todos.** Una política IAM puede aplicarse con éxito en local y **no significar nada**. Un rol con permisos insuficientes funcionará en el laboratorio y fallará en AWS. Lo contrario también: un rol excesivamente permisivo pasará desapercibido |
| **Regla derivada** | El laboratorio valida que las políticas **se crean y se adjuntan**, no que **autorizan correctamente**. La verificación de mínimo privilegio es **AWS-only** |
| **Quién lo valida de verdad** | Task/025 creación; Task/028 federación sin políticas de recursos; Task/032 autorización del rol Lambda; Task/038 y Task/039 permisos mínimos de despliegue; Task/040 integral |

### 6.6 CloudWatch Logs

| Campo | Detalle |
| --- | --- |
| **Soporte declarado** | Sí |
| **Qué necesitamos** | Grupo de logs de la Lambda, **retención explícita** (nunca infinita), lectura para diagnóstico |
| **Declarado disponible** | Grupos y flujos, `PutLogEvents`, `GetLogEvents`, retención, tags, `FilterLogEvents` y un subconjunto de Logs Insights (`fields`, `filter`, `sort`, `dedup`, `limit`) |
| **Declarado ausente / degradado** | Los **filtros de suscripción se almacenan pero NO se entregan** al destino (Lambda, Kinesis, Firehose no están conectados). Logs Insights **degrada en silencio**: la sintaxis no soportada no falla, y un filtro compuesto con `and`/`or` conserva solo la primera condición, devolviendo resultados vacíos sin avisar |
| **Riesgo de diferencia** | **Medio.** La degradación silenciosa de Insights es peligrosa para una tarea de diagnóstico: una consulta puede parecer correcta y estar mintiendo |
| **Quién lo valida de verdad** | `Task/017` (formato de log) · `Task/025` (local) · **`Task/031` (AWS real)** |

### 6.7 CloudWatch Metrics y alarmas

| Campo | Detalle |
| --- | --- |
| **Soporte declarado** | Parcial |
| **Qué necesitamos** | Alarmas mínimas de error y de costo (`Task/031`, `Task/041`) |
| **Declarado disponible** | `PutMetricData`, listado y consulta de métricas, `GetMetricStatistics` / `GetMetricData` con expresiones; alarmas: creación, listado, borrado y **cambio manual de estado** vía `SetAlarmState` |
| **Declarado ausente / degradado** | No hay evidencia oficial de un **motor de evaluación** que dispare alarmas por sí mismo a partir de las métricas: el estado se fija manualmente. Los *dashboards* no aparecen documentados |
| **Riesgo de diferencia** | **Alto para el propósito real de las alarmas.** El laboratorio puede validar que la alarma **existe y está bien definida**, no que **se dispara cuando debe** |
| **Quién lo valida de verdad** | **`Task/031` y `Task/041` (AWS real)** — y las alarmas de presupuesto de `Task/027` son **AWS-only** por naturaleza |

### 6.8 Terraform, AWS CLI y SDK

| Campo | Detalle |
| --- | --- |
| **Terraform** | Compatibilidad declarada y **verificada por una suite versionada en el repositorio** (`compatibility-tests/compat-terraform`), que usa el provider oficial `hashicorp/aws ~> 6.0` y un backend `s3` local con bloqueo en DynamoDB |
| **Cobertura observada de esa suite** | S3 (bucket y versionado), SQS, SNS, DynamoDB, **IAM** (roles, políticas, *attachments*, catálogo gestionado, tags), **SSM** (`String` y `SecureString`), Secrets Manager, RDS PostgreSQL, Cognito, **alarma métrica de CloudWatch**, VPC/EC2, Route53, Firehose, Application Auto Scaling y SES |
| **Hueco observado — importante** | La suite oficial de compatibilidad Terraform **no incluye** `aws_lambda_function`, **ni** recursos `aws_apigatewayv2_*`, **ni** `aws_cloudwatch_log_group`. Es decir: **el camino crítico exacto de este proyecto —API Gateway v2 → Lambda → CloudWatch Logs, definido con Terraform— no está cubierto por la suite oficial.** Los servicios están documentados individualmente; su combinación con Terraform no está demostrada por el proyecto upstream |
| **Consecuencia** | Esa combinación es **precisamente** lo que `Task/025` tiene que demostrar. Si no se logra, se documenta como limitación y esos recursos pasan a *AWS-only* en la matriz — no se inventa un sustituto local |
| **AWS CLI / boto3 / SDK** | Compatibilidad declarada mediante `AWS_ENDPOINT_URL` o `--endpoint-url`. Existen suites `sdk-test-awscli`, `sdk-test-python`, `sdk-test-node`, `sdk-test-go` y `sdk-test-java` en el repositorio. La imagen `:latest-compat` incluye AWS CLI y boto3 |
| **Riesgo de diferencia** | Bajo para la mecánica de invocación; el riesgo real está en el comportamiento del servicio, no en el cliente |

### 6.9 RDS PostgreSQL — **no se utilizará**

> **Hallazgo histórico, conservado.** Lo verificado el 2026-08-15 sigue siendo cierto y no se
> borra. Lo que cambió es el **destino elegido**, no el hallazgo.

| Campo | Detalle |
| --- | --- |
| **Soporte declarado** | Sí, con **motores reales**: contenedores Docker `postgres:16-alpine`, `mysql:8.0` y `mariadb:11`, expuestos por un rango de puertos proxy (7001–7099) |
| **Declarado disponible** | Instancias y clústeres, grupos de subred y de parámetros, listado de *snapshots*, *DB proxies* con esquema de autenticación IAM, tags |
| **Declarado ausente / degradado** | El plano de datos de **DB Proxy** es solo metadatos de plano de control: sin *pooling* real, *timeouts*, TLS ni *session pinning* |
| **Postura del proyecto** | **RDS no es el destino de producción.** [ADR-007](../adr/ADR-007-production-postgresql-on-vps.md) sitúa PostgreSQL en un **VPS externo**. Por tanto **no se emula RDS**, `Task/025` **no crea recursos RDS** y este apartado queda como registro de investigación. Ver §8 |
| **Enmienda (`Task/028.2`)** | [ADR-010](../adr/ADR-010-production-postgresql-on-rds.md) —Aceptada— fija RDS privado, **por créditos AWS y prioridad de aprendizaje, no por este soporte declarado**. Estos hallazgos pasan a ser la **hipótesis de partida** de `Task/031`: qué recursos RDS y de red acepta el emulador se **comprueba**, no se supone. El DB Proxy emulado **no sirve** para evaluar *pooling*, TLS ni *pinning* (**D-12**). Ver §8.4 |
| **Comprobado en `Task/031` (H-031-1, 2026-10-03)** | Floci **2.1.0** declara `floci.services.rds.default-postgres-image` —por omisión `postgres:16-alpine`, **por etiqueta**— y `floci.services.rds.mock`. El laboratorio usa **`FLOCI_SERVICES_RDS_MOCK=true`**: plano de control sin motor, sin descargas fuera del perímetro y sin imagen sin digest. Lo que el emulador acepta y lo que no devuelve está en la matriz (§7). **Ningún resultado del plano de datos de RDS sale del laboratorio** |

---

## 7. Matriz de paridad

**Historia de Task032, iteración offline (2026-10-26/27 local):** el módulo `computo` incorpora
validaciones del contrato del artefacto y capacidad; el ZIP incorpora la CA regional con
pin y controles negativos. Son controles de configuración/artefacto, **no evidencia de
TLS, IAM, VPC ni rendimiento en AWS**. La topología actual de tres roots no se modifica;
su separación de API se presenta como [propuesta pendiente](task032-lambda-design.md).
Los resultados y las pruebas todavía pendientes figuran en el
[reporte de Task032](../task-reports/TASK-032-report.md). No se reclasifica ningún recurso
como validado en AWS por estas comprobaciones. Los 890 casos pendientes de PostgreSQL y
MinIO aprobaron en servicios locales efímeros; no son evidencia de Lambda→RDS/S3 en AWS
ni un ciclo Floci del grafo pendiente de aprobación.

Matriz **canónica y evolutiva**. Es el único lugar donde el proyecto declara qué grado de
paridad tiene cada servicio.

**Estados admitidos:**

| Estado | Significado |
| --- | --- |
| `No evaluada` | Nadie lo ha probado en este proyecto. **Estado inicial de todo.** |
| `Compatible local` | Funciona en el laboratorio, con evidencia registrada. |
| `Paridad parcial` | Funciona en local con diferencias conocidas y anotadas. |
| `Requiere adaptación` | Necesita configuración distinta entre local y AWS. |
| `AWS-only` | No se puede validar localmente con fidelidad suficiente. |
| `Validada en AWS` | Confirmada contra AWS real, con evidencia. |

> **Revalidada el 2026-09-20 por el addendum Floci de `Task/027.1`**, **aprobado el
> 2026-09-21**. Sigue siendo evidencia **local**: hipótesis hasta la ETAPA 10.
>
> Floci **2.1.0**, índice OCI `sha256:f5aa8c18302cedb4f2385f5c4e455b3efc77fee6bf7b6e5d1712b2817ba102db`,
> plataforma `linux/amd64`. Terraform **1.16.2**, provider **hashicorp/aws 6.64.0**.
> Evidencia nueva: [Task/027.1 §14](../task-reports/TASK-027.1-report.md#14-addendum-floci--regresión-s-09-descubierta-durante-el-cierre-de-task0271).
> Historia de 2.0.1 conservada en [Task/025](../task-reports/TASK-025-report.md), aprobada
> el 2026-09-14. La actualización revalida servicios y no convierte observaciones locales
> en validación AWS. Floci es solo laboratorio local y no se despliega a producción.
>
> **Revalidada con Floci 2.3.0 el 2026-10-26** (mantenimiento de CI de `Task/031`): índice OCI
> `sha256:e0b292df4dc9559b7b1bf4f51bdda4bb8e269276236438cd03cae661260ea8a9`, Terraform **1.16.7** y provider
> **6.70.0**. Ciclo completo de los tres roots en verde: creación, idempotencia, deriva controlada, dos *destroy* con
> ausencia por API, reconstrucción y *smoke*. Tres cambios de comportamiento de 2.3.0, detectados por el laboratorio
> fallando cerrado y adaptados con autorización expresa, sin `ignore_changes` y sin relajar los controles
> ([reporte §53](../task-reports/TASK-031-report.md#53-mantenimiento-de-ci-tras-la-aprobación-2026-10-22-a-2026-10-26)):
> - **ID de zona:** 2.3.0 los publica con el formato de AWS (`use1-az1`, PR #5486) y `CreateSubnet` rechaza el
>   que publicaba 2.1.0 (`us-east-1-az1`). Cambia solo el valor de `local.tfvars`.
> - **Contenedores de Lambda:** 2.3.0 los nombra `floci-aws-<función>-<id>` (PR #4273). El reconocedor del runtime
>   fijado conserva su estrechez con el prefijo nuevo.
> - **RDS, SSM y alarmas:** 2.3.0 ya devuelve `enabled_cloudwatch_logs_exports`, `engine_lifecycle_support`,
>   `max_allocated_storage`, el `KeyId` y el `Tier` de SSM y `DatapointsToAlarm`; esas seis tolerancias se
>   retiraron. `latest_restorable_time` avanza como en AWS y se exige con el mismo contrato `instante_movil` que la
>   convergencia productiva.
>
> **Advertencia de versión.** ADR-006 verificó el emulador en la **1.6.0** el 2026-08-15.
> `2.0.1` es un salto de **major**, así que las capacidades declaradas allí se re-observaron
> aquí en lugar de heredarse. Una diferencia concreta quedó **sin re-evaluar** y se anota en
> su fila: el CHANGELOG de `2.0.0` menciona un cambio en la evaluación de alarmas de
> CloudWatch, que contradiría lo observado en la 1.6.0. **No se ha comprobado**, y por eso
> esa fila **no** cambia de estado.

**S-11 del addendum:** 21 recursos, plan/apply/readback/destroy y ausencia por API
revalidados. H-025-1 cerrada técnicamente, baseline H-025-6 **70 → 2, −68/+0**.
Lambda cold **16,063 s**, segunda invocación **3,750 s**; ambas HTTP/payload 200.
No son mediciones comparables con AWS. El runtime recibe credenciales temporales
sintéticas ASIA… de la cuenta ficticia; el launcher usa `test/test`.
Solo red `ejecucion`, emulador alcanzable; Internet TCP, DNS externo y metadata bloqueados
**desde el contenedor Lambda real**. Fue necesario confinar el reenvío DNS del emulador
a loopback IPv6 y desactivar resolutores públicos: `internal: true` por sí sola no bastaba.
El parser API Gateway corrige un falso negativo **preexistente en 2.0.1**, no causado
por la actualización. Un API existente ya no puede producir una falsa prueba de ausencia.

**Estado inicial — 2026-08-15.** Todo estaba en `No evaluada` porque no se había ejecutado
nada. Las columnas *Local Floci*, *Terraform local* y *AWS real* se rellenan con evidencia
real, nunca con expectativas.

| Servicio | Local Floci | Terraform local | AWS real | Paridad | Diferencias conocidas a vigilar | Se evalúa en |
| --- | --- | --- | --- | --- | --- | --- |
| **S3** | **Sí** — `PUT`/`GET`/`DELETE`, `ListObjectsV2` por prefijo y **URL prefirmada** correctos; el objeto recuperado coincide **byte a byte** | **Sí** — 8 recursos creados y destruidos | **Sí** *(`Task/030`, aprobada el 2026-09-29)* — bucket de medios real: GET **sin firma 403 `AccessDenied`**, BPA de cuenta y de bucket, policy sin ningún `Allow` e `IsPublic=false`; prefirmada GET **200** desde el anfitrión regional; *lifecycle* 30/7 configurado y releído, **expiración efectiva no observada** | `Paridad parcial` | **La lectura ANÓNIMA del objeto devolvió 200, no 403**: el emulador no aplica la autorización de S3 por omisión (`FLOCI_SERVICES_S3_ENFORCE_AUTH=false`). El laboratorio demuestra que la **configuración** de privacidad se acepta, **no** que el bucket sea privado. Direccionamiento *path-style*. El *lifecycle* se acepta, pero **ninguna versión expiró**: un vencimiento tarda días y no se puede observar en un ciclo | `Task/025` ✔ → **`Task/030`** ✔ (privacidad efectiva y configuración de *lifecycle* en AWS real; la expiración de versiones tarda días y no se observó) |
| **SSM Parameter Store** | **Sí** — 4 parámetros leídos; `PutParameter` persiste Tags y `ListTagsForResource` los devuelve en 2.1.0 | **Sí**, segundo plan **exit 0** | Pendiente | `Paridad parcial` | **H-025-1 cerrada técnicamente por Task/027.1.** En 2.0.1 se descartaban Tags y el plan daba exit 2 por `tags_all`; evidencia histórica conservada en Task/025. Se retira la tolerancia del launcher, sin `ignore_changes` de etiquetas ni cambios productivos. **SecureString sigue sin cifrar**: solo valores ficticios (S-07) | `Task/025` ✔, addendum `Task/027.1` (aprobado 2026-09-21) → **Task/031** (AWS real) |
| **IAM** | **Solo creación** — `GetRole` devuelve 200 y la política de confianza nombra exclusivamente a `lambda.amazonaws.com` | **Sí** — rol y política en línea creados, adjuntados y destruidos | Pendiente | `Paridad parcial` | ***Enforcement* desactivado por omisión.** El laboratorio demuestra que el rol **se crea** y la política **se adjunta**; **no** demuestra que autorice. Un rol insuficiente —o excesivo— pasaría igual. La política se escribió con mínimo privilegio real (objeto acotado a `medios/*`, `ListBucket` condicionado a `s3:prefix`, logs al grupo propio, SSM a parámetros nombrados) porque es la que irá a AWS, **no** porque esté probada. **Mínimo privilegio = AWS-only** | `Task/025` ✔ (creación) → **Task/032** (rol Lambda); **Task/028** solo federación; **Task/038/039** permisos de despliegue |
| **Lambda** | **Sí** — el ZIP de `Task/024` (`sha256 6580410109…a02841`) se despliega e **invoca**; `package_type=Zip`, `runtime=python3.12`, `handler=app.lambda_handler.handler`, `x86_64` | **Sí** — dos ciclos históricos en Task/025 y ciclo revalidado en Task/027.1 | Pendiente | `Compatible local` | Ejecuta en contenedor Docker real. El emulador solicita `public.ecr.aws/lambda/python:3.12`; el lanzador **descarga por el digest del manifiesto Task/024**, asocia localmente esa etiqueta al contenido fijado y comprueba la imagen efectiva del contenedor real. No exige que la etiqueta remota conserve el digest histórico ni usa solo los logs como evidencia (H-025-3, Task/025 §15 ter). En el addendum se observó `sha256:a89893d9…05daa`. **El arranque en frío local NO es comparable** con el de AWS: **no sirve para dimensionar** | `Task/024` ✔, `Task/025` ✔ → **`Task/032`** (arranque real y **D-12**) |
| **API Gateway v2 (HTTP API)** | **Sí** — `GET /health` por **HTTP real** devolvió **200** y el cuerpo del *handler* atravesando API → Lambda → FastAPI. **`Task/033`** (2026-12-28, Floci 2.3.0): las rutas aprobadas llegan al backend; `/`, `/ready`, `/docs`, `/openapi.json` y `POST /health` reciben 404 del gateway; cerrar la API la deja sin responder y reabrirla la recupera | **Sí** — api, integración `AWS_PROXY` *payload* 2.0, ruta y *stage* creados y destruidos. Desde `Task/033`, los 11 recursos de la API: cuatro rutas, registro de acceso y dos alarmas incluidos | **Sí** *(`Task/033`, 2026-12-29)* — 11 altas y segundo plan sin cambios. `/health` 200 con TLS 1.2 y 1.3; las cerradas, 404 sin ejecutar la Lambda; 429 al superar el límite; registro con los 13 campos aprobados; alarma de 5xx activada; cierre y reapertura ([resultados](../task-reports/TASK-033-report.md#143-la-api)). Pendiente: costo real y R-46 con las tablas de `Task/036` | `Requiere adaptación` | **El atributo `api_endpoint` NO sirve contra el destino local**: lo sintetiza el **provider** como `https://{id}.execute-api.{region}.amazonaws.com`, que en local no resuelve. La API se direcciona por el dominio del emulador (`{id}.execute-api.localhost.floci.io:4566`) o por cabecera `Host` contra `127.0.0.1` —esta segunda **no depende de DNS externo**—. La diferencia queda confinada al **cliente**: el grafo, los módulos y las salidas son idénticos. Sin dominios propios ni TLS gestionado. **`Task/033`:** `GetApi` no devuelve `IpAddressType`, así que el segundo plan difiere siempre en `ip_address_type`; está declarado por tipo y atributo. Tras crear, 10 recursos pasan de `null` a `[]` o `{}` en `resource_drift`: es la representación del SDKv2, y en AWS fueron los mismos 10. Allí, además, `deployment_id` del *stage* pasa de vacío al despliegue automático. Cerrar la API tarda unos segundos en AWS y no llega a la vez a todos sus servidores; en Floci es inmediato. **Guarda los límites de peticiones y no los aplica, no genera el registro de acceso, no evalúa el permiso de invocación y siempre presenta al cliente como `127.0.0.1`** | `Task/025` ✔, `Task/033` ✔ (local y AWS) → `Task/035` (dominio), `Task/036` (R-46) |
| **CloudWatch Logs** | **Sí** — grupo con retención de 7 días creado, y **`FilterLogEvents` recuperó eventos reales** de las invocaciones (2 en Task/025, 6 en el ciclo final del addendum), incluido el JSON de la aplicación y `GET /health 200` | **Sí** — creado y destruido; conserva las etiquetas por omisión | Pendiente | `Compatible local` | Se usó `FilterLogEvents` **a propósito** y no Logs Insights: Insights **degrada en silencio** ante sintaxis no soportada, así que un resultado vacío no distinguiría «no hay eventos» de «la consulta no se entendió». **No se crearon filtros de suscripción**, que se almacenan pero no entregan. El grupo lo crea Terraform y no el servicio, para que nazca con retención declarada y no infinita | `Task/017` ✔, `Task/025` ✔ → **`Task/031`** (retención real, **D-11**) |
| **CloudWatch Metrics / alarmas** | **No evaluada** | **No evaluada** | Pendiente | `No evaluada` | **`Task/025` no creó ninguna alarma ni métrica, a propósito.** ADR-006 §6.7 observó en la 1.6.0 que el estado se fija a mano con `SetAlarmState` y que no hay motor de evaluación documentado; crear una alarma solo habría demostrado que la definición se acepta. **Observación sin comprobar:** el CHANGELOG de `2.0.0` menciona *«evaluate alarms over CloudWatch's wider evaluation range»*, que contradiría aquello. **No se ha verificado**, así que esta fila **no** cambia de estado: `SetAlarmState` nunca demuestra evaluación automática | **`Task/031`, `Task/041`** |
| **Aviso por correo de la API: SNS** *(`Task/034`)* | **Plano de control** — tópico, política y acciones de las dos alarmas creados, releídos y destruidos en Floci 2.3.0 | **Sí** — 2 altas y 2 cambios sobre la API ya creada. Segundo plan sin más cambios que `ip_address_type` | Pendiente de autorización | `Paridad parcial` | La `policy` del tópico pasa en `resource_drift` de la política por omisión a la del módulo: está declarada con su valor exacto. Floci no envía correos, no evalúa las alarmas y no aplica la política de publicación | `Task/034` (AWS real) → `Task/040` (RDS) |
| **Terraform (`plan`/`apply`/`destroy`)** | **Sí** | **Ciclo completo revalidado en 2.1.0**: 21 recursos, apply, segundo plan **exit 0**, destroy y ausencia por API | Pendiente | `Paridad parcial` | Camino crítico APIGWv2 → Lambda → Logs correcto. La divergencia histórica `tags_all` de 2.0.1 está resuelta, sin excepciones activas de idempotencia. API Gateway presente y ausente comprobado con parser corregido. Estado local fuera de Git y del emulador (D-06); se conserva el único grafo Terraform. *Desde `Task/030` (§4.1.1): dos roots con un state cada uno —medios 8 recursos, aplicación 13—, sin duplicar definiciones; ciclo completo y `crear`/`validar`/`destruir` reales el 2026-09-29. Desde `Task/031` (H-031-1, 2026-10-03): **tres** roots —medios 8, datos 22, aplicación 13 (histórico H-031-1; **21 en datos desde H-031-1A**)—; ciclo completo real con creación en orden, *ownership* disjunto de los tres states, idempotencia (aplicación exit 0; datos exit 2 solo por las diferencias del emulador declaradas; **desde H-031-1A también `resource_drift` contra una lista cerrada**, tras un ciclo rechazado por `domain_dns_ips`, y ciclo nuevo en verde el 2026-10-03), drift controlado, dos destroy en orden inverso y ausencia demostrada en 12 categorías. La contraseña canario del root de datos **no** apareció en el plan, el state ni las salidas. *Desde H-031-6 (2026-10-20, [§50.3](../task-reports/TASK-031-report.md#503-laboratorio-causa-y-corrección-del-fallo-del-ciclo-completo)): datos con **39** recursos, ciclo completo real en verde; idempotencia de datos con exit 2 solo por 12 clases de diferencia del emulador y 16 entradas de deriva, todas declaradas (dos formas nuevas, `refleja_politicas_en_linea` y `nulo_a_mapa_vacio`); tres canarios ausentes. Con Floci 2.3.0 (mantenimiento de CI, 2026-10-26): 6 clases de diferencia y las mismas 16 entradas de deriva, con `latest_restorable_time` como instante móvil* | `Task/025` ✔, addendum `Task/027.1` (aprobado 2026-09-21) → **ETAPA 10** |
| **AWS CLI / boto3** | **boto3: sí**, inspección desde el ZIP canónico en Task/026; **AWS CLI: no evaluada** | Inventario de recursos del ciclo local | Pendiente | `Paridad parcial` | Task/025 y el addendum 027.1 usaron el cliente SigV4 de biblioteca estándar; no acreditan por sí solos CLI/SDK. Task/026 sí ejecutó la inspección con boto3 desde el ZIP, corrigió DEF-026-1 y verificó ausencia; [evidencia](../task-reports/TASK-026-report.md). No implica validación AWS | `Task/026` ✔ → **ETAPA 10** |
| **PostgreSQL** | **No aplica** | — | **No aplica** | `AWS-only` (fuera de AWS) | La base de datos de producción vive en un **VPS externo** ([ADR-007](../adr/ADR-007-production-postgresql-on-vps.md)): no pertenece al grafo AWS y el laboratorio **no debe reproducirla** | **`Task/029`** — proveedor y dimensionamiento. *(Sustituida el 2026-09-27 por las tres filas siguientes, al aceptarse ADR-010)* |
| **RDS PostgreSQL, *parameter group* y DB subnet group** *(`Task/028.2`)* | **Solo plano de control** *(`Task/031`, H-031-1, 2026-10-03)* — Floci 2.1.0 con `FLOCI_SERVICES_RDS_MOCK=true`: acepta y devuelve instancia, DB subnet group y *parameter group*, **sin motor** | **Sí** — root `terraform-datos`, 22 recursos históricos en H-031-1 (**21 desde H-031-1A**), segundo plan, destroy y ausencia por API en dos ciclos | H-031-3: apply **parcial** (20/21): parameter group *tainted*, **sin instancia**; recuperación en revisión ([§28](../task-reports/TASK-031-report.md#28-h-031-3-recovery--corrección-de-d-22-y-plan-de-recuperación-2026-10-05)) | `Paridad parcial` | **Floci 2.1.0 NO devolvía** siete atributos de la instancia —`ca_cert_identifier`, `enabled_cloudwatch_logs_exports`, `engine_lifecycle_support`, `max_allocated_storage`, `network_type`, `storage_type` (devuelve `gp2`) y `port` (devuelve su puerto proxy `7001`)—; **2.3.0 ya devuelve** `enabled_cloudwatch_logs_exports`, `engine_lifecycle_support` y `max_allocated_storage`, y hace avanzar `latest_restorable_time` como AWS (2026-10-26). Tampoco devuelve los parámetros de usuario del *parameter group*: esos deltas de `resource_changes` se toleran por tipo y atributo, **nunca** con `ignore_changes`. **Hallazgo H-031-1A:** `resource_drift` incluye además `domain_dns_ips: null → []`, que la guarda de entonces omitía; ese ciclo quedó **rechazado** sin ampliar tolerancias (reporte §14.5). Diagnosticado después como representación del SDKv2 del provider, **no** del emulador (reporte §15): el laboratorio lo admite solo en `resource_drift`, en ese sentido y con el conjunto exacto de atributos; contra AWS el gate productivo lo rechaza. **Hallazgo H-031-3** ([reporte §27.4](../task-reports/TASK-031-report.md#274-h-031-3--reintento-apply-fallido-en-el-parameter-group-2026-10-05)): Floci aceptó en `ModifyDBParameterGroup` el parámetro `superuser_reserved_connections`, que AWS real declara `IsModifiable = false` y rechazó con `InvalidParameterValue`, dejando un apply parcial (20/21). **El laboratorio no valida si un parámetro es modificable**; lo cubre `scripts/terraform_datos/check_parametros.py` contra el catálogo real antes de cada plan productivo. **Hallazgos de AWS real en la recuperación de H-031-3** ([§32](../task-reports/TASK-031-report.md#32-h-031-3--recovery-apply-fallido-restricción-del-plan-gratuito-de-la-cuenta-2026-10-05)): la cuenta rechazó `CreateDBInstance` por `FreeTierRestrictionError` —restricción del **plan de cuenta**, que Floci no emula— y AWS reporta como `Source = system` / `pending-reboot` los parámetros explícitos cuyo valor coincide con el de sistema, lo que el laboratorio tampoco reproduce; por eso `rds.force_ssl` y `ssl_min_protocol_version` pasan a invariantes de sistema verificadas por `check_parametros.py` ([§33](../task-reports/TASK-031-report.md#33-h-031-3-recovery-2--plan-de-cuenta-y-parameter-group-de-cuatro-parámetros-2026-10-05)). Sin motor no hay SQL, TLS ni conexiones: **nada del plano de datos es evidencia**. El modo *mock* evita además que el emulador descargue `postgres:16-alpine` **por etiqueta** fuera del perímetro | `Task/031` → `Task/040` |
| **VPC, subnets, security groups, DNS y *endpoints*** *(`Task/028.2`)* | **Plano de control** *(`Task/031`, H-031-1)* — VPC, dos subredes, tablas, gateway endpoint de S3, tres grupos y cinco reglas por referencia de grupo o prefix list, creados y destruidos | **Sí** — mismo root y mismos módulos que AWS real | H-031-3: red **creada** en AWS (VPC, subredes, tablas, grupos, cinco reglas y endpoint); readback completo pendiente de la recuperación ([§28](../task-reports/TASK-031-report.md#28-h-031-3-recovery--corrección-de-d-22-y-plan-de-recuperación-2026-10-05)) | `Paridad parcial` | **Floci NO aplica `RevokeSecurityGroupEgress`**: los **tres grupos explícitos** conservan la salida `0.0.0.0/0` que AWS crea y que el provider intenta revocar. En H-031-1 también se gestionaba el grupo por omisión; **desde H-031-1A no se gestiona ni usa**. La revocación del provider está comprobada (código de la v6.64.0). Que `sg-rds` no tenga salida **solo** se demuestra en AWS real. Floci 2.1.0 publicaba los ID de zona como `us-east-1-az1` frente a `use1-az1` de AWS: **cambio de configuración** en `local.tfvars`, validación ampliada a los dos formatos. Desde 2.3.0 (2026-10-26) publica el formato de AWS y `local.tfvars` usa `use1-az1`. Con `skip_requesting_account_id` el provider escribía `<cuenta>/sg-…` en las reglas y el plan nunca convergía: el root de datos pide su cuenta también en el laboratorio. Aceptar el plan **no** demuestra aislamiento, rutas ni permisos | `Task/031`/`Task/032` → `Task/040` |
| **KMS de RDS, TLS, backup/PITR, restore y *failover*** *(`Task/028.2`)* | **No simulable** — RDS en modo *mock*, sin motor; SecureString sin cifrar. Floci 2.1.0 no devolvía `KeyId` ni `Tier`; 2.3.0 sí (2026-10-26), sin que eso implique cifrado | No aplica | **Validado en AWS** ([§51](../task-reports/TASK-031-report.md#51-h-031-6-aplicada-y-verificada-y-h-031-7-completa-2026-10-20-y-2026-10-21)): KMS `aws/rds`; TLS con `rds.force_ssl = 1` y sesiones TLSv1.3 `verify-full` (H-031-3 y H-031-6); PITR y restore reales con integridad, RPO 180 s y RTO 774 s (H-031-7, 2026-10-20). *Failover*: no probado (Single-AZ) | `AWS-only` | Exigen evidencia en AWS real; la emulación **nunca** cuenta como prueba de seguridad ni de DR | `Task/031`/`Task/032` → `Task/040` |
| **Ejecutora privada de D-24** *(`Task/031`, H-031-5)* | **Plano de control** en el ciclo completo del 2026-10-20: función, rol, política y grupo de logs creados, idempotentes salvo lo declarado y destruidos; sin invocación. El reflejo `inline_policy` y `layers` `null` → `[]` tras crear son los mismos que en AWS | **Plan offline**: mismo root y mismo módulo; `terraform test` con provider simulado | **Desplegada y convergente** el 2026-10-19: 4 creates, refresh-only de normalizaciones y 0/0/0. D-24 modificada y aprobada el 2026-10-19 | `No evaluada` | **La cuota de concurrencia de la cuenta es AWS-only.** Floci declara la concurrencia reservada disponible y las *account settings* ausentes (§6), así que no reproduce que esta cuenta rechace `reserved_concurrent_executions = 1`. La ENI Hyperplane real y la evaluación de la política IAM (§6.5) también son AWS-only | H-031-5 (apply) → H-031-6 · [reporte §44](../task-reports/TASK-031-report.md#44-h-031-5--ejecutora-privada-de-d-24-por-fases-implementación-offline-y-cuota-lambda-2026-10-06). Desde el 2026-10-08, el módulo está fuera del root hasta la cuota, con su contrato de regreso ([§47.3](../task-reports/TASK-031-report.md#473-reordenamiento-de-terraform-datos)). El 2026-10-16 se solicitó la cuota, y AWS abrió un caso (`CASE_OPENED`), y quedaron preparados la guarda con la línea base real, la fase `h0315` y el refresh-only ([§48.5](../task-reports/TASK-031-report.md#485-h-031-5--preparación-offline-sin-crear-recursos)). El 2026-10-18, con D-24 modificada (aprobada el 2026-10-19), el módulo vuelve al root sin concurrencia reservada (`-1`) y la cuota deja de bloquear ([§49](../task-reports/TASK-031-report.md#49-d-24-modificada-y-plan-de-h-031-5-2026-10-18)). En AWS real (2026-10-19): creación de la función en 3 min 12 s por las ENI Hyperplane, 2 ENI privadas solo con `sg-admin`, `selfcheck` exacto y normalizaciones `inline_policy` y `layers` tras crear ([§49.15](../task-reports/TASK-031-report.md#4915-aprobación-de-d-24-y-40-y-apply-de-h-031-5-2026-10-19)) |
| **Ejecutora h0316: PostgreSQL, TLS y `export`** *(`Task/031`, H-031-6)* | **Plano de control** en el ciclo del 2026-10-20: artefacto h0316 desplegado; SecureString de `blog_migrate` y `blog_app` (Floci 2.1.0 no devolvía `KeyId` ni `Tier`; 2.3.0 sí), política y regla de `export` creadas y destruidas. Sin SQL: RDS en modo *mock*, sin motor. Integración local **fuera de Floci**: PostgreSQL 17.11, MinIO y la imagen base de Lambda con el ZIP real | Cableados en el root desde el 2026-10-19; `terraform test` simulado, matriz IAM offline y guarda `check_plan_h0316` | **Desplegada, convergente y SQL conforme** el 2026-10-20 ([§51](../task-reports/TASK-031-report.md#51-h-031-6-aplicada-y-verificada-y-h-031-7-completa-2026-10-20-y-2026-10-21)): apply 4/1/0, refresh-only y 0/0/0 sobre 39; `identidades`, `verify` TLS `verify-full` con controles negativos, DDL rechazado y `export` sin tablas de aplicación. En una sesión de RDS, `current_setting('rds.force_ssl', true)` devuelve NULL: el TLS forzado se prueba por la API y por el rechazo del servidor | `No evaluada` | `rds_superuser`, la CA y el certificado de RDS, la evaluación de `s3:if-none-match` y `aws:SourceVpce`, el gateway endpoint y CloudTrail son AWS-only. La integración local prueba el código y PostgreSQL, no la nube | H-031-6 (apply) · [reporte §46](../task-reports/TASK-031-report.md#46-remainder--h-031-6-a-h-031-9-preparados-offline-aws-bloqueado-por-la-cuota-de-lambda-2026-10-07) |
| **Restore sintético con PITR** *(`Task/031`, H-031-7)* | **No simulable**: RDS en modo *mock* | — (por API, fuera del state) | **Validado en AWS el 2026-10-20** ([§51](../task-reports/TASK-031-report.md#51-h-031-6-aplicada-y-verificada-y-h-031-7-completa-2026-10-20-y-2026-10-21)): el plan FREE aceptó el PITR; integridad `true`, RPO 180 s, RTO 774 s; un único `DeleteDBInstance` y cero residuos. Sin backups automáticos, la API responde 404 `DBInstanceAutomatedBackupNotFound`, no una lista vacía | `AWS-only` | PITR real, `LatestRestorableTime`, tiempos y limpieza solo existen en AWS; el orquestador se prueba con un RDS simulado | H-031-7 |
| **Alarmas de D-11** *(`Task/031`, H-031-8)* | **Plano de control** en el ciclo del 2026-10-20: creadas y destruidas. Floci 2.1.0 **no devolvía** `DatapointsToAlarm` ni `ExtendedStatistic` (llamada directa a `DescribeAlarms`); declarado en el laboratorio. Desde 2.3.0 (2026-10-26) devuelve `DatapointsToAlarm` y sigue sin devolver `ExtendedStatistic`. Sin motor de evaluación (fila de CloudWatch) | Cableado en `terraform-datos` desde el 2026-10-08; el laboratorio exige el endpoint `cloudwatch` (fail-closed) e inventaría las alarmas; `terraform test` simulado | **Aplicada el 2026-10-15**: 8 alarmas, readback 8/8 y convergencia | `No evaluada` | Que una definición se acepte no demuestra evaluación. En AWS, `memoria` está en `ALARM` en reposo, un hallazgo de calibración. La normalización `null` → `[]` de las listas de acciones tras crear la vio AWS | H-031-8 ✔ · [reporte §47](../task-reports/TASK-031-report.md#47-h-031-8-y-h-031-9--alarmas-de-d-11-y-rol-de-d-20-aplicados-y-convergentes-2026-10-08-a-2026-10-15) |
| **Rol de D-20** *(`Task/031`, H-031-9)* | **Plano de control** en el ciclo del 2026-10-20: tras crear, el reflejo `inline_policy` y `tags` `null` → `{}`, igual que en AWS. Sin *enforcement* de IAM | Cableado en `terraform-datos` desde el 2026-10-08, con una integración de Grafana ficticia en el laboratorio; `terraform test` simulado y matriz IAM offline | **Aplicado el 2026-10-15**: readback exacto, simulación IAM 20/20 y convergencia | `No evaluada` | El *enforcement* de IAM está desactivado en Floci por omisión; la asunción entre cuentas con ExternalId y la deriva de `inline_policy` y `tags` tras crear son de AWS. «Save & test» del 2026-10-16: API de métricas validada y logs denegados por diseño; Explore con métricas reales de RDS: **PASS**. Estados de alarma en Grafana: no probados, porque sus anotaciones requieren `DescribeAlarmHistory`, que no se concede | H-031-9 ✔ · [reporte §47](../task-reports/TASK-031-report.md#47-h-031-8-y-h-031-9--alarmas-de-d-11-y-rol-de-d-20-aplicados-y-convergentes-2026-10-08-a-2026-10-15) |
| **Cloudflare Pages / DNS** | **No aplica** | — | Pendiente | `AWS-only` (fuera de AWS) | Floci no emula Cloudflare | `Task/034`, `Task/035` |
| **Presupuestos y alarmas de costo** | **No aplica** | — | Configuración verificada en Task/027, aprobada el 2026-09-17; operación continua pendiente | `AWS-only` | No se emula facturación. El alcance aprobado de Task/027 incluye presupuesto y cuatro alertas; no demuestra un disparo futuro ni autoriza nuevas acciones cloud. Evidencia original identificada en [Task/027.1 §15](../task-reports/TASK-027.1-report.md#15-reconciliación-documental-y-estrategia-de-cierre--2026-09-21) | `Task/027` ✔, `Task/041` |

**Reglas de mantenimiento de la matriz:**

1. Se actualiza durante la **ETAPA 08** con evidencia local y durante la **ETAPA 10** con
   evidencia real de AWS.
2. Una celda solo cambia de estado **con evidencia registrada en el reporte de la tarea**.
3. **Nunca se marca «paridad completa».** Ese estado no existe en esta matriz, a propósito.
4. Si Floci deja de soportar algo tras una actualización, la celda **retrocede** y se
   registra el motivo.

### 7.1 Evidencia de Task032 — DH-032-1

**Actualización 2026-11-08.** La separación en cuatro roots de §4.1.1.2 está autorizada e
implementada para validación offline. **Ciclo completo Floci exit 0**, con 60 recursos
(medios 8, datos 39, aplicación 8, API 5), reconstrucción y dos teardowns con ausencia por
API en 14 categorías. Retirada del emulador exit 0, sin residuos. Esta evidencia nueva
es local y conserva la historia de tres roots. Resultados y límites en el
[reporte de Task032](../task-reports/TASK-032-report.md).

**Iteración 7, 2026-11-11.** Actualización offline autorizada de Terraform a
**1.17.1** y AWS Provider a **6.72.0**. Los siete roots actuales aprobaron los
28 gates y 99 pruebas en copia Linux sin red, con locks readonly e integridad
de los artefactos oficiales. La topología, contratos, imagen Floci 2.3.0 y
runtime fijados conservan su definición. La recalificación del ciclo utiliza
estados efímeros independientes. El ciclo nuevo dio **exit 1** por timeout de
Invoke al reconstruir Lambda: límite del cliente 30 s y health 200 local tras
33 s. Las fases previas aprobaron y la continuación se registra separadamente;
no se convierte ese resultado tardío en un ciclo ininterrumpido aprobado.
La continuación con el mismo límite dio exit 0: Lambda y HTTP 200, segunda
destrucción y ausencia en 14 categorías. Retirada sin recursos de Floci restantes;
los siete contenedores habituales permanecen intactos. El fallo de transporte
del ciclo original sigue abierto.
Resultados y retirada se registran en el
[reporte §11](../task-reports/TASK-032-report.md#11-iteración-7--actualización-coordinada-autorizada-2026-11-11).
No aporta evidencia de IAM efectivo, TLS de RDS ni de entrega SQL en AWS;
DH-032-2 continúa pendiente. En la iteración 7 la identidad de Terraform en S-09
quedó pendiente de aprobación separada. La **iteración 8** aplica el diff exacto
autorizado: coherencia exit 0 y 120 pruebas de seguridad aprobadas, sin nuevas
aceptaciones. Los nueve hallazgos de las otras imágenes siguen bloqueando el
comparador de informes. No se repite el ciclo ni se cambian límites de ejecución
o transporte; las observaciones anteriores conservan su alcance local.

| Comprobación | Alcance de la evidencia actual |
| --- | --- |
| Ownership y contrato de API | Variables explícitas de nombre/invoke ARN/timeout; cuenta y región verificadas contra el destino; API fuera del root de aplicación |
| Invocación de Lambda independiente | `/health` 200 por Invoke directo antes de crear API; después HTTP API→Lambda 200, runtime efectivo y SDK verificados |
| Camino HTTP y lifecycle de los cuatro roots | Idempotencia de medios/aplicación/API exit 0; datos exit 2 solo por las 6 clases y 16 entradas ya declaradas, sin ampliarlas. Drift controlado reconciliado; reconstrucción HTTP 200 y dos ausencias verificadas |
| SQL, secretos y red productivos | Sin evidencia nueva de AWS; DH-032-2 pendiente, D-23 intacta |

No cambia ningún estado de validación AWS de las filas anteriores. RDS permanece en modo
mock del laboratorio: este ciclo no demuestra TLS/SQL, cifrado, autorización efectiva,
tráfico de Lambda hacia RDS/S3/SSM ni rendimiento en AWS.

#### 7.1.1 Identidad de Terraform conservada en documentación versionada

La entrada S-09 de Terraform 1.17.1 identifica el ZIP **linux_amd64** usado por CI.
La firma de sumas se verificó el **2026-11-11 UTC** con la clave HashiCorp ya fijada;
la iteración 8 reutiliza esa comprobación y aplica el diff expresamente autorizado.

| Evidencia de identidad | Valor |
| --- | --- |
| ZIP | `terraform_1.17.1_linux_amd64.zip` |
| SHA-256 del ZIP | `4638628058e71a55212b1c563712eac03b902128f40740f3dc8174df12135061` |
| SHA-256 del archivo de sumas | `409e0070c49c6d754d2cd52883ce7cef03fc3f190d13c97150035b9a181027cb` |
| SHA-256 de la firma de sumas | `78279dbdc5a948fde11156fc0c93495c577818ae7b699e2225df2fff1a026965` |
| Clave primaria GPG | `C874011F0AB405110D02105534365D9472D7468F` |
| Subclave firmante GPG | `374EC75B485913604A831CC7C820C6D5CD27AB87` |

Fuentes permanentes: [sumas oficiales](https://releases.hashicorp.com/terraform/1.17.1/terraform_1.17.1_SHA256SUMS)
y [firma oficial de las sumas](https://releases.hashicorp.com/terraform/1.17.1/terraform_1.17.1_SHA256SUMS.72D7468F.sig).
El workflow de CI verifica la firma y el SHA antes del escaneo; el lanzador fija
el mismo SHA y la coherencia S-09 comprueba que los tres coincidan. El
[reporte §11.1](../task-reports/TASK-032-report.md#111-procedencia-implementación-y-tdd)
conserva también las cuatro identidades Linux/Windows de CLI y provider y el
alcance de su verificación. Los logs temporales complementan este registro;
no son la única fuente de procedencia. Esta identidad no acepta vulnerabilidades:
Terraform mantiene `accepted_findings: []`, y la medición CVE conserva su fecha.

La revisión documental del **2026-11-15** confirmó que el baseline conserva
exactamente el JSON autorizado y que los resultados de coherencia y seguridad
del 11 de noviembre local mantienen sus inputs. No se repitió el ciclo ni se
actualizó ninguna celda de validación AWS. Los nueve hallazgos pendientes
corresponden a imágenes del Compose de desarrollo; su remediación no modifica
por sí misma los artefactos productivos RDS, S3 o API Gateway.

**Iteración 9, 2026-11-15:** se construyó un candidato PostgreSQL 17.11 local con
solo los tres parches autorizados y builds finales byte a byte reproducibles.
Los tres HIGH originales desaparecen; respecto al control con la misma DB fresca,
el candidato conserva 19 HIGH y 7 MEDIUM. El gate `zero-tolerance` sigue en exit 1 y
la receta candidata no se promueve. La evidencia SQL/migraciones/respaldo de este
ensayo sintético no valida RDS ni modifica las celdas AWS de la matriz.
[Resultados y límites](../task-reports/TASK-032-report.md#13-iteración-9--candidato-aislado-postgresql-y-revisión-de-portainer-2026-11-15).

**Iteración 10, 2026-11-24.** Otro candidato local conservó PostgreSQL 17.11
y los parches de I9. `krb5-libs` 1.22.3-r0, `libxslt` 1.1.43-r4 y `libxml2`
2.13.9-r3 quedan validados con inventario de 45 paquetes, reconstrucción
idéntica y gate PostgreSQL exit 0. Aprobaron arranque, migraciones y conexión,
XML/XSLT, bibliotecas, respaldo/restauración y persistencia. Los cinco CHECK
mantienen su diferencia textual y equivalencia semántica medida. La imagen
candidata queda pendiente de adopción bajo aprobación. Se conserva el alcance
local del ensayo y el estado de las celdas AWS.
[Evidencia de la iteración 10](../task-reports/TASK-032-report.md#14-iteración-10--evaluación-aislada-de-postgresql-y-portainer-2026-11-24).

### 7.2 Evidencia de Task033 — frontera de la API

**2026-12-28 (UTC).** Un ciclo completo, desde cero y sin interrupciones, terminó con código 0 en
Floci 2.3.0 y con el ZIP desplegado en producción (`9236ed80…`). Creó los 70 recursos de los cuatro
roots (8 de medios, 43 de datos, 8 de aplicación y 11 de la API), comprobó las rutas publicadas y
las cerradas, repitió los planes, cerró y reabrió la API, corrigió un drift provocado, lo retiró
todo, lo reconstruyó y volvió a retirarlo.

Fue el primer ciclo desde que Task032 añadió el endpoint privado de SSM. En el segundo plan, su grupo
de seguridad muestra las reglas que se crean aparte, igual que los demás grupos. Esa diferencia se
añadió a la lista cerrada de `resource_drift` con la misma comprobación exacta.

Lo que Floci no puede demostrar de la API está en la fila de la matriz y en el
[diseño §14](task033-api-gateway-design.md#14-qué-puede-demostrar-el-laboratorio). Resultados
completos en el [reporte de Task033](../task-reports/TASK-033-report.md#5-floci).

**2026-12-29, en AWS.** El mismo grafo creó 11 recursos y su segundo plan no propuso cambios. Las
diferencias con el laboratorio fueron las previstas, más dos: `deployment_id` en el *stage* y un cierre que
tarda unos segundos en llegar a todos los servidores. AWS creó además un rol vinculado al servicio y una
política en el grupo de registro, que Floci no crea.
[Resultados](../task-reports/TASK-033-report.md#14-despliegue-y-validación-en-aws).

---

## 8. PostgreSQL — fuera del grafo AWS

> **Actualizado el 2026-08-15 por `Task/005.3` (aprobada).** Este apartado planteaba dos
> ramas posibles según lo que eligiera `Task/029`. Esa disyuntiva ya está resuelta a nivel
> de **modelo**.

Floci soporta RDS con motores PostgreSQL reales (§6.9). **Eso nunca decidió nada**, y la
regla que lo decía sigue siendo correcta:

> **La disponibilidad de un emulador no es un criterio de arquitectura de datos.**

La regla se cumplió: la decisión se tomó por **costo y aprendizaje**, no por lo que Floci
soporte. Y su resultado es que se activa la segunda de las dos ramas que este documento ya
tenía escritas — *«un proveedor externo, no AWS»*.

### 8.1 Situación vigente

[ADR-007](../adr/ADR-007-production-postgresql-on-vps.md) (**Aceptada**) establece que
**PostgreSQL de producción será autogestionado en un VPS externo**, con PgBouncer delante,
mientras Lambda permanece en AWS. Estrategia completa:
[production-postgresql-vps.md](production-postgresql-vps.md).

Consecuencia directa para el laboratorio de paridad:

| Regla | Estado |
| --- | --- |
| **La base de datos de producción no forma parte del grafo AWS.** | Vigente |
| **`Task/025` no debe crear recursos RDS** para imitar producción. | Vigente |
| **La matriz de paridad (§7) no necesita validar PostgreSQL/RDS** de producción. | Vigente |
| **No se usará RDS por el mero hecho de que Floci lo soporte.** | Vigente, sin cambios |
| Los hallazgos de §6.9 sobre el soporte de RDS en Floci **se conservan**. | Vigente — eran correctos y siguen siéndolo |

### 8.2 Dónde vive PostgreSQL en cada modo

| Modo | PostgreSQL |
| --- | --- |
| **Modo A — desarrollo** | PostgreSQL real en Docker, desde `Task/003`. Sin cambios. |
| **Modo B — Parity Lab** | **Local**, cuando una prueba de integración lo requiera. **No se emula**: el laboratorio existe para Terraform + IAM + Lambda + API Gateway + S3 + SSM + Logs. |
| **Modo C — producción** | Lambda → **TLS** → PgBouncer → PostgreSQL en el **VPS externo**. Fuera de AWS. |

### 8.3 Qué queda para `Task/029`

`Task/029-Preparar-PostgreSQL-Produccion-en-VPS` sigue decidiendo **el proveedor, la
región y el dimensionamiento**, con precios actuales — no el modelo, que ya está aceptado.
Detalle en [open-decisions.md](open-decisions.md), **D-01**.

### 8.4 Enmienda — RDS en el grafo AWS (`Task/028.2`, aprobada el 2026-09-27)

[ADR-010](../adr/ADR-010-production-postgresql-on-rds.md) —**Aceptada**— fija **Amazon RDS for
PostgreSQL privado**. La regla de este apartado **se cumple otra vez**: la elección se
hace por **créditos AWS disponibles y prioridad de aprendizaje de servicios
administrados**, no porque Floci soporte RDS.

| Regla de §8.1 | Con la enmienda |
| --- | --- |
| La base de datos de producción no forma parte del grafo AWS | **Pasa a formar parte**: `Task/031` amplía los módulos comunes con red y RDS, **después** del backend de estado de `Task/030` |
| `Task/025` no debe crear recursos RDS | **Sigue siendo cierto para `Task/025`**, aprobada y no reabierta: sus 21 recursos no incluyen RDS |
| La matriz no necesita validar PostgreSQL/RDS | Las filas de red y RDS se añaden **No evaluadas** (§7); lo que el emulador no soporte se registra como **AWS-only**, con evidencia, sin simularlo |
| No se usará RDS porque Floci lo soporte | **Vigente, sin cambios** |
| Los hallazgos de §6.9 se conservan | **Vigente**; ahora son la hipótesis de partida de `Task/031` |

| Modo | PostgreSQL con la enmienda |
| --- | --- |
| **Modo A — desarrollo** | PostgreSQL real en Docker. **Sin cambios.** |
| **Modo B — Parity Lab** | La **misma definición** Terraform se aplica al emulador; los recursos de red y RDS que no soporte se registran en la matriz. **Ningún resultado local prueba TLS, KMS, IAM, security groups, backups, PITR ni disponibilidad reales** |
| **Modo C — producción** | Lambda en VPC → **TLS verificado** → **RDS privado**, en AWS |

`Task/029` **decide y prepara** (**D-22**, **D-23**, **D-24**, **D-10**); `Task/031`
**implementa**; `Task/032` conecta la Lambda; `Task/040` valida carga y DR. **No se duplica
el grafo** local/cloud ni se crean recursos Terraform específicos del emulador.

---

## 9. Seguridad

Floci se clasifica como **infraestructura local privilegiada**, en la misma categoría que
Portainer (**C-09** en [security-boundaries.md](security-boundaries.md)), y por la misma
razón: **acceso al socket de Docker**.

### 9.1 Por qué es privilegiado

La ejecución de Lambda en Floci se apoya en contenedores Docker reales, y el
`docker-compose.yml` oficial monta `/var/run/docker.sock` dentro del contenedor. Quien
controla el socket de Docker **controla el host**: puede crear, modificar y destruir
contenedores, redes y volúmenes de cualquier proyecto de la máquina, incluidos los
volúmenes del entorno local del blog.

Esto agrava el escenario ya descrito en **R-09**: pasaría a haber **más de un componente**
con capacidad administrativa sobre el mismo demonio de Docker.

### 9.2 Controles obligatorios

| # | Control | Detalle |
| --- | --- | --- |
| S-01 | **Publicación solo en `localhost`** | El endpoint de Floci se publica en `127.0.0.1` cuando el host lo necesite. |
| S-02 | **Nunca exponer 4566 a internet** | Sin excepciones, en ningún entorno. |
| S-03 | **Evitar exposición innecesaria a la LAN** | Ni el puerto 4566 ni los rangos auxiliares (proxies RDS, buscadores) se ofrecen a la red local. |
| S-04 | **Credenciales ficticias, exclusivamente locales** | `test` / `test` o equivalentes. Su valor es público por diseño y no protege nada. |
| S-05 | **Nunca usar credenciales AWS reales contra Floci** | Prohibido sin excepción: expone una credencial real a un servicio local que no la necesita y que no la protege. |
| S-06 | **Ningún secreto se versiona** | Regla ya vigente del proyecto, sin cambios. |
| S-07 | **Ningún secreto real en el SSM emulado** | `SecureString` **no cifra** en Floci (§6.4). Solo valores ficticios. |
| S-08 | **El socket / control de Docker es privilegio de host** | Su compromiso es un incidente de **nivel host**, no de nivel aplicación. Mismo tratamiento que Portainer. |
| S-09 | **Revisar el *networking* de Docker antes de implementar** | Redes, alias y DNS embebido se revisan en `Task/025` antes de levantar nada. |
| S-10 | **Versión fijada, nunca `latest`** | Ver §5.4. Una etiqueta móvil en infraestructura reproducible es un defecto. |
| S-11 | **Verificar release y dependencias antes de actualizar** | Una actualización de Floci es un cambio de infraestructura: se revisa el CHANGELOG y se vuelve a validar la matriz de §7. |

### 9.3 Protección contra AWS real accidental — **fail-closed**

> **Un comando pensado para Floci no debe poder terminar hablando con AWS real por
> olvidar un endpoint.**

Ese es el fallo más caro posible del laboratorio: un `terraform apply` —o peor, un
`terraform destroy`— que, al faltar el endpoint, resuelve contra AWS de verdad.

La implementación **debe** incluir guardas *fail-closed*. Task/025 las implementó y
Task/026 endureció su ejecución; el addendum de Task/027.1 conserva y revalida su contrato.
Estas son las exigencias de la estrategia:

| # | Guarda | Idea |
| --- | --- | --- |
| G-01 | **Entorno explícito** | El destino se declara (`local` \| `production`). Sin declaración, no se ejecuta nada. |
| G-02 | **Endpoint explícito** | Para el destino local, ausencia de endpoint = **abortar**, nunca «continuar con el valor por omisión». |
| G-03 | **Verificación de cuenta** | Comprobar que el *account id* observado es el ficticio esperado antes de `apply` o `destroy`. |
| G-04 | **Credenciales ficticias** | Detectar y rechazar credenciales con forma de credencial real en el flujo local. |
| G-05 | **Validación del destino previa a `apply` y `destroy`** | Un paso de comprobación que se ejecuta **antes**, no un aviso posterior. |

#### Extensión multi-provider — registrada en `Task/005.5`

G-01 a G-05 nacieron pensando en un único destino equivocado posible: **AWS real**. Desde
[ADR-007](../adr/ADR-007-production-postgresql-on-vps.md), Terraform pasa a ser
**multi-provider**, y el mismo tipo de error puede ocurrir con los otros dos. El principio
no cambia; su alcance sí:

> Antes de un `apply` o un `destroy`, debe verificarse **el destino esperado de cada
> provider implicado**: **cuenta AWS**, **proyecto/zona de Cloudflare** y
> **proyecto/región del proveedor del VPS**. Cualquier discrepancia **aborta**.

Esto **no se implementa aquí ni se convierte en código Terraform ahora**. Es un requisito
con propietarios explícitos: **`Task/025`** para el destino local/AWS y **`Task/039`** para
extenderlo a Cloudflare y al VPS en la automatización. *(Enmienda por
`Task/028.2`: sin VPS, los providers vuelven a ser **dos**, AWS y Cloudflare. La guarda de
**cuenta y región AWS** cubre también la red y RDS de `Task/031`, que además necesita
protección contra borrado. La guarda del proveedor del VPS pierde objeto.)*

**Nada de esto se implementa en `Task/005.2`.** Queda registrado como **requisito** para:

- **`Task/025-Terraform-Cloud`** — las guardas técnicas.
- **`Task/026-Runbooks-de-Despliegue`** — el procedimiento escrito que las ejerce.
- **`Task/039-Automatizar-Terraform`** — la extensión multi-provider en CI.

Es coherente con la regla ya vigente de que **ninguna automatización ejecuta
`terraform destroy`** ([security-boundaries.md](security-boundaries.md) §3).

---

## 10. Infrastructure Learning Loop

El propósito del laboratorio **no** es que un agente genere Terraform y el usuario nunca
vea qué ocurrió. Es lo contrario: que cada recurso se entienda.

Cada bloque relevante de infraestructura de la ETAPA 08 debe dejar explicado:

| # | Pregunta que debe quedar respondida |
| --- | --- |
| 1 | Qué recurso se está creando. |
| 2 | Por qué existe —qué problema resuelve. |
| 3 | De qué depende y qué depende de él. |
| 4 | Qué ARN o identificador produce. |
| 5 | Qué permisos necesita, y quién se los concede. |
| 6 | Qué muestra `terraform plan` y cómo se lee. |
| 7 | Qué registra el estado de Terraform. |
| 8 | Cómo se inspecciona con AWS CLI o SDK. |
| 9 | Qué ocurre si se modifica fuera de Terraform (*drift*). |
| 10 | Cómo se destruye. |
| 11 | Cómo se reconstruye desde cero. |
| 12 | **Qué diferencia tiene respecto a AWS real.** |

Ciclo pedagógico previsto (**ilustrativo — no se ejecuta en `Task/005.2`**):

```mermaid
flowchart LR
    P1["terraform plan<br/>observar '+ create'"] --> P2["terraform apply"]
    P2 --> P3["inspeccionar con<br/>aws --endpoint-url ..."]
    P3 --> P4["modificar o eliminar<br/>fuera de Terraform<br/>→ drift"]
    P4 --> P5["terraform plan<br/>leer la reconciliación"]
    P5 --> P6["terraform destroy<br/>verificar ausencia"]
    P6 --> P7["terraform apply<br/>reconstruir"]
    P7 --> P1
```

La pregunta 12 es la que impide que el laboratorio se convierta en una falsa sensación de
dominio: **aprender Floci no es aprender AWS**.

---

## 11. Encaje en el roadmap

Este documento **no añade tareas**. El roadmap sigue teniendo exactamente **41 tareas** y
ninguna se renumera. La estrategia del 2026-08-15 amplió el alcance de tareas ya existentes; Task/023–026
quedaron aprobadas después. El estado vigente está en STATUS y ROADMAP.

### 11.1 ETAPA 08 — Preparación Cloud + AWS Local Parity

El objetivo de la etapa se reformula de *«listos y validados en seco»* a **«preparación
cloud y paridad AWS local, sin cuentas ni recursos reales»**. Sigue sin crearse ninguna
cuenta AWS y sin gastarse nada.

| Tarea | Alcance ampliado por la estrategia (los IDs y nombres **no cambian**) |
| --- | --- |
| **`Task/023-Compatibilidad-FastAPI-Lambda`** | Adaptador FastAPI → Lambda, ejecutable localmente; se prepara además para ejecutarse **bajo Lambda emulada en el laboratorio**. |
| **`Task/024-Artefacto-ZIP-Lambda`** | ZIP reproducible; el artefacto pasa a ser **validable en el laboratorio local**, no solo medido. |
| **`Task/025-Terraform-Cloud`** | Terraform **portable** con provider oficial AWS: configuración local → Floci, configuración real → AWS; módulos compartidos; `plan`/`apply`/`destroy` **ejecutados localmente**; S3, SSM, IAM, Lambda, API Gateway v2 y CloudWatch **cuando el soporte y la fidelidad lo permitan**; matriz de paridad rellenada con evidencia; guardas *fail-closed* (§9.3); **cero recursos AWS reales**. **D-06 se resuelve aquí, no antes.** |
| **`Task/026-Runbooks-de-Despliegue`** | Runbooks que incluyen: levantar Floci, **validar el destino**, `init`/`plan`/`apply`, inspección, *drift* controlado, `destroy`, reconstrucción, *troubleshooting*, transición futura a AWS y **qué hacer cuando Floci no tenga paridad suficiente**. |

### 11.2 ETAPA 10 — AWS real

`Task/030`–`Task/033` **no reinventan recursos Terraform**. La expectativa explícita es:

> **Utilizar los módulos construidos y validados localmente en `Task/025` y materializarlos
> contra AWS real.**

Durante la etapa se documenta, recurso a recurso:

- Qué funcionó **sin cambios**.
- Qué necesitó **configuración distinta**.
- Qué necesitó **adaptación** de diseño.
- Qué **no se podía validar** en Floci.
- Diferencias reales de **IAM, red, cuotas, DNS y servicios**.

Esa evidencia **retroalimenta la matriz de §7**, que pasa a tener celdas
`Validada en AWS`.

### 11.3 ETAPA 11 — `Task/039-Automatizar-Terraform`

Intención futura, **sin crear ningún workflow ahora** y **sin desplazar ni duplicar** las
responsabilidades ya asignadas a `Task/020`, `Task/037`, `Task/038` y `Task/039`:

```mermaid
flowchart TD
    PR["Pull Request"] --> GHA["GitHub Actions"]
    GHA --> EPH["Floci efímero"]
    EPH --> V["terraform validate<br/>terraform plan<br/>terraform apply (local)<br/>tests<br/>terraform destroy (local)"]
    V --> OK["CI de IaC en verde"]
    OK --> OIDC["GitHub Actions + OIDC"]
    OIDC --> AWS["AWS real"]
    AWS --> PLAN["plan revisable"]
    PLAN --> APPLY["apply protegido<br/>por aprobación manual"]
```

Regla que **no** cambia: **ningún workflow ejecuta `terraform destroy` contra AWS real.**
El `destroy` automático solo tiene sentido contra un Floci efímero de CI, que se tira
entero al terminar el *job*.

---

## 12. Criterios de éxito de la ETAPA 08

Definidos el 2026-08-15 para demostrarse **sin cuenta AWS y sin gasto cloud**. No se
ejecutaron en Task/005.2; la ETAPA 08 quedó completada con Task/026, aprobada el
2026-09-15. Se conserva la especificación y su [evidencia](../task-reports/TASK-026-report.md).

| # | Criterio |
| --- | --- |
| 1 | Floci levantado localmente, con versión fijada. |
| 2 | `terraform init` correcto. |
| 3 | `terraform validate` correcto. |
| 4 | `terraform plan` legible y comprendido. |
| 5 | `terraform apply` contra Floci, correcto. |
| 6 | Terraform crea los servicios requeridos **que tengan soporte suficiente**. |
| 7 | API Gateway local invoca a la Lambda local. |
| 8 | La Lambda ejecuta el backend FastAPI real del proyecto. |
| 9 | La Lambda accede a S3 y a SSM según corresponda. |
| 10 | Los logs son observables. |
| 11 | AWS CLI / SDK pueden inspeccionar los recursos creados. |
| 12 | `terraform destroy` elimina el entorno. |
| 13 | Se verifica la **ausencia** de los recursos tras el `destroy`. |
| 14 | `terraform apply` reconstruye todo. |
| 15 | Se introduce al menos un **drift controlado** y se observa la reconciliación. |
| 16 | Todo sin credenciales AWS reales. |
| 17 | Todo sin crear un solo recurso AWS real. |

Los criterios 6 y 7 llevan la salvedad de §6.8 a propósito: si la combinación
Terraform + API Gateway v2 + Lambda no resulta viable con la fidelidad necesaria, **se
documenta como limitación y esos recursos pasan a `AWS-only`**. No se fabrica un sustituto
local que finja lo que no existe.

---

## 13. Transición a AWS real

La validación final en AWS (ETAPA 10) debe comparar **explícitamente**, recurso a recurso:

| Dimensión | Qué se compara |
| --- | --- |
| Recurso | ¿Existe el mismo recurso, con el mismo módulo? |
| Configuración | ¿Se necesitó cambiar algún atributo? |
| Comportamiento | ¿Responde igual ante la misma petición? |
| Permisos | ¿La política que «funcionaba» en local autoriza realmente en AWS? |
| Red | DNS, TLS, `execute-api`, orígenes CORS. |
| Logs | ¿Aparecen los mismos eventos, con el mismo formato? |
| Outputs | ¿Coinciden ARN, IDs y URLs en forma y contenido? |
| Diferencias | Todo lo que Floci no reprodujo. |

Cada hallazgo se clasifica en una de estas cinco categorías y se vuelca en la matriz de §7:

1. **Funcionó sin cambios.**
2. **Cambio de configuración.**
3. **Adaptación necesaria.**
4. **No simulable localmente.**
5. **AWS-only.**

---

## 14. Riesgos

Riesgos introducidos por esta estrategia. Están **abiertos y vigentes** desde la aprobación
de `Task/005.2` el 2026-08-15, y se registran en
[STATUS.md](../project-management/STATUS.md).

| # | Riesgo | Impacto | Mitigación | Tarea que lo valida |
| --- | --- | --- | --- | --- |
| **R-19** | El comportamiento de Floci difiere del de AWS en detalles que solo aparecen en producción. | Medio | La matriz de §7 nace en `No evaluada`; AWS real es la autoridad final; toda diferencia se registra. | `Task/025` → ETAPA 10 |
| **R-20** | **Falsa sensación de paridad**: un laboratorio verde convence de que la nube funcionará. | **Alto** | Prohibido el estado «paridad completa»; el vocabulario obligatorio distingue *emulado* de *validado*; la pregunta 12 del *learning loop* es obligatoria. | ETAPA 10 |
| **R-21** | Una actualización de Floci rompe la compatibilidad ya validada. | Medio | Versión fijada, nunca `latest` (§5.4); actualizar es un cambio de infraestructura que exige revalidar la matriz. | `Task/025`, `Task/026` |
| **R-22** | Floci necesita **acceso al socket de Docker**: privilegio de nivel host, junto a Portainer. | **Alto** | Tratamiento idéntico al de **R-09**: solo local, nunca expuesto, compromiso = incidente de nivel host. Revisión del *networking* antes de implementar. | `Task/025`, `Task/018` |
| **R-23** | El endpoint local (4566 y rangos auxiliares) queda expuesto a la LAN o a internet por descuido. | **Alto** | Controles S-01 a S-03 (§9.2); verificación de publicación en los runbooks de `Task/026`. | `Task/025`, `Task/026` |
| **R-24** | Un comando pensado para Floci acaba ejecutándose **contra AWS real** por falta de endpoint, o se usan credenciales reales contra Floci. | **Alto** | Guardas *fail-closed* G-01 a G-05 (§9.3), obligatorias antes del primer `apply`; S-05 prohíbe credenciales reales. | `Task/025`, `Task/026` |
| **R-25** | El camino crítico del proyecto —**Terraform + API Gateway v2 + Lambda + CloudWatch Logs**— **no está cubierto por la suite oficial de compatibilidad Terraform** de Floci (§6.8). | **Alto** | Es el objetivo explícito de `Task/025`; si no se logra con fidelidad suficiente, esos recursos pasan a `AWS-only` y se documenta, sin fabricar sustitutos. | `Task/025` |
| **R-26** | Acumular condicionales por entorno acaba creando **dos IaC distintas** disfrazadas de una. | Medio | Tabla cerrada de diferencias legítimas (§4.4); cualquier diferencia fuera de ella es defecto de diseño, no configuración. | `Task/025`, revisión del usuario |
| **R-27** | Dependencia excesiva del emulador: se aplaza indefinidamente la validación real. | Medio | El laboratorio es una **puerta**, no un destino: la ETAPA 10 sigue siendo obligatoria y sus criterios de salida no se relajan. | ETAPA 10 |
| **R-28** | **IAM no aplica políticas por omisión** en Floci: un rol puede validarse en local y ser incorrecto —insuficiente o excesivo— en AWS. | **Alto** | El laboratorio valida **creación y adjunción**, nunca autorización; la verificación de mínimo privilegio queda declarada **AWS-only** (§6.5). | `Task/028`, `Task/032` |

---

## 15. Criterio de revisión y de abandono

Esta estrategia **no es irreversible**. Se revisa o se abandona si ocurre alguna de estas
condiciones:

| # | Condición | Consecuencia |
| --- | --- | --- |
| 1 | `Task/025` no consigue desplegar localmente **API Gateway v2 + Lambda + S3 + SSM + Logs** con Terraform y fidelidad suficiente. | Se reduce el alcance del laboratorio a los servicios que sí funcionen y el resto pasa a `AWS-only`. La ETAPA 08 vuelve a `fmt` + `validate` para esa parte. |
| 2 | El costo de mantener el laboratorio (versiones, roturas, tiempo) supera al beneficio de aprendizaje y validación. | Se abandona Floci. La IaC **no cambia**: es portable por diseño (§4), así que perder el destino local no obliga a reescribir nada. |
| 3 | Aparece una diferencia de comportamiento que hace **engañosa** la validación local. | Se degrada el estado de ese servicio en la matriz y se anota la advertencia. |
| 4 | El proyecto Floci se archiva, cambia de licencia o deja de recibir mantenimiento. | Se evalúa un emulador alternativo o se abandona el Modo B, sin tocar la definición de infraestructura. |

Que abandonar Floci **no** obligue a reescribir la IaC es, de hecho, el principal
argumento a favor de la regla de portabilidad de §4.

---

## 16. Referencias

**Del proyecto:**

- [ADR-006 — Paridad AWS local con Floci](../adr/ADR-006-local-aws-parity-with-floci.md) — **Aceptada**
- [ADR-001 — Local-first](../adr/ADR-001-local-first.md)
- [ADR-003 — Nube serverless de bajo costo](../adr/ADR-003-serverless-low-cost-cloud.md)
- [Arquitectura — visión general](overview.md)
- [Correspondencia local → nube](local-to-cloud-mapping.md)
- [Límites de seguridad](security-boundaries.md)
- [Decisiones diferidas](open-decisions.md) — **D-06 Resuelta** por Task/025; **D-14 Resuelta**;
  **D-01 Resuelta** (modelo) por `Task/005.3`
- [PostgreSQL de producción en VPS](production-postgresql-vps.md) ·
  [ADR-007](../adr/ADR-007-production-postgresql-on-vps.md) — **Reemplazada** el 2026-09-27
  por [PostgreSQL en RDS](production-postgresql-rds.md) ·
  [ADR-010](../adr/ADR-010-production-postgresql-on-rds.md) — **Aceptada**
- [ETAPA 08 — Preparación Cloud + AWS Local Parity](../stages/STAGE-08-cloud-ready.md)
- [ETAPA 10 — Despliegue Cloud](../stages/STAGE-10-cloud-deployment.md)
- [ETAPA 11 — Automatización de Despliegues](../stages/STAGE-11-deployment-automation.md)
- `images/Infraestructura.png` — **vista visual vigente** de la arquitectura objetivo,
  mantenida por el usuario. La autoridad **textual** es
  [target-production-architecture.md](target-production-architecture.md) (§3.3)

**Oficiales de Floci, consultadas el 2026-08-15:**

- Repositorio: `https://github.com/floci-io/floci`
- Documentación: `https://floci.io/floci/`
- `README.md`, `CHANGELOG.md`, `docker-compose.yml`
- `docs/services/` — 74 páginas de servicio
- `docs/configuration/`
- `compatibility-tests/compat-terraform/`
- Listado de *releases* del repositorio

## Addendum Task/028 — federación fuera del emulador

Checkpoint del 2026-09-22: root IAM independiente y pruebas offline, **federación
real pendiente**. No cambia ninguna celda a Validada en AWS. Task/028 valida la
identidad GitHub → STS sin políticas de recursos, no el rol de aplicación Task/032.
Task/038 y Task/039 definen permisos de despliegue; Task/040 valida integralmente.

D-06 está Resuelta desde Task/025. Bucket pendiente; EX-028-C7 permite solo estado
bootstrap OIDC local privado hasta materialización/migración por Task/030, antes
del primer apply de aplicación. ETAPA 10 incorpora la excepción explícita del
bootstrap S3 dedicado sin duplicar los módulos de aplicación Task/025.
[Runbook](../runbooks/github-oidc-bootstrap.md).


**Task032 DH-032-2.** Los mismos módulos declaran el endpoint SSM de interfaz
en el root de datos. En offline se validan el grafo, los permisos, las guardas
y el arranque del ZIP con SSM sintético. La resolución privada de DNS, la
evaluación efectiva de la política del endpoint y de KMS y el TLS con RDS se
comprueban contra AWS con autorización. La sonda Invoke local conserva su
presupuesto de transporte de I14. [Runbook](../runbooks/task032-primer-plan-lambda.md).

**Cierre Task032, 2026-12-06.** En AWS se verificaron DNS privado, lectura
de SSM mediante el endpoint, KMS, arranque real, acceso a S3 y TLS
`verify-full` hacia RDS. La sonda privada corroboró los permisos SQL por
omisión, el rechazo DDL y los tres negativos TLS. La validación HTTP por
API Gateway en laboratorio corresponde a la topología de paridad.
Su despliegue real se hizo en Task033, el 2026-12-29 (§7.2).
[Evidencia productiva](../task-reports/TASK-032-report.md#22-validación-final-de-task032).
