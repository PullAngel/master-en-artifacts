---
name: csp-form-handling
description: Maneja formularios dentro de un Artifact sin destino de envío, interceptando el submit con preventDefault y validando en el cliente. Úsala al construir cualquier formulario en un Artifact.
---

# csp-form-handling

Un formulario en un Artifact no tiene a dónde enviar. Maneja el submit en script.

## Instrucciones

```jsx
<form onSubmit={(e) => { e.preventDefault(); handleSubmit(e); }}>
  ...
</form>
```

Reglas:
- Nunca uses `action` ni `method` en el form.
- Nunca esperes una respuesta de red del submit.
- Valida en el cliente antes de procesar.
- Si el formulario recopila datos para el modelo vía `complete()`, pásalos como parte del prompt (ver `complete-structured-output`).

## Ver también

- `artifacts-csp-design`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
