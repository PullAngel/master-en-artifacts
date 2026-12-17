# Resultados de EXP-6a: MOA Portable Probe en las cuentas A y B

Corrido el 2026-12-16. Protocolo en `evidencia/registro.md` (Procedimiento de EXP-6) y en `exp-6-paquete-probe/LEEME.md`. Este archivo es el registro detallado; el registro de evidencia resume y cita estos resultados como E48 a E52.

Son observaciones de un experimento propio, en dos cuentas y una fecha. No son afirmaciones de Anthropic ni garantías para otras cuentas, planes, superficies o fechas.

## Qué se probó

| Dato | Valor |
|---|---|
| Paquete | `evidencia/experimentos/exp-6-paquete-probe/`, commit `b978053` de la rama `v2/paso-1-base` |
| `index.html` | 22767 bytes, sha256 `51e426f5ab437bdceeb721446c61bb33a36c29b60aa799fe89d6f556f5eed7f7` (el del manifiesto) |
| `manifiesto.json` | 940 bytes, sha256 `c7ae6d9bc37a273a8188301762bc0834d965e468a310e2051bd31334962a4d24` |
| Capacidades del manifiesto | `db` con la regla `probe` (read `owner`, write `owner`) y `sample` vacío |
| Código del Probe | Sin cambios desde `b978053`. Este cierre no modifica el paquete ni vuelve a publicar nada |

## Fuentes de cada dato

| Fuente | Qué cubre | Cómo se obtuvo |
|---|---|---|
| F-EXP6A-A | Etapa 1 en la cuenta A | La sesión de Claude que hizo la reconstrucción anotó cada resultado de herramienta en el momento (canal de Claude Duet del autor, 2026-12-16, de 15:59 a 16:06 UTC) |
| F-EXP6A-R | Etapas 2 a 4 en A y etapas 1 a 4 en B | Reporte escrito del autor, 2026-12-16 17:38 UTC, con el veredicto por etapa y los valores que mostró el Probe. El registro en Markdown que arma el Probe no está en el repo |

## Cuenta A (control)

Cuenta del autor, de pago (el plan exacto no quedó registrado).

| Etapa | Resultado | Fuente |
|---|---|---|
| 1. Reconstrucción y publicación | Aprobada | F-EXP6A-A, veredicto del autor |
| 2. Funcionamiento local | Aprobada | F-EXP6A-R |
| 3. Persistencia | Aprobada | F-EXP6A-R |
| 4. Claude | Parcial: `use("sample")` disponible y `limits()` respondió, pero la llamada rechazó con `rate_limited` y `reason: "usage_limit"` | F-EXP6A-R |

**Detalle de la etapa 1 (F-EXP6A-A):**

- Hash calculado con `sha256sum` sobre el archivo descargado del commit `b978053`: igual al del manifiesto.
- Un primer intento de publicar falló antes de publicar porque el archivo estaba bajo `/tmp`. La herramienta respondió que los archivos bajo `/tmp` no se adjuntan y que `publish_files` no se llamó. Se movió el archivo y se publicó una sola vez, sin cambios en `index.html`.
- Declaración enviada con `declare_capabilities` sobre esa versión, sin errores. La herramienta informó contrato 0.2.110.
- Declarar creó una versión nueva con el mismo contenido: el historial muestra dos versiones aunque se publicó una sola vez.
- Declaración leída con `read_declaration`: igual al campo `capacidades` del manifiesto. El artifact quedó privado (solo el dueño) y no se escribió nada en `db` desde la sesión.
- El slug, el enlace y los ids de versión no se copian a este repo (regla de ids privados de `docs/historico/plan-publicacion-investigacion.md`). Están en el registro del canal donde se corrió.

**Desvíos de método respecto del LEEME, anotados por trazabilidad:**

- Se corrió en un canal de Claude Duet y no en un chat nuevo fuera de cualquier proyecto.
- Los archivos llegaron como enlaces al commit `b978053` en GitHub, no como adjuntos. El hash se calculó sobre el archivo descargado, no sobre una copia escrita a mano.
- Hicieron falta dos mensajes del autor: la sesión se reinició después de declarar y el segundo mensaje pidió completar la lectura. Dentro del presupuesto de tres.

El autor dio la etapa 1 por aprobada. Estos desvíos no cambian el hash verificado ni la declaración leída, pero hacen que A no sea una réplica exacta del método que siguió B.

**Sobre el rechazo de la etapa 4:** según el contrato observado, `reason: "usage_limit"` indica el límite de uso de la persona (ver `skills/moa-motor-claude/references/api-sample.md`). La causa concreta en la cuenta A no se verificó. El rechazo no dice nada sobre si la copia reconstruida puede usar `sample`: la función estaba disponible y `limits()` respondió.

## Cuenta B (Free)

Cuenta nueva, Free, sin tarjeta de crédito, sin pertenencia a la organización de la cuenta A, usada desde un navegador en modo incógnito (F-EXP6A-R). Recibió los dos archivos del paquete descargados del commit `b978053`, byte a byte iguales a los del repo (mismos sha256 de la tabla de arriba). Por la secuencia del canal, la corrida fue entre las 17:09 y las 17:38 UTC.

| Etapa | Resultado | Fuente |
|---|---|---|
| 1. Reconstrucción y publicación | Parcial: hash correcto, publicación exitosa y declaración enviada sin errores; la declaración guardada no se pudo recuperar para compararla con el manifiesto | F-EXP6A-R |
| 2. Funcionamiento local | Aprobada | F-EXP6A-R |
| 3. Persistencia | Aprobada | F-EXP6A-R |
| 4. Claude | Aprobada: `use("sample")` disponible, `limits()` respondió y una llamada real devolvió `listo`, con `modelTierApplied: "quick"` y `truncated: false`, en 749 ms | F-EXP6A-R |

La llamada del Probe pide `modelTier: "quick"`, así que `quick` es el nivel pedido, no una rebaja.

## Tres niveles por cuenta

Declaración enviada, declaración leída y capacidades verificadas funcionalmente son tres cosas distintas. Una no reemplaza a la otra.

| Nivel | Cuenta A | Cuenta B |
|---|---|---|
| Declaración enviada | Sí, sin errores; contrato 0.2.110 informado por la herramienta | Sí, sin errores. Contrato no registrado |
| Declaración leída | Sí, igual al manifiesto | No se pudo recuperar. Mensaje exacto no registrado |
| `db` verificado en la página | Sí: lectura, Guardar y valor de control tras recargar y reabrir (etapa 3) | Sí, igual que en A |
| `sample` verificado en la página | No del todo: disponible y `limits()` respondió; la llamada rechazó por límite de uso | Sí: una llamada real respondió |

En B, que la declaración no se haya podido leer no invalida las pruebas funcionales. Que `db` y `sample` respondieran en la página es evidencia propia de que esas capacidades funcionaron para la cuenta dueña de la copia. Lo que no queda verificado en B es que la declaración guardada sea idéntica a la del manifiesto, incluida la regla `probe` con `owner` y `owner`: la etapa 3 muestra que la cuenta dueña pudo leer y escribir, no qué pasaría con otra persona.

## Conclusiones

1. **La reconstrucción independiente funcionó en un caso fuera de la cuenta del autor.** Una cuenta Free nueva, sin relación con la organización de A, publicó su propia copia desde el paquete y usó `db` y `sample` como dueña. Es la primera evidencia de runtime para la fila de reconstrucción independiente de la tabla de mecanismos. Vale para esa cuenta y esa fecha; no es una garantía para todas las cuentas Free.
2. **El paquete y el método de un solo pedido bastaron en B para publicar y declarar.** En A el método tuvo desvíos (canal, enlaces en lugar de adjuntos, dos mensajes).
3. **Leer la declaración puede no estar disponible** en la superficie de quien reconstruye. Por eso la validación de un paquete separa declaración enviada, declaración leída y prueba funcional, y no da por fallida la prueba funcional cuando falta la lectura.
4. **`limits()` respondiendo no garantiza que una llamada vaya a responder.** En A, `limits()` respondió y la llamada rechazó por límite de uso.
5. **El contrato 0.2.110 es contexto, no una regla general.** Se observó en la cuenta A el 2026-12-16. En B no se registró el contrato.

## Qué cierra y qué no

| Id | Antes | Después de EXP-6a |
|---|---|---|
| E45 (cancelar `sample` con `signal`) | Contrato, sin probar | Sigue sin probar: no se reportó el uso de Detener |
| E46 (`limits()` local, no gasta ni pregunta) | Contrato, sin probar | `limits()` respondió en A y B. Si gastó uso o mostró un diálogo no se registró |
| E47 (`db`: leer no escribe, regla de prefijo) | Contrato, sin probar | Lectura, escritura de Guardar y persistencia tras recargar y reabrir funcionaron para la cuenta dueña en A y B. Que leer no cree el almacén y que la regla bloquee a otras personas no se probó |
| Fila de reconstrucción independiente | Sin probar | Un caso corrido con `db` y `sample` funcionales (B) |
| E19 y EXP-1 (uso por alguien que no es dueño) | Sin probar | Sin cambios: EXP-6a no comparte el artifact con nadie |

## Datos que no se registraron

- Cantidad de mensajes que usó B para construir y publicar.
- El mensaje exacto con el que falló la lectura de la declaración en B, y qué herramienta se usó.
- Contrato informado en B.
- Si apareció un diálogo de permiso en `sample`, y en qué momento, en A y en B.
- Si se probó Detener.
- Consumo de construcción y de uso por separado.
- El registro en Markdown que arma el Probe en cada cuenta.

Si aparecen, se agregan acá con su fecha, sin cambiar lo anterior.

## Tipo de prueba de cada resultado

| Resultado | Tipo (ver `docs/entorno-y-pruebas.md`) |
|---|---|
| Etapa 1 de A | Real en claude.ai, hecha por una sesión de Claude en la cuenta A |
| Etapas 2 a 4 de A | Real en claude.ai, hecha por una persona en la página |
| Etapas 1 a 4 de B | Otra cuenta, hecha por una persona |
| Relectura de A (abajo) | Real en claude.ai, solo lectura |
| Validadores y simulación del paquete | Estática y simulación; no cuentan como resultado de EXP-6a |

## Relectura de la copia de A (2026-12-16, hacia las 17:45 UTC)

Agregado después del cierre, sin cambiar lo anterior. Fuente F-EXP6A-L, afirmación E53. Una sesión de Claude en la cuenta A leyó la copia con el servidor de artifacts, sin escribir nada:

| Herramienta | Resultado |
|---|---|
| `read_declaration` | `db` con la regla `probe` (`owner`, `owner`) y `sample` vacío; contrato 0.2.110; solo el dueño la ve |
| `list_files` | `index.html`, 22767 bytes, sha256 `51e426f5ab437bdceeb721446c61bb33a36c29b60aa799fe89d6f556f5eed7f7` |
| `db_rules_get` | La misma regla, tal como se declaró |
| `db_list` en `probe` | Un documento, `registro`, escrito a las 16:57:39 UTC, formato `moa-probe/1`, con valor de control y hora. Los resultados por etapa guardados en él dicen "no corrida": se apretó Guardar antes de marcar la lista |

Corrobora desde el servidor que Guardar escribió en `db` en la cuenta A. No dice nada sobre la recarga ni sobre la cuenta B, cuya copia esta sesión no puede leer.
