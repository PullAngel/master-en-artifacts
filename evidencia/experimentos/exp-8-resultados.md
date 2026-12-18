# Resultados de EXP-8: Laboratorio de contrato en la cuenta A

Corrido el 2026-12-18. Procedimiento en `exp-8-laboratorio/LEEME.md`. Este archivo es el registro detallado; el registro de evidencia lo cita como E109 (etapa de servidor), E112 a E117 (página, primera vuelta), E118 (superficie), E119 a E123 (segunda vuelta, teléfono) E124 a E129 (tercera corrida, Brave en Windows) y E130 a E134 (cuarta, app de escritorio).

Son observaciones de un experimento propio, en una cuenta, una superficie y una fecha. No son afirmaciones de Anthropic ni garantías para otras cuentas, planes, superficies o fechas.

## Qué se probó

| Dato | Valor |
|---|---|
| Paquete | `evidencia/experimentos/exp-8-laboratorio/`, versión 0.1.0 |
| `index.html` | 17249 bytes, sha256 `7414ee049f7f79ac04c9228eb3941dfb47d5ec0c4a4adfc846f11387768d8442` (el del manifiesto) |
| Contrato | 0.2.111 |
| Cuenta | A, la del autor, de pago. Publicado con su permiso (mensaje del 2026-12-18 a las 01:34 UTC), privado y sin compartir |
| Superficie | La app de Claude en el teléfono, según el autor (mensaje del 2026-12-18 a las 02:14 UTC). La página informó Chromium sin marca de escritorio. Después el autor abrió el artifact en Brave en la PC y apretó solo los dos botones de descarga; esa corrida parcial no quedó registrada |
| Corrida | Una carga, 2026-12-18 01:50 UTC. Registro guardado en `lab/registro` (versión 1, 44 filas) y pegado por el autor (43 filas: la fila 44 es "copiar registro") |

El slug, el enlace y los ids de versión no se copian a este repo.

## Etapa de servidor (F-EXP8-S, real en claude.ai)

| Paso del LEEME | Resultado | Detalle |
|---|---|---|
| 1. `probar_todo` | Aprobado | 20 de 20 antes de publicar |
| 2. Publicar en privado | Aprobado | Una vez, sin cambios. Solo lo abre el dueño |
| 3. Declarar | Aprobado | Capacidades del manifiesto |
| 4. Comprobar | Aprobado con una diferencia | Hash y reglas iguales; `downloads: true` guardado como `{}` (E109) |

## Página (F-EXP8-P, real en claude.ai)

### Al abrir, sin gastar uso

| Medición | Resultado | ms |
|---|---|---|
| `window.claude` | Objeto no congelado con dos miembros: `hot` y `use` | 0 |
| `window.claude.hot` | Objeto congelado: `accept`, `data`, `from`, `gen`, `ready`, `restart`, `signal`, `snapshot`; `data` vacío | 0 |
| `hot.ready` | Llamó con datos vacíos (primera carga, sin republicar) | 21 |
| `DOMContentLoaded` | Llegó | 7 |
| `use("sample")` | Una función congelada con miembros `json`, `limits`, `sample` | 114 |
| `use("db")` | Objeto: `acquire`, `collection`, `delete`, `doc`, `get`, `query`, `set`, `subscribe`, `unsubscribe`, `update` | 112 |
| `use("artifact")` y `use("self")` | Objetos distintos con los mismos miembros: `edit`, `metadata`, `publish`, `sync` | 109 y 110 |
| `use("assets")` | `delete`, `list`, `upload` | 110 |
| `use("user")`, sin declarar | Objeto: `avatarUrl`, `can`, `canEdit`, `email`, `id`, `isOwner`, `me`, `name`, `profiles`, `search` | 114 |
| `use("room")` | `canSendToClaudeSession`, `connected`, `emit`, `followControls`, `join`, `on`, `onConnection`, `onFollow`, `onPeers`, `peers`, `presence`, `sendToClaudeSession` | 113 |
| `use("downloads")` | `save` | 112 |
| `use("desktop")` | `install` | 110 |
| `use("comments")` | `anchorFor`, `canSendToClaude`, `create`, `customAnchors`, `delete`, `openComposer`, `reply`, `resolve`, `sendToClaude` | 109 |
| `use("embed")`, sin declarar | Objeto: `emit`, `fit`, `input`, `list`, `onInput`, `picture`, `render` | 110 |
| `use("dictation")` y `use("tts")`, declarados | `null` | 114 y 115 |
| `use("ui")`, `use("mcp")`, `use("files")`, sin declarar | `null` | 113 a 114 |
| `use("speech")` y `use("no-existe-lab")` | `null`, antes de `DOMContentLoaded` | 1 |
| `use("db")` dos veces | El mismo objeto | 118 |
| `embed.input()` | `null` (nada la embebe) | 115 |
| `user.isOwner()`, `user.canEdit()`, `user.can("data.write")`, sin declarar | `true` los tres | 0 a 8 |
| `user.id()`, sin declarar | `null` | 0 |
| `user.me()`, sin declarar | Un objeto con los campos `avatarUrl`, `canEdit`, `color`, `email`, `id`, `isOwner`, `name`. La página no anota valores, así que no se sabe cuáles vinieron llenos | 0 |

Todos los `use()` devolvieron una promesa. Todos los namespaces que no fueron `null` vinieron congelados.

### Con botones

| Botón | Resultado | ms |
|---|---|---|
| Lecturas: `sample.limits()` | 262144 bytes máximos de prompt, hasta 16 herramientas, niveles de modelo `default`, `complex`, `quick` e `inherit` | 1 |
| Lecturas: `room.canSendToClaudeSession()` | `no_session` | 3086 |
| Lecturas: `desktop.install.state()` | `unavailable` | 8 |
| Lecturas: `assets.list()` | Ningún asset; tope de 5000 archivos y 1 GiB por cuenta | 267 |
| Probar db | `set`, `get` (existe, versión 1, `fromCache: false`), `delete` y `get` de nuevo (no existe) | 246 a 458 |
| Ofrecer descarga | `saved` | 4567 |
| Errores esperados: archivo `.exe` | Rechazado con `rejected_extension`; el mensaje lista las extensiones permitidas | 10 |
| Errores esperados: archivo vacío | Rechazado con `bad_request` | 3 |
| Abrir compositor | `opened: true` | 24 |

"Errores esperados" no descarga nada a propósito: los dos guardados están hechos para fallar.

### No corrido

- Dictado y voz: `use()` dio `null`, así que los botones no tenían qué probar.
- Probar Claude: no aparece en el registro.
- Paso 8 y 9 (`claude.hot` con una republicación): no se hizo. Republicar necesita un pedido del autor.
- Paso 11 (otras superficies): no se hizo.

## Relectura del servidor (F-RT6, solo lectura)

| Lectura | Resultado |
|---|---|
| `db_list` de `lab` como dueño | Un documento, `registro`, versión 1, guardado a las 01:50:53 UTC, con 44 filas. Coincide con lo que pegó el autor más la fila de copiar |
| `db_list` de `lab` con `asLevel` `admin`, `interact` y `view` | Lista vacía en los tres |

## Versión publicada y versión 0.1.1

- El artifact privado sigue en la 0.1.0. Esa versión, la que se corrió, queda copiada tal cual en `exp-8-laboratorio/historial/0.1.0/index.html` (sha256 `7414ee049f7f79ac04c9228eb3941dfb47d5ec0c4a4adfc846f11387768d8442`).
- La 0.1.1 (segunda vuelta: `me()` por campo, oráculo de tiempo y Explorar embed) está solo en el repo y probada en simulación. Se republica únicamente si el autor lo pide.
- La página registró "Chromium" sin la marca de app de escritorio. El autor confirmó que corrió desde el teléfono (E118).
- El 2026-12-18 a las 02:14 UTC, con la página 0.1.0 abierta en el teléfono y "segunda prueba" escrito en la nota, la sesión de Claude republicó la 0.1.1 en el mismo artifact, a pedido del autor: privado, misma declaración, contrato 0.2.111, `list_files` con 19860 bytes y el sha256 del manifiesto 0.1.1. Lo que pase en la página va en la próxima afirmación libre.
- El 2026-12-18 a las 02:19 UTC, también a pedido del autor (en el teléfono no encontraba cómo recargar la página), la sesión de Claude republicó la 0.1.2: la 0.1.1 con la etiqueta "Nota de prueba" en azul, para ver si la página abierta se actualiza sola. Privado, misma declaración, contrato 0.2.111, `list_files` con 19918 bytes y el sha256 del manifiesto 0.1.2. La 0.1.1 publicada queda en `exp-8-laboratorio/historial/0.1.1/` (19860 bytes, sha256 0c12d14f1c7ac430065c0abe313de5e08364ab2800dffd5945885dbe19d06972).

## Segunda vuelta con la 0.1.2 (F-EXP8-H, F-EXP8-B y F-RT7)

La página 0.1.2 (19918 bytes, sha256 `78458ce2b6952a173cbcced398bc369d90b301331726a02c6b97f243ffb53d0b`, el del manifiesto) es la 0.1.1 con la etiqueta de la nota en azul. Corrió en la app de Claude del teléfono, el 2026-12-18. Registro guardado a las 02:22 UTC en `lab/registro` (versión 2, 39 filas).

### `claude.hot` en una republicación en vivo (E119)

| Paso | Qué pasó | Quién lo vio |
|---|---|---|
| Antes | Página abierta en el teléfono con una nota de 14 caracteres escrita por el autor | El autor |
| Republicación de 0.1.1 (02:14 UTC) | Sin dato: el autor no dijo si la página cambió | — |
| Republicación de 0.1.2 (02:19 UTC) | La página se reemplazó sola; la etiqueta se puso azul sin tocar nada; la nota siguió escrita | El autor (02:23 UTC) |
| Al arrancar la 0.1.2 | `hot.data` ya trae la clave `nota` (14 caracteres) | El registro |
| `hot.ready` | Llamó a los 12 ms con la clave `nota` | El registro |
| `DOMContentLoaded` | A los 27 ms: documento nuevo, el código corrió de cero | El registro |

Dos explicaciones posibles para que la nota siguiera: que `hot.snapshot` de la página anterior la pasara a la nueva, o que la plataforma conservara el DOM viejo. El registro apoya la primera: el valor llega por `hot.data` antes de `ready` y la página entera volvió a correr. No la cierra del todo: la página escribe en el campo solo si está vacío, pero no anota si lo estaba. Para cerrarlo, una próxima versión puede anotar el largo del campo justo antes de reponer.

### `user.me()` por campo, sin declarar `user` (E120)

| Campo | Clase | Comparación |
|---|---|---|
| `avatarUrl` | texto con valor | `user.avatarUrl()` da `null` |
| `color` | texto con valor | — |
| `email` | `null` | `user.email()` da `null` |
| `id` | `null` | `user.id()` da `null` |
| `name` | texto vacío | `user.name()` da texto vacío |
| `canEdit` | `true` | `user.canEdit()` da `true` |
| `isOwner` | `true` | `user.isOwner()` da `true` |

Los valores no se muestran ni se guardan.

### Tiempos al abrir y oráculo (E121)

| Grupo | Nombres | ms |
|---|---|---|
| `null` rápido, antes de `DOMContentLoaded` | `speech`, `no-existe-lab`, `no-existe-2`, `no-existe-3` | 2 como máximo |
| `null` lento, después de `DOMContentLoaded` | `dictation`, `files`, `mcp`, `tts`, `ui` | 93 a 95 |
| Objeto | `sample`, `db`, `artifact`, `self`, `assets`, `user`, `room`, `downloads`, `desktop`, `comments`, `embed` | 86 a 93 |

La fila del oráculo dice "se separan: sí".

### Explorar embed (E122)

| Llamada | Resultado |
|---|---|
| `embed.input()` | `null` |
| `embed.list()` | lista de 0 |
| `embed.fit()` | sin error, sin valor |

El autor apretó el botón dos veces; la página guarda una fila por prueba, con el último resultado.

### Relectura (E123)

`lab/registro` quedó en la versión 2: el registro de 0.1.0 (E117) se reemplazó con este. Con `asLevel` `admin`, `interact` y `view`, `db_list` de `lab` da lista vacía.

## Tercera corrida: Brave en Windows (F-EXP8-W, F-EXP8-C y F-RT8)

La misma página 0.1.2, abierta en Brave en Windows (la página informó Chromium), el 2026-12-18. Registro guardado a las 03:08 UTC en `lab/registro` (versión 3, 54 filas), con todos los botones apretados. Sobre la 0.1.1: el autor no sabe si la página del teléfono se actualizó sola; queda sin observar.

### Comparación con el teléfono

| Medición | Teléfono (0.1.2, 02:22 UTC) | Brave en Windows (03:08 UTC) | Afirmación |
|---|---|---|---|
| `use("dictation")` | `null` | objeto: `active`, `onFinal`, `onPartial`, `onState`, `start`, `stop` | E124 |
| `use("tts")` | `null` | objeto: `active`, `add`, `languages`, `mute`, `onLine`, `onPosition`, `onSound`, `onState`, `pause`, `resume`, `setRate`, `soundButton`, `speak`, `stop`, `voices` | E124 |
| Nombres conocidos | 86 a 95 ms | 2674 a 2683 ms | E125 |
| `speech` y nombres inventados | 2 ms o menos | 2 ms o menos | E125 |
| `null` de nombres conocidos | `dictation`, `files`, `mcp`, `tts`, `ui`, 93 ms o más | `files`, `mcp`, `ui`, 2678 ms o más | E125 |
| `DOMContentLoaded` | 27 ms | 10 ms | E125 |
| `hot.ready` | 12 ms, con la nota | 276 ms, vacío (carga nueva) | E119, E125 |
| `me()` por campo | `avatarUrl` y `color` con texto; `email`, `id` en `null`; `name` vacío | Igual | E124 |
| `embed` | `input()` `null`, `list()` vacía, `fit()` sin valor | Igual | E124 |

### Botones en Brave en Windows

| Botón | Resultado | ms | Teléfono (0.1.0) |
|---|---|---|---|
| `sample.limits()` | 262144 bytes, 16 herramientas, `default`, `complex`, `quick`, `inherit` | 0 | Igual |
| `room.canSendToClaudeSession()` | `available_if_opened` | 24 | `no_session` |
| `desktop.install.state()` | `unavailable` | 5 | `unavailable` |
| `assets.list()` | 0 archivos; tope 5000 archivos y 1 GiB | 257 | Igual |
| `db` set, get, delete, get | `exists: true`, versión 1, `fromCache: false`; después `exists: false` | 229 a 565 | 246 a 458 ms |
| `downloads.save()` | Rechazó con `declined`: quien mira no aceptó | 14149 | `saved` a los 4,6 s |
| `.exe` | `rejected_extension` | 67 | Igual |
| Archivo vacío | `bad_request` | 11 | Igual |
| `comments.openComposer()` | `opened: true` | 19 | Igual |
| `dictation.start()` | `starting`, `listening`, `finishing`, `idle` (`stopped`); 25 caracteres, texto no guardado | 5605 | Sin namespace |
| `tts.speak()` | `playedMs` 1900 | 2916 | Sin namespace |
| `sample()` `quick` | Respondió; `modelTierApplied: "quick"`, `truncated: false` | 588 | No se apretó |

### Comentario enviado a Claude (E128)

Desde el compositor que abrió `openComposer()`, el autor mandó a Claude un comentario corto. El servidor lo guardó como hilo enviado por el dueño, anclado en la sección de botones, y avisó a la sesión del proyecto alrededor de un segundo después. La sesión contestó en el hilo.

### Relectura (E129)

`lab/registro` quedó en la versión 3; el registro del teléfono se reemplazó en `db` y su contenido está en la sección anterior. Con `asLevel` `view`, `db_list` de `lab` da lista vacía.

## Cuarta corrida: app de escritorio de Claude en Windows (F-EXP8-D, F-EXP8-E y F-RT9)

La misma página 0.1.2, en la app de escritorio (la página detectó la marca de escritorio), el 2026-12-18. Registro guardado a las 03:24 UTC en `lab/registro` (versión 4, 52 filas). Explorar embed no se apretó; `embed.input()` quedó con la medición al abrir.

### Las tres superficies

| Medición | Teléfono (02:22) | Brave en Windows (03:08) | App de escritorio (03:24) | Afirmación |
|---|---|---|---|---|
| Marca de la página | Chromium | Chromium | Chromium, app de escritorio | E118, E130 |
| `dictation`, `tts` | `null` | objetos | objetos | E124, E130 |
| `DOMContentLoaded` | 27 ms | 10 ms | 1463 ms | E131 |
| Nombres conocidos | 86 a 95 ms | 2674 a 2683 ms | 4696 a 4707 ms | E131 |
| Nombres desconocidos y `speech` | hasta 2 ms | hasta 2 ms | hasta 4 ms | E131 |
| Oráculo del `null` | separa | separa | separa | E131 |
| `hot.ready` | 12 ms, con la nota (republicación) | 276 ms, vacío | 1472 ms, vacío | E119, E131 |
| `me()` por campo | igual en las tres | | | E120, E130 |
| `room.canSendToClaudeSession()` | `no_session` (0.1.0) | `available_if_opened` | `available` | E132 |
| `desktop.install.state()` | `unavailable` (0.1.0) | `unavailable` | `unavailable` | E132 |
| `downloads.save()` | `saved`, 4,6 s (0.1.0) | `declined`, 14 s | `declined`, 2,4 s | E132 |
| `dictation.start()` | sin namespace | 25 caracteres | rechazó `stopped` antes de escuchar, 8,9 s | E130 |
| `tts.speak()` | sin namespace | 1900 ms sonados | 1850 ms sonados | E130 |
| `sample()` `quick` | no se apretó | 588 ms | 575 ms | E132 |
| `db` set, get, delete | 246 a 458 ms (0.1.0) | 229 a 565 ms | 330 a 541 ms | E132 |

### Comentario y relectura (E133, E134)

El comentario enviado a Claude desde la app de escritorio llegó en segundos a más de una sesión del proyecto; la segunda respuesta fue rechazada con `summon_already_answered` porque la primera ya había contestado. `lab/registro` quedó en la versión 4; con `asLevel` `view` sigue sin verse.
