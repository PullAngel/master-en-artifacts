---
name: artifacts-csp-design
description: Diseña y construye Artifacts dentro de la CSP y el iframe sandbox de Claude Artifacts, usando solo los hosts y APIs permitidos y patrones nativos en lugar de librerías o APIs bloqueadas. Úsala al empezar cualquier Artifact o al decidir si una capacidad es viable.
---

# artifacts-csp-design

Diseña dentro de la CSP y del sandbox en lugar de luchar contra ellos.

## Instrucciones

El Artifact corre bajo una CSP estricta y un iframe sandbox.

Lo que SÍ puedes usar:
- Scripts: inline, o desde `cdnjs.cloudflare.com`, `cdn.jsdelivr.net/npm/`, `cdn.jsdelivr.net/pyodide/`, `cdn.jsdelivr.net/gh/python-visualization/`, `unpkg.com`, `cdn.tailwindcss.com`, `code.jquery.com`, `cdn.plot.ly`.
- Estilos: inline, o desde `fonts.googleapis.com`, `cdnjs.cloudflare.com`, `cdn.jsdelivr.net/npm/`, `unpkg.com`.
- Imágenes: `data:` y `blob:` URIs; SVG inline.
- fetch / XHR / WebSocket: solo al propio origen del Artifact y a Google Fonts.
- Web Workers desde `blob:` o archivos propios.
- File inputs y drag-and-drop.

Lo que NO funciona (no lo intentes):
- fetch a hosts externos, imágenes remotas, `alert` / `confirm` / `prompt`, `window.print`, descargas por `<a download>`, lectura de clipboard, cámara / micrófono / geolocalización, service workers, WebRTC, `<object>` / `<embed>` / iframes de otros sitios, `window.open` (falla en la mayoría de visores).

Patrones obligatorios:
- Diálogos propios en HTML/CSS en lugar de `alert` / `confirm` / `prompt`.
- Botón "Copiar" en lugar de botón "Exportar": `navigator.clipboard.writeText` solo desde un click handler, con catch.
- Formularios con `preventDefault()` en el submit.
- Carruseles con `overflow-x: auto` + `scroll-snap-type: x mandatory`, botones Anterior/Siguiente y flechas de teclado.
- Enrutamiento por hash solo con `#nombre` (letras ASCII, dígitos, guiones), evitando `settings`, `sidebar`, `customize`, `upgrade`, `downloads`, `comment-*`.
- Datasets de más de 100 KB como archivo `.csv` / `.json` separado y `fetch()` relativo.

## Combinaciones

Con todas las demás skills de esta biblioteca: es la capa de restricciones que condiciona cómo se implementan.

## Cuándo no usarla

Cuando el Artifact necesita una capacidad que la CSP bloquea y no hay compensación dentro del sandbox (por ejemplo, autenticación real de usuarios o acceso a una API externa que no sea el propio origen). En ese caso, declara explícitamente qué no puede funcionar y no lo finjas.

Deuda pendiente: mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior) antes de darla por buena. Versión fusionada, sin verificar.
