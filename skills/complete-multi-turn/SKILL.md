---
name: complete-multi-turn
description: Mantiene una conversación multi-turno con window.claude.complete(), que no recuerda turnos previos, serializando el historial en cada llamada y limitándolo en tamaño. Úsala para chats o asistentes dentro de un Artifact.
---

# complete-multi-turn

`complete()` es stateless: no recuerda llamadas previas. El historial debe viajar en cada prompt.

## Instrucciones

Estructura del historial:
```js
const history = [
  { role: "user", content: "..." },
  { role: "assistant", content: "..." },
  { role: "user", content: "..." }
];
```

Prompt efectivo:
```js
const prompt = `
Historial de conversación (JSON):
${JSON.stringify(history)}

Turno actual del usuario:
<<<USER_INPUT>>>${userMessage}<<<END_USER_INPUT>>>

Responde al turno actual, manteniendo coherencia con el historial.
`;
const respuesta = await window.claude.complete(prompt);
history.push({ role: "user", content: userMessage });
history.push({ role: "assistant", content: respuesta });
```

Reglas:
- Limita el historial a los últimos N turnos (por ejemplo, 10) para no exceder el contexto ni inflar el costo.
- Persiste el historial en `window.storage` con `shared: false` si debe sobrevivir entre sesiones del mismo espectador.
- No incluyas en el historial datos que no quieras enviar al modelo.

## Ver también

- `artifacts-complete-hardening` (multi-turno), `artifacts-storage-shared`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
