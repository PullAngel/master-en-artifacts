# Resultados de EXP-6b: Tarjetas de repaso en la cuenta B

Corrido en parte el 2026-12-16. Procedimiento en `exp-6b-tarjetas-cuenta-b.md`. El registro de evidencia cita estos resultados como E60 a E62, fuente F-EXP6B.

Son observaciones de un experimento propio, en una cuenta y una fecha. No son afirmaciones de Anthropic ni garantías para otras cuentas, planes o fechas.

## Qué llegó

El autor pegó a las 21:23 UTC dos cosas:

- la respuesta del Claude de la cuenta B al pedido 1;
- el registro de la página.

Dijo que ese chat ya no admitía más adjuntos. El pedido 2 (relectura del servidor) no se hizo. El enlace del artifact de la cuenta B no se copia a este repo.

## Pedido 1, en el chat de la cuenta B (F-EXP6B, informe del Claude de esa cuenta)

| Paso | Resultado | Detalle |
|---|---|---|
| 1. Hashes | Aprobado | `index.html` 28432 bytes, `0b61ec75…cdfd2d`; semilla 745 bytes, `d9f49ddf…ffdb3`. Calculados con `sha256sum` sobre los adjuntos; iguales a los esperados |
| 2. Publicar en privado | Aprobado | Artifact nuevo, privado, título "Tarjetas de repaso" |
| 3. Declarar | Aprobado según el informe | Capacidades iguales al manifiesto |
| 4. Leer la declaración | No leída | `read` devolvió los archivos y `capabilities` devolvió la guía del contrato 0.2.110. Ninguna dio error ni la declaración guardada |
| 5. Archivo publicado | Aprobado | 28432 bytes y el sha256 del manifiesto, leído del servidor |
| 5. Reglas de `db` | No leídas | Según el informe, ninguna acción de la herramienta las devuelve |
| 6. Semilla | Aprobado | `mazos/ejemplo`, versión 1, releída con los mismos campos. La primera escritura falló con "File path not allowed: provide an absolute path under /mnt/user-data/outputs/" y funcionó desde una copia verificada en esa carpeta |

Mensajes de chat usados y si apareció un permiso: no informados.

La herramienta de artifacts de ese chat no es la misma que usa la sesión de este repo. Pide archivos bajo `/mnt/user-data/outputs/`, y su `read` y su `capabilities` no devuelven la declaración guardada. Eso explicaría la declaración no leída de EXP-6a (E50) sin que tenga que ver con el plan Free. Es una hipótesis: sin probar.

## Registro de la página (versión 0.2.0, carga 1, tal cual)

| Comprobación | Resultado | Detalle |
|---|---|---|
| validador | aprobado | 7 casos |
| use("db") | aprobado | namespace recibido |
| use("sample") | aprobado | función recibida |
| sample.limits() | aprobado | maxPromptBytes 262144, niveles default/complex/quick/inherit |
| db: escribir, leer y borrar | aprobado | leída igual, después de borrar existe: false |
| db: mazos guardados | aprobado | 2 mazos, ejemplo presente, otros: m362d6e77911a, fromCache false |
| persistencia tras recargar | sin probar | todavía no se guardó un mazo con esta página |
| llamada a Claude (quick) | aprobado | texto recibido, modelTierApplied quick, truncated false, 1129 ms, tarjetas válidas 2, descartadas 0 |

Encabezado: versión 0.2.0, `window.claude` presente, carga actual 1, registro guardado en `db`: sí.

## Estado de cada pregunta

| # | Pregunta | Estado | Evidencia |
|---|---|---|---|
| 1 | Respuesta real de Claude desde la app reconstruida | Aprobado | E61 |
| 2 | Generar y guardar un mazo con texto propio | Probable, sin registro. El segundo mazo tiene un id que solo crea Guardar, pero no hay fila de generar ni de guardar | E62 |
| 3 | Persistencia tras recargar | Sin probar | E62 |
| 4 | Detener con una llamada en curso | Sin probar: no hay filas de Detener | E62 |
| 5 | Publicar, declarar, leer, semilla en Free | Publicar, declarar y semilla aprobados. La declaración y las reglas no se leyeron | E60 |

## Por qué faltan filas

Las filas de generar, guardar, Detener y marcar se anotan solas cuando se aprietan esos botones. El registro llegó con solo la carga 1 y sin ellas, aunque `db` ya tenía un mazo creado por la página. Hay dos explicaciones posibles:

- Se apretó "Empezar registro nuevo" después de guardar. Eso borra el registro y vuelve a la carga 1.
- Al abrir la página, la lectura de `mazos/_registro` no lo trajo, y la primera fila nueva lo pisó.

La primera es uso normal. La segunda sería una falla de la 0.2.0 y obligaría a corregirla.

Para distinguirlas hace falta:

- la respuesta del autor sobre ese botón;
- la relectura del servidor de `mazos/_registro` y de los campos `creado` de los mazos.

## Mínimo para cerrar

1. Abrir otra vez el artifact en la cuenta B y correr la autoprueba. Si el mazo guardado sigue en la lista, en una carga nueva y con `fromCache` falso, se prueba la persistencia.
2. En esa misma carga, apretar Probar Claude y después Probar Detener. Son dos llamadas.
3. Repasar el mazo guardado y marcar una tarjeta con La sabía.
4. Copiar el registro.
5. Pegar el pedido 2 revisado en el chat de la cuenta B, con el registro. No hace falta adjuntar archivos.
6. Responder si se apretó "Empezar registro nuevo".

## Segunda corrida, 2026-12-17 (F-EXP6B-2)

El autor volvió a abrir el artifact de la cuenta B y corrió los pasos del protocolo. Pegó el registro de la página y la respuesta del Claude de la cuenta B al pedido 2. Ese Claude solo leyó: no escribió en `db` ni volvió a crear el artifact. Lo que sigue es de un experimento propio, en una cuenta y dos fechas.

### Registro de la página (versión 0.2.0, carga actual 3, registro guardado en `db`: sí, tal cual)

| Fila | Estado | Detalle | Carga |
|---|---|---|---|
| llamada a Claude (quick) | aprobado | 1622 ms, tarjetas válidas 2, descartadas 0 | 2 |
| generar mazo (sample.json) | aprobado | respondió en 5102 ms, texto de 680 caracteres, tarjetas válidas 6, descartadas 0 | 2 |
| guardar mazo | aprobado | id `m2ada4b866bd8`, 6 tarjetas | 2 |
| Detener: llamada en curso al cortar | aprobado | seguía sin respuesta a los 2633 ms; otra llamada de esta carga había respondido en 1622 ms | 2 |
| Detener: corte en la página | aprobado | rechazó con `cancelled` 1 ms después de `abort()` | 2 |
| Detener: corte en el servidor | no observable | — | 2 |
| validador | aprobado | 7 casos | 3 |
| `use("db")` y `use("sample")` | aprobado | — | 3 |
| sample.limits() | aprobado | 262144 bytes, niveles `default`, `complex`, `quick` e `inherit` | 3 |
| db: escribir, leer y borrar | aprobado | — | 3 |
| db: mazos guardados | aprobado | 3 mazos, ejemplo presente, otros: `m2ada4b866bd8` `m362d6e77911a`, fromCache false | 3 |
| persistencia tras recargar | aprobado | mazo `m2ada4b866bd8` guardado en la carga 2: presente en la carga 3, fromCache false | 3 |
| actualizar progreso (update) | aprobado | mazo `m2ada4b866bd8`, sabidas [0, 3] | 3 |

El texto de 680 caracteres tiene el largo exacto del texto de estudio sugerido en el protocolo; el registro no guarda el texto, así que no se puede confirmar que sea el mismo.

### Relectura del servidor (pedido 2, Claude de la cuenta B)

| Documento | Lo que devolvió |
|---|---|
| `mazos/ejemplo` | versión "0.1.0", 3 tarjetas, `sabidas` vacío, última escritura 2026-12-16T20:05:39Z |
| `mazos/m2ada4b866bd8` | versión "0.2.0", `creado` 2026-12-17T16:41:53.180Z, 6 tarjetas, `sabidas` [0, 3], última escritura 2026-12-17T17:15:05Z |
| `mazos/m362d6e77911a` | versión "0.2.0", `creado` 2026-12-16T21:21:38.380Z, 6 tarjetas, `sabidas` vacío, última escritura 2026-12-16T21:21:38Z |
| `mazos/_registro` | formato `moa-tarjetas-registro/1`, versión "0.2.0", `cargas` 3, último guardado en la carga 2 (`m2ada4b866bd8`, 6 tarjetas), 14 filas iguales a las del registro pegado (6 de la carga 2 y 8 de la carga 3) |
| `mazos/_autoprueba` | no existe, como debe quedar |
| Declaración y reglas de `db` | no se pudieron leer: la acción `capabilities` de ese chat devuelve la guía del contrato 0.2.110, no la declaración del artifact |

Las fechas de última escritura salieron de una consulta aparte, porque el listado no las trae.

### Qué cambia respecto de la primera corrida

- El registro sobrevivió a dos recargas: pasó de `cargas` 1 a 3 y conservó las filas. Como cada fila se guarda por nombre, una fila nueva reemplaza a la vieja del mismo nombre; por eso no quedan filas de la carga 1.
- La explicación de E62 de que la página pisara el registro al abrir no se repitió. Lo más probable es que el 2026-12-16 se apretó "Empezar registro nuevo"; el autor no lo confirmó, así que queda sin confirmar.
- El mazo `m362d6e77911a` confirma que el 2026-12-16 sí se generó y guardó un mazo, y que sigue al día siguiente.

### Estado de cada pregunta, al cierre

| # | Pregunta | Estado | Tipo | Evidencia |
|---|---|---|---|---|
| 1 | Respuesta real de Claude desde la app reconstruida | Aprobado, dos veces (1129 y 1622 ms) | real en claude.ai, cuenta B | E61, E63 |
| 2 | Generar y guardar un mazo con texto pegado | Aprobado: 6 de 6 válidas, guardado y releído | real en claude.ai, cuenta B | E63 |
| 3 | Persistencia tras recargar | Aprobado en la página y en el servidor; también al día siguiente | real en claude.ai, cuenta B | E64 |
| 4 | Detener con una llamada en curso | Aprobado en la página. En el servidor, no observable | real en claude.ai, cuenta B | E65 |
| 5 | Publicar, declarar, leer, semilla en Free | Publicar, declarar y semilla aprobados. La declaración y las reglas no se leyeron, dos veces, por la herramienta del chat | real en claude.ai, cuenta B | E60, E66 |
| — | Actualizar un mazo (La sabía) | Aprobado en la página y en el servidor | real en claude.ai, cuenta B | E66 |

EXP-6b queda cerrado con dos límites: leer la declaración y las reglas desde un chat normal de la cuenta B, y saber si el servidor deja de trabajar al cortar una llamada (E45). Ninguno de los dos se puede resolver con otra corrida igual.

Actualización del 2026-12-17, 17:24 UTC (F-EXP6B-3, E67): el autor confirmó que el 2026-12-16 apretó "Empezar registro nuevo". Eso explica el hueco de la carga 1; la 0.2.0 no pierde el registro al abrir.
