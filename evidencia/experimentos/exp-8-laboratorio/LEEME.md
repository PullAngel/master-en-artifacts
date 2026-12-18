# EXP-8 · Laboratorio de contrato

Estado: la versión 0.1.0 se publicó en privado en la cuenta A y corrió una vez el 2026-12-18 desde el teléfono (resultados en `../exp-8-resultados.md`, E109 y E112 a E118). La 0.1.1 se republicó a pedido del autor a las 02:14 UTC y queda en `historial/0.1.1/`. La 0.1.2, republicada a las 02:19 UTC también a su pedido, es la 0.1.1 con la etiqueta "Nota de prueba" en azul: sirve de señal visible para saber si la página abierta se actualiza sola. No cambia ninguna medición ni la declaración. La segunda vuelta corrió con la 0.1.2 en el teléfono (E119 a E123) la tercera en Brave en Windows (E124 a E129) y la cuarta en la app de escritorio de Claude (E130 a E134).

## Cambios de 0.1.4

La 0.1.4 prepara la segunda parte de EXP-14: enviar desde Brave, donde `canSendToClaudeSession()` dio `available_if_opened` (E126). Está en `archivos/` y pasó la simulación (55 comprobaciones); la 0.1.3 queda en `historial/0.1.3/`. Se republicó con el sí del autor el 2026-12-18 a las 15:51 UTC; `list_files` dio 23838 bytes y el sha256 del manifiesto.

- El botón de envío se habilita con `available` o con `available_if_opened`; la fila anota con cuál.
- Como con `available_if_opened` el envío puede sacar a la persona de la página, el resultado (comprobación, a dónde fue o el código de error, y los ms) se guarda solo en un documento nuevo `lab/envio-` y la fecha. No guarda el texto enviado.
- La sección de EXP-14 muestra la versión de la página, para saber a simple vista si la republicación llegó.
- La fila de "Guardar registro" dice "guardado"; antes mostraba `undefined`, el valor que devuelve `set()` (se vio en el registro de las 15:48 UTC).
- `VERSION` pasa a "0.1.4". La declaración no cambia.

## Cambios de 0.1.3

La 0.1.3 lleva EXP-14 (`../exp-14-enviar-a-claude/LEEME.md`). Está en `archivos/` y pasó la simulación; la 0.1.2 queda en `historial/0.1.2/`. Se republicó a pedido del autor el 2026-12-18 a las 03:57 UTC, con el sha256 del manifiesto verificado en el servidor.

- Sección nueva "EXP-14 · Enviar a mi Claude": un botón comprueba `room.canSendToClaudeSession()` y otro, habilitado solo con `available`, llama `room.sendToClaudeSession` dentro del clic con un texto fijo de prueba, `deliver: "stage"` y sin presencia. Anota a dónde fue o el código de error, nunca el texto.
- "Guardar registro" escribe un documento nuevo por corrida (`lab/registro-` y la fecha). Antes cada corrida tapaba la anterior (E123, E129, E134).
- `VERSION` pasa a "0.1.3". La declaración no cambia: `room` ya estaba.

## Cambios de 0.1.2

- La etiqueta "Nota de prueba" pasa a azul (un tono para tema claro y otro para oscuro) y en negrita.
- `VERSION` pasa a "0.1.2". Nada más cambia.

## Cambios de 0.1.1

La segunda vuelta junta, en una sola republicación del mismo artifact privado, lo que quedó abierto en la primera y las partes seguras del mapa del entorno. Todo es contra el propio artifact: nada toca otra cuenta ni la infraestructura de la plataforma.

- **`me()` por campo:** en lugar de los nombres de los campos, anota para cada uno si viene `null`, vacío o con valor, y de qué tipo. Nunca el valor. Lo mismo para `user.name()`, `user.email()` y `user.avatarUrl()` sin declarar (E115).
- **Oráculo de tiempo:** suma dos nombres inventados más y una fila que separa los `null` rápidos (menos de 20 ms) de los lentos, y dice si se separan sin cruzarse. Repetido en cada carga, dice si el hallazgo de E113 se sostiene.
- **Explorar embed:** un botón llama `input()`, `list()` y `fit()` sin argumentos y anota el tipo del resultado o el error; de una lista anota la cantidad y los nombres de los campos del primer elemento, nunca títulos ni ids. No llama a `render` ni a `picture` (E114).
- **`claude.hot`:** la republicación misma es la prueba: la nota escrita antes tiene que volver.

Quedan para otra tarea, a propósito: inyección de instrucciones contra una app propia, suplantación en `room` y todo lo que necesite otra cuenta.

## Qué es

Una página de diagnóstico que, al abrirse, mide qué ofrece de verdad el entorno de artifacts en lugar de lo que dicen los textos del servidor. Es la idea A de `investigacion/documentacion/SEGUNDA-REVISION.md`. Al abrir no llama a Claude, no escribe en `db`, no descarga, no habla y no pide permisos: solo pide los namespaces con `use()` y lee lo que no necesita consentimiento. Lo que puede pedir permiso o gastar uso queda detrás de botones, y los dos que pueden contar en el uso tienen borde rojo.

El registro vuelve a Claude por `db`: el botón "Guardar registro en db" escribe `lab/registro`, y Claude lo lee con la herramienta del servidor. Nadie tiene que copiar y pegar, aunque el botón Copiar sigue para el chat.

## Qué mide al abrir

| Medición | Hipótesis que pone a prueba | Afirmaciones |
|---|---|---|
| Miembros propios de `window.claude` y si es un objeto congelado | Las reglas comunes dicen que solo trae `use` | E85, E99 |
| Si existe `window.claude.hot`, sus miembros, y si `snapshot` y `ready` responden | La guía de páginas lo describe; las reglas comunes no lo prometen | E82, E98 |
| `use()` de 20 nombres: las 14 capacidades, `self`, `embed`, `speech` y tres nombres inventados (uno en 0.1.0). Para cada uno: `null` u objeto, si es promesa, milisegundos, antes o después de `DOMContentLoaded`, miembros y si está congelado | Lo declarado da un namespace; lo no declarado, `null`; un nombre desconocido, `null`; `embed` existe sin estar en la lista; `speech` no existe | E88, E97, E99, E108 |
| Si `use("db")` pedido dos veces da el mismo objeto, y si `self` y `artifact` dan el mismo | Memoización y alias | E68, E99 |
| `user` sin declarar: `isOwner()`, `canEdit()`, `can("data.write")`, `id()` y `me()`, con 10 s de tope | Las tres primeras no necesitan declarar; `id()` y `me()` sí. Del id solo se anota el largo, y de `me()` solo los nombres de los campos | E69, E89 |
| `embed.input()` si `use("embed")` da algo | Una página no embebida recibe `null` | E108 |
| Un `use()` que no resuelve en 90 s queda marcado | `null` puede tardar más de 60 s | E99 |

## Qué mide con botones

| Botón | Qué llama | Puede pedir permiso | Puede gastar uso |
|---|---|---|---|
| Lecturas | `sample.limits()`, `room.canSendToClaudeSession()`, `desktop.install.state()`, `assets.list()` (solo la cantidad) | Puede | No se espera |
| Probar db | Escribe, lee y borra `lab/_prueba` | No | No |
| Ofrecer descarga | `downloads.save` de un `.md` con el registro | Sí, la confirmación del navegador | No |
| Errores esperados | `downloads.save` de un `.exe` y de un archivo vacío: se esperan `rejected_extension` y `bad_request`, sin guardar nada (E105) | No se espera | No |
| Explorar embed (0.1.1) | `embed.input()`, `embed.list()` y `embed.fit()` sin argumentos; solo tipos, cantidades y nombres de campos | No se espera | No |
| Abrir compositor | `comments.openComposer` sobre la tabla (forma solo-compositor, sin consentimiento) | No | No |
| Probar dictado | `dictation.start()` 4 s; anota estados y cantidad de caracteres, no el texto | Sí, la primera vez | No se sabe |
| Probar voz | `tts.speak` de una frase corta | Puede | Puede |
| Probar Claude | Una llamada `quick` de una palabra, sin caché | Sí, la primera vez | Sí |
| Guardar registro en db | Escribe `lab/registro` | No | No |

## Declaración

`sample`, `db` (regla `lab` de `owner` para leer y escribir), `artifact`, `assets`, `room`, `downloads: true`, `dictation`, `tts`, `desktop` y `comments` solo-compositor. Quedan afuera a propósito:

- `user`, para medir qué responde sin declarar.
- `ui`, porque toma la fila de Compartir y Comentar de la plataforma.
- `files`, porque necesita el id de un proyecto de Claude Code y el validador lo rechaza en un paquete.
- `mcp`, porque necesita nombrar un conector de la persona. Una variante con un conector de solo lectura es decisión del autor.

## Cómo se corre

| # | Paso | Quién | Tipo |
|---|---|---|---|
| 1 | `python3 -I herramientas/probar_todo.py .` pasa entero, incluida `simular_laboratorio.mjs` | Claude, en el repo | Estática, entorno y simulación |
| 2 | Publicar `archivos/index.html` en privado, una vez, sin cambios, con el contrato actual (no 0.0.0) | Claude en una sesión de la cuenta A, con el permiso del autor | Real en claude.ai |
| 3 | Declarar `capacidades` del manifiesto (página nueva: publicar y después declarar) | Claude | Real en claude.ai |
| 4 | `read_declaration` (hecho el 2026-12-18: coincide, y `downloads` declarado con `true` queda guardado como `{}`, E109), `list_files` (sha256 contra el manifiesto) y `db_rules_get` | Claude | Real en claude.ai, solo lectura |
| 5 | Abrir la página y esperar a que diga "Mediciones al abrir terminadas" (hasta 90 s) | El autor | Real en claude.ai, en la página |
| 6 | Apretar Lecturas y Probar db. Si quiere, Ofrecer descarga, Abrir compositor y Probar dictado | El autor | Real en claude.ai, en la página |
| 7 | Opcional, cuenta como uso: Probar voz y Probar Claude | El autor | Real en claude.ai, en la página |
| 8 | Escribir algo en "Nota de prueba" y pedirle a Claude que republique la página sin cambios | El autor y Claude | Real en claude.ai |
| 9 | Ver si la nota volvió, y apretar Guardar registro en db | El autor | Real en claude.ai, en la página |
| 10 | Leer `lab/registro` con `db_get`, y con `asLevel` `view` para ver que no lo lee otro nivel | Claude | Real en claude.ai, solo lectura |
| 11 | Si hay tiempo, repetir los pasos 5, 6 y 9 en la app de escritorio y en el teléfono. Cada guardado pisa `lab/registro`, así que Claude lo lee después de cada uno | El autor y Claude | Real en claude.ai |

## Cómo se etiqueta cada resultado

- **Estática**: lo que dicen los validadores sobre el paquete.
- **Simulación**: lo que pasó con `window.claude` falso en `herramientas/simular_laboratorio.mjs`. Prueba la página, no la plataforma.
- **Entorno**: lo que pasó en el contenedor de Claude (hashes, validadores).
- **Consulta en vivo**: lo que el servidor dijo en una sesión (E88 a E108). Es texto, no comportamiento.
- **Pendiente de claude.ai**: todo lo de los pasos 2 a 11 hasta que se corran.

## Qué no hace

- No guarda ids, nombres ni correos: de `user.id()` anota el largo y de `me()` los nombres de los campos.
- No guarda el texto dictado.
- No escribe en `db` al abrir.
- No usa `innerHTML`, `localStorage` ni recursos externos.

## Resultado esperado y qué cambia

Si `isOwner()` responde sin declarar, la fila `user` de `moa-arquitectura` pasa de "sin probar en página" a probada. Si `window.claude.hot` existe y repone la nota tras republicar, `moa-plataforma-paginas` puede recomendar el módulo estándar con evidencia. Si `use("embed")` da un namespace sin estar declarado, se confirma que es una capacidad fuera de la lista. Los tiempos de `use()` fijan cuánto esperar antes de mostrar una página sin funciones.

## Segunda vuelta (0.1.1), si el autor la pide

| # | Paso | Quién |
|---|---|---|
| 1 | Con la versión 0.1.0 abierta, escribir algo en "Nota de prueba" y dejar la página abierta | El autor |
| 2 | Republicar el `index.html` de 0.1.1 en el mismo artifact, privado, sin cambiar la declaración, y comprobar hash con `list_files` | Claude |
| 3 | Ver si la página se recarga sola y si la nota vuelve (fila `hot.ready`). Si no se recarga, recargar a mano: entonces la nota no tiene por qué volver | El autor |
| 4 | Esperar "Mediciones al abrir terminadas", apretar Explorar embed y Guardar registro en db | El autor |
| 5 | Leer `lab/registro` y anotar desde la próxima afirmación libre | Claude |
