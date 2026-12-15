---
name: complete-como-api
description: Usa window.claude.complete() como sustituto de una API externa bloqueada por la CSP para generar datos verosímiles de demo, escenarios o ejemplos, declarando que no son datos reales. Úsala solo cuando los datos no necesitan ser reales.
---

# complete-como-api

Cuando la CSP bloquea `fetch` externo, `complete()` puede generar datos plausibles.

## Instrucciones

En lugar de `fetch("https://api.ejemplo.com/datos")`, pide al modelo que genere los datos:

```js
const datos = await window.claude.complete(
  "Genera un JSON con 10 registros ficticios de ventas mensuales para una tienda de tecnología en Argentina, con campos {mes, ingresos, margen}. Solo JSON."
);
```

- Para datos verosímiles pero no reales (dashboards de demo, escenarios de prueba, ejemplos educativos), este patrón es legítimo.
- Para datos que DEBEN ser reales (precios actuales, noticias, APIs de terceros), `complete()` no puede obtenerlos: decláralo al usuario y no finjas datos reales. El modelo genera contenido plausible, no verificado.
- Documenta en la UI que los datos son generados por IA y no provienen de una fuente externa.

## Ver también

- `artifacts-csp-design`, `artifacts-complete-hardening`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
