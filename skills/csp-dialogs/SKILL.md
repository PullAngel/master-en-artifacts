---
name: csp-dialogs
description: Construye diálogos y modales propios en HTML y CSS porque alert, confirm y prompt están bloqueados en Claude Artifacts. Úsala cada vez que un Artifact necesite confirmar una acción o mostrar un aviso.
---

# csp-dialogs

No uses `alert`, `confirm` ni `prompt`. Construye diálogos propios.

## Instrucciones

```jsx
{showDialog && (
  <div className="fixed inset-0 bg-black/50 flex items-center justify-center">
    <div className="bg-white rounded-xl p-6 max-w-md w-full">
      <h3>{title}</h3>
      <p>{message}</p>
      <div className="flex gap-2 justify-end mt-4">
        <button onClick={() => setShowDialog(false)}>Cancelar</button>
        <button onClick={onConfirm}>Confirmar</button>
      </div>
    </div>
  </div>
)}
```

Reglas:
- Un diálogo por estado booleano, con el contenido en estado.
- Confirmación con dos botones: Cancelar / Confirmar.
- Cierre con Escape.
- No uses `window.confirm` para confirmaciones destructivas.

## Ver también

- `csp-blocked-apis`, `artifacts-csp-design`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
