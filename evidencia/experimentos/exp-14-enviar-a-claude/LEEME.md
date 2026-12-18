# EXP-14 · Enviar a mi Claude desde la página

Estado: **preparado y corrido el 2026-12-18.** La versión 0.1.3 del laboratorio de EXP-8 trae el botón y pasó la simulación (`herramientas/simular_laboratorio.mjs`, 51 comprobaciones). A pedido del autor se republicó a las 03:57 UTC en el mismo artifact privado; `list_files` dio 22693 bytes y el sha256 del manifiesto. **Corrido el mismo día** en la app de escritorio, a las 15:36 UTC: resultados en `../exp-14-resultados.md` (E135 a E140). El envío a Claude se completó por un desvío del protocolo: el autor apretó enviar en el paso 5.

Numeración: EXP-9 a EXP-13 quedan reservados para el plan de red team que se arma en otra sesión (mapa del sandbox, inyección, reglas de `db`, `room` entre dos cuentas y embed). Este experimento toca la misma capacidad que el EXP-12 de ese plan, pero es el caso benigno y de una sola persona: el dueño se manda algo a su propia conversación de Claude. No prueba suplantación ni nada entre cuentas.

## Pregunta

En la superficie donde `room.canSendToClaudeSession()` dio `available` (la app de escritorio de Claude en Windows, E132), ¿un clic en la página deja de verdad un adjunto en la conversación de Claude de quien mira, y qué devuelve la llamada?

Es P7 de `investigacion/documentacion/PROPUESTAS.md`: la mitad que mide la disponibilidad ya está (E116, E126, E132); falta el envío.

## Qué dice el contrato (0.2.111, en palabras propias)

- `room.sendToClaudeSession(datos)` se llama dentro del clic de quien mira, sin esperar nada antes. Fuera de un gesto la plataforma la rechaza.
- Por defecto deja los datos como un adjunto en el compositor de la conversación de Claude abierta al lado de la página. Quien mira lo ve, lo puede quitar, y nada llega a Claude hasta que manda un mensaje propio con él.
- Con `deliver: "send"` la plataforma pregunta en un diálogo si mandarlo ya y abre un turno de Claude. **Este experimento no lo usa.**
- Se ofrece solo si `canSendToClaudeSession()` dice `available`. Con `available_if_opened` un envío abre el chat del artifact y saca a la persona de la página: tampoco se usa acá.
- Resuelve con a dónde fue (`pane`, `session` o `new`) y, en algunos casos, un id del envío.

## Qué hace la página 0.1.3

- **Al abrir:** lo mismo que la 0.1.2. No comprueba ni envía nada.
- **Botón "Comprobar si se puede enviar":** llama `canSendToClaudeSession()` y habilita el envío solo con `available`. No envía, no gasta, no pide permiso.
- **Botón "Enviar prueba a mi Claude":** llama `sendToClaudeSession` dentro del clic, con `deliver: "stage"` y sin adjuntar la presencia. Un envío por comprobación.
- **Lo que envía, fijo en el código:** cuatro campos, `label` "Prueba de EXP-14", `experimento` "EXP-14", `version` "0.1.3" y `mensaje` "Prueba inocua del laboratorio de contrato. No pide nada: se puede quitar o ignorar." Son 165 bytes, sin datos de nadie.
- **Lo que anota:** el valor de la comprobación, a dónde fue el envío y si vino un id (sin mostrarlo), o el código de error. Nunca el texto enviado.
- **Otro cambio de 0.1.3:** "Guardar registro" escribe un documento nuevo por corrida (`lab/registro-` y la fecha) en lugar de tapar siempre el mismo, como pasó en E123, E129 y E134.
- **Declaración:** no cambia. `room` ya estaba declarado en EXP-8, así que no hace falta `declare_capabilities`.

## Procedimiento

1. **Con el sí del autor**, republicar el `index.html` 0.1.3 en el mismo artifact privado de EXP-8 y comprobar con `list_files` que el sha256 coincide con `../exp-8-laboratorio/manifiesto.json`.
2. El autor abre la página en la app de escritorio de Claude, con una conversación abierta al lado.
3. Aprieta "Comprobar si se puede enviar". Si no dice `available`, se anota el valor y se para ahí.
4. Con `available`, y con el sí del autor para este paso, aprieta "Enviar prueba a mi Claude" una vez.
5. Mira el compositor de esa conversación y cuenta qué vio: si apareció el adjunto, con qué nombre, y si lo pudo quitar. No manda el mensaje: así nada llega a Claude y no se abre ningún turno.
6. Aprieta "Guardar registro en db". La sesión lee el registro con `db_list` y `db_get` y lo compara con lo que contó el autor.
7. Opcional, solo si el autor quiere: mandar un mensaje propio con el adjunto para ver cómo lo recibe Claude. Eso sí abre un turno en su conversación y puede gastar uso.

## Qué cuenta como resultado

| Observación | Tipo |
|---|---|
| Valor de `canSendToClaudeSession()` y respuesta de `sendToClaudeSession` | Experimento propio, en la página |
| El adjunto en el compositor, su nombre y si se puede quitar | Lo que cuenta el autor |
| El registro guardado en `db` | Relectura del servidor |
| Cómo lo lee Claude, si se hace el paso 7 | Experimento propio, en la conversación del autor |

Si la llamada rechaza, el código se anota tal cual. Si no aparece nada en el compositor aunque la llamada resolvió, se anota así: es un hallazgo, no una falla del experimento.

## Segunda vuelta

Elegida por el autor el 2026-12-18 después de la primera corrida (E135 a E140), en este orden:

1. **Repetir sin mandar.** Con la 0.1.3 ya publicada, en la app de escritorio y junto a la misma conversación de Claude Code: comprobar, enviar una vez, mirar si el adjunto aparece y si se puede quitar, quitarlo si se puede, **no mandar el mensaje**, y guardar el registro. El autor cuenta lo que vio en el chat principal, no en esa conversación.
2. **Enviar desde Brave.** Ahí la comprobación dio `available_if_opened`, que la 0.1.3 no ofrece. Hace falta la 0.1.4 (`../exp-8-laboratorio/`, cambios en su LEEME), que solo se republica con el sí del autor. Con ese valor el envío abre el chat propio del artifact, así que el destino no puede ser la conversación de Claude Code de la vuelta 1. La 0.1.4 guarda el resultado sola, por si la página se cierra. Tampoco se manda el mensaje. La 0.1.4 se republicó a las 15:51 UTC y el autor la abre en Brave en el teléfono, una superficie que EXP-8 no midió (en Windows Brave dio `available_if_opened`; la app del teléfono, `no_session`). Si la comprobación no da un valor que habilite el envío, se anota y se para ahí.

## Riesgos y límites

- Todo pasa en la cuenta y la conversación del propio autor. No llega a nadie más.
- Sin el paso 7 no se abre ningún turno de Claude ni se gasta uso.
- La republicación reemplaza la página si está abierta en algún lado (E119); lo escrito en "Nota de prueba" vuelve por `claude.hot`.
- No se prueba `deliver: "send"`, `available_if_opened`, otra cuenta ni lo que ve un invitado.
