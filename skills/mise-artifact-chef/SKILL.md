---
name: mise-artifact-chef
description: Convierte la generación y edición de recetas de Mise Cocina en un Artifact interactivo, con formulario de generación, edición incremental de la receta y persistencia en window.storage, sin salir a un chatbot externo. Úsala cuando se trabaje en una superficie de recetas Mise dentro de Claude Artifacts.
---

# mise-artifact-chef

Extiende la lógica de Mise Cocina dentro de un Artifact, sin modificar la app Android.

## Instrucciones

1. Formulario de generación: tres preguntas (experiencia, prioridad, cuánto guiar) más un campo de "qué tengo disponible". Al enviar, construye un prompt que incluya el esquema `mise.recipe` 1.2 y pide `.mise.json` estricto. Llama a `window.claude.complete(prompt)`, parsea el JSON y renderiza la receta como superficie de cocina (pasos, ingredientes, temporizadores).
2. Edición incremental: si el usuario pide "cambia el paso 3 a fuego medio" o "agrega una guía para el punto de la pasta", usa `edit_version` sobre el `.mise.json` almacenado en `window.storage`, no regeneres la receta completa.
3. Persistencia compartida: guarda las recetas con `window.storage.set('mise:recipe:<id>', JSON.stringify(recipe), true)` para que cualquier espectador pueda ver y editar recetas públicas. Muestra la advertencia de visibilidad compartida.
4. Sin API key ni servidor: todo el consumo de `complete()` se factura al espectador autenticado.
5. Respeta la CSP: no uses `localStorage` como único almacén; usa `window.storage` con `try/catch`; construye diálogos propios.

## Combinaciones

- Con `artifacts-storage-shared`: ámbito de las recetas.
- Con `artifacts-versioning`: editar la receta sin regenerarla.
- Con `artifacts-complete-hardening`: prompt de generación.

## Cuándo no usarla

- Cuando el usuario no tiene una cuenta de Claude autenticada en el navegador donde abre el Artifact: `complete()` fallará o pedirá login.
- Cuando el esquema `mise.recipe` cambie de versión y no exista un validador local para verificar el JSON generado.

## Pasos adicionales (fusionado de H1)

6. CSP: diálogos propios, sin `alert`, sin descargas, carrusel nativo de pasos (ver `csp-carousel-native`) y botón Copiar.
7. Facturación: el consumo de `complete()` se factura al espectador, no al creador.

Deuda pendiente: esta skill fusiona borradores en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior) antes de darla por buena.
