# Registro de evidencia

Afirmaciones en las que se apoyan las skills `moa-`, con su fuente, su etiqueta y su confianza. Las skills citan los ids (E1, E2…). Este archivo vive en el repo y no se instala con las skills.

Última revisión: 2026-12-17.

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
| experimento propio | Resultado de un experimento de este repo, corrido en una cuenta, un plan y una fecha concretos. Vale para ese caso; no es una afirmación de Anthropic ni una garantía para otras cuentas |
| documento aportado | Paráfrasis o copia de lo que devolvió una superficie, hecha por otra sesión y aportada por el autor. Esta investigación no vio las llamadas. Sirve para orientar y planear experimentos; no es contrato ni oficial |

Confianza: **alta** si lo dice la ayuda oficial o dos fuentes de distinto tipo; **media** si solo lo muestra una superficie; **baja** si solo aparece en una filtración o sin fuente.

## Fuentes

| Id | Fuente | Fecha de lectura |
|---|---|---|
| F-OF1 | Ayuda oficial, "What are artifacts and how do I use them?": https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them | 2026-12-16 |
| F-OF2 | Ayuda oficial, "How to create custom skills": https://support.claude.com/en/articles/12512198-how-to-create-custom-skills | 2026-12-16 |
| F-OF3 | Ayuda oficial, "Use Skills in Claude": https://support.claude.com/en/articles/12512180-use-skills-in-claude | 2026-12-16 |
| F-OF4 | Ayuda oficial, "Share artifacts": https://support.claude.com/en/articles/9547008-share-artifacts | 2026-12-16 |
| F-RT1 | Servidor MCP `claude-artifacts` de una sesión de claude.ai: `describe_capabilities` (con y sin definiciones de tipos), `guide`, `list_types`. Contrato 0.2.110 | 2026-12-16 |
| F-RT2 | Descripciones de herramientas y subagentes visibles en una sesión de Claude Code de la misma fecha, que nombran las herramientas de artifacts | 2026-12-16 |
| F-REPO | Este repo, commit 8ed7d50 | 2026-12-16 |
| F-LEAK | Repositorio público de terceros que recopila instrucciones de sistema filtradas (versión del 2026-12-15). Solo se extrajeron diferencias de versión; no se copia texto. El enlace se retiró el 2026-12-17 porque la redistribución de ese material no está justificada; consta en el historial de git | 2026-12-16 |
| F-OBS1 | Documento de instrucciones observado, aportado por el autor (Markdown, unos 18 KB). No se publica ni se cita en fragmentos; su descripción sanitizada está en `docs/investigacion/documento-observado.md` | 2026-12-16 |
| F-REF1 | github.com/aiwithremy/claude-skills-llm-council (README y SKILL.md, copia almacenada del lector web). Se usó solo su método de consejo; no es fuente sobre artifacts | 2026-12-16 |
| F-EXP6A-A | EXP-6a, etapa 1 en la cuenta A: resultados de herramientas anotados en el momento por la sesión de Claude que reconstruyó el paquete. Detalle en `experimentos/exp-6a-resultados.md` | 2026-12-16 |
| F-EXP6A-L | Relectura de la copia de la cuenta A desde una sesión de la misma cuenta, con el servidor de artifacts, solo lectura: `read_declaration`, `list_files`, `db_rules_get`, `db_list`. Detalle en `experimentos/exp-6a-resultados.md` | 2026-12-16 |
| F-EXP6A-R | EXP-6a, reporte escrito del autor con el veredicto por etapa en las cuentas A y B y los valores que mostró el Probe. Detalle en `experimentos/exp-6a-resultados.md` | 2026-12-16 |
| F-EXP7-S | EXP-7 en la cuenta A: publicación privada, declaración, semilla y lecturas del servidor hechas por la sesión de Claude, con cada resultado anotado en el momento. Detalle en `experimentos/exp-7-resultados.md` | 2026-12-16 |
| F-EXP7-P | EXP-7 en la cuenta A: registro en Markdown que armó la autoprueba de la página, copiado por el autor el 2026-12-16 a las 19:45 UTC, más la relectura del servidor hecha después por la sesión de Claude. Detalle en `experimentos/exp-7-resultados.md` | 2026-12-16 |
| F-EXP6B | EXP-6b en la cuenta B: el autor pegó el 2026-12-16 a las 21:23 UTC el registro que armó la página (versión 0.2.0, solo la carga 1) y la respuesta del Claude de la cuenta B al pedido 1 (hashes, publicación, declaración, semilla). La relectura del pedido 2 no se hizo. Detalle en `experimentos/exp-6b-resultados.md` | 2026-12-16 |
| F-EXP6B-2 | EXP-6b en la cuenta B, segunda corrida: el autor pegó el 2026-12-17 a las 17:17 UTC el registro que armó la página (versión 0.2.0, cargas 2 y 3) y la respuesta del Claude de la cuenta B al pedido 2, una relectura del servidor sin escrituras. Detalle en `experimentos/exp-6b-resultados.md` | 2026-12-17 |
| F-EXP6B-3 | El autor respondió el 2026-12-17 a las 17:24 UTC que el 2026-12-16 apretó "Empezar registro nuevo" en la página de la cuenta B | 2026-12-17 |
| F-AUD1 | Auditoría de las skills `moa-` desde una sesión de la cuenta A: `list_files` sobre artifacts propios de esa cuenta, solo lectura. No se registran títulos, slugs ni contenidos | 2026-12-16 |
| F-DOC1 | Documentos aportados por el autor: paráfrasis, hechas por otra sesión de Claude, de las respuestas del servidor MCP `claude-artifacts` a `guide`, `describe_capabilities` y `list_types` en una sesión de Claude Code, contrato 0.2.111. Algunos traen además la respuesta literal que sirvió de fuente. No están en el repo y no se citan textualmente; inventario y análisis en `investigacion/documentacion/` | 2026-12-17 |

## Afirmaciones

| Id | Afirmación | Fuente | Etiqueta | Confianza |
|---|---|---|---|---|
| E1 | Capacidad: una página puede pedirle respuestas a Claude sin clave de API; el uso cuenta en el plan de quien la usa, no del creador. Algunas piden permiso la primera vez, y un dueño de Team o Enterprise puede apagarlo para la organización. No dice quién puede usarla al compartir: eso es E27 a E31 | F-OF1 | oficial | Alta |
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
| E13 | Las skills de claude.ai sincronizan con Claude Code desde la versión 2.1.273, en un solo sentido: al iniciar la sesión y luego cada unos 10 minutos. No sincronizan con clave de API ni en proveedores como Bedrock; `syncClaudeAiSkills: false` lo apaga | F-OF3 | oficial | Alta |
| E14 | La herramienta Artifact de Claude Code declara capacidades al publicar y envuelve la página en un esqueleto, así que la página va sin `<!DOCTYPE>` | F-LEAK | ingeniería inversa | Baja |
| E15 | La versión 0.2.99 traía `permissions` integrado, no traía `ui` y limitaba `assets` a 20 MiB | F-LEAK | ingeniería inversa | Baja |
| E16 | Un artifact de tipo design system guarda un índice, tokens, componentes con vista previa y fuentes | F-LEAK, F-RT1 | ingeniería inversa, runtime-observado | Media |
| E17 | Sheets, Whiteboards y Motion están en beta; Motion es solo para Team y Enterprise | F-OF1 | oficial, experimental | Alta |
| E18 | `window.storage` limita a 5 MB por clave y 200 caracteres por clave | README de la v1 | sin fuente | Baja |
| E19 | Qué hace `sample` en la práctica cuando abre la página alguien que no es el dueño, mecanismo por mecanismo. La ayuda oficial describe algunos casos (E27, E29, E31) y calla sobre otros (E30). Ningún caso está probado en runtime | — | pendiente (EXP-1) | Sin verificar |
| E20 | `claude.use()` devuelve el namespace o `null`, sin distinguir entre no servida, no concedida o fallida; el consentimiento y los límites aparecen en la primera llamada | F-RT1 | runtime-observado | Media |
| E21 | Cada declaración de capacidades reemplaza entera a la anterior. Orden: página nueva, publicar y declarar; sumar, declarar y publicar; quitar, publicar y declarar | F-RT1 | runtime-observado | Media |
| E22 | `data/users/<id>/` en `db` es privado incluso para el dueño; la regla `self` no es cifrado y un dueño o editor puede aflojarla | F-RT1 | runtime-observado | Media |
| E23 | Claude Code ofrece herramientas llamadas `Artifact`, `ArtifactData`, `ArtifactComments` y `ArtifactCheck` | F-RT2 | runtime-observado (solo nombres) | Media |
| E24 | `list_types` devolvió diez tipos: Android widget, Data, Design, Design System, Docs, Science file, Sheets, Slides, Whiteboard, Widgets (iOS) | F-RT1 | runtime-observado | Media |
| E25 | En organizaciones Team y Enterprise, algunos miembros ven actividad de visualización y fechas de escritura en `db` | F-RT1 | runtime-observado | Media |
| E26 | `edit_version` aplica las ediciones en orden y no publica nada si una falla; `publish_version` rechaza artifacts creados desde un tipo | F-RT1 | runtime-observado | Media |
| E27 | Enlace público ("Anyone with the link"): la mayoría se abre sin cuenta ni sesión. Las partes que usan Claude o conectores no funcionan para quien está fuera de la organización o no inició sesión. Quien entra por enlace solo ve docs y hojas, y no ve ni deja comentarios | F-OF4 | oficial | Alta |
| E28 | Condiciones del enlace público: Free solo para docs, slides y sheets, con cuenta de 30 días o más; Pro, Max y Ultra sí; Team y Enterprise solo con External sharing activo o permiso del Owner para ese artifact. No se ofrece en artifacts que se conectan a otros sitios, ni con subidas en revisión o rechazadas, ni en configuraciones HIPAA. Docs anteriores al 2026-12-14 (16:00 PT) y todas las hojas piden sesión | F-OF4 | oficial | Alta |
| E29 | Invitación por email a gente de afuera (beta, Pro, Max, Ultra, Team, Enterprise): las partes que usan Claude o conectores no funcionan para esas personas; en Docs pueden pedirle cambios a su propio Claude. En Pro, Max y Ultra acepta cualquiera con el link de la invitación; en Team y Enterprise, solo la dirección invitada. Hasta 50 personas por artifact; vencen a los 30 días. Viene activa en Team y apagada en Enterprise | F-OF4 | oficial, experimental | Alta |
| E30 | Compartir dentro de la organización: solo invitados, toda la organización o cualquiera con el link. Roles Viewer, Commenter, Contributor (Team y Enterprise; cambia datos guardados, no el artifact) y Editor. Grupos solo en Enterprise. No se cambia desde iOS ni Android. La ayuda no dice cómo se comportan las partes con Claude para miembros de la organización | F-OF4 | oficial | Alta; el silencio sobre Claude queda en EXP-1 |
| E31 | Artifacts legacy publicados desde un chat (Free, Pro, Max, Ultra): cualquiera con el link los ve y usa sin cuenta y solo se le pide registrarse para lo que usa Claude, que cuenta en su propio límite. Despublicar es definitivo y borra el almacenamiento personal y compartido. En Team y Enterprise, un link de "Share & copy link" no abre para gente de afuera | F-OF4 | oficial, legacy | Alta |
| E32 | Un artifact que lee apps conectadas usa las conexiones de quien mira. Excepción: un dashboard de Claude Data compartido en vivo (beta) muestra a la organización resultados de la conexión de quien lo compartió. El almacenamiento compartido lo ve cualquiera que abre el artifact | F-OF4 | oficial | Alta |
| E33 | Skills en claude.ai: requieren ejecución de código; cada persona las prende o apaga y una apagada no está disponible para Claude. Claude elige una skill propia por su descripción; si no la usa, conviene nombrarla en el pedido. Disponible en Free, Pro, Max, Ultra, Team y Enterprise | F-OF3 | oficial | Alta |
| E34 | La ayuda de skills no dice si una skill puede referenciar o invocar a otra, ni describe en claude.ai un comando para invocarlas a mano (sí existe "/" en los complementos de Microsoft 365). Tampoco dice que Claude pueda leer archivos de una skill que no está habilitada | F-OF3 | oficial (ausencia) | Alta sobre lo que no dice; nada sobre lo que pasa |
| E35 | Seguridad de skills: instalar solo de fuentes confiables; los riesgos principales son inyección de prompts y exfiltración de datos; revisar los archivos que trae antes de habilitarla | F-OF3 | oficial | Alta |
| E36 | En 0.2.110, `window.claude` existe dentro del visor y también en la copia que la plataforma sirve en el host propio del artifact, donde por ahora todo `use()` da `null`. Una copia fuera de esos dos lugares no tiene `window.claude` | F-RT1 | runtime-observado | Media. No dice qué vista usa cada mecanismo de compartir |
| E37 | La documentación de tipos de `sample` contempla páginas que vienen de fuera de la organización de quien mira (en ese caso solo responde un modelo publicado). Sugiere que existe al menos una vía de uso entre organizaciones; no dice cuál | F-RT1 | runtime-observado | Baja como conclusión; es una pista para EXP-1 |
| E38 | La forma `sample({prompt})` del contrato 0.2 hoy se rechaza con `invalid_request`: el texto va como primer argumento | F-RT1 | runtime-observado | Media |
| E39 | Firmas y comportamiento de `window.claude.complete` (texto entra, texto sale, sin memoria) y de `window.storage` (`get`, `set`, `delete`, `list`, marca de compartido, forma de lo que devuelve) | Skills de la v1 marcadas como borrador sin verificar (F-REPO) | sin fuente | Baja |
| E40 | Herramientas del servidor MCP para exportar y reconstruir: `list_files` da ruta, tamaño, tipo y sha256 de cada archivo (un artifact de un solo archivo lista solo `index.html`, sin tamaño ni sha256); `read_file` con `paths` devuelve archivos enteros; `read_declaration` da contrato, capacidades y con quién está compartido, y no sirve para artifacts hechos desde un tipo; `db_rules_get` es solo para editores; `db_write_files` solo escribe en artifacts propios que no son públicos (256 KiB por documento, 50 archivos por llamada); `upload_asset` exige la capacidad `assets` declarada; `list_assets` y `read_asset` solo para el dueño, y nada si alguien de fuera de la organización escribió | F-RT1 (descripciones de herramientas) | runtime-observado | Media, solo para esa superficie |
| E41 | `copy_file` copia archivos publicados desde otro artifact de varios archivos que la persona puede abrir, de su organización o de otra que la invitó; nunca `index.html`, nunca desde el artifact público de un desconocido, y marca para siempre el destino como escrito desde afuera si la copia viene de otra organización | F-RT1 (descripciones de herramientas) | runtime-observado | Media; sin probar (EXP-6c) |
| E42 | `list_files` puede mostrar archivos que vienen de otro artifact por referencia y que siguen su "versión exportada"; `read_file` no los lee. La ayuda oficial no describe el mecanismo | F-RT1 (descripciones de herramientas) | runtime-observado | Baja como mecanismo de distribución |
| E43 | La segunda parte de F-OBS1 coincide casi palabra por palabra con lo que devolvió `guide` (tema `pages`) del servidor MCP en la misma fecha. La primera parte es un resumen en castellano escrito por el autor | F-OBS1 comparado con F-RT1 | runtime-observado | Media sobre la coincidencia; no dice nada sobre otros modelos o fechas |
| E44 | Las reglas de `db` van dentro de la declaración (`db:{rules:[...]}`) y `db_rules_get` las devuelve "como el artifact las declara". Los datos iniciales no se escriben desde el código al cargar: se escriben con la herramienta de escritura después de publicar. `data/users/<id>/` es privado incluso para el dueño | F-RT1 (`describe_capabilities` de `db` y descripciones de herramientas) | runtime-observado | Media, solo para esa superficie |
| E45 | `sample` acepta `signal` de un `AbortController` nuevo por llamada. Al abortar, la llamada rechaza con `cancelled` y, según el contrato, se le pide a Claude que deje de escribir; si Claude ya había empezado, parte del uso ya se gastó. Abortar con el diálogo de permiso abierto no gasta nada, pero el diálogo queda abierto. No hay opción de tiempo límite | F-RT1 (`describe_capabilities` de `sample`) | runtime-observado | Media sobre el contrato; el corte real en el servidor, sin probar (EXP-6a) |
| E46 | `sample.limits()` es local según el contrato: no gasta uso ni le pregunta nada a quien mira; devuelve al menos `maxPromptBytes` | F-RT1 (`describe_capabilities` de `sample`) | runtime-observado | Media sobre el contrato; sin probar en runtime (EXP-6a) |
| E47 | `use("db")` no pide permiso ni escribe; el almacén se crea con la primera escritura y las lecturas (`get`, `onSnapshot`) no escriben. Un tiempo vencido, un error o "no encontrado" con `fromCache` verdadero no prueban que no haya datos. Una regla de prefijo fija `read` y `write`, con los niveles `view` < `interact` < `admin` < `owner` | F-RT1 (`describe_capabilities` de `db`) | runtime-observado | Media sobre el contrato; sin probar en runtime (EXP-6a) |
| E48 | EXP-6a, cuenta A (del autor, de pago), etapa 1: hash de `index.html` igual al del manifiesto, calculado sobre el archivo descargado del commit; publicado una vez sin cambios; declaración enviada sin errores con contrato 0.2.110 informado; declaración leída igual al manifiesto. Declarar creó una segunda versión con el mismo contenido. Un intento previo falló antes de publicar porque el archivo estaba bajo `/tmp`. Desvíos del LEEME: canal en lugar de chat nuevo, enlaces en lugar de adjuntos, dos mensajes | F-EXP6A-A | experimento propio | Alta para ese caso |
| E49 | EXP-6a, cuenta A, etapas 2 a 4: local y persistencia en `db` aprobadas; `use("sample")` disponible y `limits()` respondió, pero la llamada rechazó con `rate_limited` y `reason: "usage_limit"`. Causa concreta sin verificar. Que `limits()` responda no garantiza que una llamada responda | F-EXP6A-R | experimento propio | Media: reporte del autor, sin captura en el repo |
| E50 | EXP-6a, cuenta B (Free, nueva, sin tarjeta, fuera de la organización de A, navegador incógnito), etapa 1: hash correcto, publicación exitosa y declaración enviada sin errores; la declaración guardada no se pudo recuperar para compararla con el manifiesto. Contrato no registrado | F-EXP6A-R | experimento propio | Media: reporte del autor |
| E51 | EXP-6a, cuenta B, etapas 2 a 4: local y persistencia en `db` aprobadas; `use("sample")` disponible, `limits()` respondió y una llamada real devolvió `listo`, `modelTierApplied: "quick"` (el nivel pedido), `truncated: false`, en 749 ms. Es verificación funcional de `db` y `sample` para la cuenta dueña de la copia, independiente de E50 | F-EXP6A-R | experimento propio | Media: reporte del autor. Vale para esa cuenta y esa fecha, no para todas las cuentas Free |
| E52 | Lo que EXP-6a dice de E45 a E47 en runtime. E45: sin probar (no se reportó Detener). E46: `limits()` respondió en A y B; si gastó uso o mostró un diálogo no se registró. E47: lectura, escritura y persistencia tras recargar y reabrir funcionaron para la cuenta dueña en A y B; que leer no cree el almacén y que la regla bloquee a otras personas no se probó | F-EXP6A-R | experimento propio | Media; acota E45 a E47 sin reemplazarlas |
| E53 | Relectura real de la copia de la cuenta A, 2026-12-16 hacia las 17:45 UTC: la declaración sigue igual al manifiesto con contrato 0.2.110; `list_files` da para `index.html` 22767 bytes y el sha256 del manifiesto; `db_rules_get` devuelve la regla `probe` con `owner` y `owner`; la colección `probe` tiene un documento `registro` escrito a las 16:57:39 UTC con formato `moa-probe/1` y un valor de control. Corrobora desde el servidor la escritura de la etapa 3 de A (E49). El contenido del documento no se copia | F-EXP6A-L | experimento propio | Alta para ese caso: prueba real en claude.ai, solo lectura |
| E54 | En dos artifacts de un solo archivo de la cuenta A (la copia del Probe, publicada con `publish_files`, y otra página propia de método de publicación desconocido), `list_files` devolvió tamaño, tipo y sha256 de `index.html`. La descripción de la herramienta dice lo contrario para un artifact de un solo archivo (E40). Puede depender de cómo se publicó; sin probar | F-AUD1, F-EXP6A-L | runtime-observado | Media para esa superficie y fecha; contradice E40 |
| E55 | EXP-7, cuenta A, etapa de servidor: `publish_files` publicó el `index.html` del paquete en privado sin errores y avisó que la página usa `db` y `sample` sin declararlos; `declare_capabilities` creó una segunda versión e informó contrato 0.2.110; `read_declaration`, justo después, devolvió la declaración igual al manifiesto; `list_files` dio 22016 bytes y el sha256 del manifiesto para `index.html` (de nuevo con hash, como en E54); `db_rules_get` devolvió la regla `mazos` con `owner` y `owner`; la semilla `mazos/ejemplo` se escribió con `db_write` y se releyó igual al archivo de `semillas/`. Leída con `db_get` como rol `view`, la misma semilla dio `exists: false` | F-EXP7-S | experimento propio | Alta para ese caso. La lectura como `view` es la simulación de rol del servidor, no otra persona: no cierra la parte de E52 sobre bloquear a otras personas |
| E56 | EXP-7, cuenta A, autoprueba en la página publicada: el validador pasó sus 7 casos; `use("db")` y `use("sample")` devolvieron su namespace; `sample.limits()` respondió con `maxPromptBytes` 262144 y niveles `default`, `complex`, `quick` e `inherit`; en `db`, un documento de prueba se escribió, se leyó igual y después de borrarlo no existía; la colección `mazos` mostró la semilla escrita desde el servidor con `fromCache` falso. Desde el servidor, el documento de prueba no existe | F-EXP7-P | experimento propio | Alta para ese caso: registro generado por la página y corroborado desde el servidor |
| E57 | EXP-7, cuenta A: la llamada corta a Claude (`quick`) rechazó con `rate_limited` y `reason: "usage_limit"` en 517 ms, con `limits()` respondiendo en la misma corrida. El autor contó que se había quedado sin uso de su sesión. Es la misma situación que E49 en la misma cuenta: la página manejó el error, pero no hay respuesta de Claude en A | F-EXP7-P | experimento propio | Alta para ese caso. No dice nada sobre otras cuentas |
| E58 | EXP-7, cuenta A, Detener: la llamada abortada con `signal` a los 300 ms rechazó con `cancelled` en 301 ms. Como la cuenta estaba sin uso y la otra llamada tardó 517 ms en rechazar, el corte casi seguro llegó antes de que el servidor respondiera. Prueba que abortar rechaza con `cancelled` en la página; que el servidor deje de escribir una respuesta que ya empezó (E45) sigue sin probar | F-EXP7-P | experimento propio | Alta para lo que prueba; no cierra E45 |
| E59 | EXP-7, cuenta A: marcar una tarjeta como sabida en la página actualizó `mazos/ejemplo` a la versión 2 a las 19:37:39 UTC, con `sabidas` [0] y el resto del documento igual a la semilla, según la relectura del servidor. Es la primera actualización de un documento existente desde una página probada en este repo | F-EXP7-P | experimento propio | Alta para ese caso: leído desde el servidor |
| E60 | EXP-6b, cuenta B (Free), pedido 1 hecho por el Claude de esa cuenta en un chat normal de claude.ai: calculó con `sha256sum` sobre los adjuntos los hashes de `index.html` (28432 bytes) y de la semilla, iguales a los esperados; creó el artifact privado con el título del manifiesto; declaró las capacidades, iguales al manifiesto según su informe; releyó del servidor `index.html` con 28432 bytes y el sha256 del manifiesto; escribió la semilla `mazos/ejemplo` (versión 1) y la releyó con los mismos campos. La primera escritura de la semilla la rechazó su herramienta con "File path not allowed: provide an absolute path under /mnt/user-data/outputs/" y funcionó desde una copia en esa carpeta. No pudo leer la declaración guardada ni las reglas de `db`: según su informe, la herramienta de ese chat no tiene una acción que las devuelva, y ninguna dio error | F-EXP6B | experimento propio | Media: informe del Claude de la cuenta B, pasado por el autor. Sugiere que E50 viene de las herramientas de ese chat y no del plan Free; sin probar |
| E61 | EXP-6b, cuenta B, página reconstruida (0.2.0), carga 1: la autoprueba aprobó el validador (7 casos), `use("db")`, `use("sample")`, `limits()` (262144 bytes y niveles `default`, `complex`, `quick` e `inherit`, como en A) y escribir, leer y borrar en `db`. La llamada corta a Claude (`quick`, sin caché) respondió en 1129 ms con `modelTierApplied: "quick"`, `truncated: false` y 2 tarjetas válidas de 2. Es la primera respuesta real de Claude en la app de EXP-7 | F-EXP6B | experimento propio | Alta para ese caso: registro generado por la página. Vale para esa cuenta y esa fecha |
| E62 | EXP-6b, cuenta B: en la misma carga, la colección `mazos` mostró dos mazos con `fromCache` falso, la semilla y otro con un id de la forma que solo crea Guardar en la página. Por eso es casi seguro que la página generó y guardó un mazo. Pero el registro no tiene filas de generar, guardar, Detener ni marcar, y anota la persistencia como "sin probar". La causa no se sabe: una opción es que se apretó "Empezar registro nuevo"; otra, que al cargar la página no recuperó el registro guardado y lo pisó con uno nuevo. Ni la generación con texto propio, ni la persistencia tras recargar, ni Detener quedan probados por el registro | F-EXP6B | experimento propio | Baja para lo que no muestra el registro: inferido de un id, sin relectura del servidor |
| E63 | EXP-6b, cuenta B, carga 2 (2026-12-17): la llamada corta a Claude (`quick`) respondió en 1622 ms con 2 tarjetas válidas de 2. Generar mazo con `sample.json` respondió en 5102 ms sobre un texto de 680 caracteres, el largo exacto del texto de estudio sugerido en el protocolo, con 6 tarjetas válidas y 0 descartadas. Guardar escribió el mazo `m2ada4b866bd8` con 6 tarjetas. La relectura del servidor lo muestra con versión 0.2.0, 6 tarjetas y `creado` 2026-12-17T16:41:53.180Z | F-EXP6B-2 | experimento propio | Alta para ese caso: registro de la página y relectura del servidor coinciden. Vale para esa cuenta y esa fecha |
| E64 | EXP-6b, cuenta B: en la carga 3 la autoprueba encontró el mazo `m2ada4b866bd8`, guardado en la carga 2, con `fromCache` falso, y el servidor lo confirma. El mazo `m362d6e77911a`, creado el 2026-12-16T21:21:38.380Z, seguía en la colección al día siguiente. El documento `mazos/_registro` tiene `cargas` 3 y 14 filas iguales a las pegadas: la página recuperó el registro guardado en las dos cargas de ese día. La segunda explicación de E62 (que la página pisara el registro al abrir) no se repitió. La causa del hueco de E62 sigue sin confirmar; lo que queda más probable es que se apretó "Empezar registro nuevo" | F-EXP6B-2 | experimento propio | Alta para la persistencia: página y servidor coinciden. Baja para la causa de E62: el autor no respondió sobre ese botón |
| E65 | EXP-6b, cuenta B, carga 2: Detener cortó una llamada que seguía sin respuesta a los 2633 ms, después de que otra llamada de la misma carga respondiera en 1622 ms. La promesa rechazó con `cancelled` 1 ms después de `abort()`. Es el primer Detener válido según el criterio del protocolo: la cancelación en la página queda probada para ese caso. Si el servidor dejó de trabajar, y si se cobró, no se puede observar desde la página ni desde las herramientas del servidor | F-EXP6B-2 | experimento propio | Alta para el corte en la página. Nula para el servidor: no observable |
| E66 | EXP-6b, cuenta B: marcar una tarjeta con La sabía en la carga 3 actualizó el mazo `m2ada4b866bd8` a `sabidas` [0, 3]; el servidor lo muestra con última escritura 2026-12-17T17:15:05Z. `mazos/_autoprueba` no existe, como debe quedar después de la autoprueba. El Claude de la cuenta B de nuevo no pudo leer la declaración guardada ni las reglas de `db`: su acción `capabilities` devuelve la guía del contrato 0.2.110, no la declaración del artifact | F-EXP6B-2 | experimento propio | Alta para la actualización: página y servidor coinciden. Lo de la declaración refuerza E60 sin probar la causa |
| E67 | EXP-6b, cuenta B: el hueco del registro de la carga 1 (E62) lo explica la primera opción: el autor confirmó que el 2026-12-16 apretó "Empezar registro nuevo", que borra el registro y vuelve a la carga 1. Con E64, no hay indicio de que la versión 0.2.0 pierda el registro al abrir | F-EXP6B-3 | experimento propio | Alta: palabra del autor sobre su propia acción, coherente con E64 |
| E68 | Los documentos del 2026-12-17 informan el contrato 0.2.111 en el servidor MCP. Las capacidades listadas son las mismas de la tabla de 0.2.110 (`sample`, `db`, `artifact`, `assets`, `user`, `mcp`, `room`, `files`, `downloads`, `dictation`, `tts`, `desktop`, `comments`, `ui`) más el alias `self`. Un resumen no permite saber qué cambió entre versiones | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E69 | `user`: `isOwner()`, `canEdit()` y `can(nombre)` funcionan sin declarar la capacidad; `id()`, `me()` y `profiles()` piden `{user:{}}`, y nombres o correos piden scopes. El id es opaco y solo se compara dentro de un mismo ámbito; los invitados vienen marcados. Los nombres se resuelven al dibujar, nunca se guardan | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E70 | `db` sin reglas propias: leen las personas con sesión, escriben `interact` y arriba, nunca Viewers, Commenters ni gente de afuera con el link; `use("db")` da `null` sin sesión. El nivel `self` no lo tiene nadie, ni el dueño; va solo en la regla de prefijo de una regla `{self}`, y con escritura `self` el nivel de lectura del prefijo decide quién ve las filas | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E71 | Prácticas de `db`: una segunda lista privada va en una subcolección, porque `data/users/<id>/x` nombra un documento; un documento por elemento que se edita, no por entrada de un registro que crece; suscribirse una vez por consulta; una escritura a la vez por documento. Después de publicar, listar cada colección y repetir con un nivel más bajo donde las reglas ocultan filas | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E72 | `downloads` se declara con `true`, no con un objeto. Algunos navegadores no piden confirmación para un archivo chico de tipo común guardado dentro del clic. Quien mira desde afuera recibe `null` | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia. La forma de la declaración, sin probar |
| E73 | `files`: además de listar y leer, `download()` le pide a quien mira guardar un archivo del proyecto y rechaza algunos tipos ejecutables; `asSampleTools()` da herramientas de lectura para `sample`. Solo los miembros del proyecto publican un artifact que la declara; sin acceso, `not_found` sin aviso | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E74 | `assets`: tope de 32 MiB, otra vez. Un editor invitado de otra organización solo sube fuentes, imágenes, CSS, JS y video, y lo mismo vale para Contributors si el artifact fue editado o copiado desde afuera; el rechazo `unsupported_type` no se reintenta. Un id guardado se sirve en `/_blob/` más el id | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia. No resuelve E7 contra E8: es la misma superficie |
| E75 | `comments` se declara de dos formas: solo el compositor, sin pedir consentimiento, o completa, con verbos de escritura bajo consentimiento; la completa da `null` a quien entra por enlace público o por invitación de email. La plataforma dibuja los hilos | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E76 | `mcp` se declara por servidor y herramienta; `host:` más un nombre apunta a un servidor MCP local de quien mira, solo en la app de Claude. `watchTool` muestra datos y `callTool` hace acciones; solo se reintentan errores marcados como reintentables. No se ejecuta una escritura para conocer la forma de la respuesta, ni se pegan datos reales como ejemplo. El conector remoto de Claude Code le da a la página menos herramientas que a Claude | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E77 | `room`: eventos y presencia de quienes tienen la página abierta; nada persiste. Los temas de eventos son de Editors salvo que se abran a `interact`, nunca a Viewers. Lo que llega incluye invitados y la sesión que publicó. `sendToClaudeSession`, dentro de un clic, deja una elección de quien mira lista para su propia sesión de Claude, si `canSendToClaudeSession` dice que está disponible | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E78 | `dictation`: solo en Chromium y en la app de escritorio actualizada, en su ventana principal; `start()` desde el gesto; un `not_granted` no se vuelve a pedir; nunca para gente de otra organización. `tts`: después de que quien mira hizo clic o escribió; cuatro voces con nombre, ritmo de 0,7 a 1,5, lecturas por líneas con pausa; `busy` mientras se dicta. El texto de `dictation` nombra una capacidad `speech` que la lista no describe | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia. Baja para `speech`: sin descripción |
| E79 | `ui`: tomar toda la fila de compartir, comentar y presencia, o una parte; etiquetas propias que no necesitan script y se ocultan si no se ofrecen; API por script. Se declara sin que la pidan en apps, herramientas y juegos, no en páginas para leer | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E80 | `desktop`: las funciones de escritorio se listan en una etiqueta JSON dentro del HTML y pueden pedir permiso en el primer uso y en cada versión nueva. Fuera de la app instalada solo existe el botón de instalar. Un archivo que elige la persona no necesita `desktop` | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E81 | `claude.use("embed")` muestra en vivo otro artifact, una parte o la app de un conector, sin declarar capacidad. Exige publicar con el contrato actual, no con 0.0.0. Es acceso anticipado; solo artifacts de la misma organización, no anidados; lo que envía lo embebido no es confiable. No figura en la lista de capacidades | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E82 | La guía de páginas describe `claude.hot` (guardar y reponer campos cuando una republicación recarga la página, con un módulo estándar que excluye campos secretos) y el evento `claude:export` (entregar todas las filas al exportar a Markdown). Usa `window.claude?.hot`, mientras las reglas comunes dicen que `window.claude` solo trae `use` | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia. Baja para la convivencia de `hot` con esa regla: sin probar |
| E83 | Republicar con otra organización: `shared_live` acepta dos valores más y una lectura propia para artifacts de otra organización; un artifact público de otra organización se rechaza salvo invitación como Editor. Un archivo sigue en la versión hasta quitarlo, aunque no se use, y puede bloquear la revisión externa | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E84 | `list_types` devolvió los mismos diez tipos que E24. Crear un artifact de un tipo informa dónde vive su contenido (archivos, base de datos del artifact o Claude Docs); se llena con `publish_files` en modo parche o con escrituras de `db`, nunca enviando los archivos del tipo. `read_artifact` no lee artifacts de un tipo | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E85 | Reglas comunes de 0.2.111: `use()` nunca resuelve durante la primera ejecución síncrona del script; el HTML ajeno que hay que mostrar con formato pasa por DOMPurify fijado a 3.5.0 dentro de un shadow root; el JSON dentro de `<script>` escapa `<`; los enlaces `/_blob/` de assets valen | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E86 | Búsqueda web de `sample`: las fuentes pueden venir vacías y `sample.json` no las devuelve, así que se piden dentro del JSON; los términos pueden salir a proveedores externos y no llevan datos privados. Ese día las definiciones de tipos no listaban la opción | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |
| E87 | Guía de diseño y diagramas: la página funciona a 400 px y a unos 700 px; tres estados de tema (oscuro, claro o ninguno); "hoy" es la fecha local; más de unas 300 filas piden paginar; Mermaid y DOT no se dibujan solos y quedan como texto | F-DOC1 | documento aportado | Media-baja: documento aportado, sin observación propia |

## Claude en artifacts compartidos: dos afirmaciones distintas

Que una página pueda usar Claude (E1) y que alguien de otra cuenta pueda usar esa parte son afirmaciones separadas. Esta tabla junta lo que dice la ayuda oficial para cada mecanismo y lo que falta probar. La columna de runtime queda vacía hasta correr EXP-1.

| Mecanismo | Quién abre | Partes con Claude, según la ayuda oficial | Evidencia | Probado en runtime |
|---|---|---|---|---|
| Dueño en su propia cuenta | El creador | Funcionan; el uso cuenta en su plan | E1 | Sin probar (EXP-1h) |
| Enlace público, sin sesión | Cualquiera | No funcionan | E27, E28 | Sin probar (EXP-1a) |
| Enlace público, con sesión de otra cuenta fuera de la organización | Cualquiera con cuenta | No funcionan | E27 | Sin probar (EXP-1b) |
| Invitación por email externa, Pro, Max o Ultra | Cualquiera con el link de la invitación | No funcionan, salvo pedirle cambios a un Doc con su propio Claude | E29 | Sin probar (EXP-1c) |
| Invitación por email externa, Team o Enterprise | Solo la dirección invitada | No funcionan, salvo Docs | E29 | Sin probar (EXP-1d) |
| Compartido dentro de la organización, por rol | Miembros | La ayuda no lo dice | E30 | Sin probar (EXP-1e) |
| Legacy publicado desde un chat | Cualquiera con el link | Piden registrarse; cuentan en el límite de quien usa | E31 | Sin probar (EXP-1f) |
| Legacy de Team o Enterprise con "Share & copy link" | Miembros de la organización | La ayuda no lo dice; gente de afuera no lo abre | E31 | Sin probar (EXP-1g) |
| Reconstrucción independiente desde un paquete | Quien publica la copia en su propia cuenta, sin abrir el artifact original | Deberían funcionar, porque es dueño de su copia (E1); la ayuda no describe este caso | E1, E40, E48 a E51 | Un caso corrido el 2026-12-16 (EXP-6a): en una cuenta Free nueva, `db` y `sample` funcionaron para la cuenta dueña de la copia (E51), sin poder leer la declaración (E50). En la cuenta A, `sample` rechazó por límite de uso (E49). No vale como garantía para otras cuentas. EXP-6b corrido en parte el mismo día con la app de EXP-7: en la cuenta B la copia publicó, escribió la semilla y respondió a Claude (E60, E61); persistencia y Detener sin registrar (E62). Antes del 2026-12-16: sin probar El 2026-12-17 EXP-6b se completó en la cuenta B: generar con texto pegado, guardar, persistencia tras recargar y al día siguiente, actualización y Detener con la llamada en curso (E63 a E66). La declaración y las reglas siguen sin poder leerse desde el chat de la cuenta B. |

Pistas que no cierran nada: E36 (la copia servida en el host propio da `null` en todo `use()`) y E37 (el contrato contempla páginas de otra organización).

## Experimentos pendientes

| Id | Qué comprobar | Cómo | Cierra |
|---|---|---|---|
| EXP-1 | `sample` según el mecanismo de compartir | Procedimiento abajo. Ocho casos, EXP-1a a EXP-1h | E19; confirma o contradice E27 a E31 en runtime |
| EXP-2 | Tope real de subidas | Subir un archivo de entre 20 y 32 MB a un artifact de prueba | E7 contra E8 |
| EXP-3 | Contrato de la herramienta Artifact de Claude Code | Leer la descripción de la herramienta en una sesión actual | E14, E15 |
| EXP-4 | Compatibilidad del nombre del archivo de skill entre superficies | F-OF2 y F-OF3 escriben `skill.md`; las skills de este repo y Claude Code usan `SKILL.md`. Subir a claude.ai un zip con `SKILL.md` y otro con `skill.md`, e instalar ambos en Claude Code. Anotar cuál acepta cada superficie | Formato de la v2 y guía de instalación pública. Protocolo para claude.ai preparado el 2026-12-17 en `experimentos/exp-4-instalacion.md`, con zips de `herramientas/empaquetar_skills.py`. Sin correr |
| EXP-5 | Mover datos de `window.storage` de un legacy a `db` | En un legacy de prueba con datos personales y compartidos, comprobar si la página todavía puede editarse para mostrar un botón Copiar, y si hay otra vía. Anotar qué se pudo recuperar | Paso de datos de `moa-legacy` |
| EXP-6 | Reconstrucción en una cuenta externa | Procedimiento abajo. Tres casos, EXP-6a a EXP-6c | `moa-empaquetado`; reconstrucción independiente de la tabla de mecanismos |
| EXP-7 | Construir y probar una app real con las skills `moa-`: tarjetas de repaso con `db`, `sample` y autoprueba | Procedimiento en `experimentos/exp-7-tarjetas/LEEME.md`: simulación, publicación privada en la cuenta A, lecturas del servidor, autoprueba y uso por la persona dueña. El mismo paquete sirve para EXP-6b | E45 para este caso; escritura, lectura, borrado y actualización en `db` desde una página; semilla escrita después de publicar; primera prueba real de `moa-pruebas` |

### Procedimiento de EXP-1

Regla: ningún caso se marca como resultado sin haberlo corrido. Un caso que no se pudo correr se anota como "no probado" con el motivo (falta una cuenta, un plan o un permiso de organización).

**Preparación**

1. Publica en la cuenta A la sonda `evidencia/experimentos/exp-1-sonda/index.html` y declara `{sample:{}}` (primero publicar, después declarar; confirmar con `read_declaration`).
2. Consigue las cuentas que pide cada caso. Mínimo: A (dueño, Pro o superior) y B (otra cuenta personal, otra organización). Para EXP-1d, 1e y 1g hace falta una organización Team o Enterprise con dos miembros.
3. La sonda no guarda nada ni manda datos a otro lado: muestra en pantalla lo que observa.

**Casos**

| Caso | Mecanismo | Quién abre |
|---|---|---|
| EXP-1a | Enlace público | Navegador sin sesión de Claude |
| EXP-1b | Enlace público | Cuenta B con sesión |
| EXP-1c | Invitación por email externa desde Pro, Max o Ultra | Cuenta B, aceptando la invitación |
| EXP-1d | Invitación por email externa desde Team o Enterprise | La dirección invitada |
| EXP-1e | Compartido en la organización | Un miembro con cada rol: Viewer, Commenter, Contributor, Editor |
| EXP-1f | Legacy publicado desde un chat | Sin sesión y con la cuenta B (requiere un legacy anterior al 2026-09-16) |
| EXP-1g | Legacy de Team o Enterprise con "Share & copy link" | Un miembro de la organización |
| EXP-1h | Control | La cuenta A, dueña |

**Qué anotar en cada caso**

| Campo | Cómo se obtiene |
|---|---|
| Fecha, app y navegador | A mano |
| Plan de quien abre y de quien comparte | A mano |
| `window.claude` presente | La sonda lo muestra al cargar |
| `use("sample")`: función o `null`, y cuánto tardó | La sonda lo mide |
| `limits()` | La sonda lo muestra |
| Diálogo de consentimiento: aparece o no, y su texto en palabras propias | A mano, al apretar "Probar" |
| Resultado: texto, `modelTierApplied`, o código de error y `reason` | La sonda lo muestra |
| En qué plan contó el uso | Solo si se puede ver en la pantalla de uso de cada cuenta; si no, "sin determinar" |

**Cierre.** Con los resultados, actualiza E19 y la columna "Probado en runtime" de la tabla de mecanismos. Si un caso contradice a la ayuda oficial, anota las dos cosas con su fecha; no corrijas la fila oficial.

### Procedimiento de EXP-6

Regla: la reconstrucción no se da por funcional hasta correr al menos EXP-6a en una cuenta que no sea la del autor. Un caso que no se pudo correr se anota como "no probado" con el motivo.

| Caso | Qué se reconstruye | Quién | Qué anotar |
|---|---|---|---|
| EXP-6a | El paquete del MOA Portable Probe (`evidencia/experimentos/exp-6-paquete-probe/`). Antes era la sonda de EXP-1, que queda como referencia | Cuenta A como control y cuenta B (Free), cada una en un chat nuevo, con `manifiesto.json` e `index.html` adjuntos y el pedido del LEEME en el mismo mensaje; el sha256 se calcula sobre el archivo recibido | Resultado por etapa (reconstrucción y publicación, local, persistencia, Claude): aprobado, parcial, fallido o no corrida. Mensajes del chat para construir, aparte de las llamadas de la página. Si los hashes coinciden; `read_declaration`; lo que muestra el Probe: `use("db")`, la lectura, el valor de control tras recargar y reabrir, `use("sample")`, `limits()`, una llamada y si Detener cortó. Si Free no permite un paso, la limitación exacta, sin cambiar de método. Cierra E45 a E47 en runtime |
| EXP-6b | Una app con `db`, reglas y semillas no personales | Cuenta B | Lo mismo, más: reglas leídas con `db_rules_get`, semillas escritas después de publicar, ningún dato personal del autor en el paquete. Preparado el 2026-12-16 con el paquete de EXP-7, versión 0.2.0: procedimiento y pedidos en `experimentos/exp-6b-tarjetas-cuenta-b.md` Corrido en la cuenta B el 2026-12-16 y el 2026-12-17 (E60 a E66): cerrado, salvo leer la declaración y las reglas desde un chat de esa cuenta |
| EXP-6c | Copia con `copy_file` desde un artifact de otra organización que invitó a la cuenta B | Cuenta B invitada | Qué archivos se copiaron, qué faltó (`index.html`), qué quedó marcado como escrito desde afuera |

**Cierre.** Con los resultados, actualiza la fila de reconstrucción independiente en la tabla de mecanismos y el estado de `moa-empaquetado`.

### Resultados de EXP-6a (2026-12-16)

Corrido en las cuentas A y B con el paquete del commit `b978053`, sin cambios en el código del Probe. Registro detallado, fuentes y desvíos en `experimentos/exp-6a-resultados.md`. EXP-6b y EXP-6c siguen sin correr. Actualización del 2026-12-17: EXP-6b ya corrió en la cuenta B (E60 a E66); EXP-6c sigue sin correr.

| Etapa | Cuenta A (control, de pago) | Cuenta B (Free) |
|---|---|---|
| 1. Reconstrucción y publicación | Aprobada (E48) | Parcial: declaración enviada, no leída (E50) |
| 2. Funcionamiento local | Aprobada (E49) | Aprobada (E51) |
| 3. Persistencia | Aprobada (E49) | Aprobada (E51) |
| 4. Claude | Parcial: `rate_limited`, `usage_limit` (E49) | Aprobada: `listo`, `quick`, 749 ms (E51) |

| Nivel | Cuenta A | Cuenta B |
|---|---|---|
| Declaración enviada | Sí, sin errores | Sí, sin errores |
| Declaración leída | Sí, igual al manifiesto | No se pudo recuperar |
| `db` verificado en la página | Sí | Sí |
| `sample` verificado en la página | Disponible; la llamada rechazó por límite de uso | Sí, con una llamada real |

Conclusiones:

- La reconstrucción independiente funcionó en un caso fuera de la cuenta del autor: una cuenta Free nueva publicó su propia copia y usó `db` y `sample` como dueña. Es un caso, no una garantía para todas las cuentas Free.
- No poder leer la declaración en B no invalida sus pruebas funcionales. Sí deja sin verificar que la declaración guardada sea idéntica al manifiesto, incluida la regla de `db`.
- El contrato 0.2.110 se observó en A ese día y es contexto, no un contrato universal. En B no se registró.
- Que `limits()` responda no garantiza que una llamada a `sample` responda (A).
- Ninguno de estos resultados es una afirmación de Anthropic. Las filas oficiales (E1, E27 a E31) no cambian.

## Cambios

| Fecha | Cambio |
|---|---|
| 2026-12-16 | Primera versión, en el Doc de auditoría (E1 a E18) |
| 2026-12-16 | E9 corregida: la restricción es de la beta de edición "Ask Claude from inside an artifact", no de los artifacts que usan Claude. Antes se presentaba como límite para compartir apps con Claude |
| 2026-12-16 | E1 ampliada con el permiso de la primera llamada y el control de organización |
| 2026-12-16 | E3 acotada a la superficie observada |
| 2026-12-16 | Nuevas: E19 (pendiente), E20 a E26 (respaldan las skills del paso 1), experimentos EXP-1 a EXP-4 |
| 2026-12-16 | F-OF3 con su URL; nueva fuente F-OF4 (compartir artifacts) |
| 2026-12-16 | E1 separada: la capacidad de usar Claude (E1) queda aparte del uso desde otra cuenta (E19, E27 a E31) |
| 2026-12-16 | E13 ampliada; nuevas E27 a E38; tabla de mecanismos de compartir; EXP-1 dividido en ocho casos con sonda; EXP-4 pasa a compatibilidad entre superficies |
| 2026-12-16 | E39 y EXP-5 para la skill `moa-legacy` |
| 2026-12-16 | Fuentes F-OBS1 y F-REF1; nuevas E40 a E44; fila de reconstrucción independiente en la tabla de mecanismos; EXP-6 con tres casos. Los ocho casos de EXP-1 siguen sin cambios |
| 2026-12-16 | Nuevas E45 a E47 (contrato de `sample` y `db` leído para el MOA Portable Probe). EXP-6a pasa a usar el paquete del Probe, con control en la cuenta A y prueba en la cuenta B (Free); la sonda queda como referencia. Ids y fechas anteriores sin cambios |
| 2026-12-16 | Fuente F-EXP6A-L y E53: relectura real de la copia de A desde una sesión de la misma cuenta |
| 2026-12-16 | EXP-6a corrido en A y B. Nueva etiqueta "experimento propio", fuentes F-EXP6A-A y F-EXP6A-R, afirmaciones E48 a E52, sección de resultados y registro detallado en `experimentos/exp-6a-resultados.md`. La fila de reconstrucción independiente pasa de "sin probar" a un caso corrido, con el texto anterior conservado. E45 a E47 y las filas oficiales no se tocan; E52 dice qué acota EXP-6a de cada una |
| 2026-12-16 | Fuente F-AUD1 y E54: `list_files` dio tamaño y sha256 en dos artifacts de un solo archivo, contra lo que dice E40. E40 no se cambia |
| 2026-12-16 | EXP-7 agregado a los experimentos pendientes. Sin resultados todavía: el paquete está simulado, no publicado |
| 2026-12-16 | EXP-7 publicado en privado en la cuenta A con el permiso del autor. Fuente F-EXP7-S y E55 (etapa de servidor). La prueba en la página sigue pendiente |
| 2026-12-16 | EXP-7, etapa en la página: fuente F-EXP7-P y E56 a E59. E45 y E52 no se cambian; E58 dice qué acota de E45 |
| 2026-12-16 | EXP-6b preparado con el paquete de EXP-7 0.2.0 (Detener con respuesta previa y llamada en curso, registro guardado en `db`, persistencia tras recargar). Sin correr; no cambia ninguna afirmación |
| 2026-12-16 | EXP-6b corrido en parte en la cuenta B: fuente F-EXP6B y E60 a E62. Fila de reconstrucción independiente actualizada. E45, E47, E50 y E52 no se cambian |
| 2026-12-17 | EXP-6b completado en la cuenta B: fuente F-EXP6B-2 y E63 a E66. E60 a E62 no se cambian; E64 dice qué se sabe ahora de la causa de E62. Filas de reconstrucción independiente y de EXP-6b ampliadas, con el texto anterior conservado. E45 sigue abierta para el servidor |
| 2026-12-17 | Fuente F-EXP6B-3 y E67: el autor confirmó que apretó "Empezar registro nuevo". E62 y E64 no se cambian; E67 dice cuál de las dos explicaciones de E62 vale |
| 2026-12-17 | EXP-4 preparado para claude.ai (protocolo y zips). Sin correr; no cambia ninguna afirmación. Estados de `moa-empaquetado` y `moa-pruebas` al día con EXP-6b y EXP-7, citando E60, E61 y E63 a E67 y no E62 |
| 2026-12-17 | Se retira el enlace de F-LEAK de la tabla de fuentes. E14, E15 y E16 conservan texto, etiqueta y confianza: E14 y E15 siguen en confianza baja y sin fuente verificable hasta EXP-3. Aplicado como recomendación técnica, sin confirmación explícita del autor |
| 2026-12-17 | Nueva etiqueta "documento aportado", fuente F-DOC1 y E68 a E87, de la investigación documental en la rama `investigacion/documentacion-artifacts`. Ninguna afirmación anterior cambia: E7, E8, E14, E15 y E36 siguen igual, y E14 solo gana una pista para EXP-3. EXP-4 sigue sin correr |
