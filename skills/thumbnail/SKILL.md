---
name: thumbnail
description: Define la miniatura personalizada de un Artifact publicando una imagen propia y declarándola con link artifact-thumbnail en el index.html, con variante para modo oscuro. Úsala solo cuando el usuario pida una miniatura específica.
---

# thumbnail

Por defecto, la plataforma toma una captura de la página como miniatura.

## Instrucciones

1. Publica un PNG o JPEG (~1200×630 px, máximo 2048 px por lado y 1 MB) como uno de los archivos del Artifact.
2. Decláralo en los primeros 8 KB de `index.html`:
   `<link rel="artifact-thumbnail" href="thumb.png">`
3. Opcionalmente, define una segunda imagen para modo oscuro:
   `<link rel="artifact-thumbnail" href="thumb-dark.png" media="(prefers-color-scheme: dark)">`

Reglas:
- Solo añade o cambia una miniatura cuando el usuario lo pida.
- Si la página ya tiene una, no la reemplaces salvo petición explícita.
- La página debe publicarse desde archivos (no desde un tipo) para poder definir miniatura.

## Ver también

- `publish-files-vs-version`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
