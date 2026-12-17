# Inventario: documentación de Claude Artifacts aportada el 2026-12-17

Revisado: 2026-12-17, rama `investigacion/documentacion-artifacts`, base `fc7ca02`. Análisis por documento: [`HALLAZGOS.md`](HALLAZGOS.md). Fuente en el registro: F-DOC1.

Este archivo describe el material. **No lo contiene**: ningún documento, bloque textual ni fragmento se copió al repositorio. Los nombres de archivo se dan para poder encontrarlos en la carpeta de importaciones del autor, fuera del repo.

## Qué es el material

- **Origen declarado:** respuestas del servidor MCP `claude-artifacts` a `guide` (sin tema, los cinco temas y las tres intenciones), `describe_capabilities` (sin argumento y una por capacidad) y `list_types`, en una sesión de Claude Code del 2026-12-17, con el contrato de runtime **0.2.111**.
- **Forma:** 22 documentos en inglés, uno por llamada, más una guía en castellano que los resume. Cada documento es una paráfrasis técnica. Nueve de ellos, y la guía en castellano, llevan además al principio un bloque textual de la respuesta, que es la fuente de esa paráfrasis.
- **Quién lo hizo:** otra sesión de Claude, a pedido del autor. Esta investigación no vio las llamadas: recibió los archivos.

## Procedencia

| | |
|---|---|
| Observado | Los archivos existen, tienen la forma descrita arriba y dicen venir de esas llamadas, con contrato 0.2.111. El autor indicó que los bloques textuales son la fuente original de cada paráfrasis |
| Inferencia | Es el mismo tipo de material que F-RT1 (guía y contrato que una herramienta le entrega al modelo), un día después y una versión de contrato más arriba. No es ayuda oficial publicada ni una filtración de instrucciones de sistema |
| Duda | No se pudo comparar con la salida en vivo: esta investigación no repitió las llamadas. Una paráfrasis puede resumir de más o de menos; el número de contrato es la única forma de fechar la versión |
| Conclusión | Se registra como **documento aportado** (etiqueta nueva del registro), confianza media-baja. Sirve para orientar y para planear experimentos, no como contrato ni como garantía. Al repo solo entran hallazgos con palabras propias |

Las ids de tipos, de proyectos y de sesiones que aparecen en el material no se copian: son de una cuenta.

## Documentos

Todos se pudieron leer. Columnas:

- **Tipo:** paráfrasis de `describe_capabilities` o de `guide`, o resumen.
- **Procedencia:** con la clasificación del proyecto (oficial, de terceros público, propio del autor, observado en sesión, dudoso o restringido). Los 23 son **observados en sesión**, por otra sesión de Claude, y aportados por el autor (F-DOC1). Ninguno es oficial.
- **Citable:** si sus hallazgos pueden entrar al repo. En todos los casos, solo con palabras propias y con su id. Los que traen un **bloque textual** (la respuesta literal que sirvió de fuente a la paráfrasis) no se citan en ese bloque.
- **Bytes:** tamaño en la carpeta de importaciones el 2026-12-17.

| Documento | Tipo | Bloque textual | Citable | Bytes | Resumen de una línea |
|---|---|---|---|---|---|
| `2026-12-17-artifacts-capacidades-indice.md` | Paráfrasis, `describe_capabilities` sin argumento | No | Sí, con palabras propias | 4871 | Contrato 0.2.111; misma lista de capacidades que 0.2.110; dos reglas comunes nuevas |
| `2026-12-17-artifacts-capacidad-db.md` | Paráfrasis, `describe_capabilities` `db` | No | Sí, con palabras propias | 7492 | Permisos por defecto, nivel `self`, rutas privadas y prácticas de escritura |
| `2026-12-17-artifacts-capacidad-sample.md` | Paráfrasis, `describe_capabilities` `sample` | No | Sí, con palabras propias | 6198 | Lo de `api-sample.md` más detalles de búsqueda web |
| `2026-12-17-artifacts-capacidad-user.md` | Paráfrasis, `describe_capabilities` `user` | No | Sí, con palabras propias | 4786 | Qué llamadas no piden declaración; corrige una fila de la tabla |
| `2026-12-17-artifacts-capacidad-downloads.md` | Paráfrasis, `describe_capabilities` `downloads` | No | Sí, con palabras propias | 4184 | Se declara con `true`; confirmación del navegador |
| `2026-12-17-artifacts-capacidad-artifact.md` | Paráfrasis, `describe_capabilities` `artifact` | No | Sí, con palabras propias | 4737 | Casi todo ya cubierto en `donde-vive-el-estado.md` |
| `2026-12-17-artifacts-capacidad-mcp.md` | Paráfrasis, `describe_capabilities` `mcp` | No | Sí, con palabras propias | 5946 | API de conectores, servidores locales, cuidados con datos reales |
| `2026-12-17-artifacts-capacidad-assets.md` | Paráfrasis, `describe_capabilities` `assets` | Sí | Sus hallazgos sí; el bloque no | 9982 | Restricción de tipos para editores de otra organización; el tope repite E8 |
| `2026-12-17-artifacts-capacidad-comments.md` | Paráfrasis, `describe_capabilities` `comments` | Sí | Sus hallazgos sí; el bloque no | 8716 | Dos formas de declarar y quién recibe `null` |
| `2026-12-17-artifacts-capacidad-room.md` | Paráfrasis, `describe_capabilities` `room` | Sí | Sus hallazgos sí; el bloque no | 9174 | API completa y pasar una elección a la sesión de Claude de quien mira |
| `2026-12-17-artifacts-capacidad-dictation.md` | Paráfrasis, `describe_capabilities` `dictation` | Sí | Sus hallazgos sí; el bloque no | 8823 | API y errores; nombra `speech`, que el índice no lista |
| `2026-12-17-artifacts-capacidad-tts.md` | Paráfrasis, `describe_capabilities` `tts` | Sí | Sus hallazgos sí; el bloque no | 10933 | Voces, ritmo, lecturas largas, errores |
| `2026-12-17-artifacts-capacidad-desktop.md` | Paráfrasis, `describe_capabilities` `desktop` | Sí | Sus hallazgos sí; el bloque no | 8983 | Manifiesto en el HTML y botón de instalar |
| `2026-12-17-artifacts-capacidad-files.md` | Paráfrasis, `describe_capabilities` `files` | Sí | Sus hallazgos sí; el bloque no | 8923 | Corrige "solo lectura"; herramientas para `sample` |
| `2026-12-17-artifacts-capacidad-ui.md` | Paráfrasis, `describe_capabilities` `ui` | Sí | Sus hallazgos sí; el bloque no | 8981 | Toma parcial de la fila, etiquetas propias y API |
| `2026-12-17-artifacts-guide-index.md` | Paráfrasis, `guide` sin argumento | No | Sí; no aporta | 1278 | Índice de los cinco temas |
| `2026-12-17-artifacts-guide-pages.md` | Paráfrasis, `guide` `pages` | No | Sí, con palabras propias | 13997 | `claude.hot`, `claude:export` y compartir con otra organización |
| `2026-12-17-artifacts-guide-design.md` | Paráfrasis, `guide` `design` | No | Solo las reglas funcionales | 12086 | Reglas funcionales (ancho, tema, fechas, rendimiento) y una guía de estilo |
| `2026-12-17-artifacts-guide-editorial.md` | Paráfrasis, `guide` `editorial` | No | No hace falta | 2403 | Postura estética para landings, juegos y apps |
| `2026-12-17-artifacts-guide-diagrams.md` | Paráfrasis, `guide` `diagrams` | No | Solo un hecho | 3843 | Mermaid y DOT no se dibujan solos; prácticas de SVG |
| `2026-12-17-artifacts-guide-embedding.md` | Paráfrasis, `guide` `embedding` | No | Sí, con palabras propias | 5466 | `claude.use("embed")`, que el repo no menciona |
| `2026-12-17-artifacts-guide-intents-y-tipos.md` | Paráfrasis, `guide` con intenciones y `list_types` | Sí | Sus hallazgos sí; el bloque y las ids de tipo no | 10607 | Dónde vive el contenido de un tipo y cómo se llena |
| `2026-12-17-guia-artifacts-claude.md` | Resumen en castellano de los 22 | Sí, al principio | Sus hallazgos sí; el bloque no | 35544 | Duplica los otros; no aporta nada propio |

## Excluidos

No se abrieron, no se resumieron y no se copiaron:

- `ignorar - pensamiento y lectura sobre artifacts.md`, también llamado antes `pensamiento y lectura sobre artifacts.md`. Antes de que se pidiera excluirlo se buscaron solo sus títulos una vez; nada de eso se usó.
- `2026-11-17-mapeo-respaldo-2ds.md`: no es parte de este material.
