# Resultados de EXP-8: Laboratorio de contrato en la cuenta A

Corrido el 2026-12-18. Procedimiento en `exp-8-laboratorio/LEEME.md`. Este archivo es el registro detallado; el registro de evidencia lo cita como E109 (etapa de servidor), E112 a E117 (página, primera vuelta), E118 (superficie) y E119 a E123 (segunda vuelta).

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
