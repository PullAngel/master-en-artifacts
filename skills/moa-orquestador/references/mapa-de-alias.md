# Mapa de alias: v1 a v2

Los códigos A–H y las 28 skills de la v1 siguen en el repo y no se borran. Esta tabla dice dónde queda su contenido en la v2. Los códigos salen de `indice-biblioteca.md`.

Estado del destino al 2026-12-16: solo `moa-orquestador` y `moa-arquitectura` existen. El resto está planificado.

## Bloques granulares

| Código | Skill v1 | Destino v2 | Qué pasa con el contenido |
|---|---|---|---|
| A1 | `complete-basics` | `moa-legacy` y `moa-motor-claude` | La API pasa a legacy; cooldown y manejo de errores se rescatan para `sample` |
| A2 | `complete-structured-output` | `moa-legacy` y `moa-motor-claude` | La validación de forma sigue sirviendo, porque `sample.json` no valida esquema |
| A3 | `complete-multi-turn` | `moa-legacy` y `moa-motor-claude` | El historial serializado pasa a lista de turnos |
| A4 | `complete-pipeline` | `moa-legacy` y `moa-motor-claude` | Etapas y validación entre etapas se mantienen |
| A5 | `complete-como-api` | `moa-legacy` | Patrón legacy; revisar si sigue teniendo sentido con la búsqueda web de `sample` |
| B1–B2 | `artifacts-storage-shared` | `moa-legacy` y `moa-datos` | El modelado compartido o personal pasa a `db` |
| B3 | `storage-hierarchy` | `moa-legacy` y `moa-datos` | Las claves `tabla:id` pasan a rutas de colección y documento |
| C1–C2 | `artifacts-versioning` | `moa-plataforma-paginas` | Se quita el orden inverso de ediciones |
| D1 | `csp-allowed-hosts` | `moa-plataforma-paginas` | Corregir: `fetch` solo llega a los archivos propios |
| D2 | `csp-blocked-apis` | `moa-plataforma-paginas` | Actualizar: descargas, dictado y voz ahora tienen capacidad |
| D3 | `csp-form-handling` | `moa-plataforma-paginas` | Vigente |
| D4 | `csp-carousel-native` | `moa-plataforma-paginas` | Vigente |
| D5 | `csp-hash-routing` | `moa-plataforma-paginas` | Vigente |
| D6 | `csp-dialogs` | `moa-plataforma-paginas` | Vigente |
| E1 | `search-meta` | `moa-plataforma-paginas` | Vigente |
| E2 | `thumbnail` | `moa-plataforma-paginas` | Vigente; las páginas con `db` no tienen captura automática |
| E3 | `files-datasets` | `moa-plataforma-paginas` | Vigente |
| E4 | `publish-files-vs-version` | `moa-plataforma-paginas` | Sumar `edit_version` y conflictos de versión |
| F1 | `guide-before-new` | `moa-orquestador` y `moa-plataforma-paginas` | Vigente |
| F2 | `capabilities-check` | `moa-arquitectura` | Absorbida en el paso 1 |
| G1 | `redteam-surface-map` | `moa-seguridad` | Sumar herramientas de página, conectores, `db` y `room` |
| G2 | `redteam-injection-test` | `moa-seguridad` | Corregir: con herramientas de `sample` la inyección tiene más impacto |
| G3 | `redteam-boundary-test` | `moa-seguridad` | Actualizar a capacidades actuales |
| G4 | `redteam-storage-channel` | `moa-seguridad` | Pasa de `window.storage` a `db` compartida |
| H1 | `mise-artifact-chef` | `ejemplos/mise/` | Caso real para portar y para probar el empaquetado |
| H2 | `cvflow-haiku-pipeline` | `ejemplos/cvflow/` | Caso real; su validador anti-invención es el modelo para `moa-motor-claude` |

## Skills fusionadas

| Skill v1 | Integra | Destino v2 |
|---|---|---|
| `artifacts-complete-hardening` | A1–A4 | `moa-motor-claude`, `moa-seguridad` y `moa-legacy` |
| `artifacts-csp-design` | D1–D6 | `moa-plataforma-paginas` y `moa-diseno` |

## Nota sobre B1–B2

En `indice-biblioteca.md`, B1–B2 figuran integrados tanto en `artifacts-versioning` como en `artifacts-storage-shared`. Por el contenido (almacenamiento con `window.storage`), parecen corresponder solo a `artifacts-storage-shared`. Conviene aclararlo en el índice cuando lo actualices.
