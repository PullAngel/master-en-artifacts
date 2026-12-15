---
name: artifacts-versioning
description: Edita Artifacts existentes con el menor costo de tokens: usa edit_version para cambios pequeños y publish_version solo para reestructuraciones, y recupera conflictos de base_version sin perder trabajo. Úsala cuando haya que modificar, iterar o republicar una página de Claude Artifacts.
---

# artifacts-versioning

Minimiza los tokens de salida al editar un Artifact.

## Instrucciones

Cuando edites un Artifact existente:

1. Si el cambio afecta a menos de 10 líneas o a un solo componente, usa `edit_version` con `old_text` y `new_text`. Incluye 1-2 líneas de contexto alrededor del fragmento para garantizar que `old_text` sea único.
2. Si el cambio toca más de 3 secciones distintas o reestructura el layout, usa `publish_version`.
3. Si `edit_version` devuelve un conflicto de `base_version`:
   - No reintentes `publish_version` con el HTML viejo.
   - Llama a `read_artifact` para obtener la versión viva.
   - Aplica la edición sobre esa base.
   - Reintenta con el nuevo `base_version`.
4. Si hay varios cambios pequeños en la misma página, agrúpalos en UNA llamada a `edit_version` con un array de `{old_text, new_text}`, ordenados de abajo hacia arriba del archivo.
5. Tras un `edit_version` exitoso, responde en una sola frase con el número de versión nuevo. No repitas el enlace si la interfaz ya muestra la tarjeta.

## Combinaciones

- Con `artifacts-storage-shared`: para persistir el estado tras la edición.
- Con `artifacts-complete-hardening`: si la edición toca prompts de `complete()`.

## Cuándo no usarla

- Cuando el Artifact es un "live document" o fue creado desde un tipo (slide deck, documento, diseño): `edit_version` sin `path` está bloqueado para esos casos.
- Cuando no conoces la versión viva y no puedes llamar a `read_artifact` primero: en ese caso, `publish_version` con `base_version` es más seguro que un `edit_version` a ciegas.

## Regla de decisión y conflictos (fusionado de los bloques C1 y C2)

- Cambio menor de 10 líneas o de un solo componente: `edit_version`.
- Reestructuración, más de 30% del archivo, o más de 3 secciones: `publish_version`.
- `edit_version`: `old_text` debe aparecer exactamente una vez; si una edición del array no aplica, no se publica ninguna. Ordena las ediciones de abajo hacia arriba.
- `publish_version` reenvía la página entera: úsalo también para cambiar el `title` o el meta `claude:search`.
- Ante un conflicto de `base_version`: no reintentes con el contenido viejo (sobrescribe cambios ajenos). Llama a `read_artifact` (por partes con `offset` si es grande), aplica tu edición sobre la versión viva y reintenta. Si el conflicto se repite dos veces, informa al usuario y pide confirmación antes de forzar `publish_version`.

Deuda pendiente: esta skill fusiona borradores en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior) antes de darla por buena.
