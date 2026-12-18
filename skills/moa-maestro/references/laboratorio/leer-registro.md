# Leer el registro y decidir

Revisado: 2026-12-18. Los ejemplos son de EXP-8 en la cuenta A (E112 a E134). Ids: `evidencia/registro.md` del repo.

## Leerlo

1. `db_list` de la colección del registro, por ejemplo `lab`, y `db_get` de cada documento. Si la persona pegó el registro en el chat, sirve igual; di de dónde salió.
2. Agrupa por superficie. Una sonda abierta en tres lugares son tres registros, no uno.
3. Si un documento se repite con versiones crecientes, cada corrida tapó la anterior: lo que no esté en el chat se perdió (E123, E129, E134).

## El oráculo de tiempo del `null`

Un `null` de `use()` no dice por qué. El contrato lo hace indistinguible a propósito: no servido, no concedido o no cargó. Pero en EXP-8 el tiempo sí separó dos clases en seis cargas y cuatro superficies (E113, E121, E125, E131, E138, E145):

| Clase | Tiempo | Qué quiere decir |
|---|---|---|
| Nombre que la plataforma no conoce (`speech`, inventados) | 5 ms o menos, antes de `DOMContentLoaded` | El runtime lo descarta sin preguntar |
| Capacidad conocida que da `null` (no declarada, o declarada sin soporte en esa superficie) | Igual que los namespaces que sí llegan | La plataforma preguntó y no la dio |

Úsalo para diagnosticar, no como contrato: es un comportamiento observado, no prometido. Si tus testigos inventados no dan `null` rápido, el oráculo no vale en esa carga.

## Qué dio cada superficie en EXP-8

La misma página, la misma cuenta, tres lugares (E113, E116, E124 a E126, E130 a E132, E135, E138):

| Medición | App del teléfono | Brave en Windows | App de escritorio en Windows |
|---|---|---|---|
| `use()` de lo conocido | unos 0,1 s | unos 2,7 s | de 0,6 a 4,7 s en dos cargas |
| `dictation` y `tts` declarados | `null` | objeto | objeto; `start()` del dictado rechazó antes de escuchar |
| `room.canSendToClaudeSession()` | `no_session` | `available_if_opened` | `available` |
| `room.sendToClaudeSession()` en `stage` | no se ofrece | no probado | adjunto en el compositor de al lado (`pane`), que se puede quitar |
| `downloads.save()` | `saved` | `declined` a los 14 s | `declined` a los 2,4 s |
| `desktop.install.state()` | `unavailable` | `unavailable` | `unavailable` |

Brave en el teléfono, una cuarta superficie, dio `no_session` como la app del teléfono, pero con dictado y voz como objetos (E144, E145). Tres lecciones salen de esa tabla. Lo que se mide en una superficie no se traslada a otra. El tiempo de `use()` cambia también entre dos cargas de la misma superficie, así que no se planea con un número fijo. Y el primer dibujo no puede esperar a `use()`: hubo casi 5 s de pantalla en blanco en la app de escritorio.

## Decidir

Para cada capacidad que la app necesita, en cada superficie destino:

| Lo que dio la sonda | Decisión |
|---|---|
| Namespace, y el botón de la función respondió | Disponible: construir |
| Namespace, pero el botón falló o la persona rechazó | Disponible con cuidado: la app maneja ese error y explica qué hacer |
| Namespace sin botón probado | Sin probar: construir con el camino de error y probar con `references/pruebas/` |
| `null` lento | No en esta superficie: un camino sin esa capacidad, otra capacidad u otra superficie |
| `null` rápido de algo que declaraste | Revisar el nombre y la declaración guardada con `read_declaration` |
| Valor que cambia por superficie (como `canSendToClaudeSession`) | La app pregunta en cada carga y muestra el control solo con el valor que lo permite |

El veredicto se dice por superficie: "viable en Brave y en la app de escritorio; en el teléfono, sin voz". Si una capacidad central da `null` en la superficie principal, la app no se construye así: se vuelve a `references/arquitectura/` con el registro.

## Qué no dice el registro

- Cuánto uso gasta una llamada ni si responde siempre (E127).
- Qué ve otra persona: la sonda corrió como dueño. Para otra cuenta, otra corrida en esa cuenta.
- Si un permiso que la persona rechazó se puede volver a pedir.
