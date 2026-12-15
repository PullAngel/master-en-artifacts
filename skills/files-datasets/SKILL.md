---
name: files-datasets
description: Guarda datasets de más de unos 100 KB como archivos separados del Artifact y los carga con fetch relativo, en lugar de incrustarlos en el HTML. Úsala cuando un Artifact maneje datos grandes que se editarán con el tiempo.
---

# files-datasets

Datasets grandes como archivos separados, no incrustados.

## Instrucciones

Cuando un dataset supera ~100 KB:

1. Publícalo como archivo `.csv` o `.json` junto al `index.html`. El JSON debe ser un array con un registro por línea.
2. Cárgalo con `fetch()` relativo (mismo origen, permitido por la CSP):
   ```js
   const res = await fetch('./data.json');
   const data = await res.json();
   ```
3. No incrustes el dataset como data: URIs en el HTML: infla el archivo y dificulta las ediciones posteriores.

Razón: cada `edit_version` sobre un HTML con el dataset dentro reenvía esos bytes de más. Un dataset de 500 KB dentro del HTML se paga en cada edición.

Límite duro: la página puede ser de hasta 16 MiB en total.

## Ver también

- `artifacts-versioning`, `publish-files-vs-version`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
