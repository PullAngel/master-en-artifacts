---
name: csp-blocked-apis
description: Enumera las APIs del navegador bloqueadas o ignoradas en el sandbox de Claude Artifacts y la alternativa para cada una, además de las que funcionan. Úsala al escribir JavaScript para un Artifact que toque diálogos, descargas, portapapeles, dispositivos o red.
---

# csp-blocked-apis

APIs bloqueadas en el sandbox y sus alternativas. No las uses; usa la alternativa.

## Instrucciones

Bloqueadas o ignoradas:
- `alert` / `confirm` / `prompt` → construye diálogos propios en HTML/CSS (ver `csp-dialogs`).
- `window.print` → sin alternativa; decláralo al usuario.
- Descargas (`<a download>`, descarga por script) → botón "Copiar" con `navigator.clipboard.writeText`.
- Lectura de clipboard → el espectador pega manualmente (paste funciona).
- Cámara / micrófono → file inputs y drag-and-drop.
- Geolocalización, movimiento, captura de pantalla, Web Share → sin alternativa; decláralo.
- Service workers, WebRTC → no.
- `<object>` / `<embed>` / iframes de otros sitios → no.
- `window.open` → falla en la mayoría de visores; usa `<a href>` normal para enlaces externos.

Permitidos solo desde un click handler (con catch del rechazo):
- `navigator.clipboard.writeText`
- fullscreen
- pointer lock
- audio playback

Sí funcionan:
- File inputs y drag-and-drop
- Web Workers desde `blob:` o archivos propios
- `localStorage` / `sessionStorage` / IndexedDB (con try/catch)

## Ver también

- `artifacts-csp-design` (versión integrada).

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
