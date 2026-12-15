# master en Artifacts

Biblioteca de skills para aprovechar Claude Artifacts: edición con bajo costo, `window.claude.complete()`, `window.storage`, restricciones de CSP y sandbox, y dos aplicaciones (Mise Cocina y CVflow).

## Skills

| Skill | Para qué sirve |
|---|---|
| [artifacts-versioning](skills/artifacts-versioning/SKILL.md) | Editar con `edit_version` y reservar `publish_version` para reestructuraciones. |
| [artifacts-storage-shared](skills/artifacts-storage-shared/SKILL.md) | Elegir `shared: true` o `false` en `window.storage` según la visibilidad. |
| [artifacts-complete-hardening](skills/artifacts-complete-hardening/SKILL.md) | Prompts para `complete()` que resisten inyección y devuelven formato predecible. |
| [artifacts-csp-design](skills/artifacts-csp-design/SKILL.md) | Diseñar dentro de la CSP y del sandbox. |
| [mise-artifact-chef](skills/mise-artifact-chef/SKILL.md) | Recetas de Mise Cocina como Artifact interactivo. |
| [cvflow-haiku-pipeline](skills/cvflow-haiku-pipeline/SKILL.md) | Pipeline de CVflow con Haiku y validación anti-fabricación. |

## Combinaciones

| Combinación | Resultado |
|---|---|
| `artifacts-versioning` + `artifacts-storage-shared` | Editar una receta o un CV persistido: `edit_version` sobre el JSON guardado, sin regenerar el HTML completo. |
| `artifacts-complete-hardening` + `cvflow-haiku-pipeline` | Pipeline de tres llamadas a `complete()` con entrada delimitada y validación de shape en cada etapa. |
| `artifacts-csp-design` + `mise-artifact-chef` | Recetas como SPA dentro del sandbox: carrusel nativo de pasos, botón Copiar, diálogos propios, sin `alert` ni descargas. |
| `artifacts-versioning` + `artifacts-csp-design` + `cvflow-haiku-pipeline` | Iterar el changelog de CVflow con `edit_version` sobre el JSON de la Base, respetando la CSP. |
| `artifacts-storage-shared` (shared: false) + `cvflow-haiku-pipeline` | Base Profesional persistida en el navegador del usuario entre sesiones, sin exposición a otros espectadores. |
| `artifacts-complete-hardening` + `artifacts-storage-shared` | Historial multi-turno: cada llamada a `complete()` recibe el array de turnos previos leído de `window.storage`. |

**Patrón "orquestador de etapas":** un Artifact ejecuta N llamadas a `complete()` en secuencia, cada una con prompt y validación de salida propios, y persiste el estado intermedio con `shared: false`. Base de cualquier pipeline (CVflow, Mise, generadores de escenarios).

**Patrón "catálogo pre-generado":** si el creador quiere asumir el costo de tokens, pre-genera los resultados con su cuenta, los incrusta como datos estáticos o los guarda con `shared: true`, y el Artifact compartido no llama a `complete()` del lado del espectador. Cambia interactividad por control de facturación.

## Cuidados y límites

- **Facturación:** `complete()` factura al espectador autenticado, no al creador. No hay parámetro para redirigirla.
- **Almacenamiento:** local al navegador/conversación del espectador. `shared: true` es visible para todos los usuarios del Artifact. Límite 5 MB por clave, claves de menos de 200 caracteres, last-write-wins. No es una base de datos transaccional.
- **CSP / sandbox:** bloquea fetch externo, imágenes remotas, `alert`/`confirm`/`prompt`, descargas, cámara/micrófono, service workers, WebRTC e iframes de otros sitios. Si una restricción no tiene compensación, decláralo y no finjas funcionalidad.
- **Revisión externa:** un archivo con cientos de `data:` URIs, formatos AVIF/HEIC/M4A o `iframe srcdoc` puede quedar bloqueado para quien esté fuera de la organización del dueño. Se corrige cambiando o eliminando el archivo y republicando.
- **Inyección en `complete()`:** la entrada del usuario concatenada sin delimitadores es un vector de inyección indirecta. Mitigación: delimitar, validar el shape y no ejecutar acciones destructivas sobre el output sin confirmación.

## Cuándo no usarlas (aunque se pueda)

- No uses `shared: true` para datos personales (CV, diario, notas privadas) aunque el usuario lo pida de forma ambigua.
- No uses `complete()` en bucles automáticos (`setInterval` sin confirmación): puede agotar la cuota del espectador sin su consentimiento.
- No uses `edit_version` sin `read_artifact` previo cuando no conoces la versión viva.
- No uses `publish_version` para cambios de una línea en páginas largas.
- No prometas búsqueda web agéntica si el servidor no lista esa capability.
- No publiques Artifacts que suplanten a personas u organizaciones reales.
