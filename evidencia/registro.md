# Registro de evidencia

Afirmaciones en las que se apoyan las skills `moa-`, con su fuente, su etiqueta y su confianza. Las skills citan los ids (E1, E2…). Este archivo vive en el repo y no se instala con las skills.

Última revisión: 2026-12-16.

## Etiquetas

| Etiqueta | Significado |
|---|---|
| oficial | Ayuda pública de Anthropic leída en la fecha indicada |
| runtime-observado | Lo que devolvió una superficie concreta en una sesión concreta. Vale para esa superficie y fecha |
| verificado | Comprobado sobre archivos (conteos, nombres, frontmatter) |
| ingeniería inversa | Prompts filtrados de terceros. Pista de versión, nunca contrato |
| experimental | Funciona hoy pero la fuente lo marca beta o cambiante |
| legacy | Sigue andando en artifacts viejos, pero ya no se crea |
| pendiente | Sin fuente todavía; tiene un experimento asignado |

Confianza: **alta** si lo dice la ayuda oficial o dos fuentes de distinto tipo; **media** si solo lo muestra una superficie; **baja** si solo aparece en una filtración o sin fuente.

## Fuentes

| Id | Fuente | Fecha de lectura |
|---|---|---|
| F-OF1 | Ayuda oficial, "What are artifacts and how do I use them?": https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them | 2026-12-16 |
| F-OF2 | Ayuda oficial, "How to create custom skills": https://support.claude.com/en/articles/12512198-how-to-create-custom-skills | 2026-12-16 |
| F-OF3 | Ayuda oficial sobre usar skills en Claude (support.claude.com). URL exacta a completar | 2026-12-16 |
| F-RT1 | Servidor MCP `claude-artifacts` de una sesión de claude.ai: `describe_capabilities`, `guide`, `list_types`. Contrato 0.2.110 | 2026-12-16 |
| F-RT2 | Descripciones de herramientas y subagentes visibles en una sesión de Claude Code de la misma fecha, que nombran las herramientas de artifacts | 2026-12-16 |
| F-REPO | Este repo, commit 8ed7d50 | 2026-12-16 |
| F-LEAK | github.com/asgeirtj/system_prompts_leaks, commit 5bb4098 (2026-12-15). Solo se extrajeron diferencias de versión; no se copia texto | 2026-12-16 |

## Afirmaciones

| Id | Afirmación | Fuente | Etiqueta | Confianza |
|---|---|---|---|---|
| E1 | Los artifacts que usan Claude se comparten sin clave de API, no le cuestan nada al creador y cada persona consume su propio plan. Algunos piden permiso la primera vez, y un dueño de Team o Enterprise puede apagarlos para la organización | F-OF1 | oficial | Alta |
| E2 | Los artifacts legacy creados antes del 2026-09-16 siguen andando y no se pueden crear nuevos | F-OF1 | oficial, legacy | Alta |
| E3 | Las páginas actuales piden capacidades con `claude.use()`. El servidor MCP observado expone el contrato 0.2.110. No es una garantía para otras superficies | F-RT1 | runtime-observado | Media, solo para esa superficie |
| E4 | `sample` no tiene rol de sistema ni memoria entre llamadas; tope de 256 KiB por entrada | F-RT1 | runtime-observado | Media |
| E5 | `sample.json` parsea de forma tolerante pero no valida contra un esquema | F-RT1 | runtime-observado | Media |
| E6 | Almacenamiento por defecto: 100 MB y 25.000 documentos por artifact | F-OF1 | oficial | Alta |
| E7 | Subidas: 20 MB por archivo (2 MB los SVG), 5.000 archivos y 1 GB por artifact | F-OF1 | oficial | Alta; choca con E8 |
| E8 | Subidas de hasta 32 MiB | F-RT1 | runtime-observado | Media |
| E9 | La beta "Ask Claude from inside an artifact" (pedirle cambios al artifact desde su interfaz) no está en artifacts públicos, compartidos por email, Docs, Sheets, Whiteboards, Motion, Data, chats incógnito ni artifacts con permisos de la computadora; tampoco en las apps de iOS y Android. No dice nada sobre `sample` | F-OF1 | oficial, experimental | Alta |
| E10 | Conectores en artifacts: Pro en adelante, web y escritorio; cada persona usa su propia conexión, salvo al compartir en vivo | F-OF1 | oficial | Alta |
| E11 | Una skill es una carpeta con nombre igual a la skill y un archivo con frontmatter YAML: `name` hasta 64 caracteres y `description` hasta 200; `dependencies` opcional para paquetes. El zip lleva la carpeta como raíz | F-OF2 | oficial | Alta |
| E12 | 23 de las 28 descripciones de la v1 pasan los 200 caracteres | F-REPO | verificado | Alta |
| E13 | Las skills de claude.ai sincronizan con Claude Code desde la versión 2.1.273, en un solo sentido | F-OF3 | oficial | Alta |
| E14 | La herramienta Artifact de Claude Code declara capacidades al publicar y envuelve la página en un esqueleto, así que la página va sin `<!DOCTYPE>` | F-LEAK | ingeniería inversa | Baja |
| E15 | La versión 0.2.99 traía `permissions` integrado, no traía `ui` y limitaba `assets` a 20 MiB | F-LEAK | ingeniería inversa | Baja |
| E16 | Un artifact de tipo design system guarda un índice, tokens, componentes con vista previa y fuentes | F-LEAK, F-RT1 | ingeniería inversa, runtime-observado | Media |
| E17 | Sheets, Whiteboards y Motion están en beta; Motion es solo para Team y Enterprise | F-OF1 | oficial, experimental | Alta |
| E18 | `window.storage` limita a 5 MB por clave y 200 caracteres por clave | README de la v1 | sin fuente | Baja |
| E19 | Cómo responde `sample` cuando alguien de otra cuenta abre un artifact compartido o público | — | pendiente (EXP-1) | Sin verificar |
| E20 | `claude.use()` devuelve el namespace o `null`, sin distinguir entre no servida, no concedida o fallida; el consentimiento y los límites aparecen en la primera llamada | F-RT1 | runtime-observado | Media |
| E21 | Cada declaración de capacidades reemplaza entera a la anterior. Orden: página nueva, publicar y declarar; sumar, declarar y publicar; quitar, publicar y declarar | F-RT1 | runtime-observado | Media |
| E22 | `data/users/<id>/` en `db` es privado incluso para el dueño; la regla `self` no es cifrado y un dueño o editor puede aflojarla | F-RT1 | runtime-observado | Media |
| E23 | Claude Code ofrece herramientas llamadas `Artifact`, `ArtifactData`, `ArtifactComments` y `ArtifactCheck` | F-RT2 | runtime-observado (solo nombres) | Media |
| E24 | `list_types` devolvió diez tipos: Android widget, Data, Design, Design System, Docs, Science file, Sheets, Slides, Whiteboard, Widgets (iOS) | F-RT1 | runtime-observado | Media |
| E25 | En organizaciones Team y Enterprise, algunos miembros ven actividad de visualización y fechas de escritura en `db` | F-RT1 | runtime-observado | Media |
| E26 | `edit_version` aplica las ediciones en orden y no publica nada si una falla; `publish_version` rechaza artifacts creados desde un tipo | F-RT1 | runtime-observado | Media |

## Experimentos pendientes

| Id | Qué comprobar | Cómo | Cierra |
|---|---|---|---|
| EXP-1 | `sample` desde otra cuenta | Abrir un artifact propio que use `sample`, compartido y público, desde otra cuenta. Anotar si pide consentimiento, si responde y contra qué plan cuenta | E19 |
| EXP-2 | Tope real de subidas | Subir un archivo de entre 20 y 32 MB a un artifact de prueba | E7 contra E8 |
| EXP-3 | Contrato de la herramienta Artifact de Claude Code | Leer la descripción de la herramienta en una sesión actual | E14, E15 |
| EXP-4 | Mayúsculas del archivo de skill | Subir a claude.ai una skill con `SKILL.md`; F-OF2 escribe `skill.md` | Formato de la v2 |

## Cambios

| Fecha | Cambio |
|---|---|
| 2026-12-16 | Primera versión, en el Doc de auditoría (E1 a E18) |
| 2026-12-16 | E9 corregida: la restricción es de la beta de edición "Ask Claude from inside an artifact", no de los artifacts que usan Claude. Antes se presentaba como límite para compartir apps con Claude |
| 2026-12-16 | E1 ampliada con el permiso de la primera llamada y el control de organización |
| 2026-12-16 | E3 acotada a la superficie observada |
| 2026-12-16 | Nuevas: E19 (pendiente), E20 a E26 (respaldan las skills del paso 1), experimentos EXP-1 a EXP-4 |
