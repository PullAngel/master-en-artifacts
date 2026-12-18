# moa-sismografo · BORRADOR (propuesta, no es una skill instalable)

Estado: propuesta del 2026-12-18. No está en `skills/` ni la cubren los validadores de skills. Pasa a ser skill solo si el autor lo decide después de probar P1 y P2 de `investigacion/documentacion/PROPUESTAS.md`.

## Para qué

Avisar cuándo cambió el contrato de artifacts y qué partes del repo hay que releer, sin copiar texto del servidor.

## Cuándo se usaría

- "¿Cambió algo en artifacts desde la última vez?"
- "¿Qué cambió entre la versión en la que publiqué esta app y la de hoy?"
- Una tarea programada semanal.

## Cómo trabajaría

1. Pedir `describe_capabilities` sin capacidad y con cada una, y los temas de `guide`. Con un artifact concreto, pedirlo con ese artifact para obtener su versión (E104).
2. Calcular el sha256 de cada texto y la lista de identificadores de API que menciona (nombres de funciones, opciones y códigos de error).
3. Compararlos con `evidencia/contrato/huellas.json` (a crear): versión, capacidad, hash, identificadores.
4. Si cambió el hash pero no los identificadores, anotar "cambio de redacción" y releer solo si la persona lo pide.
5. Si cambiaron los identificadores, listar qué afirmaciones E citan esa capacidad y qué filas de qué skills la usan, y proponer una consulta en vivo nueva (fuente F-RT) para actualizarlas.
6. Nunca guardar el texto del servidor: solo hashes, identificadores y un resumen propio.

## Qué necesita antes

- Comprobar que dos consultas seguidas dan el mismo hash (estabilidad).
- Decidir dónde corre la tarea periódica y quién recibe el aviso.
- Un validador que revise `huellas.json` (formato, versiones ordenadas, sin texto largo).

## Riesgos

- Falsas alarmas si el servidor reordena el texto. Mitigación: comparar identificadores además del hash.
- Que el aviso se vuelva ruido. Mitigación: avisar solo cuando cambian identificadores o la lista de capacidades.
