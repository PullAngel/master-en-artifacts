---
name: storage-hierarchy
description: Modela datos de un Artifact en window.storage con claves jerárquicas tipo tabla:id, listados por prefijo y actualizaciones de un registro en una sola operación. Úsala cuando el Artifact guarde varios registros del mismo tipo.
---

# storage-hierarchy

Claves jerárquicas para modelar datos en `window.storage`.

## Instrucciones

Patrón: `table_name:record_id`. Ejemplos: `todos:todo_1`, `recetas:receta_pasta`, `cv:perfil_backend`, `sesiones:2026-12-15`.

Listar registros de una tabla:
```js
const keys = await window.storage.list('todos:', false);
```

Actualizar un registro:
```js
const raw = await window.storage.get('todos:todo_1');
const todo = JSON.parse(raw);
todo.done = true;
await window.storage.set('todos:todo_1', JSON.stringify(todo));
```

Reglas:
- No anides más de 2 niveles en la clave: `table:id` basta.
- No uses caracteres especiales en las claves.
- Los campos que se actualizan juntos van en una sola operación `set`, no en varios.

## Ver también

- `artifacts-storage-shared` (versión integrada, ámbito y límites).

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
