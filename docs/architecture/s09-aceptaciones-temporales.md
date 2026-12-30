# S-09 — Aceptaciones temporales del 27 de diciembre de 2026

El propietario del proyecto aceptó el **2026-12-27** el riesgo de 40 hallazgos
conocidos para recuperar CI: 39 HIGH de infraestructura y uno MEDIUM del backend.
**Ninguno está corregido.** Siguen presentes en los artefactos y CI los imprime en
cada ejecución.

**Una CI verde no autoriza un despliegue.** El
[gate de Lambda](../../scripts/lambda_gate/gate.py) exige cero hallazgos de
`pip-audit` y cero accionables en el ZIP, en Terraform y en el provider. Estas
aceptaciones, por sí solas, no lo cambian.

> **2026-12-29.** El propietario aceptó además desplegar Task033 con los 13
> hallazgos de Pillow, Terraform y el provider de esta lista. Es una
> [excepción aparte](task033-api-gateway-design.md#151-decisiones-del-2026-12-29),
> con su propia lista y las mismas fechas. Se desplegó ese día. S-09 y sus aceptaciones no
> cambian.
>
> **2026-12-30.** Esa excepción ya se usó. La sustituye
> [la de Task034](task034-cloudflare-pages-design.md#11-gate-y-costo): solo los 12 hallazgos de Terraform y
> del provider, sin Pillow, para dos cambios y con las mismas fechas.

## Fechas y corrección esperada

| Artefacto | Hallazgos | Revisión | Vence después del | Corrección esperada |
| --- | --- | --- | --- | --- |
| Backend: Pillow 13.0.0, en los dos *locks* y en la imagen | 1 MEDIUM | 2027-01-02 | 2027-01-09 | Pillow 13.1.0, prevista para el 2 de enero |
| Provider AWS 6.72.0 | 6 HIGH | 2027-01-15 | 2027-01-31 | Versión oficial con Go 1.27.5 y `x/net` 0.64.0 o posteriores |
| Terraform 1.17.1 | 6 HIGH | 2027-01-15 | 2027-01-31 | Versión oficial con Go 1.26.12 o 1.27.5, `x/net` 0.64.0 y `klauspost/compress` 1.20.2 o posteriores |
| Floci 2.3.0 | 6 HIGH | 2027-01-15 | 2027-01-31 | Versión estable con glibc `2.34-290.el9_9.3` o posterior |
| Derivado propio de MinIO y `mc` | 21 HIGH | 2027-01-15 | 2027-01-31 | Reconstruirlo con Go 1.27.5, `x/net` 0.64.0, `klauspost/compress` 1.20.2, `thrift` 0.24.0 y glibc `2.34-290.el9_9.3` |

Las fechas son UTC: el último día válido termina a las 18:00 de Guatemala.

**Motivo.** Recuperar CI mientras se corrigen. El 27 de diciembre no hay ninguna
versión oficial de Pillow, del provider, de Terraform ni de Floci sin estos
hallazgos: el provider 6.75.0 conserva los seis, Terraform 1.17.3 conserva cinco y
Floci 2.7.0 conserva tres. MinIO sí puede corregirse reconstruyendo el derivado. Ese
trabajo está preparado, pero no se ha hecho.

Los 10 hallazgos de MinIO aceptados antes (**R-018-3**) y el de Portainer no
cambian.

## Riesgo de cada CVE

| CVE | Componente | Qué puede ocurrir |
| --- | --- | --- |
| CVE-2026-97044 | Biblioteca estándar de Go y `x/net` | Un nombre de host largo e inválido consume CPU en exceso |
| CVE-2026-97048 | Biblioteca estándar de Go | Una cabecera `Content-Type` o `Content-Disposition` manipulada consume memoria en exceso |
| CVE-2026-97049 | Biblioteca estándar de Go | Una cabecera `Content-Disposition` larga queda en memoria sin contar para los límites |
| CVE-2026-97050 | Biblioteca estándar de Go | Un JSON manipulado consume CPU o memoria en exceso |
| CVE-2026-97053 | Biblioteca estándar de Go | Con un proxy `https://`, una petición HTTPS puede llegar al proxy, que vería su contenido |
| CVE-2026-116591 | `klauspost/compress` | Un contenido zstd manipulado termina el proceso |
| CVE-2026-48586 | Apache Thrift | Unos datos muy comprimidos consumen recursos en exceso al descomprimirse |
| CVE-2026-136270 | glibc | Quien ya ejecuta programas en el sistema puede ganar privilegios mediante un programa setuid |
| CVE-2026-146838 | glibc | Desbordamiento de búfer al convertir texto a CP1255 o CP1258, con posible ejecución de código |
| CVE-2026-137940 | Pillow | Una división o un módulo de `ImageMath` con `INT32_MIN` entre −1 termina el proceso |

Qué limita la exposición de cada artefacto:

- **Terraform y provider.** Son herramientas de línea de comandos del operador, del
  laboratorio y de CI. No atienden conexiones externas ni se despliegan.
- **Floci.** Solo existe en el laboratorio local, publicado en `127.0.0.1`. Ya se
  ejecuta como root y con el socket de Docker (**R-22**).
- **MinIO.** Solo es local, publicado en `127.0.0.1`, sin capacidades de Linux, sin
  posibilidad de ganar privilegios y con el sistema de archivos de solo lectura.
  Producción usa S3.
- **Pillow.** La aplicación no usa `ImageMath` y solo admite JPEG, PNG y WebP.

No se analizó si los binarios llegan a ejecutar el código vulnerable de Go
(`govulncheck`). El riesgo se acepta tal como lo informa Trivy.

## Identidades aceptadas

| Artefacto | Paquete y versión instalada | Corregido en | CVE |
| --- | --- | --- | --- |
| Provider AWS | `stdlib` v1.27.3 | 1.26.12, 1.27.5 | CVE-2026-97044, CVE-2026-97048, CVE-2026-97049, CVE-2026-97053 |
| Provider AWS | `stdlib` v1.27.3 | 1.27.5 | CVE-2026-97050 |
| Provider AWS | `golang.org/x/net` v0.62.0 | 0.64.0 | CVE-2026-97044 |
| Terraform | `stdlib` v1.26.10 | 1.26.12, 1.27.5 | CVE-2026-97044, CVE-2026-97048, CVE-2026-97049, CVE-2026-97053 |
| Terraform | `golang.org/x/net` v0.62.0 | 0.64.0 | CVE-2026-97044 |
| Terraform | `github.com/klauspost/compress` v1.19.1 | 1.20.2 | CVE-2026-116591 |
| Floci | `glibc`, `glibc-common` y `glibc-minimal-langpack` 2.34-283.el9_8 | 2.34-290.el9_9.2 | CVE-2026-136270 |
| Floci | `glibc`, `glibc-common` y `glibc-minimal-langpack` 2.34-283.el9_8 | 2.34-290.el9_9.3 | CVE-2026-146838 |
| `minio` y `mc` | `stdlib` v1.27.3 | 1.26.12, 1.27.5 | CVE-2026-97044, CVE-2026-97048, CVE-2026-97049, CVE-2026-97053 |
| `minio` y `mc` | `stdlib` v1.27.3 | 1.27.5 | CVE-2026-97050 |
| `minio` y `mc` | `golang.org/x/net` v0.62.0 | 0.64.0 | CVE-2026-97044 |
| `minio` y `mc` | `github.com/klauspost/compress` v1.18.7 | 1.20.2 | CVE-2026-116591 |
| `minio` | `github.com/apache/thrift` v0.21.0 | 0.24.0 | CVE-2026-48586 |
| Imagen de MinIO | `glibc`, `glibc-common` y `glibc-minimal-langpack` 2.34-168.el9_6.23 | 2.34-290.el9_9.2 | CVE-2026-136270 |
| Imagen de MinIO | `glibc`, `glibc-common` y `glibc-minimal-langpack` 2.34-168.el9_6.23 | 2.34-290.el9_9.3 | CVE-2026-146838 |
| Backend | `pillow` 13.0.0 | Sin versión publicada | CVE-2026-137940 |

Cada paquete y cada binario cuenta por separado. La lista se comparó el 2026-12-27
con Trivy 0.74.0 y su base de las 19:05 UTC de ese día. No apareció ningún accionable
fuera de ella y de los 10 anteriores de MinIO. Portainer está fuera del alcance
soportado y no se escaneó.

## Cómo lo comprueba CI

En infraestructura, cada aceptación es una entrada de
[`vulnerability-baseline.json`](../../security/vulnerability-baseline.json) con
`temporary`, `review_on` y `expires_after`. El
[gate de S-09](../../scripts/security/vulnerability_gate.py) compara CVE, paquete,
severidad, versión instalada, versión corregida y ubicación dentro del artefacto, y
exige además el digest o el SHA-256 aceptado.

| Situación | Resultado |
| --- | --- |
| La aceptación coincide y está vigente | Verde, con el hallazgo impreso |
| Pasó la fecha de revisión | Verde, con un aviso |
| Pasó la fecha de vencimiento | Rojo |
| Aparece un hallazgo accionable nuevo, o cambia un dato de uno aceptado | Rojo |
| Cambia el artefacto | Rojo |
| Falta un informe, está vacío o no tiene entrada en el baseline | Rojo |
| Un hallazgo aceptado desaparece | Aviso en infraestructura; rojo en backend |

En backend, `pip-audit` solo sabe ignorar un identificador completo, sin fecha ni
versión. Por eso `scripts/auditar_dependencias.py`, de `personal-blog-backend`, lee
su informe y aplica la misma regla. La severidad la comprueba sobre la imagen,
porque `pip-audit` no la publica.

Lo prueban `tests/security` en este repositorio y
`tests/unit/test_auditoria_de_dependencias.py` en el backend.

### Qué cambió en las reglas

1. El provider AWS tiene entrada propia en el baseline, ligada al SHA-256 del ZIP
   oficial. Antes, su paso exigía cero accionables y fallaba antes del gate.
2. Ese paso descarga el ZIP oficial, comprueba su SHA-256 y exige que el binario
   instalado por `terraform init` sea idéntico. Conserva el rechazo de un informe
   vacío.
3. La comprobación de coherencia entre el baseline, el workflow y el lanzador del
   laboratorio cubre también el provider.
4. Un informe sin entrada en el baseline es un error. Antes no se comparaba con nada.
5. El backend admite aceptaciones temporales exactas y con fecha. Antes no admitía
   ninguna.

No hay comodines, umbrales, `.trivyignore`, `continue-on-error` ni pasos
desactivados.

## En la revisión

1. Buscar una versión oficial que corrija los hallazgos y escanearla antes de
   adoptarla. Floci 2.7.0 exige además
   `FLOCI_SERVICES_EC2_VPC_NETWORKS_ENABLED=false`: sin esa variable, da salida a
   Internet a las Lambda del laboratorio.
2. Al adoptarla, retirar sus aceptaciones en el mismo cambio.
3. Si la fecha llega sin corrección, CI vuelve a rojo. Prorrogar una aceptación
   requiere otra decisión explícita del propietario.
