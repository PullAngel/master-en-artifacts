---
name: capabilities-check
description: Consulta las capacidades de página que ofrece el servidor de Claude Artifacts antes de escribir una página que necesite descargas, dispositivos, dictado, estado duradero o datos compartidos, y declara lo que no puede funcionar. Úsala antes de prometer una funcionalidad que depende del entorno.
---

# capabilities-check

Verifica las capacidades del servidor antes de prometer funcionalidad.

## Instrucciones

Si el servidor lista una herramienta que describe capacidades de página, llámala antes de escribir una página que necesite:
- Descargas
- Un dispositivo (cámara, micrófono, ubicación)
- La voz del espectador como texto (botón de micrófono, dictado)
- Estado que debe durar más allá de localStorage
- Datos que otros espectadores o dispositivos deben ver

Si ninguna capacidad provee lo que necesitas:
- Dile al usuario qué no puede funcionar.
- No finjas que funciona.
- No construyas un botón que no hace nada.

Regla de honestidad: es mejor un Artifact que declara "esto no se puede hacer aquí" que uno que muestra un botón roto.

## Ver también

- `guide-before-new`, `artifacts-csp-design`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
