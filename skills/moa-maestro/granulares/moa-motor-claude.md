---
name: moa-motor-claude
description: Diseña apps que usan Claude como motor vía sample en un Claude Artifact: JSON validado, chat, streaming, imágenes, herramientas de página, pipelines, caché, límites y memoria.
---

# moa-motor-claude

Cómo construir una página que usa Claude como motor con la capacidad `sample`. No enumera parámetros: elige un patrón, lo adapta y valida lo que vuelve.

## Cuándo usarla

- La app le pide a Claude que resuma, clasifique, extraiga, redacte, converse, mire una imagen o actúe sobre la página.
- Hay que decidir cuántas llamadas, de qué nivel, con qué validación y qué se guarda entre visitas.
- Se migra una app que usaba `window.claude.complete`: primero `moa-legacy`, después esta.

No sirve para artifacts legacy (no tienen `sample`) ni para decidir capacidades en general (`moa-arquitectura`).

## Procedimiento

1. **Confirma el contrato.** En el servidor MCP, llama `describe_capabilities` con `sample`. Si no es 0.2.110, manda lo que devuelve la sesión y avisa que `references/motor-claude/api-sample.md` puede estar vieja.
2. **Define el alcance.** ¿Quién va a usar la parte con Claude y cómo le llega la página? Lee `references/motor-claude/alcance-al-compartir.md`. Si incluye gente de afuera, dilo antes de seguir.
3. **Elige el patrón** con la tabla de abajo. Combina como mucho dos; si necesitas más, probablemente es un pipeline (P9).
4. **Escribe el contrato de cada llamada** antes del código: entrada (qué datos, delimitados cómo), salida (texto o forma JSON), validación, nivel, caché, y qué ve la persona si falla.
5. **Implementa** a partir del ejemplo del patrón. Todo lo que vuelve de Claude se muestra con `textContent` o se escapa.
6. **Herramientas de página:** si las hay, clasifícalas con `references/motor-claude/seguridad-herramientas.md` antes de escribirlas.
7. **Declara** `sample` (y `images` o `webSearch` si hacen falta) en el orden de la superficie (`references/arquitectura/superficies.md`).
8. **Revisa** la lista de abajo antes de entregar.

## Elegir el patrón

| Necesidad | Patrón | Archivo |
|---|---|---|
| Una respuesta ante un botón | P1 | `references/motor-claude/patrones-basicos.md` |
| Datos que alimentan la interfaz | P2, JSON más validación propia | `references/motor-claude/patrones-basicos.md` |
| Respuestas largas o lentas | P3, streaming con Detener | `references/motor-claude/patrones-basicos.md` |
| Chat o asistente de varias vueltas | P4, turnos sin caché | `references/motor-claude/patrones-basicos.md` |
| Fotos o capturas | P5, imágenes | `references/motor-claude/patrones-basicos.md` |
| Qué nivel usar | P6 | `references/motor-claude/patrones-basicos.md` |
| Respuesta al cargar, errores y límites | P7 | `references/motor-claude/patrones-basicos.md` |
| Lenguaje natural que actúa sobre la app | P8, herramientas de página | `references/motor-claude/patrones-compuestos.md` |
| Varios pasos de distinta dificultad | P9, pipeline con validación entre etapas | `references/motor-claude/patrones-compuestos.md` |
| Recordar entre visitas | P10, memoria en `db` | `references/motor-claude/patrones-compuestos.md` |
| Datos actuales con fuentes | P11, búsqueda web | `references/motor-claude/patrones-compuestos.md` |

## Reglas

- Claude no recuerda nada entre llamadas y no hay rol de sistema: cada llamada lleva instrucción, datos y formato (E4).
- `sample.json` no valida (E5). La página valida forma, rangos y, si importa, que los valores salgan de la fuente.
- Delimita los datos de terceros y di en el prompt que son datos. Ayuda, pero no reemplaza validar ni confirmar.
- Llama ante una acción de la persona o una vez al cargar con un prompt estable. Nunca en un bucle ni con un temporizador.
- Ningún reintento automático. Un código de error, un mensaje claro y la decisión para la persona.
- Un `AbortController` nuevo por llamada.
- `cache: false` en cada turno de chat y en "otra versión"; con herramientas, sin `cache`.
- Nombra un `model` o un `effort` solo si la persona los pidió.
- Lo destructivo, lo que sale al exterior o lo que cuesta dinero nunca lo ejecuta una herramienta sin confirmación de la persona en la página.
- No afirmes qué pasa con la parte de Claude para alguien de otra cuenta más allá de lo que dice `references/motor-claude/alcance-al-compartir.md` (E19, sin probar).

## Antes de entregar

1. Hay un camino para `claude.use("sample")` igual a `null` y para `not_granted`.
2. Cada llamada tiene su mensaje de error y ninguna se reintenta sola.
3. Lo que devuelve Claude no entra como HTML.
4. Las salidas JSON pasan por un validador propio.
5. La persona sabe que el uso cuenta en su plan y quién más puede (o no) usar la parte con Claude.
6. Una llamada real respondió en la copia del dueño, y anotaste `modelTierApplied`, `truncated` y el tiempo. Si rechazó con `rate_limited`, la página mostró el mensaje y no reintentó (E49, E51).

## Referencias

| Archivo | Contenido | Cuándo leerlo |
|---|---|---|
| `references/motor-claude/api-sample.md` | API detallada de `sample` en 0.2.110: opciones, resultado, errores, tiempos | Al escribir código |
| `references/motor-claude/patrones-basicos.md` | P1 a P7 con ejemplos mínimos | Paso 3 |
| `references/motor-claude/patrones-compuestos.md` | P8 a P11 con ejemplos mínimos | Paso 3 |
| `references/motor-claude/seguridad-herramientas.md` | Clases de herramienta, confirmación, pruebas mínimas | Paso 6 |
| `references/motor-claude/alcance-al-compartir.md` | Capacidad contra alcance, por mecanismo de compartir | Paso 2 |

## Dependencias

- **Skills:** `moa-arquitectura` para decidir capacidades y estado; si no está disponible, esta skill funciona sola pero no decide `db` ni otras capacidades.
- **Herramientas:** en el servidor MCP, `describe_capabilities`, `declare_capabilities`, `read_declaration`.
- **Capacidades de página:** `sample`; `db` y `user` para P10.
- **Paquetes:** ninguno.

## Procedencia

Master of Artifacts v2, 2026-12-16. API resumida con palabras propias desde `describe_capabilities` (F-RT1, runtime-observado). Patrones y ejemplos originales; P2 y P9 retoman la validación anti-invención y las etapas de las skills `complete-structured-output`, `complete-pipeline` y `cvflow-haiku-pipeline` de la v1. Los ids E remiten a `evidencia/registro.md` del repositorio, que no se instala con la skill.
