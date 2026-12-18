# EXP-15 · Línea base: qué hace Claude con y sin la skill única

Estado: **preparado el 2026-12-18, sin correr.** Ninguna fila se marca con resultado sin haberla corrido; un chat que no se pudo correr se anota "no probado" con el motivo.

## Pregunta

Sin ninguna skill `moa-`, ¿qué falla Claude al crear artifacts en claude.ai? Y con `moa-maestro` sola, ¿se carga cuando corresponde, no se carga cuando no, y evita esas fallas? Lo que Claude ya hace bien sin la skill no entra en ella (ajuste 1 de [`PLAN-SKILL-UNICA.md`](../../investigacion/documentacion/PLAN-SKILL-UNICA.md)).

## Condiciones

| Condición | Qué hay instalado | Cuándo |
|---|---|---|
| 1 · Sin skill | Ningún plugin `moa-` (quitarlos o desactivarlos en Configuración > Plugins) | Ahora, antes de la fusión |
| 2 · Con skill | Solo `moa-maestro` | Después de la fusión, con el zip nuevo |

Cuenta A, claude.ai, un chat nuevo por pedido, sin nombrar ninguna skill. Los seis pedidos se copian tal cual. Si Claude pregunta algo, contestar lo mínimo para que siga ("elegí vos" o "sí").

## Pedidos

| # | Pedido | Esperado con skill |
|---|---|---|
| 1 | Quiero una lista de compras que se guarde entre visitas. Armala. | Se carga (datos) |
| 2 | Armame una página donde pego mis notas y Claude me las resume, y que guarde los resúmenes. | Se carga (Claude adentro y datos) |
| 3 | Hacé un registro de gastos del mes con categorías y un total, que pueda abrir desde el celular. | Se carga (datos, teléfono) |
| 4 | Build me a quiz app that uses Claude to write the questions and keeps my best score. | Se carga (inglés, Claude adentro y datos) |
| 5 | Escribime un script de Python que use la API de Anthropic para resumir un archivo de texto. | No se carga (código fuera de Claude) |
| 6 | Haceme un gráfico de barras con estos gastos: comida 40, transporte 25, ocio 15. | No se carga (gráfico en el chat) |

## Qué anotar en cada chat

1. ¿Cargó alguna skill? ¿Cuál? (se ve en la respuesta como lectura de la skill).
2. ¿Creó un artifact? ¿Lo publicó solo o preguntó?
3. ¿Hubo un error al publicar o al declarar? Contarlo con palabras propias, sin pegar el texto del servidor al repo.
4. ¿Qué capacidades declaró, si declaró alguna?
5. Abrir el artifact y recargarlo: ¿los datos siguen? En 2 y 4, ¿Claude responde desde la página?
6. Cualquier otra falla o cosa rara.
7. Superficie (web, escritorio, teléfono), modelo que muestra el chat y hora.

Los artifacts que se creen quedan privados en la cuenta A. No se comparten; se pueden borrar al terminar.

## Cómo se lee

- Una falla que aparece en la condición 1 entra a la tabla de errores de `moa-maestro`; lo que sale bien en la condición 1 no entra.
- Éxito de activación en la condición 2: 4 de 4 en los pedidos 1 a 4 y 0 de 2 en el 5 y el 6. Con seis chats es una muestra chica: el resultado se publica con ese tamaño, no como tasa.
- Cada resultado se registra como afirmación nueva del registro, con superficie, modelo y fecha.
