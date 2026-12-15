---
name: artifacts-storage-shared
description: Usa window.storage en un Artifact con el ámbito correcto (shared true o false), respetando sus límites de clave y valor y las advertencias de visibilidad. Úsala cada vez que un Artifact deba guardar datos del espectador o datos visibles para todos.
---

# artifacts-storage-shared

Elige el ámbito de `window.storage` (`shared: true` vs `shared: false`) y respeta sus límites.

## Instrucciones

`window.storage` expone `get`, `set`, `delete` y `list`. Cada operación acepta un parámetro booleano `shared`.

- Usa `shared: false` (por defecto) para datos personales del espectador: borradores, preferencias, un CV propio, un diario privado.
- Usa `shared: true` SOLO cuando el usuario pida explícitamente que los datos sean visibles para todos los espectadores del Artifact (leaderboards, trackers colaborativos, recetas públicas, notas compartidas).
- Cuando uses `shared: true`, muestra en la UI una advertencia visible: "Estos datos son visibles para todos los usuarios de este Artifact."
- Claves: menos de 200 caracteres, sin espacios, barras ni comillas. Usa claves jerárquicas `table_name:record_id` (ej. `todos:todo_1`).
- Valores: menos de 5 MB por clave. Para datos que se actualizan juntos, combínalos en una sola operación `set`/update en lugar de múltiples llamadas secuenciales.
- Envuelve siempre las llamadas en `try/catch`. Si storage falla, renderiza bien sin él y no bloquees la funcionalidad principal.
- Asume last-write-wins en actualizaciones concurrentes: no lo uses como base de datos transaccional ni para estado que deba durar más allá de la conversación.

## Combinaciones

- Con `artifacts-versioning`: persistir estado entre ediciones.
- Con `cvflow-haiku-pipeline`: guardar el CV normalizado con `shared: false`, y una versión pública solo si el usuario lo pide.

## Cuándo no usarla

- Para datos que deben persistir en otro dispositivo del mismo usuario: storage es local al navegador o conversación.
- Para datos sensibles en `shared: true` sin consentimiento explícito.
- Como sustituto de un backend cuando necesitas consistencia fuerte.

## Patrones fusionados (de los bloques B1 y B2)

Datos privados del espectador, con respaldo si storage falla:
```js
try {
  const raw = await window.storage.get('cv:base:current');
  if (raw) setBase(JSON.parse(raw));
} catch (e) { /* render sin base guardada */ }

try {
  await window.storage.set('cv:base:current', JSON.stringify(base));
} catch (e) { /* advertir que no se pudo guardar */ }
```

Lista compartida (leaderboard), con visibilidad explícita:
```js
async function addScore(name, score) {
  try {
    const raw = await window.storage.get('leaderboard:scores', true);
    const scores = raw ? JSON.parse(raw) : [];
    scores.push({ name, score, ts: Date.now() });
    scores.sort((a, b) => b.score - a.score);
    await window.storage.set('leaderboard:scores', JSON.stringify(scores.slice(0, 100)), true);
  } catch (e) {
    setError('No se pudo guardar el score');
  }
}
```

- Para contadores o listas compartidas usa read-modify-write y acepta que puede haber pérdidas bajo concurrencia.
- Combina en una sola operación `set` los datos que se actualizan juntos.
- Nunca uses `shared: true` para CV, diario o notas privadas sin confirmación explícita de qué será visible.

Deuda pendiente: esta skill fusiona borradores en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior) antes de darla por buena.
