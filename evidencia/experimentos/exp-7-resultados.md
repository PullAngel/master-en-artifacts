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

## Etapa en la página (F-EXP7-P, real en claude.ai)

El autor abrió la página en la cuenta A, corrió la autoprueba, probó Claude y Detener, y marcó una tarjeta del mazo de ejemplo como sabida. Pegó el registro a las 19:45 UTC. Avisó que la cuenta se había quedado sin uso, así que no generó tarjetas con un texto propio.

Registro de la página, tal cual lo pegó (versión 0.1.0, formato moa-tarjetas/1, `window.claude` presente):

| Comprobación | Resultado | Detalle |
|---|---|---|
| validador | aprobado | 7 casos |
| use("db") | aprobado | namespace recibido |
| use("sample") | aprobado | función recibida |
| sample.limits() | aprobado | maxPromptBytes 262144, niveles default/complex/quick/inherit |
| db: escribir, leer y borrar | aprobado | leída igual, después de borrar existe: false |
| db: mazos guardados | aprobado | 1 mazos, ejemplo presente, fromCache false |
| llamada a Claude (quick) | parcial | código: rate_limited (usage_limit), 517 ms |
| Detener | aprobado | código: cancelled, 301 ms |

Relectura desde el servidor después del registro (paso 9 del LEEME, solo lectura):

| Qué | Resultado |
|---|---|
| `db_list` de `mazos` | Un solo documento, `ejemplo`, versión 2, actualizado a las 19:37:39 UTC. `sabidas` pasó de `[]` a `[0]`; el resto de los campos es igual a la semilla |
| `db_get` de `mazos/_autoprueba` | `exists: false`: la autoprueba borró su documento |
| `read_declaration` | Sin cambios, igual al manifiesto |

## Estado de cada comprobación

| Comprobación | Estado | Evidencia |
|---|---|---|
| Autoprueba: validador, `use`, `limits()`, escribir, leer y borrar en `db`, ver la semilla | Aprobado | E56 |
| Actualizar un documento existente desde la página (La sabía) | Aprobado, visto desde el servidor | E59 |
| Llamada corta a Claude | Parcial: `rate_limited` con `usage_limit`, cuenta sin uso | E57 |
| Detener una llamada | Parcial. La página rechazó con `cancelled`, pero ninguna llamada había respondido, así que probablemente se cortó antes de que el servidor contestara. No prueba que el servidor deje de escribir | E58. E45 sigue abierta |
| Generar tarjetas con un texto propio, guardar el mazo, recargar | Sin probar: la cuenta estaba sin uso | — |
| Que la regla `owner` frene a otra persona real | Sin probar: solo hay la simulación de rol `view` del servidor | — |

La página marcó Detener como aprobado. Esa corrección quedó en la versión 0.1.1 del paquete (más abajo); el registro de arriba es el de la 0.1.0 y se conserva tal cual.

## Después de la etapa en la página

- Versión 0.1.1 del paquete, solo en el repo: Detener queda parcial cuando ninguna llamada respondió en la misma corrida. Escenario 11 de la simulación lo cubre (54 de 54). `index.html` pasa a 22443 bytes, sha256 `a1fdddd2c46659a8db480b8a363a22092c97ac381d2c7d4594d54044df0278e5`.
- El artifact privado sigue en la 0.1.0. Esa versión, la que se corrió, queda copiada tal cual en `exp-7-tarjetas/historial/0.1.0/index.html` (sha256 `e914619c3edf1a884581b4e79679645709a1b08525a15f0bafad83aa3d29c311`). No se volvió a crear ni a actualizar, porque la cuenta no tiene uso para volver a probar.
- Acciones humanas en esta etapa: abrir la página, tres botones (Correr autoprueba, Probar Claude, Probar Detener), marcar una tarjeta y copiar el registro.

- Versión 0.2.0, también solo en el repo, preparada para EXP-6b: Detener corta una llamada larga cuando otra ya respondió en la carga, el registro se guarda en `mazos/_registro` y sigue tras recargar, y la autoprueba anota la persistencia. La 0.1.1 nunca se publicó; queda en `exp-7-tarjetas/historial/0.1.1/`.

## Qué falta

1. Repetir Probar Claude y Probar Detener en la cuenta A cuando vuelva a tener uso, con la 0.1.1 publicada como versión nueva del mismo artifact privado.
2. Generar un mazo con un texto propio, guardarlo y recargar (pasos 7 y 9 del LEEME).
3. EXP-6b: el mismo paquete en la cuenta B, que en EXP-6a sí respondió a Claude.

Actualización del 2026-12-17: EXP-6b cubrió los puntos 2 y 3 en la cuenta B con la 0.2.0 (E63 a E66, `exp-6b-resultados.md`). Detener también quedó probado allí en la parte de la página (E65). El punto 1 sigue pendiente en la cuenta A.
