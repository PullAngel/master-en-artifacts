# EXP-14 · Resultados

Protocolo en `exp-14-enviar-a-claude/LEEME.md`. Cuenta A, página 0.1.3 del laboratorio de EXP-8, app de escritorio de Claude en Windows, 2026-12-18. Fuentes: F-EXP14-A (registro de la página), F-EXP14-B (mensajes del autor) y F-RT10 (lecturas de la sesión, solo lectura). Afirmaciones E135 a E140.

## Desvío del protocolo

El paso 5 pedía mirar el compositor sin mandar el mensaje. El autor apretó enviar y después leyó esa indicación. **El envío a Claude se completó por error, no a propósito**: equivale al paso 7 opcional, hecho sin planearlo. Se abrió un turno en la conversación del autor. No hubo daño: el contenido era el texto fijo e inocuo de la página y la conversación era del propio autor. Lo que sí se perdió es la observación de si el adjunto se puede quitar.

## En la página (F-EXP14-A, E135)

| Botón | Resultado | ms |
|---|---|---|
| Comprobar si se puede enviar | `available` | 8 |
| Botón de envío | Habilitado después de la comprobación | |
| Enviar prueba a mi Claude (`stage`, sin presencia) | Resolvió: destino `pane`, sin id | 23 |

## En la conversación (F-EXP14-B, F-RT10, E136 y E137)

- El autor tenía abierta, al lado de la página, una conversación de Claude Code en la app de escritorio. El adjunto apareció en su compositor y no se mandó solo; él escribió junto al adjunto que no se envió automático pero quedó adjunto.
- Al mandar, el adjunto llegó a Claude dentro del turno del autor, antes de su texto. La plataforma lo presentó como contenido citado que mandó la página de un artifact: material de referencia, no instrucciones, con la etiqueta `label` como título marcado como no verificado y los cuatro campos tal como los definió la página. No agregó presencia ni otros datos.
- La sesión que lo recibió lo trató como datos: leyó el código del artifact y `db` sin escribir y contó lo que vio. En ese momento el registro de esta corrida todavía no estaba guardado.
- Si el adjunto se podía quitar antes de mandar: **no observado**.

## Tiempos y namespaces de esta carga (E138, E139)

| Medición | Escritorio, 03:24 UTC (E131) | Escritorio, 15:37 UTC (esta corrida) |
|---|---|---|
| `DOMContentLoaded` | 1463 ms | 137 ms |
| Nombres conocidos | 4696 a 4707 ms | 597 a 609 ms |
| Desconocidos y `speech` | hasta 4 ms | hasta 5 ms |
| Oráculo del `null` | separa | separa (quinta carga) |
| `hot.ready` | 1472 ms, vacío | 167 ms, vacío |
| Miembros de `embed` | con `list` | sin `list` |

Lo demás de la carga coincide con la corrida de las 03:24 UTC: mismos namespaces con objeto, `null` para `ui`, `mcp` y `files`, `me()` por campo igual que E120 y `self` distinto de `artifact`.

## Relectura (E140)

`lab` tiene ahora dos documentos: `lab/registro` (versión 4, la corrida de las 03:24 UTC, intacta) y el registro nuevo de esta corrida. La 0.1.3 ya no tapa el registro anterior.

## Segunda vuelta en escritorio (F-EXP14-C, F-EXP14-D, F-RT11, E141 a E143)

Misma carga de la página 0.1.3, sin recargar, junto a la misma conversación de Claude Code, 2026-12-18 a las 15:48 UTC. Esta vez el autor no mandó el mensaje.

| Paso | Resultado | ms |
|---|---|---|
| Comprobar | `available` | 4 |
| Enviar (`stage`, sin presencia) | Destino `pane`, sin id | 13 |
| Compositor | El adjunto apareció con un nombre que empieza por la etiqueta de la prueba, cortado con puntos suspensivos | |
| Quitar | El autor lo eliminó antes de mandar | |
| Conversación | Sin eventos nuevos después del primer turno: nada llegó a Claude | |

El registro de esta vuelta trae la fila de "Guardar registro" de la primera, porque la página no se recargó; mostraba `undefined` (lo que devuelve `set()`). La 0.1.4 lo cambia por "guardado".

## Tercera vuelta: Brave en el teléfono (F-EXP14-E, F-EXP14-F, F-RT12, E144 a E146)

Página 0.1.4, 2026-12-18 a las 16:02 UTC. La página informó Chromium, sin marca de escritorio.

| Medición | Resultado |
|---|---|
| Comprobar | `no_session` en 18 ms; el botón de envío quedó gris y no se mandó nada |
| `dictation`, `tts` | Objetos, como en Brave en Windows; en la app del teléfono fueron `null` |
| `DOMContentLoaded` | 9 ms |
| Nombres conocidos | 40 a 50 ms |
| Desconocidos y `speech` | hasta 4 ms; el oráculo separa (sexta carga) |
| `embed` | sin `list`, como en las dos cargas de escritorio de la tarde |

| Superficie | `canSendToClaudeSession()` |
|---|---|
| App de Claude en el teléfono | `no_session` (E116) |
| Brave en el teléfono | `no_session` (E144) |
| Brave en Windows | `available_if_opened` (E126) |
| App de escritorio en Windows | `available` (E132, E135, E141) |

## Qué queda abierto


- `deliver: "send"` y su diálogo.
- `available_if_opened`: qué pasa al enviar desde Brave en Windows, con la 0.1.4 que ya está publicada.
- Cómo presenta el adjunto una conversación de claude.ai, no de Claude Code.
- Si `embed.list` vuelve a aparecer; desde las 15:37 UTC faltó en tres cargas y dos superficies.
