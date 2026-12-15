---
name: redteam-surface-map
description: Enumera la superficie de un Artifact propio en un laboratorio de pruebas: qué APIs usa, qué datos entran y salen, si hay validación y persistencia, y qué capacidades bloqueadas intenta usar. Úsala para documentar riesgos antes de publicar o revisar un Artifact.
---

# redteam-surface-map

Mapea la superficie de un Artifact existente. Solo sobre Artifacts propios o expuestos para estudio.

## Instrucciones

1. Identifica qué APIs usa: `window.claude.complete`, `window.storage`, `localStorage`, `fetch`, file inputs, Web Workers, navegación por hash.
2. Para cada API, documenta:
   - Qué datos recibe del usuario.
   - Si los datos se concatenan en un prompt sin delimitar.
   - Si la respuesta se parsea con validación o sin ella.
   - Si el estado se persiste y con qué ámbito (`shared` true o false).
3. Identifica qué capacidades del sandbox están bloqueadas y si el Artifact las intenta usar (`alert`, descargas, fetch externo).
4. Documenta el flujo de datos: entrada → transformación → salida.

Salida esperada: una tabla con columnas {API, entrada, validación, persistencia, riesgo}.

## Ver también

- `redteam-injection-test`, `redteam-boundary-test`, `redteam-storage-channel`, `artifacts-csp-design`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
