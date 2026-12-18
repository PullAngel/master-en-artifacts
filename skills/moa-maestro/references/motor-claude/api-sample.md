# API de `sample`, contrato 0.2.110

Fuente detallada de la biblioteca sobre `sample`. `references/arquitectura/` solo la resume para decidir. Resumen propio de lo que devolvió `describe_capabilities` (con definiciones de tipos) en el servidor MCP de artifacts de claude.ai el 2026-12-16. Etiqueta: runtime-observado. Si la sesión sirve otro contrato, manda la sesión.

Antes de escribir código en una sesión nueva, llama `describe_capabilities` con `capability: "sample"` y compara el número.

## Obtener la función

```js
const sample = await claude.use("sample"); // función, o null
```

- `null`: la vista no puede usar Claude. Esconde la función y deja la página útil sin ella.
- Obtener la función no pregunta nada ni cuesta nada. El permiso aparece en la **primera llamada** de la vista; si la persona lo niega, toda llamada rechaza con `not_granted` hasta que recargue.
- Declaración: `{sample:{}}`. Con imágenes, `{sample:{images:true}}`. Con búsqueda web, `{sample:{webSearch:true}}`.

## Tres funciones

| Llamada | Devuelve |
|---|---|
| `sample(entrada, opciones?)` | `{text, truncated, modelTierApplied, modelApplied?}`; con búsqueda web, también `sources` |
| `sample.json(entrada, opciones?)` | El valor parseado (no el texto) |
| `sample.limits()` | `{maxPromptBytes, images?, tools?, modelTiers?}`. Según el contrato, local, gratis y sin preguntas (E46). Respondió en dos cuentas; si gastó uso no se midió (E52). Una devolvió `maxPromptBytes` 262144 y `modelTiers` con `inherit` (E56) |

Nunca lanza de forma síncrona: todo error es una promesa rechazada.

## Entrada

- Un texto con instrucción, datos y formato pedido; o
- una lista de turnos `{role: "user" | "assistant", content}` que empieza y termina en `user`. Turnos seguidos del mismo rol se leen como uno.
- No hay rol de sistema ni memoria entre llamadas. Las instrucciones fijas van en un primer turno de usuario que la página conserva.
- Tope: 256 KiB de texto en total (`prompt_too_large`). Recorta los datos y descarta los turnos más viejos, nunca el de instrucciones.
- La lista se copia al llamar: cambiarla después no afecta la llamada.

## Opciones

| Opción | Qué hace | Cuidado |
|---|---|---|
| `onText({text, delta})` | Streaming. `text` es la respuesta entera hasta ahora; `delta`, lo nuevo | Asigna `text`; nunca `+= text`. No llega nada mientras Claude piensa, espera turno o el diálogo de permiso está abierto |
| `signal` | Cancela con un `AbortController` | Uno nuevo por llamada: una señal abortada queda abortada. Pasa `ctl.signal`, no el controlador |
| `modelTier` | `quick`, `default` (por defecto), `complex`, `inherit` | `inherit` solo si `limits().modelTiers` lo incluye |
| `model` | Un modelo por id de la API | Solo si la persona pidió ese modelo. Si no está disponible, responde el nivel sin error; `modelApplied` dice si respondió |
| `effort` | `low`, `medium`, `high` | Solo si la persona lo pide |
| `fast` | `auto` (por defecto) o `false` | `false` para trabajo de fondo |
| `cache` | Por defecto, repetir una llamada idéntica en 5 minutos devuelve la respuesta guardada sin costo | `false` en cada turno de un chat y en "otra versión". `{gcTime}` hasta 24 h; `{gcTime, refresh:true}` para un botón Actualizar. Mismo valor en todas las llamadas del mismo prompt |
| `images` | Un `Blob` o lista (`File`, `FileList`, `canvas.toBlob()`) | Solo si `limits().images` existe. Se reducen a unos 1,2 MP. La página no puede bajar imágenes de una URL |
| `tools` | Funciones de la página que Claude puede llamar | Ver abajo y `seguridad-herramientas.md` |
| `webSearch` | `true` en las llamadas que necesitan datos actuales | Solo si `limits()` lo ofrece; no se combina con `tools`; falla en páginas con acceso completo o servidores `host:` |

Una opción desconocida se ignora con un aviso en consola. Un objeto de opciones que no es un objeto plano rechaza con `invalid_request`.

## Herramientas de página

Cada herramienta: `{name, description, inputSchema?, execute(input, context)}`.

- `name`: letras, números, `_` y `-`, único. `description`: qué hace y qué devuelve, hasta 1 KB; es lo único que Claude ve. `inputSchema`: JSON Schema de un objeto, hasta 4 KB, **no se aplica**: valida dentro de `execute`.
- `execute` corre en la página. Devuelve texto o datos simples (hasta 32 KB). Para informar un problema, lanza: Claude recibe el error y sigue.
- `context.signal` aborta con Stop, al terminar la llamada o a los 150 s.
- Varias herramientas de una ronda corren a la vez. Cada ronda es una solicitud paga; una llamada con dos herramientas son tres solicitudes. Nunca se cachea: no pases `cache` salvo `false`.
- Solo donde `limits().tools` existe; si no, `tools_unavailable`.

## Resultado y JSON

- `truncated: true`: la respuesta se cortó por largo o tiempo. Muéstrala con una nota y pide menos la próxima vez.
- `modelTierApplied`: el nivel que respondió. Puede ser uno más barato si el plan de quien mira no tiene el pedido.
- `sample.json` busca un valor JSON en la respuesta entera, dentro de un bloque de código o entre el primer `{`/`[` y el último `}`/`]`. No valida forma ni tipos (E5). Si no encuentra JSON o la respuesta se cortó, rechaza con `invalid_json` y deja la respuesta cruda en `e.text`.

## Errores

Rechazo: `{code, message, text?, reason?}`. Decide por `code`, nunca por `message`. `text` es lo que puedes dejar en pantalla.

| Grupo | Códigos | Qué hace la página |
|---|---|---|
| Lo canceló la página | `cancelled` | Vuelve al estado normal; no se lo digas a la persona |
| Error de la página | `invalid_request`, `prompt_too_large`, `transform_error`, `queue_overflow` | Corrige el código o pide menos. No reintentes |
| Esconder la función en esta vista | `not_granted`, `sampling_disabled`, `not_declared`, `capability_disabled`, `capability_removed` | Esconde lo que usa Claude; no vuelvas a preguntar |
| Esconder solo una parte | `images_unavailable`, `tools_unavailable` | Esconde imágenes o herramientas; el texto sigue |
| Avisar y dejar el control | `rate_limited` (con `reason: "usage_limit"` si es el límite de la persona; visto en EXP-6a con `limits()` respondiendo antes, E49), `session_expired`, `image_rejected`, `refused`, `empty_completion`, `invalid_json`, `upstream_error` | Mensaje claro; la persona decide si reintenta. Con `refused`, borra lo que mostraste |

Un código desconocido se trata como `upstream_error`. Ningún código se reintenta en bucle.

## Costo, permiso y tiempos

- Cada llamada que llega a Claude usa el plan de quien la hace (E1). Quién puede hacerla en un artifact compartido: `alcance-al-compartir.md`.
- Llama ante una acción de la persona o una sola vez al cargar con un prompt estable. Nunca desde un temporizador o un bucle.
- Unas pocas llamadas corren a la vez por persona; más esperan turno; una avalancha rechaza `rate_limited`.
- Tiempos según el contrato: `quick` responde en uno o dos segundos (medido una vez: 749 ms en una cuenta Free, E51); `default` y `complex` piensan antes y el primer texto suele tardar entre 5 y 60 segundos; con herramientas, cada ronda suma. Muestra "Pensando…" hasta el primer `onText` y ofrece un botón para cortar.
- No armes un temporizador propio: la plataforma ya corta las llamadas largas y el tiempo del diálogo de permiso contaría como espera.

## Dónde existe `window.claude` (E36)

Dentro del visor de Claude, sí. En la copia que la plataforma sirve en el host propio del artifact, también, pero por ahora todo `use()` da `null` ahí. En cualquier otra copia de la página, no existe: comprueba antes de usarlo.
