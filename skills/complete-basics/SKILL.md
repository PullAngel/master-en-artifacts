---
name: complete-basics
description: Invoca window.claude.complete() desde el JavaScript de un Artifact y consume la respuesta como string, con cooldown, manejo de errores y control de consumo. Úsala la primera vez que un Artifact llame al modelo.
---

# complete-basics

Capacidad de primera clase: el modelo desde el JavaScript de un Artifact.

## Instrucciones

`window.claude.complete(prompt)` acepta un solo string y devuelve un string. No tiene herramientas, no accede a la red y no lee archivos del espectador. El consumo se factura al espectador autenticado en el navegador, no al creador del Artifact.

```js
const respuesta = await window.claude.complete("Tu prompt aquí");
```

Reglas:
- Llama siempre desde un click handler o desde un efecto controlado, nunca en un bucle automático sin confirmación del usuario.
- Envuelve la llamada en `try/catch`. Si el espectador no está autenticado o se agota su cuota, la llamada lanza o rechaza: muestra un error claro.
- Deshabilita el botón mientras `isLoading` y aplica un cooldown mínimo de 2 segundos entre llamadas.
- El string puede incluir markdown o texto libre. Si esperas JSON, usa `complete-structured-output`.

## Ver también

- `artifacts-complete-hardening`: endurecimiento de prompts (versión integrada).

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior) antes de darla por buena.
Fuente: borrador en bruto "en bruto, skills para aprovechar al máximo Artifacts" (sin verificar).
