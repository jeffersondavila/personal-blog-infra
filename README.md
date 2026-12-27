# personal-blog-infra

Repositorio de **infraestructura, planificación y gobierno** del proyecto Blog Personal.

Este repositorio es la **fuente de verdad documental**: aquí viven el roadmap, el estado
del proyecto, las tareas, las decisiones arquitectónicas y (más adelante) la definición
de la infraestructura local y cloud.

---

## 1. Propósito del repositorio

| Sí pertenece aquí | No pertenece aquí |
| --- | --- |
| Roadmap, etapas y tareas | Código React / TypeScript del sitio |
| Estado del proyecto (`STATUS.md`) | Código FastAPI / Python del API |
| Flujo de trabajo y Definition of Done | Migraciones de base de datos |
| ADR (decisiones arquitectónicas) | Componentes de UI |
| Diagramas y mapeo local → nube | Lógica de negocio del blog |
| Docker Compose del entorno local | Tests unitarios de frontend/backend |
| Terraform de la nube *(futuro)* | Secretos, credenciales o `.env` reales |
| Runbooks de despliegue y recuperación *(futuro)* | Artefactos compilados |

Repositorios hermanos:

- `personal-blog-frontend` — React + TypeScript + Vite.
- `personal-blog-backend` — FastAPI + PostgreSQL.

---

## 2. Estado actual del proyecto

> **Instantánea del 2026-09-27.** El estado vigente vive en
> [`docs/project-management/STATUS.md`](docs/project-management/STATUS.md). Git y GitHub son
> la fuente viva de ramas y PR ([WORKFLOW §6.1](docs/project-management/WORKFLOW.md)).

- **ETAPAS 00 a 08: completadas.**
- **Etapa actual:** **ETAPA 09 — Cuentas y Seguridad Cloud**, *en curso* (2 de 3):
  `Task/027` y `Task/028` aprobadas; `Task/029` **Pendiente**.
- **Tareas aprobadas:** 28 de 41 (≈ 68 %).
- **Mantenimiento de esta fecha:** `Task/028.2-Reconsiderar-PostgreSQL-Produccion-RDS` —
  **Aprobada** el 2026-09-27, fuera de las 41. Fija PostgreSQL de producción en **RDS
  privado** ([ADR-010](docs/adr/ADR-010-production-postgresql-on-rds.md), **Aceptada**).

*(Corregido en `Task/028.2`: esta sección seguía describiendo el estado del 2026-08-16
—ETAPA 02 en curso, 5 de 41— y la tabla siguiente, el anterior a `Task/006`.)*

Estado de la implementación:

| Área | Estado (instantánea del 2026-09-27) |
| --- | --- |
| **Infraestructura local** | **Completa y respaldada.** `docker-compose.yml` con PostgreSQL, MinIO, Portainer CE, backend, frontend y Traefik; respaldo y recuperación verificados (`Task/003`, `Task/004`, `Task/007`, `Task/022`). |
| **Backend** (FastAPI) | Dominio, API pública y administrativa, almacenamiento y autenticación (`Task/008`–`Task/012`), CI (`Task/020`), compatibilidad con Lambda (`Task/023`) y artefacto ZIP (`Task/024`). |
| **Frontend** (React) | Sistema de diseño, sitio público y panel (`Task/013`–`Task/015`), SEO y accesibilidad (`Task/016`) y CI (`Task/019`). |
| **Terraform e infraestructura cloud** | Grafo portable validado **solo** contra el laboratorio local (`Task/025`) y runbooks (`Task/026`). **Ningún recurso de aplicación en AWS.** |
| **Recursos cloud y cuentas** | Cuentas, MFA y presupuestos (`Task/027`); federación OIDC de **validación**, sin permisos de despliegue (`Task/028`). |
| **Base de datos de producción** | **Ni contratada ni creada.** Decidida: RDS privado (ADR-010, Aceptada); diseño en `Task/029`, provisión en `Task/031`. |

Consulta siempre [`docs/project-management/STATUS.md`](docs/project-management/STATUS.md)
para el estado vigente.

---

## 3. Arquitectura local prevista

Estrategia **local-first**: todo debe funcionar y validarse en local antes de crear
cualquier cuenta o recurso en la nube (ver [ADR-001](docs/adr/ADR-001-local-first.md)).

| Componente | Tecnología prevista |
| --- | --- |
| Frontend | React + TypeScript + Vite |
| Backend | FastAPI (Python) |
| Base de datos | PostgreSQL en contenedor |
| Almacenamiento de objetos | MinIO (compatible con S3) |
| Entrada HTTP | Traefik v3 como reverse proxy local (`Task/007`) |
| Orquestación | Docker Compose |
| Supervisión de contenedores | Portainer CE (**solo local**) |
| Integración continua | GitHub Actions |

### Uso de Portainer

Portainer CE se usa **exclusivamente en el entorno local**, como panel de supervisión
de Docker: ver contenedores, logs, healthchecks, volúmenes y redes durante el
desarrollo y la validación local.

**Portainer no se despliega en producción** y no forma parte de la arquitectura cloud.

> **Advertencia de privilegio.** Portainer accede al socket del daemon de Docker y
> conserva **capacidad administrativa sobre el host**: puede administrar contenedores,
> redes y volúmenes de este y de cualquier otro proyecto de la máquina. El montaje `:ro`
> del socket protege el **archivo**, pero **no** convierte la Docker API en solo lectura,
> y la separación de redes tampoco limita esas acciones. El riesgo se acepta únicamente
> porque es local, se publica en `127.0.0.1` y exige autenticación propia.
> **No lo expongas a la red local ni a internet.** Detalle:
> [runbook §2.1](docs/runbooks/local-environment.md).

### Levantar el entorno local

Docker Compose y Docker Desktop son las herramientas soportadas. Portainer
queda retirado de la operación del proyecto. Su perfil conserva el contenedor
archivado y detenido. Para reanudar el blog, enumera sus servicios existentes.

```powershell
docker compose start postgres minio backend frontend traefik
docker compose ps
```

Para una instalación nueva, prepara el OCI verificado de PostgreSQL y sigue las
migraciones y el aprovisionamiento local. [Construcción de PostgreSQL](docker/postgres/README.md) ·
[Runbook de arranque](docs/runbooks/local-environment.md#4-arranque).

| Servicio | Acceso local |
| --- | --- |
| **Sitio y API** (tras Traefik v3) | **`http://localhost:8081`** |
| PostgreSQL | `127.0.0.1:55432` |
| MinIO — API S3 | `http://127.0.0.1:9000` |
| MinIO — consola | `http://127.0.0.1:9001` |
| Portainer | Pausado. Consola habitual en `https://127.0.0.1:9444` cuando se autorice su reactivación |

Desde `Task/007` el entorno integra tambien **frontend**, **backend** y **Traefik v3**:

```
navegador -> Traefik v3 :8081
                 |
                 +-- /health, /api/ --> backend (FastAPI) --> PostgreSQL
                 |                                       + -> MinIO (alcanzable,
                 |                                                   sin uso aplicativo)
                 +-- resto ----------> frontend (React estatico)
```

El sitio y el API **comparten origen**, asi que el navegador no exige CORS. `backend` y
`frontend` **no publican puertos**: solo se llega a ellos por el proxy. Sus imagenes se
construyen desde los repositorios hermanos, que deben estar clonados junto a este.

Todos los puertos se publican **solo en la interfaz de loopback**. Operación completa,
verificación y diagnóstico: [docs/runbooks/local-environment.md](docs/runbooks/local-environment.md).

### Respaldo del entorno local

Durante la pausa de Portainer, respalda PostgreSQL y MinIO con el procedimiento
de `Task/004`.

```powershell
cd scripts\backup
.\New-LocalBackup.ps1 -SkipPortainer # crear el backup durante la pausa
.\Test-LocalBackup.ps1             # verificar su integridad
.\Restore-LocalBackupTest.ps1      # probar la restauracion en aislamiento
```

El script guarda las copias **fuera de los volúmenes de Docker**, con manifiesto
y checksums SHA-256 por ejecución. En MinIO cubre el **contenido, los
metadatos y los tags** de la versión actual de cada objeto; el historial de versiones
queda fuera del alcance y el script lo detecta en lugar de ignorarlo. Procedimiento
completo y recuperación paso a paso:
[docs/runbooks/local-backup-and-recovery.md](docs/runbooks/local-backup-and-recovery.md) ·
Referencia de los scripts: [scripts/backup/](scripts/backup/README.md).

> **`docker compose down -v` destruye la base de datos y los objetos.** Haz un backup
> antes. Los conjuntos se guardan en `local-backups/`, que está **ignorado por Git** y
> contiene información sensible: no los versiones ni los compartas.

---

## 4. Arquitectura cloud objetivo (bajo costo)

> **Enmienda de `Task/028.2`, aprobada el 2026-09-27.**
> [ADR-010](docs/adr/ADR-010-production-postgresql-on-rds.md) —**Aceptada**— sustituye el
> PostgreSQL autogestionado en VPS por **Amazon RDS for PostgreSQL privado**, con la
> Lambda conectada a la VPC y **sin NAT Gateway** por defecto. Las filas y apartados
> afectados se marcan abajo; el modelo VPS se conserva como historia. **No autoriza crear
> recursos.**

| Responsabilidad | Servicio previsto |
| --- | --- |
| Frontend | Cloudflare Pages |
| Entrada HTTP | Amazon API Gateway (HTTP API) |
| Backend | AWS Lambda ejecutando FastAPI |
| Archivos e imágenes | Amazon S3 |
| Base de datos | **PostgreSQL autogestionado en VPS externo**, con PgBouncer delante. *(Desde el 2026-09-27: **Amazon RDS for PostgreSQL privado**)* |
| Configuración | AWS SSM Parameter Store |
| Logs y métricas (AWS) | Amazon CloudWatch **mínimo** (retención corta y explícita) |
| Observabilidad central | **Grafana Cloud**, alimentado desde el VPS por **Grafana Alloy**. *(Desde el 2026-09-27: alimentado desde CloudWatch por **D-20**; sin agente de host)* |
| Secretos del VPS | **Cifrados**, con la clave fuera del repositorio (herramienta pendiente, **D-17**). *(Desde el 2026-09-27: sin host; credenciales de la base de datos y KMS según **D-23**)* |
| CI/CD | GitHub Actions |
| Infraestructura como código | Terraform |

Detalle y justificación: [ADR-003](docs/adr/ADR-003-serverless-low-cost-cloud.md),
[ADR-008](docs/adr/ADR-008-observability-grafana-cloud-and-alloy.md) (**Aceptada**) y
[docs/architecture/local-to-cloud-mapping.md](docs/architecture/local-to-cloud-mapping.md).

> El diagrama versionado [`images/Infraestructura.png`](images/Infraestructura.png) es la
> **vista visual vigente** de la arquitectura objetivo. Su contraparte **textual** —la que
> permite razonar sobre la arquitectura sin mirar la imagen— es
> [`docs/architecture/target-production-architecture.md`](docs/architecture/target-production-architecture.md).
> *(Con la enmienda, la imagen **diverge en la capa de datos** hasta que el usuario
> la actualice; para esa capa manda el texto.)*

### Observabilidad de producción — dos planos

Producción vive en **dos sitios**, y por eso la observabilidad tiene dos planos:

```
AWS      → CloudWatch minimo (logs y metricas nativas, retencion corta)
VPS      → Grafana Alloy ──► Grafana Cloud (plano central: ver, consultar, alertar)
CloudWatch ····► Grafana Cloud   (integracion segura/IAM — contemplada, NO implementada)
```

**CloudWatch no desaparece** y **no observa el VPS**. **No se autohospedan Grafana,
Prometheus ni Loki** en el VPS: sus recursos son de PostgreSQL. El tier gratuito de Grafana
Cloud es una **preferencia presupuestaria**, no una dependencia arquitectónica; los precios
y límites se verifican en `Task/041`.

*(Enmienda: sin VPS, toda la producción observada vive en AWS. CloudWatch recoge
Lambda, API Gateway y las métricas nativas de RDS; Grafana Cloud recibe datos **solo** por
**D-20**, que `Task/031` decide e implementa. Plan y límites de Grafana se verifican antes
de integrar —**D-19**— y otra vez en `Task/041`.)*

Estrategia completa:
[`docs/architecture/target-production-architecture.md`](docs/architecture/target-production-architecture.md) ·
[ADR-008](docs/adr/ADR-008-observability-grafana-cloud-and-alloy.md) — **Aceptada**
(2026-08-23, `Task/006.2`).

### Papel de Docker

**Docker sí se utiliza**: es el entorno de desarrollo local, la integración local
(`Task/007`), el *build* y test reproducibles, y el laboratorio AWS local. Lo que **no** es,
es un **runtime obligatorio de producción**: el frontend son estáticos en Cloudflare Pages,
el backend es un **artefacto ZIP** en Lambda —**ECR sigue excluido**— y **Portainer no llega
a producción**.

### Base de datos de producción — RDS privado

**[ADR-010](docs/adr/ADR-010-production-postgresql-on-rds.md), Aceptada el 2026-09-27.**
PostgreSQL de producción en **Amazon RDS privado**: subnets privadas, sin
acceso público, TLS con validación de CA y *hostname*, cifrado con KMS y credenciales SQL
separadas. La Lambda se conecta a la VPC; **NAT no es consecuencia de RDS** y el candidato
preferido no lo usa. El motivo del cambio son los **créditos AWS disponibles** y la
**prioridad de aprender** servicios administrados. **RDS no es gratis**: tiene costo fijo
aunque no haya tráfico, y los créditos reducen el desembolso, no el costo bruto, que se
evalúa frente a **D-13** (USD 5 AWS / USD 20 global).

```
Cloudflare Pages → API Gateway → Lambda (FastAPI, en VPC) ──TLS──► RDS PostgreSQL (privado)
```

`Task/029` **decide y prepara, sin provisionar**; `Task/030` crea el backend de estado y
S3; `Task/031` provisiona red y RDS y demuestra un restore; `Task/032` conecta la Lambda;
`Task/036`/`Task/038` migran por un canal privado; `Task/040` valida carga, restore y DR.
Región, clase, Single-AZ o Multi-AZ, RDS Proxy y *endpoints* se deciden con datos.
Estrategia: [`docs/architecture/production-postgresql-rds.md`](docs/architecture/production-postgresql-rds.md).

<details>
<summary>Historia — «Base de datos de producción — VPS externo», vigente del 2026-08-15 al 2026-09-27</summary>

PostgreSQL de producción será **autogestionado en un VPS económico**, con **PgBouncer** como
único endpoint externo de la capa de datos y **PostgreSQL nunca expuesto a Internet**. El
backend **permanece en AWS Lambda** y se conecta por **TLS**. Motivo: evitar que la base de datos domine la factura
de una arquitectura que, por lo demás, escala a cero — y aprender operación real.

```
Cloudflare Pages → API Gateway → Lambda (FastAPI) ──TLS──► PgBouncer → PostgreSQL (VPS)
```

Estrategia completa:
[`docs/architecture/production-postgresql-vps.md`](docs/architecture/production-postgresql-vps.md) ·
[ADR-007](docs/adr/ADR-007-production-postgresql-on-vps.md) — **Aceptada** (2026-08-15). El **proveedor, la región y el tamaño se deciden en `Task/029`**.

</details>

### AWS Local Parity — laboratorio local de infraestructura

Antes de crear un solo recurso real, la infraestructura se desarrolla, se aprende, se
provisiona y se destruye **localmente**: la misma definición de Terraform se aplica contra
un emulador AWS local, sin cuenta y sin costo. **No sustituye** al entorno local de
desarrollo (Docker Compose, PostgreSQL, MinIO, Portainer) y **AWS real sigue siendo la
autoridad final**.

Estrategia completa:
[`docs/architecture/aws-local-parity.md`](docs/architecture/aws-local-parity.md) ·
[ADR-006](docs/adr/ADR-006-local-aws-parity-with-floci.md) — **Aceptada** (2026-08-15).

La estrategia está aprobada; **la implementación llega en `Task/025`**. *(Corrección de
drift de `Task/028.2`: `Task/025` y `Task/026` están aprobadas; el grafo de 21 recursos tiene
evidencia **local**. La red y RDS de la enmienda están **No evaluadas**.)*

### Servicios que NO usaremos inicialmente

- Amazon EC2
- Amazon ECR
- Amazon ECS Fargate
- Amazon EKS
- Application Load Balancer
- NAT Gateway
- Portainer en producción
- ~~**Amazon RDS**~~ *(añadido por `Task/005.3`; **retirado de esta lista el 2026-09-27**
  por `Task/028.2`, al aceptarse ADR-010)*

Motivo: costo fijo mensual y complejidad operativa desproporcionados para un blog
personal de bajo tráfico. *(Con RDS, ese costo fijo se acepta conscientemente y se evalúa
frente a **D-13**. **NAT Gateway sigue excluido.**)*

---

## 4.1 Alcance del producto

El alcance del MVP, los flujos de usuario y el modelo de contenido están definidos en
[`docs/product/`](docs/product/):

- [MVP_SCOPE.md](docs/product/MVP_SCOPE.md) — qué construimos y qué queda fuera.
- [USER_FLOWS.md](docs/product/USER_FLOWS.md) — flujos públicos y administrativos.
- [CONTENT_MODEL.md](docs/product/CONTENT_MODEL.md) — tipos de contenido (conceptual).

La arquitectura de software está en
[`docs/architecture/software-architecture.md`](docs/architecture/software-architecture.md)
y las convenciones de API en
[`docs/architecture/api-contracts.md`](docs/architecture/api-contracts.md).

---

## 5. Dónde está el roadmap

```
docker-compose.yml                     ← entorno local: PostgreSQL, MinIO, Portainer
.env.example                           ← variables del entorno local (valores ficticios)
scripts/
└── backup/                            ← respaldo, verificación y restauración local
docs/
├── runbooks/
│   ├── local-environment.md           ← arranque, parada, verificación, diagnóstico
│   └── local-backup-and-recovery.md   ← respaldo y recuperación
├── project-management/
│   ├── ROADMAP.md                     ← etapas, tareas, dependencias y avance
│   ├── STATUS.md                      ← estado vigente (fuente rápida de consulta)
│   ├── WORKFLOW.md                    ← proceso de trabajo y cierre de tareas
│   ├── TASK_TEMPLATE.md               ← plantilla reutilizable de tarea
│   └── DEFINITION_OF_DONE.md          ← criterios de "terminado"
├── product/
│   ├── MVP_SCOPE.md                   ← qué construimos y qué no
│   ├── USER_FLOWS.md                  ← flujos públicos y administrativos
│   └── CONTENT_MODEL.md               ← tipos de contenido (conceptual)
├── stages/                            ← una ficha por etapa (STAGE-00 … STAGE-12)
├── tasks/                             ← ficha detallada de cada tarea ejecutada
├── architecture/
│   ├── overview.md                    ← visión de conjunto
│   ├── software-architecture.md       ← organización de backend y frontend
│   ├── api-contracts.md               ← convenciones de API
│   ├── non-functional-requirements.md ← 59 requisitos: seguridad, rendimiento, SEO…
│   ├── security-boundaries.md         ← qué puede hablar con qué
│   ├── open-decisions.md              ← decisiones diferidas
│   ├── local-to-cloud-mapping.md      ← correspondencia local → nube
│   ├── aws-local-parity.md            ← estrategia de IaC local (AWS Local Parity)
│   ├── production-postgresql-rds.md   ← capa de datos en RDS privado (vigente, ADR-010)
│   ├── production-postgresql-vps.md   ← capa de datos en VPS externo (histórico; reemplazado)
│   └── target-production-architecture.md ← arquitectura objetivo de producción (texto)
├── adr/                               ← decisiones arquitectónicas
└── task-reports/                      ← reportes finales de ejecución
```

---

## 6. Cómo consultar las tareas pendientes

1. Abre [`docs/project-management/STATUS.md`](docs/project-management/STATUS.md):
   contiene la tabla completa de las 41 tareas con su estado.
2. Filtra por estado `Pendiente`.
3. Verifica las dependencias de la tarea en
   [`docs/project-management/ROADMAP.md`](docs/project-management/ROADMAP.md).
4. Lee la ficha de la etapa correspondiente en [`docs/stages/`](docs/stages/).

Estados oficiales: `Pendiente`, `En progreso`, `Lista para validación`, `Aprobada`,
`Bloqueada`, `Descartada`.

> Una tarea **solo puede quedar `Aprobada` cuando el usuario lo autoriza explícitamente**.

---

## 7. Estrategia de ramas

- `main` — versión estable o liberable. **Única base permitida de las ramas Task.**
- `dev` — **solo integración** de tareas aprobadas. **Nunca base de una Task.**
- `Task/<numero>-<nombre>` — trabajo aislado de una tarea, creado **desde `main`**.

> **Invariante crítico.** Toda rama `Task/<...>` nace desde `main` actualizado y limpio.
> `dev` recibe la tarea aprobada por merge, y tras la fusión manual del PR se normaliza
> `main → dev`. Motivo y validaciones obligatorias:
> [WORKFLOW §2.1](docs/project-management/WORKFLOW.md).

```
main ──► Task/<nombre> ──► dev (integración)
                       └─► PR Task → main ──► usuario fusiona ──► main → dev
```

`main` y `dev` existen y están publicadas en los tres repositorios. Estado vigente de las
ramas en [`docs/project-management/STATUS.md`](docs/project-management/STATUS.md), sección
*Estado de los repositorios*.

---

## 8. Contribución

Ver [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Instrucciones para Claude Code

- [Guía de configuración y restauración](docs/claude/README.md)
- [Instrucciones versionadas del proyecto](docs/claude/PROJECT_INSTRUCTIONS.md)

El workspace utiliza un `CLAUDE.md` raíz no versionado que importa las
instrucciones persistentes y versionadas de este repositorio.
