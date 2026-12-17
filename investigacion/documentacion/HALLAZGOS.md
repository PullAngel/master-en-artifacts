# Hallazgos: documentación de Claude Artifacts del 2026-12-17 contra el repo

Revisado: 2026-12-17, rama `investigacion/documentacion-artifacts`, base `fc7ca02`. Material: [`INVENTARIO.md`](INVENTARIO.md). Fuente: F-DOC1. Afirmaciones nuevas: E68 a E87 en `evidencia/registro.md`.

Todo está escrito con palabras propias. Ningún bloque textual del material entra al repo.

**Tipo de resultado de este análisis: estática.** Es una comparación de documentos contra los archivos del repo. No hay nada real A ni real B: todo lo que el material dice sobre el runtime queda **pendiente** hasta un experimento.

## Resumen

1. **No contradice nada probado.** Ninguna afirmación con etiqueta "experimento propio" (E48 a E67) queda en duda. Las dos versiones del contrato coinciden en la lista de capacidades (E68).
2. **Amplía mucho lo que el repo tenía en una línea.** De `mcp`, `room`, `dictation`, `tts`, `desktop`, `ui`, `comments` y `files`, la tabla de `capacidades-0.2.110.md` dice una frase. El material trae la API, los errores y quién recibe `null` (E72 a E80).
3. **Corrige tres filas de la tabla de capacidades:** `user` no pide declaración para todo (E69), `downloads` se declara con `true` (E72) y `files` no es solo lectura porque ofrece bajar un archivo a quien mira (E73).
4. **Trae tres cosas que el repo no nombra:** `claude.use("embed")` para mostrar otro artifact en vivo (E81), `claude.hot` para que una republicación no borre lo que la persona estaba escribiendo y el evento `claude:export` (E82).
5. **No justifica una skill nueva todavía.** Lo nuevo cae en `moa-integraciones` (planificada) o cabe como referencia en una existente, y nada de eso tiene un caso concreto probado (ver "Skills nuevas").
6. **Confianza.** Todo lo nuevo es de una sola fuente, aportada y no observada por esta investigación. Se usa para planear y para mejorar referencias con aviso, no como contrato.

## Procedencia

| | |
|---|---|
| Observado | 22 documentos de paráfrasis y una guía en castellano, que dicen venir de `guide`, `describe_capabilities` y `list_types` del servidor `claude-artifacts`, contrato 0.2.111, 2026-12-17 |
| Inferencia | Es material del mismo tipo que F-RT1 y que el documento de F-OBS1 (E43): lo que una herramienta le entrega al modelo cuando lo pide. No es ayuda oficial ni una filtración |
| Duda | La paráfrasis puede omitir o resumir. Esta investigación no repitió las llamadas. Una diferencia con el repo puede ser de versión o de resumen, y en general no se puede saber cuál |
| Conclusión | Etiqueta "documento aportado", confianza media-baja. Lo que se use en una skill lleva el aviso y su id |

## Matriz 0.2.110 contra 0.2.111

"0.2.110" es lo que el repo resumió de F-RT1 el 2026-12-16 (`capacidades-0.2.110.md`, `api-sample.md`). "0.2.111" es lo que dice F-DOC1. Como el resumen de 0.2.110 es corto, una diferencia de detalle **no prueba** un cambio de versión: se marca "no atribuible".

| Capacidad | 0.2.110 en el repo | 0.2.111 en F-DOC1 | Diferencia | Ids |
|---|---|---|---|---|
| Reglas comunes | `use()` da namespace o `null`, sin distinguir causa; permiso en la primera llamada | Igual, más: `use()` nunca resuelve en la primera ejecución síncrona del script; HTML ajeno con DOMPurify 3.5.0 en un shadow root | Amplía; no atribuible | E20, E85 |
| `sample` | API completa, niveles con `inherit` observado en runtime | Resumen más corto, sin `inherit` en la lista; más detalle de búsqueda web | Amplía en búsqueda web. La falta de `inherit` es del resumen: E56 y E61 lo vieron en runtime | E4, E5, E56, E61, E86 |
| `db` | Rutas, roles, `self`, privado por persona, sin semillas al cargar | Permisos por defecto, `null` sin sesión, semántica del nivel `self`, prácticas de caché y de escritura | Amplía; no contradice | E22, E44, E47, E70, E71 |
| `user` | "Declaración: sí, con scopes" | `isOwner`, `canEdit` y `can()` funcionan sin declarar; `id()`, `me()` y `profiles()` piden la declaración | Corrige la fila; no atribuible | E69 |
| `artifact` | Republica la página con su estado; lectores reciben `not_granted` | Igual, más el código `not_writer` y no serializar el DOM vivo | Amplía poco | — |
| `assets` | 32 MiB observado contra 20 MB oficial | 32 MiB otra vez; restricción de tipos para editores de otra organización | Amplía; el conflicto E7 contra E8 sigue | E7, E8, E74 |
| `mcp` | Conectores de quien mira; `null` desde afuera | Forma de la declaración, servidores locales `host:`, `watchTool` y `callTool`, errores | Amplía mucho | E10, E76 |
| `room` | Presencia y eventos; no guarda | API completa, permisos por tema, grupos y pasar una elección a la sesión de Claude de quien mira | Amplía mucho | E77 |
| `files` | Leer un proyecto de Claude Code; "solo lectura" | Además `download()` hacia quien mira y herramientas para `sample` | Corrige "solo lectura" | E73 |
| `downloads` | "Sí" | Se declara con `true`, no con un objeto | Corrige la forma; no atribuible | E72 |
| `dictation` | Chromium y ventana principal de la app | API, estados y errores. Nombra una capacidad `speech` que el índice no lista | Amplía; abre una duda | E78 |
| `tts` | Hasta 2.000 caracteres | Voces, ritmo, lecturas largas, pausa, errores | Amplía | E78 |
| `desktop` | "Sí, con un manifiesto" | Manifiesto como etiqueta JSON en el HTML, lista de funciones, botón de instalar | Amplía | E80 |
| `comments` | "Solo escritura" | Dos formas: solo compositor, sin consentimiento; o completa, con consentimiento y `null` para enlace público e invitados por email | Amplía | E75 |
| `ui` | Quita la fila de compartir y comentar | Toma parcial, etiquetas propias, API por script; declararla en apps y juegos | Amplía | E79 |
| `embed` | No aparece | Se usa sin declarar; necesita publicar con contrato actual | Nuevo. No está en la lista de capacidades del índice | E81 |
| `self` | Alias de `artifact` | Igual | Igual | E68 |

**E15 y E36 no cambian.** El material no dice nada de 0.2.99 ni de la copia servida en el host propio del artifact.

**Dos huecos internos del material:**

- `dictation` recomienda preferirla a `speech`, que no se describe en ninguna parte (E78).
- La guía de páginas usa `window.claude?.hot`, mientras las reglas comunes dicen que `window.claude` solo trae `use` (E82). Puede ser que `hot` sea un miembro aparte que esas reglas no cuentan. Hay que verlo en una página.
- La guía de páginas dice que solo un `#nombre` simple llega a `location.hash`; la de embedding dice que en una app con datos compartidos `#/ruta` o `?path=` abre ese lugar dentro del embed (E81). Puede ser otra regla dentro del embed. Agregado en la segunda revisión ([`SEGUNDA-REVISION.md`](SEGUNDA-REVISION.md)).

## Tabla de hallazgos

Cada fila apunta a su documento y sección (sin texto copiado), al tipo de hallazgo, a las afirmaciones que toca y a la acción propuesta. Las acciones no se aplicaron en esta rama.

| Documento, sección | Hallazgo | Tipo | E | Acción propuesta |
|---|---|---|---|---|
| `capacidades-indice`, tabla | Contrato 0.2.111; la lista de capacidades no cambia | Nuevo (número); ya cubierto (lista) | E3, E68 | Nota de versión en `capacidades-0.2.110.md` |
| `capacidades-indice`, reglas comunes | `use()` no resuelve en la primera ejecución síncrona; HTML ajeno con DOMPurify fijado | Amplía | E20, E85 | Regla en `moa-arquitectura`; experimento en la autoprueba |
| `capacidad-db`, permisos por defecto | Quién lee y escribe sin reglas; `null` sin sesión | Amplía | E47, E70 | `donde-vive-el-estado.md`; EXP-1 |
| `capacidad-db`, reglas | Semántica del nivel `self` | Amplía | E22, E70 | `donde-vive-el-estado.md` |
| `capacidad-db`, prácticas | Subcolección privada; un documento por elemento | Amplía | E47, E71 | `donde-vive-el-estado.md` |
| `capacidad-db`, herramientas del servidor | Listar cada colección con un nivel más bajo después de publicar | Ya cubierto (aplicado en EXP-7) | E55, E71 | `comprobar-publicado.md`, una línea |
| `capacidad-db`, herramientas del servidor | La herramienta Artifact de Claude Code tiene sus propias acciones de `db` | Requiere experimento (pista para EXP-3) | E14, E23 | Nota en EXP-3; E14 no cambia |
| `capacidad-sample`, búsqueda web | Privacidad de los términos; fuentes y `sample.json` | Amplía | E86 | `api-sample.md`, P11 |
| `capacidad-sample`, opciones | Niveles sin `inherit` | Sin valor (resumen; E56 y E61 lo vieron) | E56, E61 | Ninguna |
| `capacidad-user`, llamadas | `isOwner`, `canEdit` y `can()` sin declarar | Corrige | E69 | Fila de `user` |
| `capacidad-downloads` | Se declara con `true` | Corrige | E72 | Fila de `downloads`; probar con `read_declaration` |
| `capacidad-artifact` | Nada que cambie una regla | Ya cubierto | — | Ninguna |
| `capacidad-mcp`, todo | API, servidores `host:`, cuidados con escrituras y datos reales | Amplía | E10, E76 | Fila de `mcp`; insumo de `moa-integraciones` |
| `capacidad-assets`, editores de afuera | Restricción de tipos y `unsupported_type` | Amplía | E74 | `reconstruir.md` |
| `capacidad-assets`, llamadas | Tope de 32 MiB | Ya cubierto; no cierra el conflicto | E7, E8, E74 | Ninguna; EXP-2 sigue |
| `capacidad-comments` | Dos formas de declarar; `null` para enlace público e invitados | Amplía | E27, E75 | Fila de `comments` |
| `capacidad-room` | API completa; `sendToClaudeSession` | Amplía | E77 | Fila de `room`; experimento |
| `capacidad-dictation` | API, estados y errores | Amplía | E78 | Fila de `dictation` |
| `capacidad-dictation` | Nombra `speech`, que no se describe | Requiere experimento | E78 | `describe_capabilities` con `speech` |
| `capacidad-tts` | Voces, ritmo, lecturas largas | Amplía | E78 | Fila de `tts` |
| `capacidad-desktop` | Manifiesto en el HTML; botón de instalar | Amplía | E80 | Fila de `desktop` |
| `capacidad-files` | `download()` hacia quien mira; herramientas para `sample` | Corrige | E73 | Fila de `files`; `donde-vive-el-estado.md` |
| `capacidad-ui` | Toma parcial, etiquetas, API; declararla en apps y juegos | Amplía | E15, E79 | Fila de `ui` |
| `guide-index` | Índice de temas | Sin valor | — | Ninguna |
| `guide-pages`, republicar | `claude.hot` repone los campos | Nuevo | E82 | `html-y-sandbox.md`; experimento |
| `guide-pages`, exportar a Markdown | Evento `claude:export` | Nuevo | E82 | `html-y-sandbox.md` |
| `guide-pages`, publicar y rechazos | Reglas con artifacts de otra organización | Amplía | E26, E83 | `publicar-y-versionar.md` |
| `guide-pages`, revisión externa | Un archivo sigue en la versión hasta quitarlo | Amplía | E83 | `errores.md` |
| `guide-pages`, almacenamiento | Tensión entre `window.claude.hot` y "solo `use`" | Requiere experimento | E82, E85 | Autoprueba |
| `guide-design`, reglas de página | Ancho, tres estados de tema, fecha local, rendimiento | Nuevo | E87 | `html-y-sandbox.md`, lista corta |
| `guide-design`, diseño y tarjetas | Guía de estilo | Sin valor para el repo | — | Ninguna |
| `guide-editorial` | Postura estética | Sin valor | — | Ninguna |
| `guide-diagrams`, mecánica | Mermaid y DOT quedan como texto | Nuevo | E87 | `errores.md` |
| `guide-embedding`, todo | `claude.use("embed")` | Nuevo | E81 | Tabla de capacidades; orquestador |
| `guide-embedding`, destino, contra `guide-pages`, hash | `#/ruta` y `?path=` dentro de un embed contra "solo `#nombre`" | Requiere experimento | E81 | Probar en un embed antes de escribir una regla |
| `guide-intents-y-tipos`, `list_types` | Mismos diez tipos | Ya cubierto | E24, E84 | Ninguna |
| `guide-intents-y-tipos`, llenar un tipo | Dónde vive el contenido y cómo se llena | Amplía | E26, E84 | `tipos-nativos.md`; `exportar.md` |
| `guia-artifacts-claude`, todo | Duplica los otros | Sin valor | E1, E2, E22 | Ninguna |

Ningún hallazgo **contradice** una afirmación del registro.

## Análisis por documento

Ocho puntos por documento: **Nuevo**, **Ya cubierto**, **Corrige o amplía**, **Capacidades sin cubrir**, **Skills que mejoran**, **Skill nueva**, **Sin valor práctico**, **Requiere experimento**. "—" quiere decir nada.

### `capacidades-indice`

- **Nuevo:** contrato 0.2.111 (E68); `use()` no resuelve en la primera ejecución síncrona; DOMPurify fijado a 3.5.0 para HTML ajeno, con reglas para correos y para Markdown; JSON dentro de `<script>` con `<` escapado; los enlaces `/_blob/` de assets valen (E85).
- **Ya cubierto:** `null` sin causa (E20), orden de declarar (E21), aviso de Team y Enterprise (E25), `self` como alias.
- **Corrige o amplía:** amplía la regla de inserción de `moa-arquitectura` con el caso de HTML que hay que mostrar con formato.
- **Capacidades sin cubrir:** la lista no incluye `embed` ni `speech`.
- **Skills que mejoran:** `moa-arquitectura` (regla de HTML ajeno; contrato 0.2.111 en el paso 2).
- **Skill nueva:** —
- **Sin valor práctico:** la tabla de una línea por capacidad, que repite la del repo.
- **Requiere experimento:** que `use()` no resuelva en la primera ejecución síncrona; se puede ver en la autoprueba de EXP-7 sin gastar uso.

### `capacidad-db`

- **Nuevo:** permisos por defecto (leen las personas con sesión, escriben `interact` y arriba, nunca Viewers, Commenters ni gente de afuera con el link) y `null` sin sesión (E70); semántica completa del nivel `self` (nadie lo tiene; solo en la regla de prefijo de una regla `{self}`; con escritura `self`, el nivel de lectura del prefijo decide entre "todos", "buzón de sugerencias" y "nadie") (E70); una segunda lista privada va en una subcolección porque `data/users/<id>/x` nombra un documento; un documento por elemento editable, no por entrada de un registro que crece; suscribirse una vez; una escritura a la vez por documento (E71).
- **Ya cubierto:** rutas pares e impares, operaciones, `data/users/<id>/` privado (E22), reglas dentro de la declaración y semillas después de publicar (E44), caché y `fromCache` (E47), lectura con un rol más bajo desde el servidor (E55).
- **Corrige o amplía:** amplía E22 y E47. Confirma el procedimiento de E55: después de publicar, listar cada colección y repetir con un nivel más bajo.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-arquitectura` (`donde-vive-el-estado.md`: permisos por defecto, `self`, subcolección privada); `moa-pruebas` (`comprobar-publicado.md`: listar cada colección con un nivel más bajo); `moa-empaquetado` (`reconstruir.md`: semilla vacía bien manejada).
- **Skill nueva:** no. Es el núcleo de `moa-datos`, pero cabe como referencia de `moa-arquitectura` (ver "Skills nuevas").
- **Sin valor práctico, salvo como pista:** el documento dice que la herramienta Artifact de Claude Code tiene sus propias acciones de `db`, con otros nombres que las del servidor MCP. Es una pista para EXP-3; no es fuente para E14 y no la cambia.
- **Requiere experimento:** que `use("db")` dé `null` sin sesión; que un Viewer no pueda escribir con las reglas por defecto. Es parte de EXP-1 (otra persona abre la página).

### `capacidad-sample`

- **Nuevo:** con búsqueda web, `sources` puede venir vacío y `sample.json` no devuelve fuentes, así que hay que pedirlas dentro del JSON; los términos de búsqueda pueden salir a proveedores externos, así que no llevan datos privados. El material dice que las definiciones de tipos de ese día no listaban la opción y seguían diciendo que Claude no navega (E86).
- **Ya cubierto:** todo lo demás está en `api-sample.md`, con más detalle (E4, E5, E38, E45, E46).
- **Corrige o amplía:** no corrige. La lista de niveles sin `inherit` es un resumen: E56 y E61 vieron `inherit` en `limits()`.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-motor-claude` (`api-sample.md` y P11: privacidad de los términos de búsqueda y fuentes dentro del JSON).
- **Skill nueva:** —
- **Sin valor práctico:** la lista de opciones y errores, más corta que la del repo.
- **Requiere experimento:** P11 nunca se probó; búsqueda web con `sample.json` y fuentes.

### `capacidad-user`

- **Nuevo:** `isOwner()`, `canEdit()` y `can(nombre)` funcionan sin declarar; `can("data.write")` en `null` quiere decir "no se sabe"; `id()`, `me()` y `profiles()` piden `{user:{}}`; el id es opaco y solo se compara dentro de un mismo ámbito; los invitados vienen marcados (E69).
- **Ya cubierto:** guardar ids y no nombres; scopes `profile` y `email`.
- **Corrige o amplía:** corrige la fila de `user` de `capacidades-0.2.110.md`, que dice que se declara para todo.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-arquitectura` (tabla y `donde-vive-el-estado.md`: resolver nombres al dibujar, `||` y no `??`).
- **Skill nueva:** —
- **Sin valor práctico:** —
- **Requiere experimento:** `isOwner()` sin declarar, en la copia de la cuenta B o en la autoprueba de EXP-7. No gasta uso.

### `capacidad-downloads`

- **Nuevo:** se declara con `true` y no con un objeto; algunos navegadores no piden confirmación para un archivo chico de tipo común guardado dentro del clic (E72).
- **Ya cubierto:** quien mira confirma; `null` para gente de afuera.
- **Corrige o amplía:** corrige la forma de la declaración, que la tabla no daba.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-arquitectura` (forma de la declaración); `moa-plataforma-paginas` (`html-y-sandbox.md` ya remite a `downloads`).
- **Skill nueva:** —
- **Sin valor práctico:** —
- **Requiere experimento:** si `{downloads:{}}` también se acepta o se rechaza. Hay que verlo con `read_declaration` antes de escribirlo en una skill.

### `capacidad-artifact`

- **Nuevo:** código `not_writer` además de `not_granted`; no serializar el DOM vivo: regenerar el documento desde el estado.
- **Ya cubierto:** casi todo, en `donde-vive-el-estado.md`.
- **Corrige o amplía:** amplía poco.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-arquitectura` (una línea en `donde-vive-el-estado.md`).
- **Skill nueva:** —
- **Sin valor práctico:** el resto.
- **Requiere experimento:** — (ninguna página del repo usa `artifact`).

### `capacidad-mcp`

- **Nuevo:** declaración por servidor y por herramienta; `host:NOMBRE` para un servidor MCP local de quien mira, solo en la app de Claude; `watchTool` para mostrar, con caché y refresco; `callTool` para acciones; reintentar solo los errores marcados como reintentables; los argumentos de una herramienta no vienen en las definiciones de tipos, así que se averiguan o se avisa; nunca ejecutar una escritura para conocer la forma de la respuesta; los datos reales de la persona no se pegan como ejemplo; el conector remoto de Claude Code le da a la página menos herramientas que a Claude (E76).
- **Ya cubierto:** conectores de quien mira con su propia conexión (E10, E32).
- **Corrige o amplía:** amplía mucho.
- **Capacidades sin cubrir:** `mcp` era la principal sin cubrir del repo.
- **Skills que mejoran:** `moa-arquitectura` (forma de la declaración, manifiesto mínimo).
- **Skill nueva:** sería el centro de `moa-integraciones`, que no se crea todavía (ver "Skills nuevas").
- **Sin valor práctico:** —
- **Requiere experimento:** todo. Ninguna página del repo usó `mcp` (`capacidades-0.2.110.md`, "Sin probar").

### `capacidad-assets`

- **Nuevo:** un editor invitado de otra organización solo puede subir fuentes, imágenes, CSS, JS y video; lo mismo para Contributors si el artifact fue editado o copiado desde afuera; el error `unsupported_type` no se reintenta ni se esquiva; un id guardado se sirve en `/_blob/<id>` (E74).
- **Ya cubierto:** declaración, abrir subidas a `interact`, guardar el id en `db`.
- **Corrige o amplía:** repite 32 MiB. No resuelve el conflicto E7 contra E8: es la misma superficie otra vez, no una fuente de otro tipo.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-empaquetado` (`reconstruir.md`: si alguien de otra organización reconstruye o copia con assets, la restricción de tipos puede aplicarse; E41 ya avisa que una copia de otra organización queda marcada).
- **Skill nueva:** —
- **Sin valor práctico:** —
- **Requiere experimento:** EXP-2 sigue igual.

### `capacidad-comments`

- **Nuevo:** dos formas de declarar: solo el compositor, sin pedir consentimiento, o completa, con verbos de escritura bajo consentimiento; la completa da `null` a quien entra por enlace público o por invitación de email; anclas propias para páginas que ubican los pines; la plataforma dibuja todos los hilos y la página no arma su propia lista (E75).
- **Ya cubierto:** "solo escritura".
- **Corrige o amplía:** amplía. Coincide con E27: quien entra por enlace público no ve ni deja comentarios.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-arquitectura` (tabla: preferir la forma de solo compositor).
- **Skill nueva:** —
- **Sin valor práctico:** —
- **Requiere experimento:** — mientras ninguna app del repo lo necesite.

### `capacidad-room`

- **Nuevo:** API de eventos y presencia; los temas de eventos son solo para Editors salvo que se abran a `interact`, nunca a Viewers; grupos con nombre, que no es secreto; lo que llega incluye invitados y la sesión que publicó; `sendToClaudeSession`, dentro de un clic, deja una elección de quien mira lista para su propia sesión de Claude (E77).
- **Ya cubierto:** no guarda nada; lo que llega no es confiable.
- **Corrige o amplía:** amplía mucho.
- **Capacidades sin cubrir:** `room` estaba sin cubrir.
- **Skills que mejoran:** `moa-arquitectura` (tabla y `donde-vive-el-estado.md`: lo que necesita quien llega tarde va a `db`).
- **Skill nueva:** parte de `moa-integraciones`.
- **Sin valor práctico:** —
- **Requiere experimento:** todo, y en particular `sendToClaudeSession`, que es la única vía descrita para que una página le pase algo a una sesión de Claude.

### `capacidad-dictation`

- **Nuevo:** `start()` desde el gesto, sin esperar nada antes; parciales, finales y estados; `not_granted` no se vuelve a pedir y `dismissed` sí; nunca para gente de otra organización (E78).
- **Ya cubierto:** Chromium y ventana principal de la app.
- **Corrige o amplía:** amplía. Precisa "la app de escritorio actualizada", también al lado de un chat.
- **Capacidades sin cubrir:** nombra `speech` sin describirla.
- **Skills que mejoran:** `moa-plataforma-paginas` (`html-y-sandbox.md` ya remite a `dictation` para la voz).
- **Skill nueva:** parte de `moa-integraciones`.
- **Sin valor práctico:** —
- **Requiere experimento:** si `speech` existe: `describe_capabilities` con `speech` en una sesión propia.

### `capacidad-tts`

- **Nuevo:** solo después de que quien mira hizo clic o escribió; cuatro voces con nombre; ritmo de 0,7 a 1,5; idioma por llamada o por línea; lecturas largas por líneas con eventos de línea y posición; pausa y reanudación con un tiempo límite; `busy` mientras se dicta; `null` para quien mira desde afuera (E78).
- **Ya cubierto:** tope de 2.000 caracteres; `null` desde afuera.
- **Corrige o amplía:** amplía.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-arquitectura` (tabla).
- **Skill nueva:** parte de `moa-integraciones`.
- **Sin valor práctico:** los nombres de las voces, mientras ninguna app los use.
- **Requiere experimento:** todo.

### `capacidad-desktop`

- **Nuevo:** las funciones de escritorio se listan en una etiqueta JSON dentro del HTML; pueden pedir permiso en el primer uso y en cada versión nueva; fuera de la app instalada solo existe el botón de instalar; un archivo que elige la persona no necesita `desktop` (E80).
- **Ya cubierto:** "con un manifiesto".
- **Corrige o amplía:** amplía.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-arquitectura` (tabla).
- **Skill nueva:** parte de `moa-integraciones`.
- **Sin valor práctico:** —
- **Requiere experimento:** todo. Necesita la app de escritorio.

### `capacidad-files`

- **Nuevo:** `files.download()` le pide a quien mira guardar un archivo del proyecto y rechaza algunos tipos ejecutables; `asSampleTools()` da a `sample` herramientas para listar y leer; solo los miembros del proyecto pueden publicar un artifact que la declara; sin acceso, `not_found` sin aviso (E73).
- **Ya cubierto:** lectura de un proyecto de Claude Code con su id; el id no viaja (`donde-vive-el-estado.md`).
- **Corrige o amplía:** corrige "solo lectura": la página no escribe en el proyecto, pero sí ofrece bajar archivos a quien mira.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-arquitectura`; `moa-motor-claude` (`patrones-compuestos.md`: P8 con herramientas que vienen de `files`); `moa-empaquetado` (el id del proyecto ya está entre las exclusiones).
- **Skill nueva:** —
- **Sin valor práctico:** —
- **Requiere experimento:** `asSampleTools()` con `sample`.

### `capacidad-ui`

- **Nuevo:** declararla sin que la pidan en apps, herramientas y juegos; tomar solo una parte de la fila; etiquetas propias que no necesitan script; API por script; los nombres de las caras llegan donde la organización lo permite (E79).
- **Ya cubierto:** quitar la fila; aparece en 0.2.110 y no en 0.2.99 (E15).
- **Corrige o amplía:** amplía.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-arquitectura` (tabla; cuándo declararla); `moa-plataforma-paginas`.
- **Skill nueva:** —
- **Sin valor práctico:** las variables de estilo, mientras ninguna app las use.
- **Requiere experimento:** —

### `guide-index`

- **Nuevo:** —
- **Ya cubierto:** los cinco temas.
- **Sin valor práctico:** todo el documento. Los demás puntos: —

### `guide-pages`

- **Nuevo:**
  - `claude.hot`: un módulo estándar del servidor guarda y repone los campos cuando una republicación recarga la página, sin los campos secretos; las páginas con estado propio registran su propio estado (E82).
  - `claude:export`: una lista que dibuja solo parte de sus filas entrega todas cuando quien mira exporta la página a Markdown (E82).
  - Compartir: dos valores más para `shared_live` y una herramienta de lectura para artifacts de otra organización; un artifact público de otra organización se rechaza salvo invitación como Editor; un Editor de la organización puede republicar páginas ajenas (E83).
  - Un archivo sigue en la versión hasta quitarlo, aunque nadie lo use: para arreglar la revisión externa hay que sacarlo (E83).
  - El hash lo sigue la página propia del artifact y "Copiar enlace", pero no siempre la barra de direcciones al lado de un chat.
  - El micrófono bloqueado incluye `SpeechRecognition` y `getUserMedia`.
- **Ya cubierto:** formato, CSP, bloqueos del marco, formularios, carruseles, almacenamiento local, hash y nombres reservados, revisión externa, publicar, conflictos, rechazos, registros en `db`, miniatura (`moa-plataforma-paginas`, E26).
- **Corrige o amplía:** amplía `publicar-y-versionar.md`, que decía "los casos de otra organización tienen requisitos extra".
- **Capacidades sin cubrir:** `claude.hot` y el evento de exportación no son capacidades y el repo no los nombra.
- **Skills que mejoran:** `moa-plataforma-paginas` (`html-y-sandbox.md`: `claude.hot` y `claude:export`; `publicar-y-versionar.md`: otra organización; `errores.md`: "la versión sigue bloqueada para gente de afuera aunque ya no uso el archivo"). `moa-pruebas`: comprobar que una página con campos los repone tras republicar.
- **Skill nueva:** —
- **Sin valor práctico:** el resumen de diseño que trae adentro.
- **Requiere experimento:** `claude.hot` en una página con campos, y si `window.claude.hot` existe a pesar de la regla de que `window.claude` solo trae `use`.

### `guide-design`

- **Nuevo, funcional (E87):** título de 2 a 4 palabras; que funcione a 400 px y a unos 700 px al lado de un chat; tres estados de tema (`data-theme` oscuro, claro o ninguno); "hoy" es la fecha local y una fecha sin hora se lee como UTC; más de unas 300 filas o tarjetas piden paginar o quitar efectos; un error de script deja en blanco todos los gráficos; eventos que se repiten sincronizados con un calendario por `mcp`, declarando solo la herramienta de lectura.
- **Nuevo, de estilo:** imagen, color, tipografía, diseño, lo que se evita y tres tarjetas de estilo de partida.
- **Ya cubierto:** el repo no tiene una skill de diseño (`moa-diseno` planificada). La regla de inserción como texto ya está.
- **Corrige o amplía:** —
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-plataforma-paginas`, con una lista corta de reglas funcionales (ancho, tema, fecha local, script al final). El estilo no.
- **Skill nueva:** no. El servidor entrega esta guía en la sesión cuando se pide. Una skill que la repita quedaría vieja con la próxima versión y no tiene un caso concreto.
- **Sin valor práctico para el repo:** el estilo y las tarjetas. Sirven en la sesión, no copiados.
- **Requiere experimento:** —

### `guide-editorial`

- **Sin valor práctico:** es una postura estética para landings, juegos y apps que se conservan. No hay nada que el repo pueda probar o reglar. Los demás puntos: —

### `guide-diagrams`

- **Nuevo (E87):** nada en el servidor dibuja Mermaid ni DOT, que quedan como texto salvo que la página cargue un renderizador; el resto son buenas prácticas de SVG.
- **Skills que mejoran:** `moa-plataforma-paginas` (`errores.md`: "el diagrama se ve como texto").
- **Sin valor práctico:** las prácticas de dibujo. Los demás puntos: —

### `guide-embedding`

- **Nuevo:** `claude.use("embed")` muestra en vivo otro artifact, una parte o la app de un conector, sin declarar ninguna capacidad; exige publicar la página con el contrato actual y no con 0.0.0; es acceso anticipado; solo artifacts de la misma organización, no anidados, y no en páginas que gente de afuera puede abrir salvo que también abra el embebido; lo embebido envía mensajes que no son confiables; con `mcp`, solo herramientas que no cambian nada, porque corren como quien mira en cada carga (E81).
- **Ya cubierto:** —
- **Corrige o amplía:** —
- **Capacidades sin cubrir:** `embed` no figura en ninguna parte del repo ni en la lista de capacidades del índice.
- **Skills que mejoran:** `moa-arquitectura` (mencionarlo como opción frente a copiar datos); `moa-orquestador` (derivarlo a `moa-integraciones`, planificada); `moa-plataforma-paginas` (el contrato con el que se publica).
- **Skill nueva:** parte de `moa-integraciones`.
- **Sin valor práctico:** —
- **Requiere experimento:** todo. Depende de un acceso anticipado.

### `guide-intents-y-tipos`

- **Nuevo:** reglas de ruteo (dashboards al tipo Data, pizarras a Whiteboard, presupuestos y listas para llenar a Sheets solo con las herramientas de Claude Docs); `create_from_type` informa dónde vive el contenido (archivos, base de datos del artifact o Claude Docs); se llena con `publish_files` en modo parche o con `db_write`; nunca se mandan `index.html` ni los archivos del tipo; `read_artifact` no lee artifacts de un tipo (E84).
- **Ya cubierto:** los mismos diez tipos que E24; `publish_version` rechaza tipos (E26); un tipo no se edita como HTML (`tipos-nativos.md`).
- **Corrige o amplía:** amplía `tipos-nativos.md`.
- **Capacidades sin cubrir:** —
- **Skills que mejoran:** `moa-arquitectura` (`tipos-nativos.md`: dónde vive el contenido, cómo se llena); `moa-empaquetado` (`exportar.md`: un tipo con contenido en la base de datos podría empaquetarse por sus documentos; hoy E40 lo excluye y sigue así hasta probarlo).
- **Skill nueva:** —
- **Sin valor práctico:** las ids de tipo de la cuenta, que no se copian.
- **Requiere experimento:** crear un artifact de un tipo y leer dónde vive su contenido.

### `guia-artifacts-claude` (castellano)

- **Nuevo:** — (resume los otros 22).
- **Ya cubierto:** su sección sobre lo aprendido con CVFlow repite E2, E22 y E1.
- **Sin valor práctico:** duplicado. Su bloque textual no entra al repo. Los demás puntos: —

## Skills que mejoran

Propuestas para un paso siguiente. **No se aplicaron en esta rama:** cada cambio lleva su id y el aviso de que viene de un documento aportado.

| Skill | Archivo | Cambio | Hallazgos (tabla de arriba) | Ids |
|---|---|---|---|---|
| `moa-arquitectura` | `capacidades-0.2.110.md` | Nota de que existe 0.2.111. Corregir `user`, `downloads` y `files`. Ampliar `mcp`, `room`, `comments`, `ui`, `desktop`, `tts` y `dictation` en una línea cada una. Agregar `embed` como algo que se usa sin declarar | `capacidades-indice`, `capacidad-user`, `-downloads`, `-files`, `-mcp`, `-room`, `-comments`, `-ui`, `-desktop`, `-tts`, `-dictation`; `guide-embedding` | E68 a E81 |
| `moa-arquitectura` | `donde-vive-el-estado.md` | Permisos por defecto de `db`, nivel `self`, subcolección privada, nombres resueltos al dibujar | `capacidad-db` (permisos, reglas, prácticas); `capacidad-user` | E69, E70, E71 |
| `moa-arquitectura` | `tipos-nativos.md` | Dónde vive el contenido de un tipo y cómo se llena | `guide-intents-y-tipos`, llenar un tipo | E84 |
| `moa-plataforma-paginas` | `html-y-sandbox.md` | `claude.hot`, `claude:export`, HTML ajeno con DOMPurify y reglas funcionales de diseño | `guide-pages` (republicar, exportar); `capacidades-indice`, reglas comunes; `guide-design`, reglas de página | E82, E85, E87 |
| `moa-plataforma-paginas` | `publicar-y-versionar.md`, `errores.md` | Artifacts de otra organización; archivo que sigue en la versión; Mermaid como texto | `guide-pages` (publicar, revisión externa); `guide-diagrams` | E83, E87 |
| `moa-motor-claude` | `api-sample.md` | Búsqueda web: privacidad de los términos y fuentes con `sample.json` | `capacidad-sample`, búsqueda web | E86 |
| `moa-pruebas` | `comprobar-publicado.md` | Listar cada colección con un nivel más bajo; probar la reposición de campos | `capacidad-db`, herramientas del servidor; `guide-pages`, republicar | E55, E71, E82 |
| `moa-empaquetado` | `reconstruir.md`, `exportar.md` | Restricción de tipos de assets entre organizaciones; tipos con contenido en la base de datos | `capacidad-assets`, editores de afuera; `guide-intents-y-tipos` | E74, E84 |
| `moa-orquestador` | `SKILL.md` | `embed` en la fila de `moa-integraciones` | `guide-embedding` | E81 |

`moa-legacy` no cambia: el material no habla de las APIs viejas.

## Skills nuevas

Criterio: cubrir algo que ninguna `moa-` cubre, con un caso concreto; no caber como referencia de una existente; cada regla con su id; descripción de hasta 200 caracteres; pasar los validadores; quedar en el orquestador, el catálogo y el README.

| Candidata | Decisión | Motivo |
|---|---|---|
| `moa-integraciones` (`mcp`, `room`, `dictation`, `tts`, `downloads`, `desktop`, `embed`) | **No por ahora** | Es la que más material gana, pero no hay ningún caso concreto: ninguna página del repo usó esas capacidades. Cada regla citaría solo E72 a E81, de confianza media-baja. Se crea después de un experimento que use al menos `mcp` o `room` |
| `moa-datos` | **No en esta rama** | Sigue entre las más pedidas en la tabla de ruteo. Lo nuevo de `db` (E70, E71) cabe por ahora como referencia de `moa-arquitectura` junto a `donde-vive-el-estado.md`, y los casos reales de `db` (E53 a E66) ya los usan `moa-pruebas` y `moa-empaquetado`. Cuando se escriba, este material es su insumo principal |
| `moa-diseno` | **No** | El servidor entrega `design`, `editorial` y `diagrams` en la sesión. Copiarlos en una skill sería repetir una guía que cambia con la versión. Las pocas reglas funcionales caben en `moa-plataforma-paginas` |

Ninguna skill nueva cumple el criterio en esta rama.

## Experimentos que pide el material

Ninguno está corrido. No se agregan al registro como EXP hasta que haya un procedimiento.

| Qué | Cierra o acota | Costo |
|---|---|---|
| Pedir `describe_capabilities` y `guide` en una sesión propia y comparar con F-DOC1 | Sube E68 a E87 a "runtime-observado" o los corrige | Bajo, sin gastar uso |
| En la autoprueba de EXP-7: `use()` en la primera ejecución síncrona, `user.isOwner()` sin declarar y `window.claude.hot` | E69, E82, E85 | Bajo |
| `read_declaration` después de declarar `{downloads:true}` y `{downloads:{}}` | E72 | Bajo |
| `describe_capabilities` con `speech` | E78 | Bajo |
| Una página con `mcp` que solo lee, en la cuenta A | E76; primer caso para `moa-integraciones` | Medio |
| Una página con `room` y dos pestañas | E77 | Medio |
| `embed` de un artifact propio en otro de la misma cuenta | E81; depende del acceso anticipado | Medio |
| Subir entre 20 y 32 MB (EXP-2) | E7 contra E8; F-DOC1 no lo cierra | Medio |
| En EXP-3, mirar si la herramienta Artifact de Claude Code nombra acciones propias de `db` | Pista de `capacidad-db` para E14 | Bajo |

EXP-4 (instalación de skills) sigue sin correr: el material no habla de skills.

## Lo que no vale la pena

- Copiar al repo la guía de diseño, la editorial o las tarjetas de estilo: el servidor las da en la sesión y cambian con la versión.
- La guía en castellano y el índice de temas: duplican.
- Las ids de tipos, proyectos o sesiones de la cuenta.
- Tratar 0.2.111 como un cambio de contrato con diferencias concretas: con el material no se puede separar lo que cambió de lo que solo se resumió distinto.
