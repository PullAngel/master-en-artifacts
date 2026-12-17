# Mapa de la v1 a la v2

Las 28 skills de la v1 siguen en este repo y no se borran. Esta tabla dice en qué skill `moa-` queda su contenido. Sirve para quien ya usaba la v1 o encuentra una de sus skills en el repo.

Estado al 2026-12-17: existen `moa-orquestador`, `moa-arquitectura`, `moa-plataforma-paginas`, `moa-motor-claude`, `moa-legacy`, `moa-empaquetado` y `moa-pruebas`. Están planificadas `moa-datos`, `moa-seguridad`, `moa-integraciones` y `moa-diseno`, y la carpeta `ejemplos/` todavía no existe.

## Skills de un tema

| Skill v1 | Destino v2 | Qué pasa con el contenido |
|---|---|---|
| `complete-basics` | `moa-legacy` y `moa-motor-claude` | La API pasa a legacy; cooldown y manejo de errores se rescatan para `sample` |
| `complete-structured-output` | `moa-legacy` y `moa-motor-claude` | La validación de forma sigue sirviendo, porque `sample.json` no valida esquema |
| `complete-multi-turn` | `moa-legacy` y `moa-motor-claude` | El historial serializado pasa a lista de turnos |
| `complete-pipeline` | `moa-legacy` y `moa-motor-claude` | Etapas y validación entre etapas se mantienen |
| `complete-como-api` | `moa-legacy` | Patrón legacy; revisar si sigue teniendo sentido con la búsqueda web de `sample` |
| `artifacts-storage-shared` | `moa-legacy` y `moa-datos` | El modelado compartido o personal pasa a `db` |
| `storage-hierarchy` | `moa-legacy` y `moa-datos` | Las claves `tabla:id` pasan a rutas de colección y documento |
| `artifacts-versioning` | `moa-plataforma-paginas` | Se quita el orden inverso de ediciones |
| `csp-allowed-hosts` | `moa-plataforma-paginas` | Corregir: `fetch` solo llega a los archivos propios |
| `csp-blocked-apis` | `moa-plataforma-paginas` | Actualizar: descargas, dictado y voz ahora tienen capacidad |
| `csp-form-handling` | `moa-plataforma-paginas` | Vigente |
| `csp-carousel-native` | `moa-plataforma-paginas` | Vigente |
| `csp-hash-routing` | `moa-plataforma-paginas` | Vigente |
| `csp-dialogs` | `moa-plataforma-paginas` | Vigente |
| `search-meta` | `moa-plataforma-paginas` | Vigente |
| `thumbnail` | `moa-plataforma-paginas` | Vigente; las páginas con `db` no tienen captura automática |
| `files-datasets` | `moa-plataforma-paginas` | Vigente |
| `publish-files-vs-version` | `moa-plataforma-paginas` | Sumar `edit_version` y conflictos de versión |
| `guide-before-new` | `moa-orquestador` y `moa-plataforma-paginas` | Vigente |
| `capabilities-check` | `moa-arquitectura` | Absorbida por completo |
| `redteam-surface-map` | `moa-seguridad` | Sumar herramientas de página, conectores, `db` y `room` |
| `redteam-injection-test` | `moa-seguridad` | Corregir: con herramientas de `sample` la inyección tiene más impacto |
| `redteam-boundary-test` | `moa-seguridad` | Actualizar a capacidades actuales |
| `redteam-storage-channel` | `moa-seguridad` | Pasa de `window.storage` a `db` compartida |
| `mise-artifact-chef` | `ejemplos/mise/` | Caso real para portar y para probar el empaquetado |
| `cvflow-haiku-pipeline` | `ejemplos/cvflow/` | Caso real; su validador anti-invención es el modelo para `moa-motor-claude` |

## Skills que juntaban varias

| Skill v1 | Destino v2 |
|---|---|
| `artifacts-complete-hardening` | `moa-motor-claude`, `moa-seguridad` y `moa-legacy` |
| `artifacts-csp-design` | `moa-plataforma-paginas` y `moa-diseno` |

Si la skill v1 que buscas no está instalada, ábrela en la carpeta `skills/` del repo para leerla. Úsala solo para entender código viejo o donde la v2 todavía no tiene skill.
