---
name: publish-files-vs-version
description: Decide entre publicar un Artifact desde archivos en disco con publish_files y publicarlo con publish_version pasando el contenido completo. Úsala al publicar o republicar una página.
---

# publish-files-vs-version

Elige cómo publicar: desde archivos o con el contenido en la llamada.

## Instrucciones

Si el servidor lista `publish_files` y puedes escribir archivos:

1. Escribe la página en un archivo de tu carpeta de trabajo.
2. Publica el archivo directamente, sin pasar el contenido por el modelo.
3. El resultado trae `slug`, `version` y `url`.

Ventajas: ahorra tokens de salida, permite archivos grandes (datasets, CSS, JS separados), y el archivo queda en disco para editarlo después.

Si el servidor no lista `publish_files`, o no puedes escribir archivos: usa `publish_version` con `title`, `icon` y `content`.

## Ver también

- `artifacts-versioning`, `files-datasets`, `thumbnail`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
