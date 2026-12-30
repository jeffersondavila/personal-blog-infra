# TASK-034 — Reporte de Cloudflare Pages y aviso por correo

**2026-12-30 (America/Guatemala). Task034 está En progreso.** La implementación offline está terminada. Falta publicar
el sitio en Cloudflare, que está autorizado con condiciones, y cambiar AWS, que no lo está. **La API sigue cerrada.**

[Ficha](../tasks/TASK-034-deploy-cloudflare-pages.md) ·
[Diseño y decisiones](../architecture/task034-cloudflare-pages-design.md) ·
[Runbook](../runbooks/task034-cloudflare-pages.md)

## 1. Qué cambió

| Repositorio | Cambio |
| --- | --- |
| frontend | El build genera las cabeceras, las rutas y la página 404 que lee Pages. Las cabeceras salen de la misma fuente que las de nginx |
| frontend | Herramienta de publicación: comprueba las condiciones, publica, verifica desde fuera y vuelve a una publicación anterior. El nombre del proyecto es un parámetro |
| infra | `terraform-api` crea el tópico del aviso, limita su política a las dos alarmas y las conecta |
| infra | `api_cerrada`, variable obligatoria: aplicar `terraform-api` ya no reabre la API por descuido |
| infra | El laboratorio crea, comprueba y destruye el aviso, y ensaya la API declarada cerrada |
| infra | Fase nueva `aviso-api` en el gate, y excepción limitada a los dos cambios de esta tarea |
| infra | Runbook de publicación, aviso, actualización de la Lambda y reversión |

El backend no cambia. Para la Lambda basta con el ZIP con Pillow corregido y dos variables.

## 2. Evidencia test-first

Las pruebas se escribieron antes que la implementación y fallaron por la razón esperada.

| Pieza | Qué fallaba | Después |
| --- | --- | --- |
| Archivos de Pages | No existían `_headers`, `_redirects` ni `404.html` | 768 pruebas en la suite completa |
| Volver a una publicación y tokens de cuenta | 4 pruebas: faltaban las órdenes y la ruta de comprobación | 38 pruebas de la herramienta |
| Terraform | Faltaban el tópico, su política y `api_cerrada` | 23 pruebas |
| Laboratorio | Faltaban el inventario de SNS y el ensayo de cierre | 389 pruebas |
| Gate | No existía la fase `aviso-api` y la excepción era la de Task033 | 102 pruebas |

Las pruebas del gate usan un plan real de Terraform contra Floci, partiendo del código de Task033 y de la API cerrada.

## 3. Ensayos

**Emulador de Pages.** 339 comprobaciones sobre el sitio construido: rutas conocidas, barra final, 404,
cabeceras, caché y `noindex`. Sin diferencias.

**Floci 2.3.0.** Ciclo completo desde cero, con código de salida 0: creación, rutas, segundo plan sin cambios, destrucción,
reconstrucción y segunda destrucción. Con la API cerrada por comando y declarada cerrada, el plan ya no propone
reabrirla. No quedó ningún recurso, y los contenedores, volúmenes, redes e imágenes habituales son los mismos que antes.

**Regresión.** En infra pasan también las suites `security` (164), `oidc` (63, una omitida), `terraform_state` (12) y
`terraform_datos` (726). No hay enlaces rotos ni secretos.

En el frontend, una prueba falló una vez con otra suite pesada en marcha en el mismo equipo. No se conservó su nombre. Sin
esa carga pasan las 768, y el CI también.

**Gate con el state real.** Las comprobaciones de valores, diferencias, enlaces y salidas se ejecutaron también contra el
segundo plan que se guardó de AWS en Task033, en solo lectura y sin contactar con AWS. Lo admiten.

## 4. Decisiones de implementación

- **La política del tópico se construye con los datos de entrada**, no con los nombres que devuelve AWS. Así el plan la
  muestra completa y el gate puede comprobarla antes del apply.
- **La excepción se agota.** En la Lambda solo vale para sustituir el ZIP de Task033. En el aviso, el tópico
  solo se crea una vez.
- **La fase `api` exige el grafo nuevo**: trece altas y la API cerrada. Sirve para reconstruirla desde cero.
- **El token no puede leer sus permisos.** La herramienta comprueba que Cloudflare lo rechaza fuera de Pages y el
  usuario confirma el resumen que ve al crearlo.
- **La suscripción del correo no está en Terraform**: la dirección quedaría en el state.

## 5. Qué no prueba lo anterior

- El emulador no es Cloudflare. Lo publicado se comprueba desde fuera.
- Floci no envía correos ni evalúa las alarmas. Eso solo se prueba en AWS.
- El CORS desde la dirección publicada exige la Lambda actualizada.

## 6. Hallazgos de seguridad

- Terraform y el provider: 12 hallazgos conocidos, **sin corregir**, aceptados hasta el 2027-01-31.
- Pillow: **sin corregir** en la Lambda desplegada. La excepción de despliegue ya no lo admite, así que la actualización
  espera su versión corregida. Su aceptación en CI vence el 2027-01-09.
- `npm audit`: 0 avisos en el sitio y en la herramienta.
- S-09 no cambió.

## 7. Qué falta

1. Publicar en Cloudflare y comprobarlo, incluida la vuelta a una publicación anterior.
2. Con autorización aparte: el aviso por correo y la actualización de la Lambda.
