---
name: moa-maestro
description: Cargala antes de crear, publicar o editar un artifact: app, herramienta, juego o página en Claude que guarde datos, use Claude o se comparta. Evita errores al publicar. No para código fuera de Claude.
---

# moa-maestro

Lo que se aprendió construyendo y midiendo artifacts reales, en una sola skill. Las guías del servidor siguen mandando: esta skill suma lo probado, avisa lo que la documentación no dice y dice qué es hipótesis.

## Cuándo no usarla

- Código que corre fuera de Claude (un script con la API, una app propia en otro servidor).
- Documentos de texto, hojas o presentaciones que no son una página.
- Gráficos o visuales que van dentro del chat.
- Preguntas teóricas sin un artifact de por medio.

## Sin sobreingeniería

- Una página sin datos guardados, sin Claude adentro y sin compartir es un solo HTML: sin sonda, sin pruebas en la página y sin declarar capacidades. Publicala y listo.
- Cada paso de abajo lee su referencia solo si el pedido lo necesita. No leas todo.
- No sumes capacidades "por las dudas": declará solo lo que la página usa.

## Errores que la documentación no avisa

| Pasa | Qué hacer | Evidencia |
|---|---|---|
| Publicar una página nueva con capacidades se rechaza | En la primera publicación no pases capacidades, salvo `downloads`, `db`, `assets` y `user` con sus valores por defecto. Publicá y después declará todo con `declare_capabilities` | E21, E151, E157 |
| Conflicto de versión justo después de declarar | Declarar crea una versión nueva: usá la versión que devolvió la declaración como base | E48 |
| La página tarda o queda en blanco al abrir | Dibujá algo antes de esperar `claude.use()`; no esperes los namespaces para mostrarte | E131, E138 |
| Una capacidad devuelve `null` | No se distingue si no se sirvió, no se concedió o falló: la página necesita un camino sin esa función | E20 |
| Enviar a la conversación de Claude funciona en una superficie y no en otra | `room.canSendToClaudeSession()` cambia por superficie; ofrecé el envío solo cuando responde que se puede | E135, E141, E144 |
| `sample` no anda para quien abre por enlace público o invitación externa | Según la ayuda oficial esa parte no funciona por esos caminos; avisalo antes de compartir | E27, E29 |

Esta tabla es provisional: la línea base de EXP-15 dice qué otras fallas tiene Claude sin la skill.

## Flujo

1. **Superficie.** Antes de cualquier código: servidor MCP de artifacts (`publish_files`, `declare_capabilities`), Claude Code (herramienta `Artifact`), legacy (`window.claude.complete`, `window.storage`) o un tipo nativo (documento, hoja, pizarra, slides, diseño, dashboard). Detalle: `references/arquitectura/superficies.md` y `references/arquitectura/tipos-nativos.md`. Si no hay señales, preguntá.
2. **Capacidades y estado.** Qué tiene que recordar, de quién es el dato y quién lo ve: `references/arquitectura/capacidades-0.2.110.md` y `references/arquitectura/donde-vive-el-estado.md`. Como mucho dos preguntas de arranque: quién la va a usar y qué tiene que recordar. Si la app depende de algo sin probar en la superficie donde se va a usar (voz, `room`, descargas, escritorio, `sample` con límites), medí antes con `references/laboratorio/sonda.md`.
3. **Claude como motor.** Solo si la página usa `sample`: `references/motor-claude/api-sample.md`, después `references/motor-claude/patrones-basicos.md`; si hay herramientas o conectores, `references/motor-claude/seguridad-herramientas.md`.
4. **HTML, publicar, declarar y versionar.** `references/publicar/html-y-sandbox.md` y `references/publicar/publicar-y-versionar.md`. Si algo falla, `references/publicar/errores.md`.
5. **Probar.** Nivel según el riesgo: `references/pruebas/niveles.md`. Para una página simple alcanza con abrirla y usarla.
6. **Al final, si hace falta.** Llevarla a otra cuenta o a un repo: `references/empaquetado/exportar.md`. Código con las API viejas: `references/legacy/reconocer.md`.

Si la persona nombra una skill de la v1, buscá su destino en `references/mapa-v1.md`. Los trucos probados están en `references/trucos.md`.

## Antes de entregar el link

1. La declaración guardada coincide con lo que la página pide (`read_declaration`). Si no se puede leer, decilo como "declaración enviada, no leída".
2. Nada que venga de `db`, de conectores, de Claude o de otras personas se inserta como HTML.
3. La página tiene un mensaje para cuando una capacidad devuelve `null`.
4. Si usa `sample`, la persona sabe que el uso cuenta en el plan de quien la usa.
5. Cada capacidad que la página pide respondió al menos una vez en la copia del dueño, en la superficie donde se va a usar. Informá por separado declaración enviada, declaración leída y capacidad que respondió. Lo que no pudiste abrir, decilo como sin probar.

## Reglas

- No escribas código antes de conocer la superficie.
- No mezcles API de dos superficies en una página.
- Lo que no puedas verificar, decilo como pendiente.

## Procedencia

Master of Artifacts v2, revisión del 2026-12-18. Los ids de evidencia (E20, E151…) remiten a `evidencia/registro.md` del repositorio, que no se instala con la skill.
