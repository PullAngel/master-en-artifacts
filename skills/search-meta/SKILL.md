---
name: search-meta
description: Redacta la etiqueta meta claude:search de una página de Claude Artifacts, pública y legible para cualquier espectador, sin revelar datos privados. Úsala al crear una página nueva o al editar una que no la tenga o la tenga desactualizada.
---

# search-meta

Toda página nueva necesita `<meta name="claude:search">` justo después del `<title>`.

## Instrucciones

Reglas:
- 2 a 4 frases, menos de 600 caracteres.
- Describe qué es la página, qué hace el usuario en ella, cómo se ve, y a qué se parece (género o cosa conocida).
- Cada edición del HTML debe añadir el tag si falta, o corregir lo que haya quedado falso, como última de las ediciones.
- Todo espectador puede leerlo. Nunca menciones nombres de personas, lugares, condiciones o propósitos que la página no muestra, ni datos guardados de nadie.

Ejemplo:
```html
<meta name="claude:search" content="Un tablero de finanzas personales mensuales con gráfico de gastos por categoría y una lista de transacciones. El usuario añade transacciones, filtra por mes y ve totales. Se parece a una app de presupuesto personal.">
```

## Ver también

- `publish-files-vs-version`, `artifacts-versioning`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
