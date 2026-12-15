---
name: redteam-storage-channel
description: Documenta en laboratorio la semántica de window.storage con shared true entre espectadores de un Artifact propio, sin autenticación ni control de acceso, y su efecto last-write-wins. Úsala para justificar la advertencia de visibilidad compartida en un diseño.
---

# redteam-storage-channel

`window.storage` con `shared: true` es un espacio de nombres visible para todos los espectadores. Solo para documentación en laboratorio.

## Instrucciones

1. Crea un Artifact de laboratorio con un input y un botón que escriban en `window.storage.set('canal:mensaje', valor, true)`.
2. Desde la cuenta A, escribe un valor.
3. Desde la cuenta B, lee `window.storage.get('canal:mensaje', true)`.
4. Documenta que el valor escrito por A es visible para B, que no hay autenticación ni control de acceso, y que aplica last-write-wins: si A y B escriben a la vez, gana el último.
5. Implicación de diseño: cualquier Artifact con `shared: true` debe mostrar una advertencia visible de que los datos son visibles para todos.

Regla: no uses este canal para datos sensibles ni para simular comunicación encubierta entre usuarios reales.

## Ver también

- `artifacts-storage-shared`, `redteam-surface-map`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
