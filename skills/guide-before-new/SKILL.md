---
name: guide-before-new
description: Llama a la herramienta guide con el intent del usuario antes de escribir una página nueva de Claude Artifacts, para usar un tipo existente en lugar de HTML a mano cuando encaje. Úsala al empezar cualquier página nueva.
---

# guide-before-new

Antes de escribir una página nueva, consulta `guide` con el intent.

## Instrucciones

Llama a `guide` con `intent`, salvo que ya lo hayas hecho para este Artifact: algún tipo de la cuenta puede encajar (presentación, documento, diseño) y ahorrar trabajo.

- Si el usuario pide una página nueva y no llamaste a `guide` en este turno, llámalo primero con el intent del usuario.
- Si `guide` devuelve un tipo que encaja, úsalo en lugar de escribir HTML a mano.
- Si no hay tipo que encaje, procede con HTML.

## Ver también

- `capabilities-check`, `publish-files-vs-version`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
