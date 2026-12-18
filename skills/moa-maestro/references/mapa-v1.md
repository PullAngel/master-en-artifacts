# Mapa de la v1 a la v2

Las 28 skills de la v1 siguen en este repo y no se borran. Esta tabla dice en qué área de `moa-maestro` queda su contenido. Sirve para quien ya usaba la v1 o encuentra una de sus skills en el repo.

Estado al 2026-12-18: el contenido v2 vive en una sola skill, `moa-maestro`, con un área por carpeta en `references/`. `moa-orquestador` pasó a ser su `SKILL.md`. `moa-datos`, `moa-seguridad`, `moa-integraciones` y `moa-diseno` estaban planificadas y no se crean: donde la tabla las nombra, ese contenido no está escrito. La carpeta `ejemplos/` todavía no existe.

## Skills de un tema

| Skill v1 | Destino v2 | Qué pasa con el contenido |
|---|---|---|
| `complete-basics` | `references/legacy/` y `references/motor-claude/` | La API pasa a legacy; cooldown y manejo de errores se rescatan para `sample` |
| `complete-structured-output` | `references/legacy/` y `references/motor-claude/` | La validación de forma sigue sirviendo, porque `sample.json` no valida esquema |
| `complete-multi-turn` | `references/legacy/` y `references/motor-claude/` | El historial serializado pasa a lista de turnos |
| `complete-pipeline` | `references/legacy/` y `references/motor-claude/` | Etapas y validación entre etapas se mantienen |
| `complete-como-api` | `references/legacy/` | Patrón legacy; revisar si sigue teniendo sentido con la búsqueda web de `sample` |
| `artifacts-storage-shared` | `references/legacy/` y `moa-datos` | El modelado compartido o personal pasa a `db` |
| `storage-hierarchy` | `references/legacy/` y `moa-datos` | Las claves `tabla:id` pasan a rutas de colección y documento |
| `artifacts-versioning` | `references/publicar/` | Se quita el orden inverso de ediciones |
| `csp-allowed-hosts` | `references/publicar/` | Corregir: `fetch` solo llega a los archivos propios |
| `csp-blocked-apis` | `references/publicar/` | Actualizar: descargas, dictado y voz ahora tienen capacidad |
| `csp-form-handling` | `references/publicar/` | Vigente |
| `csp-carousel-native` | `references/publicar/` | Vigente |
| `csp-hash-routing` | `references/publicar/` | Vigente |
| `csp-dialogs` | `references/publicar/` | Vigente |
| `search-meta` | `references/publicar/` | Vigente |
| `thumbnail` | `references/publicar/` | Vigente; las páginas con `db` no tienen captura automática |
| `files-datasets` | `references/publicar/` | Vigente |
| `publish-files-vs-version` | `references/publicar/` | Sumar `edit_version` y conflictos de versión |
| `guide-before-new` | `SKILL.md` y `references/publicar/` | Vigente |
| `capabilities-check` | `references/arquitectura/` | Absorbida por completo |
| `redteam-surface-map` | `moa-seguridad` | Sumar herramientas de página, conectores, `db` y `room` |
| `redteam-injection-test` | `moa-seguridad` | Corregir: con herramientas de `sample` la inyección tiene más impacto |
| `redteam-boundary-test` | `moa-seguridad` | Actualizar a capacidades actuales |
| `redteam-storage-channel` | `moa-seguridad` | Pasa de `window.storage` a `db` compartida |
| `mise-artifact-chef` | `ejemplos/mise/` | Caso real para portar y para probar el empaquetado |
| `cvflow-haiku-pipeline` | `ejemplos/cvflow/` | Caso real; su validador anti-invención es el modelo para `references/motor-claude/` |

## Skills que juntaban varias

| Skill v1 | Destino v2 |
|---|---|
| `artifacts-complete-hardening` | `references/motor-claude/`, `moa-seguridad` y `references/legacy/` |
| `artifacts-csp-design` | `references/publicar/` y `moa-diseno` |

Si la skill v1 que buscas no está instalada, ábrela en la carpeta `skills/` del repo para leerla. Úsala solo para entender código viejo o donde la v2 todavía no tiene skill.
