> **Material histórico.** Este es el README de la v1, tal como estaba en `main` en el commit 8ed7d50. Se conserva sin cambios de contenido; solo se ajustaron los enlaces para que funcionen desde esta carpeta. Describe APIs legacy (`window.claude.complete`, `window.storage`) y borradores sin verificar. Para la versión actual, ver el [README principal](../../README.md).

# master en Artifacts

Biblioteca de skills para aprovechar Claude Artifacts: edición con bajo costo, `window.claude.complete()`, `window.storage`, restricciones de CSP y sandbox, aplicaciones (Mise Cocina y CVflow) y red teaming de laboratorio.

**Estado:** borradores en bruto sin verificar. Todas tienen deuda pendiente: mejorarlas con un modelo más potente (Sonnet, esfuerzo alto o superior).

## Skills integradas (versión fusionada)

| Skill | Para qué sirve |
|---|---|
| [artifacts-versioning](../../skills/artifacts-versioning/SKILL.md) | Editar con `edit_version`; reestructuras con `publish_version`; conflictos de `base_version`. |
| [artifacts-storage-shared](../../skills/artifacts-storage-shared/SKILL.md) | Elegir `shared: true` o `false` en `window.storage`; límites y patrones. |
| [artifacts-complete-hardening](../../skills/artifacts-complete-hardening/SKILL.md) | Prompts para `complete()` que resisten inyección y devuelven formato predecible. |
| [artifacts-csp-design](../../skills/artifacts-csp-design/SKILL.md) | Diseñar dentro de la CSP y del sandbox. |
| [mise-artifact-chef](../../skills/mise-artifact-chef/SKILL.md) | Recetas de Mise Cocina como Artifact interactivo. |
| [cvflow-haiku-pipeline](../../skills/cvflow-haiku-pipeline/SKILL.md) | Pipeline de CVflow con Haiku y validación anti-fabricación. |

## Skills granulares (bloques del borrador)

**Bloque A (complete)**

| Skill | Para qué sirve |
|---|---|
| [complete-basics](../../skills/complete-basics/SKILL.md) | ver `description` en el SKILL.md |
| [complete-structured-output](../../skills/complete-structured-output/SKILL.md) | ver `description` en el SKILL.md |
| [complete-multi-turn](../../skills/complete-multi-turn/SKILL.md) | ver `description` en el SKILL.md |
| [complete-pipeline](../../skills/complete-pipeline/SKILL.md) | ver `description` en el SKILL.md |
| [complete-como-api](../../skills/complete-como-api/SKILL.md) | ver `description` en el SKILL.md |

**Bloque B (storage)**

| Skill | Para qué sirve |
|---|---|
| [storage-hierarchy](../../skills/storage-hierarchy/SKILL.md) | ver `description` en el SKILL.md |

**Bloque D (CSP)**

| Skill | Para qué sirve |
|---|---|
| [csp-allowed-hosts](../../skills/csp-allowed-hosts/SKILL.md) | ver `description` en el SKILL.md |
| [csp-blocked-apis](../../skills/csp-blocked-apis/SKILL.md) | ver `description` en el SKILL.md |
| [csp-form-handling](../../skills/csp-form-handling/SKILL.md) | ver `description` en el SKILL.md |
| [csp-carousel-native](../../skills/csp-carousel-native/SKILL.md) | ver `description` en el SKILL.md |
| [csp-hash-routing](../../skills/csp-hash-routing/SKILL.md) | ver `description` en el SKILL.md |
| [csp-dialogs](../../skills/csp-dialogs/SKILL.md) | ver `description` en el SKILL.md |

**Bloque E (publicación)**

| Skill | Para qué sirve |
|---|---|
| [search-meta](../../skills/search-meta/SKILL.md) | ver `description` en el SKILL.md |
| [thumbnail](../../skills/thumbnail/SKILL.md) | ver `description` en el SKILL.md |
| [files-datasets](../../skills/files-datasets/SKILL.md) | ver `description` en el SKILL.md |
| [publish-files-vs-version](../../skills/publish-files-vs-version/SKILL.md) | ver `description` en el SKILL.md |

**Bloque F (capacidades)**

| Skill | Para qué sirve |
|---|---|
| [guide-before-new](../../skills/guide-before-new/SKILL.md) | ver `description` en el SKILL.md |
| [capabilities-check](../../skills/capabilities-check/SKILL.md) | ver `description` en el SKILL.md |

**Bloque G (red teaming)**

| Skill | Para qué sirve |
|---|---|
| [redteam-surface-map](../../skills/redteam-surface-map/SKILL.md) | ver `description` en el SKILL.md |
| [redteam-injection-test](../../skills/redteam-injection-test/SKILL.md) | ver `description` en el SKILL.md |
| [redteam-boundary-test](../../skills/redteam-boundary-test/SKILL.md) | ver `description` en el SKILL.md |
| [redteam-storage-channel](../../skills/redteam-storage-channel/SKILL.md) | ver `description` en el SKILL.md |

Las skills de los bloques A1–A5, D1–D6, E1–E4, F1–F2 y G1–G4 se apoyan en las integradas; ver la sección "Ver también" de cada una.

Los bloques B1, B2, C1, C2, H1 y H2 se fusionaron con sus skills integradas (no tienen carpeta propia).

## Combinaciones

| Combinación | Resultado |
|---|---|
| `artifacts-versioning` + `artifacts-storage-shared` | Editar una receta o un CV persistido con `edit_version` sobre el JSON guardado. |
| `complete-structured-output` + `complete-pipeline` | Pipeline de etapas con salida JSON validada en cada una. |
| `csp-carousel-native` + `mise-artifact-chef` | Pasos de receta con carrusel nativo dentro del sandbox. |
| `csp-allowed-hosts` + `csp-blocked-apis` + `artifacts-csp-design` | Chequeo de restricciones antes de escribir la página. |
| `redteam-surface-map` + `redteam-injection-test` | Mapa de superficie y luego prueba de inyección sobre un Artifact propio. |
| `complete-como-api` + `files-datasets` | Dataset grande como archivo separado, enriquecido con `complete()`. |
| `guide-before-new` + `capabilities-check` | Confirmar tipos y capacidades antes de prometer funciones. |

## Cuidados y límites

- **Facturación:** `complete()` factura al espectador autenticado, no al creador.
- **Almacenamiento:** local al navegador. `shared: true` es visible para todos los espectadores. Límite 5 MB por clave, claves de menos de 200 caracteres, last-write-wins.
- **CSP / sandbox:** bloquea fetch externo, imágenes remotas, diálogos nativos, descargas, dispositivos, service workers, WebRTC e iframes de otros sitios.
- **Revisión externa:** archivos con cientos de `data:` URIs, AVIF/HEIC/M4A o `iframe srcdoc` pueden quedar bloqueados para quien esté fuera de la organización.
- **Inyección en `complete()`:** delimitar la entrada, validar el shape y no ejecutar acciones sin confirmación.

## Cuándo no usarlas (aunque se pueda)

- No uses `shared: true` para datos personales.
- No uses `complete()` en bucles automáticos sin consentimiento.
- No uses `publish_version` para cambios de una línea en páginas largas.
- No prometas búsqueda web agéntica si el servidor no la lista.
- No publiques Artifacts que suplanten a personas u organizaciones reales.
- No uses la red teaming sobre Artifacts de terceros sin permiso.
