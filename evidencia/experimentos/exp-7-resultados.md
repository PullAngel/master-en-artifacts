# Resultados de EXP-7: Tarjetas de repaso en la cuenta A

Empezado el 2026-12-16. Procedimiento en `exp-7-tarjetas/LEEME.md`. Este archivo es el registro detallado; el registro de evidencia cita estos resultados como E55.

Son observaciones de un experimento propio, en una cuenta y una fecha. No son afirmaciones de Anthropic ni garantías para otras cuentas, planes o fechas.

## Qué se probó

| Dato | Valor |
|---|---|
| Paquete | `evidencia/experimentos/exp-7-tarjetas/`, versión 0.1.0 |
| `index.html` | 22016 bytes, sha256 `e914619c3edf1a884581b4e79679645709a1b08525a15f0bafad83aa3d29c311` (el del manifiesto) |
| Cambio respecto del commit 04d92a6 | Antes de publicar se agregó al final de la página el script que repone los campos escritos cuando llega una versión nueva, como pide la guía de publicación del servidor. La lógica de la app no cambió. Simulación y validadores corridos de nuevo: 13 de 13 |
| Capacidades | `db` con la regla `mazos` (read `owner`, write `owner`) y `sample` vacío |
| Cuenta | A, la del autor, de pago. Publicado con su permiso (mensaje del 2026-12-16 a las 18:51 UTC), privado y sin compartir |

El slug, el enlace y los ids de versión no se copian a este repo (regla de ids privados). Están en el registro del canal donde se corrió.

## Etapa de servidor (F-EXP7-S, real en claude.ai)

| Paso del LEEME | Resultado | Detalle |
|---|---|---|
| 1. `probar_todo` | Aprobado | 13 de 13 (estática, entorno y simulación) |
| 2. Publicar en privado | Aprobado | `publish_files` desde el repo, una vez. Quedó visible solo para el dueño. La respuesta avisó que la página usa `db` y `sample` sin declararlos |
| 3. Declarar | Aprobado | `declare_capabilities` con las capacidades del manifiesto. Creó una segunda versión e informó contrato 0.2.110, igual que en EXP-6a (E48) |
| 4. Comprobar lo publicado | Aprobado | `read_declaration` justo después de declarar: igual al manifiesto. `list_files`: 22016 bytes y el sha256 del manifiesto. `db_rules_get`: la regla `mazos` con `owner` y `owner` |
| 5. Semilla | Aprobado | `db_write` de `mazos/ejemplo` con el contenido de `semillas/mazo-ejemplo.json`; `db_get` lo devolvió igual, versión 1. Antes de escribir, la colección `mazos` estaba vacía |
| Extra | Observado | `db_get` de `mazos/ejemplo` como rol `view` dio `exists: false`. Es la simulación de rol del servidor, no otra persona |

En la cuenta A, `read_declaration` funcionó justo después de declarar. En la cuenta B de EXP-6a falló (E50). Un caso en cada cuenta no alcanza para saber de qué depende.

## Etapa en la página (pendiente)

Necesita que el autor abra la página en claude.ai. Nada de esto se corrió todavía.

| Comprobación | Quién | Estado |
|---|---|---|
| Autoprueba: validador, `use("db")`, `use("sample")`, `limits()`, escribir, leer y borrar en `db`, ver la semilla | Autor, un botón | Sin probar |
| Llamada corta a Claude | Autor, un botón | Sin probar |
| Detener una llamada (E45) | Autor, un botón | Sin probar |
| Actualizar un documento (`update` al marcar una tarjeta como sabida) | Autor, tres botones en el mazo de ejemplo | Sin probar |
| Corroborar desde el servidor los documentos que escribió la página | Claude | Sin probar |
