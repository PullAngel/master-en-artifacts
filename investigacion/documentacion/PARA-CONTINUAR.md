# Traspaso para continuar: skills y experimentos de Artifacts

Escrito: 2026-12-17, rama `investigacion/documentacion-artifacts`, base `fc7ca02`.

Este archivo es un traspaso para la sesión que sigue el trabajo. Lo escribo porque esa sesión no vio la máquina donde corre esta investigación ni los 23 documentos de importación que leí (viven fuera del repo, en la carpeta del autor). Aquí está, con palabras propias, todo lo que hace falta para dos tareas:

1. **Mejorar las skills `moa-`** con lo que trajo la documentación del 2026-12-17 (contrato 0.2.111).
2. **Crear los experimentos** de las hipótesis de las dos primeras rondas de análisis ([`HALLAZGOS.md`](HALLAZGOS.md) y [`SEGUNDA-REVISION.md`](SEGUNDA-REVISION.md)).

**Fuera de alcance, a propósito:** hay un tercer documento de estudio local que no se publica y queda ignorado por git. No forma parte de este traspaso ni de estas dos tareas. No lo busques: no está en el repo y no se toca.

Nada de texto literal del servidor entra al repo. Todo lo nuevo es de **una sola fuente aportada** (F-DOC1), de confianza media-baja: sirve para planear y para mejorar referencias con su aviso, no como contrato probado.

---

## 1. Cómo traer el trabajo

Todo está en la rama `investigacion/documentacion-artifacts`, ya en `origin`. Con acceso al repo:

```powershell
git fetch origin
git switch investigacion/documentacion-artifacts
```

Archivos nuevos de esta investigación (ya commiteados):

- [`investigacion/documentacion/INVENTARIO.md`](INVENTARIO.md): qué es el material, su procedencia y los 23 documentos (sin copiar su contenido).
- [`investigacion/documentacion/HALLAZGOS.md`](HALLAZGOS.md): **ronda 1**. Matriz 0.2.110 contra 0.2.111, tabla de hallazgos, ocho puntos por documento, mejoras propuestas a skills (con su hallazgo y su E), decisión sobre skills nuevas y los experimentos que pide el material.
- [`investigacion/documentacion/SEGUNDA-REVISION.md`](SEGUNDA-REVISION.md): **ronda 2**. Correcciones del primer análisis y once formas alternativas de trabajar (A a K), cada una con qué E cerraría.
- `evidencia/registro.md`: afirmaciones **E68 a E87** nuevas (etiqueta "documento aportado", fuente F-DOC1). Ninguna afirmación anterior (E1 a E67) cambió.

Lo que **no** debes tocar: `main`, `v2/paso-1-base`. Sin merge, PR, tag, publicación ni reescritura de historial. Las afirmaciones del registro solo se agregan, nunca se renumeran ni se borran.

**Si tu entorno no puede correr validadores ni publicar:** redacta los cambios de skill y los protocolos de experimento como texto y pásalos al autor (o a esta sesión), que valida y commitea. Lo que sigue te sirve igual para redactar.

---

## 2. Trampas del entorno (para no perder tiempo)

- **Fin de línea.** En este clon, `git config core.autocrlf false`. Los archivos deben quedar en LF. Si tu herramienta de escritura mete CRLF, normalízalos antes de commitear (en los paquetes de skill el `sha256` falla si no).
- **Autor de los commits.** GitHub rechaza el email personal del autor por privacidad. Commitea como `Claude <noreply@anthropic.com>` (igual que los commits de esta rama), y cierra el mensaje con la línea `Co-Authored-By:` que te indique tu propio entorno.
- **Validadores, antes de cada push.** Como mínimo:
  - `python3 -I herramientas/probar_todo.py .` debe dar 18/18.
  - `python3 -I herramientas/auditar_skills.py --estricto` debe salir con código 0.
  - `python3 -I herramientas/validar_evidencia.py` y `validar_documentos.py` deben pasar.
  - Si editas una skill, corre también `validar_skills.py` y, si empaquetas, `empaquetar_skills.py` + `validar_paquete.py`.
  - `investigacion/` no lo escanean los validadores de evidencia/documentos, pero igual corre `probar_todo` antes de empujar cualquier cosa.
- **EXP-4 (instalación de skills) sigue pendiente.** No lo marques aprobado: la documentación nueva no habla de skills.
- **Skill única (estructura aplicada el 2026-12-18, con el sí del autor).** Las 8 `moa-` quedaron en `skills/moa-maestro/`: un `SKILL.md`, `references/<área>/`, `references/trucos.md` (solo trucos con evidencia alta o media) y `granulares/` con los cuerpos anteriores. El empaquetador arma la única o las granulares desde la misma fuente. La tabla "Errores que la documentación no avisa" es provisional hasta EXP-15: se queda lo que la línea base sin skill muestre que Claude no sabe solo. Medición reducida aprobada: 6 pedidos, sin y con skill.
- **Numeración.** Próxima afirmación del registro: **E160**. Próximo experimento nuevo: **EXP-16** (EXP-1 a EXP-8, EXP-14 y EXP-15 existen; EXP-9 a EXP-13 quedan reservados para el plan de red team de otra sesión).
- **Actualización del 2026-12-18.** Consultas en vivo F-RT3 y F-RT4 (E88 a E108); tres filas de `moa-arquitectura` corregidas; EXP-8 (laboratorio de contrato) preparado en `evidencia/experimentos/exp-8-laboratorio/`, probado solo en simulación y sin publicar; propuestas de experimentos y skills en `PROPUESTAS.md` y el borrador `../propuestas/moa-sismografo/BORRADOR.md`.
- **Segunda actualización del 2026-12-18.** EXP-8 publicado en privado en la cuenta A con el permiso del autor (E109: hash y declaración coinciden; `downloads: true` se guarda como `{}`); la página sigue sin correr. Matriz de roles con `asLevel` sobre la app de EXP-7 (E110). Sensor de cambios: `herramientas/huellas_contrato.py` y `evidencia/contrato/huellas.json`, con `files` igual en 0.2.110 y 0.2.111 (E111).
- **Tercera actualización del 2026-12-18.** EXP-8 corrido en parte por el autor (una carga, Chromium): E112 a E117 y `evidencia/experimentos/exp-8-resultados.md`. Falta `claude.hot` con republicación (solo si el autor la pide), valores de `me()` sin declarar, dictado, voz, Claude y otras superficies.
- **Cuarta actualización del 2026-12-18.** EXP-8 0.1.2 republicada a pedido del autor (etiqueta de la nota en azul) y corrida en el teléfono: `claude.hot` repone lo escrito en una republicación en vivo (E119), `me()` sin declarar trae `avatarUrl` pero no id, nombre ni email (E120), el oráculo de tiempo se repite (E121), `embed` sin nada embebido (E122) y relectura (E123). Falta escritorio.
- **Quinta actualización del 2026-12-18.** EXP-8 0.1.2 corrida en Brave en Windows con todos los botones (E124 a E129): dictado y voz funcionan en el navegador y dan `null` en el teléfono; los nombres conocidos tardan unos 2,7 s; `sample` `quick` respondió en la cuenta A; `room` da `available_if_opened`; un comentario enviado a Claude llega en un segundo. La 0.1.1 queda sin observar. Falta la app de escritorio de Claude.
- **Sexta actualización del 2026-12-18.** EXP-8 0.1.2 corrida en la app de escritorio de Claude (E130 a E134): EXP-8 ya tiene teléfono, Brave y escritorio. `room.canSendToClaudeSession()` da `available` solo en escritorio; `desktop.install` `unavailable` en las tres; el dictado en escritorio se cortó antes de escuchar; `use()` tarda de 90 ms a 4,7 s según la superficie. P7 medido y P9 hecho en `PROPUESTAS.md`.
- **Séptima actualización del 2026-12-18.** `moa-laboratorio` pasó de propuesta a `skills/` (sonda y lectura del registro), con dos ajustes que también entraron en `moa-pruebas` y `moa-orquestador`: probar en la superficie destino y no esperar `use()` para el primer dibujo. Ya son ocho skills `moa-`. EXP-14 (enviar desde la página a la conversación de Claude del autor, P7) quedó preparado y simulado con la página 0.1.3 del laboratorio; republicar y enviar esperan su sí.
- **Octava actualización del 2026-12-18.** La 0.1.3 se republicó con el sí del autor y EXP-14 se corrió en la app de escritorio (E135 a E140, `evidencia/experimentos/exp-14-resultados.md`): `stage` dejó el adjunto en el compositor de la conversación de al lado (`pane`, sin id). El autor además apretó enviar, un desvío del protocolo y no algo buscado, y así se vio que Claude lo recibe como contenido citado de la página, no como instrucciones. En la misma app, `use()` tardó 0,6 s en vez de 4,7 s y `embed` vino sin `list`. Falta: quitar el adjunto, `send`, el navegador y una conversación de claude.ai.
- **Novena actualización del 2026-12-18.** Segunda vuelta de EXP-14 en escritorio sin mandar (E141 a E143): el adjunto se puede quitar y nada llega a Claude sin un mensaje. La 0.1.4 del laboratorio, para enviar con `available_if_opened`, está en el repo; el autor dio el sí para republicarla y abrirla en Brave en el teléfono.
- **Décima actualización del 2026-12-18.** La 0.1.4 se republicó y se abrió en Brave en el teléfono: `no_session`, sin envío (E144 a E146). Dictado y voz llegan como objetos en ese navegador; `embed` viene sin `list` desde la tarde. Sigue EXP-4 con los zips rearmados desde esta rama, ocho skills.
- **Undécima actualización del 2026-12-18.** EXP-4 corrido en parte en claude.ai, cuenta A (E147 a E151): `SKILL.md` entra por subir plugin; la orquestadora no se activó sola en el pedido de prueba y sí al nombrarla; leyó la tabla de otra skill y avisó que faltaba `moa-motor-claude`; lo instalado aparece en Claude Duet; no hay sección de skills aparte de la de plugins (E152). Dos propuestas de ajuste (descripción de `moa-orquestador` y primera publicación sin capacidades) en `evidencia/experimentos/exp-4-resultados.md`, aplicadas el mismo día. Segunda vuelta del paso 5 (E153, E154): descripción nueva instalada, tampoco se vio la skill cargada; el cambio de respuesta no se atribuye.
- **Nada privado al repo.** Sin texto literal del servidor, sin ids de tipos, proyectos ni sesiones de ninguna cuenta.

---

## 3. Lo que no viste: la documentación 0.2.111, en resumen

Esto es nivel-decisión, suficiente para redactar reglas y diseñar experimentos. Para la firma exacta de cada API (cada parámetro y cada error), el material tiene más de lo que resumí, pero **no se copia al repo**; lo limpio es volver a pedir `describe_capabilities` de esa capacidad en una sesión viva 0.2.111 (misma clase de fuente, F-DOC1) cuando necesites el detalle fino. El texto completo de cada E está en `evidencia/registro.md`.

**La lista de capacidades no cambió** entre 0.2.110 y 0.2.111 (E68): `sample`, `db`, `artifact`, `assets`, `user`, `mcp`, `room`, `files`, `downloads`, `dictation`, `tts`, `desktop`, `comments`, `ui`, más el alias `self`. Como el resumen de 0.2.110 era corto, **una diferencia de detalle no prueba un cambio de versión**: trátala como "no atribuible".

### Tres correcciones a la tabla de capacidades de la skill `moa-arquitectura`

- **`user` no se declara para todo (E69).** `isOwner()`, `canEdit()` y `can(nombre)` funcionan sin declarar la capacidad. Solo `id()`, `me()` y `profiles()` piden `{user:{}}`, y los nombres o correos piden scopes. El id es opaco y solo se compara dentro de un mismo ámbito; los invitados vienen marcados; los nombres se resuelven al dibujar con `||` (no `??`), nunca se guardan.
- **`downloads` se declara con `true`, no con un objeto (E72).** Quien mira desde afuera recibe `null`.
- **`files` no es "solo lectura" (E73).** No escribe en el proyecto, pero `download()` le ofrece a quien mira guardar un archivo (rechaza algunos tipos ejecutables), y `asSampleTools()` le da a `sample` herramientas de lectura. Solo los miembros del proyecto publican un artifact que lo declara; sin acceso, `not_found` sin aviso.

### Tres cosas que el repo no nombraba

- **`claude.use("embed")` (E81):** muestra en vivo otro artifact, una parte o la app de un conector, sin declarar capacidad. Exige publicar con el contrato actual (no 0.0.0). Es acceso anticipado; solo artifacts de la misma organización, no anidados; lo que envía lo embebido no es confiable. No figura en la lista de capacidades del índice.
- **`claude.hot` (E82):** un módulo estándar guarda y repone los campos cuando una republicación recarga la página (sin los campos secretos). Hay una tensión por resolver: la guía de páginas usa `window.claude?.hot`, pero las reglas comunes dicen que `window.claude` solo trae `use`. Requiere verlo en una página.
- **Evento `claude:export` (E82):** una lista que dibuja solo parte de sus filas entrega todas cuando quien mira exporta la página a Markdown.

### Ampliaciones (el repo tenía una línea; ahora hay API, errores y quién recibe `null`)

- **`db` (E70, E71):** permisos por defecto (leen quienes tienen sesión, escriben `interact` y arriba, nunca Viewers/Commenters/gente de afuera con link); `use("db")` da `null` sin sesión; semántica del nivel `self` (no lo tiene nadie, va solo en la regla de prefijo `{self}`); una segunda lista privada va en subcolección; un documento por elemento editable; una escritura a la vez por documento; tras publicar, listar cada colección con un nivel más bajo donde las reglas ocultan filas.
- **`mcp` (E76):** declaración por servidor y por herramienta; `host:NOMBRE` apunta a un servidor MCP local de quien mira, solo en la app de Claude; `watchTool` muestra datos, `callTool` hace acciones; solo se reintentan errores marcados reintentables; nunca ejecutar una escritura para conocer la forma de la respuesta ni pegar datos reales como ejemplo; el conector remoto de Claude Code le da a la página menos herramientas que a Claude.
- **`room` (E77):** eventos y presencia; nada persiste; los temas son de Editors salvo que se abran a `interact`, nunca a Viewers; lo que llega incluye invitados y la sesión que publicó; `sendToClaudeSession`, dentro de un clic, deja una elección lista para la propia sesión de Claude de quien mira (si `canSendToClaudeSession` lo permite). Es la única vía descrita de la página hacia una sesión de Claude.
- **`comments` (E75):** dos formas de declarar, solo-compositor (sin consentimiento) o completa (con consentimiento); la completa da `null` a quien entra por enlace público o invitación de email; la plataforma dibuja los hilos.
- **`dictation` y `tts` (E78):** `dictation` solo en Chromium y en la app de escritorio, `start()` desde el gesto, nunca para gente de otra organización; `tts` solo tras un clic o tecla, cuatro voces, ritmo 0,7–1,5, lecturas por líneas con pausa. `dictation` nombra una capacidad `speech` que la lista no describe.
- **`desktop` (E80):** manifiesto como etiqueta JSON en el HTML; puede pedir permiso en el primer uso y en cada versión; fuera de la app instalada solo existe el botón de instalar; un archivo que elige la persona no necesita `desktop`.
- **`ui` (E79):** toma total o parcial de la fila de compartir/comentar/presencia; etiquetas propias sin script; API por script; se declara en apps, herramientas y juegos, no en páginas para leer.
- **`assets` (E74):** 32 MiB otra vez (no cierra el conflicto E7 contra E8); un editor invitado de otra organización solo sube fuentes, imágenes, CSS, JS y video; `unsupported_type` no se reintenta; un id guardado se sirve en `/_blob/` + id.
- **`sample`, búsqueda web (E86):** las fuentes pueden venir vacías y `sample.json` no las devuelve (se piden dentro del JSON); los términos pueden salir a proveedores externos y no llevan datos privados.
- **`artifact`:** código `not_writer` además de `not_granted`; no serializar el DOM vivo, regenerar desde el estado.

### Reglas y publicación

- **Reglas comunes (E85):** `use()` nunca resuelve durante la primera ejecución síncrona del script; el HTML ajeno que se muestra con formato pasa por DOMPurify fijado a 3.5.0 en un shadow root; el JSON dentro de `<script>` escapa `<`; los enlaces `/_blob/` de assets valen.
- **Publicar con otra organización (E83):** `shared_live` acepta dos valores más y una lectura propia para artifacts de otra organización; un público de otra organización se rechaza salvo invitación como Editor; un archivo sigue en la versión hasta quitarlo y puede bloquear la revisión externa.
- **Tipos (E84):** mismos diez tipos; crear uno informa dónde vive su contenido (archivos, base de datos del artifact o Claude Docs); se llena con `publish_files` en parche o con escrituras de `db`, nunca enviando los archivos del tipo; `read_artifact` no lee artifacts de un tipo.
- **Diseño y diagramas (E87):** la página funciona a 400 px y a ~700 px; tres estados de tema; "hoy" es fecha local; más de ~300 filas piden paginar; Mermaid y DOT quedan como texto salvo que la página cargue un renderizador. La guía de estilo y la editorial **no se copian**: el servidor las entrega en la sesión y cambian con la versión.

---

## 4. Tarea A: mejorar las skills

El plan de cambios ya está en la tabla "Skills que mejoran" de [`HALLAZGOS.md`](HALLAZGOS.md), con la fila de hallazgo y la E de cada uno. Resumen del backlog:

| Skill | Archivo | Qué cambiar | E |
|---|---|---|---|
| `moa-arquitectura` | `capacidades-0.2.110.md` | Nota de que existe 0.2.111. Corregir `user`, `downloads`, `files`. Ampliar en una línea `mcp`, `room`, `comments`, `ui`, `desktop`, `tts`, `dictation`. Agregar `embed` como algo que se usa sin declarar | E68–E81 |
| `moa-arquitectura` | `donde-vive-el-estado.md` | Permisos por defecto de `db`, nivel `self`, subcolección privada, nombres resueltos al dibujar | E69, E70, E71 |
| `moa-arquitectura` | `tipos-nativos.md` | Dónde vive el contenido de un tipo y cómo se llena | E84 |
| `moa-plataforma-paginas` | `html-y-sandbox.md` | `claude.hot`, `claude:export`, HTML ajeno con DOMPurify y reglas funcionales de diseño | E82, E85, E87 |
| `moa-plataforma-paginas` | `publicar-y-versionar.md`, `errores.md` | Otra organización; archivo que sigue en la versión; Mermaid como texto | E83, E87 |
| `moa-motor-claude` | `api-sample.md` | Búsqueda web: privacidad de los términos y fuentes con `sample.json` | E86 |
| `moa-pruebas` | `comprobar-publicado.md` | Listar cada colección con un nivel más bajo; probar la reposición de campos tras republicar | E55, E71, E82 |
| `moa-empaquetado` | `reconstruir.md`, `exportar.md` | Restricción de tipos de assets entre organizaciones; tipos con contenido en la base de datos | E74, E84 |
| `moa-orquestador` | `SKILL.md` | `embed` en la fila de `moa-integraciones` | E81 |

Al aplicar:

- **Cada cambio lleva su id (E68–E87) y el aviso de que viene de un documento aportado**, confianza media-baja. No lo presentes como contrato probado.
- `moa-arquitectura` tiene **fuente única** en `capacidades-0.2.110.md`: no dupliques la tabla de capacidades en otro archivo.
- **`moa-legacy` no cambia:** el material no habla de las APIs viejas.
- No inventes contenido que el material no da. Donde falte el detalle fino de una API, deja la regla a nivel decisión y marca que el parámetro exacto está pendiente de una consulta viva o de un experimento.

**Decisión de criterio pendiente (ver sección 7):** las tres correcciones y la nota de versión son de bajo riesgo y pueden ir ya con su aviso. Las ampliaciones profundas (`mcp`, `room`, `dictation`, `tts`, `desktop`) convendría apoyarlas primero en el experimento A (abajo), que sube esas E de "documento aportado" a "experimento propio".

### Skills nuevas: no todavía

El criterio ya quedó decidido en [`HALLAZGOS.md`](HALLAZGOS.md): ninguna cumple en esta rama.

- **`moa-integraciones`** (`mcp`, `room`, `dictation`, `tts`, `downloads`, `desktop`, `embed`): es la que más material gana, pero **no hay ningún caso concreto probado**. Se crea después de un experimento que use al menos `mcp` o `room`.
- **`moa-datos`**: lo nuevo de `db` cabe por ahora como referencia de `moa-arquitectura`.
- **`moa-diseno`**: el servidor entrega esas guías en la sesión; copiarlas envejecería con la versión.

Criterio para crear una skill nueva: cubrir algo que ninguna `moa-` cubre, con un caso concreto; no caber como referencia de una existente; cada regla con su id; descripción de hasta 200 caracteres; pasar los validadores; quedar en el orquestador, el catálogo y el README.

---

## 5. Tarea B: crear los experimentos (rondas 1 y 2)

Dos fuentes de hipótesis. Regla de oro del repo: **ningún experimento se marca con resultado sin haberlo corrido**; un caso que no se pudo correr se anota "no probado" con el motivo. Los experimentos nuevos se numeran **EXP-15** en adelante (EXP-9 a EXP-13 son del plan de red team y EXP-14 es el envío por `room`) y se escriben como protocolo (igual que `experimentos/exp-7-tarjetas/LEEME.md` y las sondas de `evidencia/experimentos/`), no como resultado.

### Ronda 1: experimentos que pide el material (de `HALLAZGOS.md`)

| Qué | Cierra o acota | Costo |
|---|---|---|
| Pedir `describe_capabilities` y `guide` en una sesión propia y comparar con F-DOC1 | Sube E68–E87 a "runtime-observado" o los corrige | Bajo, sin gastar uso |
| En la autoprueba de EXP-7: `use()` en la primera ejecución síncrona, `user.isOwner()` sin declarar, `window.claude.hot` | E69, E82, E85 | Bajo |
| `read_declaration` tras declarar `{downloads:true}` y `{downloads:{}}` | E72 | Bajo |
| `describe_capabilities` con `speech` | E78 | Bajo |
| Una página con `mcp` que solo lee, en la cuenta A | E76; primer caso para `moa-integraciones` | Medio |
| Una página con `room` y dos pestañas | E77 | Medio |
| `embed` de un artifact propio en otro de la misma cuenta | E81 (depende del acceso anticipado) | Medio |
| Subir entre 20 y 32 MB (es EXP-2, ya definido) | E7 contra E8 | Medio |
| En EXP-3, mirar si la herramienta Artifact de Claude Code nombra acciones propias de `db` | Pista para E14 | Bajo |

### Ronda 2: las once formas alternativas (de `SEGUNDA-REVISION.md`)

Cada una dice qué regla del repo estira (las de la plataforma no se tocan) y qué E cierra. En orden sugerido:

1. **A, laboratorio de contrato.** Una sola página privada que declara todas las capacidades y mide al abrir, sin gastar uso: qué devuelve cada `use()`, si alguno resuelve en la primera ejecución síncrona, qué miembros tiene `window.claude` (`hot`, `embed`), si `user.isOwner()` responde sin declarar, qué da `limits()`. Lo que gasta uso queda tras botones. Cierra E68, E69, E72, E78 (`speech`), E82, E85. **Es la forma barata de subir casi todo F-DOC1 a "experimento propio", y debería ir primero.** La base ya existe: el MOA Portable Probe y la autoprueba de EXP-7.
2. **B, plano de control en `db`.** Claude escribe un documento `plan` con la lista de pruebas; la página lo lee y corre lo que no gasta uso, y deja un botón para lo que sí; escribe resultados en `db` que Claude lee con `db_query`. Sin copiar y pegar. **Ojo:** el plan solo elige entre pruebas ya escritas en el código, nunca trae código nuevo.
3. **C, matriz de roles con `asLevel`.** `db_get`/`db_list`/`db_query` aceptan `asLevel` (`view`, `interact`, `admin`): prueban las reglas de `db` nivel por nivel desde el servidor, en una sesión. Cierra E70 y E71 del lado del servidor. **No** reemplaza a EXP-1 (otra persona); hay que decir siempre que es la simulación del servidor, no otra cuenta.
4. **D, comentarios como QA** y **K, canal a la sesión de Claude** (`sendToClaudeSession`): bucles de vuelta a Claude que hoy no existen. Cierran E75, el comportamiento de `watch`, y E77.
5. Después, cuando A–C confirmen el contrato: **E** (página que se republica como historial, `artifact` + `claude.hot`), **F** (corredor de pruebas con `embed`), **G** (biblioteca con `copy_file`), **H** (el repo como tablero con `files`), **I** (validadores locales por `mcp host:` o `desktop`), **J** (tipo Data alimentado por `db_write`).

### Lo que no se hace, aunque "funcione" (de la sección 3 de `SEGUNDA-REVISION.md`)

Pedir permisos o gastar uso al cargar o sin gesto; esconder a quien mira qué capacidades usa o qué guarda; partir imágenes o elegir formatos para esquivar la revisión externa; ejecutar como código lo que llega de `db`, `assets`, comentarios, `room` o Claude; mandar datos privados en los términos de búsqueda o en lo que la página emite; probar reglas de `db` con datos reales de otras personas; presentar una simulación `asLevel` como si fuera otra cuenta.

**Publicar cualquier página de prueba en la cuenta A necesita el permiso del autor.**

---

## 6. Qué necesito que decidas (para el autor)

1. **¿Aplicamos ya las mejoras de bajo riesgo a las skills** (las tres correcciones de `user`/`downloads`/`files` y la nota de 0.2.111, con su aviso de "documento aportado"), **y dejamos las ampliaciones profundas para después del experimento A?** Es mi recomendación. La alternativa es esperar a tener todo confirmado antes de tocar nada.
2. **¿La sesión que continúa vuelve a pedir `describe_capabilities` en una sesión viva 0.2.111** para el detalle fino de cada API, o trabaja a nivel decisión desde este traspaso? Lo segundo alcanza para casi todo; lo primero hace falta solo si se quiere una referencia de API exhaustiva.
3. **¿`moa-integraciones` se crea solo después del primer experimento con `mcp` o `room`** (lo que ya decidimos), o quieres adelantarla con el material aunque cada regla cite solo E media-baja?

---

## 7. Qué podría faltar (respuesta a "¿falta algo más?")

- **El detalle fino de las APIs no está en el repo.** E68–E87 son nivel decisión. Los documentos de importación tienen más (cada parámetro, cada error), pero no se copian literalmente. Si hace falta una referencia de API exhaustiva, lo limpio es re-pedir `describe_capabilities` en una sesión viva, no traer el texto del servidor al repo.
- **Los experimentos que necesitan una segunda persona o una organización Team/Enterprise no los puede cerrar una sola sesión:** EXP-1 completo (ocho casos de compartir) y EXP-6c dependen del autor y de cuentas reales. La idea C (`asLevel`) cubre solo la parte de `db` desde el servidor, no la de `sample` ni la de compartir.
- **EXP-4 (instalación de skills) sigue sin correr** y no se marca aprobado.
- **El estudio local de la tercera ronda queda fuera a propósito** y no debe aparecer en nada que se publique.
- **Si la sesión que continúa no tiene una máquina con el repo**, su rol es redactar contenido de skill y protocolos de experimento como texto; validarlos y commitearlos lo hace quien sí tenga el clon.
