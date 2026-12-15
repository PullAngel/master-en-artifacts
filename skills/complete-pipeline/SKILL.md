---
name: complete-pipeline
description: Orquesta varias llamadas en secuencia a window.claude.complete() donde cada etapa recibe la salida validada de la anterior, con progreso visible y checkpoints. Úsala para flujos de N etapas dentro de un Artifact.
---

# complete-pipeline

Pipeline de N etapas, cada una una llamada a `complete()`.

## Instrucciones

```js
async function pipeline(input) {
  // Etapa 1: parseo
  const parsed = await window.claude.complete(
    `Parsea esta entrada y devuelve JSON estricto con {keywords: string[], idioma: string}.
     <<<USER_INPUT>>>${input}<<<END_USER_INPUT>>>`
  );
  const stage1 = JSON.parse(parsed);

  // Etapa 2: enriquecimiento
  const enriched = await window.claude.complete(
    `Dada esta lista de keywords: ${JSON.stringify(stage1.keywords)},
     genera 3 sinónimos por keyword. Devuelve JSON estricto:
     {pairs: [{original: string, synonym: string}]}.`
  );
  const stage2 = JSON.parse(enriched);

  // Etapa 3: síntesis
  const final = await window.claude.complete(
    `Con estos datos: ${JSON.stringify({stage1, stage2})}, escribe un párrafo que los integre en español.`
  );
  return { stage1, stage2, final };
}
```

Reglas:
- Valida el shape en cada etapa antes de pasar a la siguiente.
- Si una etapa falla, detén el pipeline y muestra en qué etapa falló.
- Persiste el estado intermedio en `window.storage` con `shared: false` para reanudar tras un error (checkpoint: no re-ejecutar etapas ya válidas).
- Muestra progreso al usuario (Etapa 1/3, 2/3, 3/3).
- Cada etapa es una llamada facturada al espectador: sé económico en cada prompt.

## Ver también

- `cvflow-haiku-pipeline` (caso real de pipeline de tres etapas), `artifacts-complete-hardening`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
