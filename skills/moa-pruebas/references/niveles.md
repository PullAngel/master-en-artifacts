# Niveles de prueba y cómo informar

Revisado: 2026-12-16. Ids: `evidencia/registro.md` del repo.

## Cinco tipos de prueba

Cada resultado dice de cuál de estos tipos es. Uno no reemplaza a otro.

| Tipo | Qué es | Qué no prueba |
|---|---|---|
| Estática | Leer los archivos sin ejecutar la página | Que algo funcione |
| Entorno | Código que corre en la máquina de trabajo, como un validador o un script | Nada de claude.ai |
| Simulación | La página corre con un `window.claude` falso que imita el contrato | Cómo responde la plataforma |
| Real en claude.ai | Herramientas del servidor de artifacts, o la página abierta, en la cuenta de la sesión | Otras cuentas, planes o fechas |
| Otra cuenta o una persona | Una cuenta independiente, o alguien que abre la página y aprieta botones | Más allá de ese caso |

Una sesión de Claude no es una cuenta independiente: lo que corre con el servidor de artifacts de la sesión corre en la cuenta de quien la abrió.

## Revisión estática antes de publicar

- Documento completo con `<!DOCTYPE html>`, `<title>` y `claude:search` (`moa-plataforma-paginas`).
- Ningún recurso ni `fetch` fuera de la CSP.
- Nada de `alert`, `confirm`, `prompt` ni `print`.
- Lo que llega de `db`, Claude u otras personas se pone con `textContent`, nunca con `innerHTML`.
- Cada `claude.use()` tiene su camino para `null`.
- La página dibuja antes de que resuelva ningún `claude.use()`: nada de `await` de un namespace antes del primer dibujo. En la app de escritorio resolvieron a los 4,7 s (E131).
- Ninguna escritura en `db` ni llamada a Claude al cargar.
- Cada llamada a `sample` lleva un `AbortController` nuevo y ningún reintento automático.
- Los datos iniciales están en archivos aparte para escribir después de publicar, no en el código.
- La declaración pide solo las capacidades que el código usa.
- Si la página tiene campos para escribir, los repone cuando llega una versión nueva (`claude.hot`, según la guía de publicación del servidor). Sin eso, publicar o declarar mientras alguien la tiene abierta borra lo que escribió. Probado en el teléfono: la página abierta se reemplazó sola al republicar y `hot.snapshot` pasó la nota a la versión nueva (E119).

## Cómo informar

Una tabla, una fila por cosa probada:

| Qué | Resultado | Tipo de prueba | Dónde | Evidencia |
|---|---|---|---|---|
| Ejemplo: guardar un mazo | Aprobado | Real en claude.ai, en la página | Cuenta del dueño, plan, fecha | Registro de la autoprueba |

- "Aprobado" solo si se vio el resultado esperado. "Parcial" si respondió pero no del todo, por ejemplo `rate_limited`. "Fallido" con el mensaje exacto. "Sin probar" con el motivo.
- Si no hubo prueba en la página, di "publicado, sin prueba funcional".
- Lo que la persona contó y lo que leíste en el servidor van en filas distintas. Cuando coinciden, dilo: es la evidencia más fuerte que tienes (E53).
