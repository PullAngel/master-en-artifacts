# Catálogo de skills

Estado al 2026-12-18, rama `investigacion/documentacion-artifacts`. Cada estado dice de qué tipo de prueba sale, con los tipos de [`entorno-y-pruebas.md`](entorno-y-pruebas.md):

- **Estática:** los validadores del repo revisan frontmatter, referencias, citas de evidencia y sintaxis. No prueba que la skill funcione.
- **Real en claude.ai:** algo que la skill describe se usó en una cuenta real y quedó en el registro de evidencia.
- **Instalada:** la skill se subió a claude.ai o se cargó en Claude Code como skill. Las skills anteriores a la fusión se instalaron en claude.ai en EXP-4 (E147 a E159); `moa-maestro` todavía no (EXP-15). Procedimiento de EXP-4 en [`../evidencia/experimentos/exp-4-instalacion.md`](../evidencia/experimentos/exp-4-instalacion.md)).

Que una skill tenga un caso real quiere decir que su procedimiento lo aplicó una sesión de Claude que leía los archivos del repo, no que la skill se haya cargado sola.

## Skills de la v2 (`moa-`)

Una sola fuente, `skills/moa-maestro/`, con dos formas de instalarla. Instalá una, no las dos: compiten por el mismo pedido. Todas pasan los validadores estáticos y la auditoría de citas, y sus descripciones entran en el límite de 200 caracteres de claude.ai (E11).

| Skill | Para qué | Referencias | Caso real en claude.ai |
|---|---|---|---|
| [`moa-maestro`](../skills/moa-maestro/SKILL.md) | La skill única: cuándo no usarla, errores que la documentación no avisa, flujo de seis pasos, lista antes de entregar y trucos probados | `references/` por área (`arquitectura`, `publicar`, `motor-claude`, `pruebas`, `laboratorio`, `legacy`, `empaquetado`), `trucos.md` y `mapa-v1.md` | Sin instalar todavía; su línea base es EXP-15 |

Las granulares son el cuerpo de cada skill anterior, en `skills/moa-maestro/granulares/`. El empaquetador (`--modo granular`) arma un zip por cada una con las áreas de `references/` que cita, también las que citan esas áreas, y comprueba que cada referencia esté dentro del zip. `moa-orquestador` desaparece: su papel lo cumple `moa-maestro`.

| Skill | Para qué | Referencias propias | Depende de | Caso real en claude.ai |
|---|---|---|---|---|
| [`moa-arquitectura`](../skills/moa-maestro/granulares/moa-arquitectura.md) | Superficie, capacidades de `claude.use()`, cómo declararlas y dónde vive el estado | `capacidades-0.2.110.md`, `donde-vive-el-estado.md`, `superficies.md`, `tipos-nativos.md` | Ninguna | Su tabla de lo probado en runtime cita casos reales en las cuentas A y B (E49 a E66) |
| [`moa-plataforma-paginas`](../skills/moa-maestro/granulares/moa-plataforma-paginas.md) | Publicar y versionar páginas: HTML, sandbox, CSP, metadatos, miniatura, datasets y errores | `errores.md`, `html-y-sandbox.md`, `metadatos-y-datasets.md`, `publicar-y-versionar.md` | `moa-arquitectura` | Publicar en privado y releer con `list_files` en la cuenta A (E54, E55) |
| [`moa-motor-claude`](../skills/moa-maestro/granulares/moa-motor-claude.md) | Usar Claude dentro de la página con `sample`: 11 patrones | `alcance-al-compartir.md`, `api-sample.md`, `patrones-basicos.md`, `patrones-compuestos.md`, `seguridad-herramientas.md` | `moa-arquitectura` | `sample` respondió en la cuenta B (E51, E61, E63); en la cuenta A rechazó por límite de uso (E49, E57) |
| [`moa-legacy`](../skills/moa-maestro/granulares/moa-legacy.md) | Reconocer y migrar artifacts con `window.claude.complete` y `window.storage` | `migrar.md`, `reconocer.md` | `moa-arquitectura`, `moa-motor-claude`, `moa-plataforma-paginas` | No (EXP-5 sin correr) |
| [`moa-empaquetado`](../skills/moa-maestro/granulares/moa-empaquetado.md) | Exportar un artifact a un paquete que otra cuenta reconstruye como dueña | `exportar.md`, `manifiesto.md`, `reconstruir.md`, `validar.md` | `moa-arquitectura`, `moa-motor-claude`, `moa-plataforma-paginas` | Dos paquetes reconstruidos en una cuenta Free (EXP-6a, E48 a E52; EXP-6b, E60, E61 y E63 a E67). La declaración y las reglas no se pudieron leer desde ese chat (E50, E60, E66) |
| [`moa-pruebas`](../skills/moa-maestro/granulares/moa-pruebas.md) | Probar un artifact antes de entregarlo: estática, simulación, autoprueba en la página y lecturas del servidor | `autoprueba.md`, `comprobar-publicado.md`, `niveles.md` | Opcionales: `moa-arquitectura`, `moa-motor-claude`, `moa-plataforma-paginas` | Su procedimiento se aplicó en la app de EXP-7, en la cuenta A (E55 a E59) y en la cuenta B (E60, E61 y E63 a E67) |
| [`moa-laboratorio`](../skills/moa-maestro/granulares/moa-laboratorio.md) | Medir con una página sonda qué da el runtime en una cuenta y superficie antes de construir | `leer-registro.md`, `sonda.md` | Opcionales: `moa-arquitectura`, `moa-pruebas`, `moa-plataforma-paginas` | La sonda de la que sale corrió en la cuenta A en el teléfono, Brave en Windows y la app de escritorio (EXP-8, E112 a E134); la plantilla genérica no corrió tal cual |

Las skills que estaban planificadas (`moa-datos`, `moa-seguridad`, `moa-integraciones`, `moa-diseno`) no se crean. Lo que `mapa-v1.md` les asignaba no está escrito.

## Skills de la v1 (histórico)

Las 28 skills sin prefijo `moa-` de `skills/` son la versión 1. Se conservan sin cambios como referencia; no son la base actual y no se mantienen. Describen APIs legacy (`window.claude.complete`, `window.storage`) y su autor las marcó como borradores sin verificar. 23 de sus descripciones pasan los 200 caracteres, así que no se suben a claude.ai tal como están (E12). El destino de cada una en la v2 sale de [`mapa-v1.md`](../skills/moa-maestro/references/mapa-v1.md); `ejemplos/` todavía no existe.

| Skill v1 | Destino en la v2 | Caracteres de la descripción | Entra en 200 |
|---|---|---|---|
| `artifacts-complete-hardening` | `moa-motor-claude`, `moa-seguridad` y `moa-legacy` | 256 | No |
| `artifacts-csp-design` | `moa-plataforma-paginas` y `moa-diseno` | 263 | No |
| `artifacts-storage-shared` | `moa-legacy` y `moa-datos` | 248 | No |
| `artifacts-versioning` | `moa-plataforma-paginas` | 286 | No |
| `capabilities-check` | `moa-arquitectura` | 294 | No |
| `complete-basics` | `moa-legacy` y `moa-motor-claude` | 210 | No |
| `complete-como-api` | `moa-legacy` | 235 | No |
| `complete-multi-turn` | `moa-legacy` y `moa-motor-claude` | 219 | No |
| `complete-pipeline` | `moa-legacy` y `moa-motor-claude` | 212 | No |
| `complete-structured-output` | `moa-legacy` y `moa-motor-claude` | 199 | Sí |
| `csp-allowed-hosts` | `moa-plataforma-paginas` | 214 | No |
| `csp-blocked-apis` | `moa-plataforma-paginas` | 259 | No |
| `csp-carousel-native` | `moa-plataforma-paginas` | 226 | No |
| `csp-dialogs` | `moa-plataforma-paginas` | 200 | Sí |
| `csp-form-handling` | `moa-plataforma-paginas` | 188 | Sí |
| `csp-hash-routing` | `moa-plataforma-paginas` | 191 | Sí |
| `cvflow-haiku-pipeline` | `ejemplos/cvflow/` | 298 | No |
| `files-datasets` | `moa-plataforma-paginas` | 220 | No |
| `guide-before-new` | `moa-maestro` y `moa-plataforma-paginas` | 218 | No |
| `mise-artifact-chef` | `ejemplos/mise/` | 302 | No |
| `publish-files-vs-version` | `moa-plataforma-paginas` | 182 | Sí |
| `redteam-boundary-test` | `moa-seguridad` | 272 | No |
| `redteam-injection-test` | `moa-seguridad` | 259 | No |
| `redteam-storage-channel` | `moa-seguridad` | 259 | No |
| `redteam-surface-map` | `moa-seguridad` | 261 | No |
| `search-meta` | `moa-plataforma-paginas` | 237 | No |
| `storage-hierarchy` | `moa-legacy` y `moa-datos` | 225 | No |
| `thumbnail` | `moa-plataforma-paginas` | 229 | No |
