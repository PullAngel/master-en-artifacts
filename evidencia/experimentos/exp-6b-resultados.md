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
