---
name: csp-allowed-hosts
description: Lista qué hosts de scripts, estilos, fuentes, imágenes y conexiones permite la CSP de Claude Artifacts y cómo cargar librerías dentro de ellos. Úsala antes de incluir cualquier CDN o recurso externo en un Artifact.
---

# csp-allowed-hosts

Hosts permitidos por la CSP. Cualquier otro se bloquea en silencio.

## Instrucciones

Scripts:
- inline
- cdnjs.cloudflare.com (preferido)
- cdn.jsdelivr.net/npm/ y cdn.jsdelivr.net/pyodide/ y cdn.jsdelivr.net/gh/python-visualization/
- unpkg.com
- cdn.tailwindcss.com
- code.jquery.com
- cdn.plot.ly

Estilos:
- inline
- fonts.googleapis.com
- cdnjs.cloudflare.com (preferido)
- cdn.jsdelivr.net/npm/
- unpkg.com

Fuentes:
- fonts.gstatic.com (a través del stylesheet de Google Fonts)
- cdnjs.cloudflare.com, cdn.jsdelivr.net/npm/, unpkg.com
- data: URIs inline

Imágenes y media:
- data: URIs, blob: URIs, SVG inline
- Las imágenes remotas NO cargan, ni siquiera las de un stylesheet de librería.

fetch / XHR / WebSocket: solo al propio origen del Artifact y a Google Fonts.

Patrón:
```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/react/18.2.0/umd/react.production.min.js"></script>
<script src="https://cdn.tailwindcss.com"></script>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter">
```

Si una librería no está en un host permitido, inlínala en el HTML o inclúyela como archivo propio del Artifact.

## Ver también

- `artifacts-csp-design` (versión integrada), `csp-blocked-apis`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
