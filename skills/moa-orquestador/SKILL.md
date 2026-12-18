---
name: moa-orquestador
description: Úsala para crear una app o página que corre dentro de Claude, aunque no diga artifact: por ejemplo, una que use Claude y guarde datos. También para revisar, migrar o empaquetar un artifact.
---

# moa-orquestador

Punto de entrada de Master of Artifacts v2. Ordena el pedido antes de escribir código y dice qué skill tiene el detalle. No tiene reglas técnicas propias: cada regla vive en una sola skill.

## Cómo se combina con otras skills

Esta skill no carga otras. Solo dice cuál conviene. Hay tres cosas distintas y no hay que confundirlas:

1. **Selección automática.** Claude elige una skill por su `description` cuando el pedido encaja. Nada garantiza que la elija (E33).
2. **Skills habilitadas.** Solo está disponible una skill instalada y activa en la superficie: en claude.ai, la que la persona subió y dejó encendida en su lista de skills; en Claude Code, la que aparece en la lista de skills de la sesión. Una skill apagada o no instalada no está, aunque sus archivos existan en el repo (E33).
3. **Lectura manual de archivos.** Leer el `SKILL.md` o una referencia de otra skill como archivo solo es posible donde el entorno expone esos archivos y da una herramienta para leerlos, por ejemplo el sistema de archivos de Claude Code. No supongas que claude.ai puede leer archivos de skills a mano, ni que una skill puede invocar a otra por código: la ayuda oficial no lo dice (E34).

Cómo actuar:

- Si la skill que hace falta aparece entre las disponibles de la sesión, sigue su procedimiento. En Claude Code se carga con la herramienta de skills por su nombre.
- Si no aparece, sugiere a la persona que la habilite y que la nombre en el pedido ("usa moa-motor-claude para…"). Mientras tanto, no inventes su contenido: usa la columna "Si no está disponible" y di qué skill falta.
- Lee una referencia de otra skill (`../moa-x/references/…`) solo si esa skill está disponible y el entorno te deja leer sus archivos. Si no, nómbrala y sigue con lo que tienes.

## Procedimiento

1. **Clasifica el pedido** con la tabla de ruteo. Si toca varias filas (por ejemplo, "una app con Claude que guarde datos"), empieza por `moa-arquitectura`.
2. **Identifica la superficie** antes de cualquier código. Señales rápidas:
   - herramientas `publish_version` o `declare_capabilities` en la sesión: servidor MCP de artifacts;
   - herramienta `Artifact` en Claude Code: Claude Code;
   - código con `window.claude.complete` o `window.storage`: artifact legacy;
   - pedido de documento, hoja, pizarra, slides, diseño, dashboard o widget: posible tipo nativo.
   El detalle está en `moa-arquitectura`. Si no hay señales, pregunta.
3. **Haz como mucho dos preguntas de arranque**, solo si el pedido no las responde:
   - ¿Quién la va a usar: solo tú, tu equipo o gente de afuera?
   - ¿Tiene que recordar algo entre visitas, y de quién es ese dato?
4. **Si la app depende de una capacidad que no se probó en la superficie donde se va a usar** (voz, dictado, `room`, descargas, escritorio, `sample` en una cuenta con límites), corre antes la sonda de `moa-laboratorio` en esa superficie y decide con su registro. En EXP-8 la misma página dio respuestas distintas en el teléfono, en Brave y en la app de escritorio (E118, E124, E132).
5. **Deriva** a la skill de la tabla y sigue su procedimiento.
6. **Antes de entregar un link**, sigue `moa-pruebas` si está habilitada. Si no, repasa la lista mínima de abajo.

## Tabla de ruteo

| Pedido | Skill | Estado | Si no está disponible |
|---|---|---|---|
| App nueva, elegir capacidades, dónde guardar datos, tipo o página | `moa-arquitectura` | Disponible | Pide habilitarla; no decidas capacidades de memoria |
| Publicar, editar, versiones, sandbox, CSP, metadatos, miniatura, datasets | `moa-plataforma-paginas` | Disponible | Consulta la guía de la superficie antes de publicar |
| Claude como motor de la página (`sample`) | `moa-motor-claude` | Disponible | Llama `describe_capabilities` con `sample` antes de escribir código |
| Código con `window.claude.complete` o `window.storage` | `moa-legacy` | Disponible | No escribas código nuevo con esas APIs |
| Guardar, compartir, roles, subidas | `moa-datos` | Planificada | Usa `donde-vive-el-estado.md` de `moa-arquitectura` |
| Revisar seguridad o endurecer | `moa-seguridad` | Planificada | Revisa solo artifacts propios; avisa que la skill no existe todavía |
| Medir qué da el runtime en una cuenta y superficie antes de construir | `moa-laboratorio` | Disponible, sale de EXP-8 en tres superficies (E112 a E134) | Declara solo lo que vas a usar, prueba en la superficie destino y deja los `null` con su camino |
| Verificar antes de entregar | `moa-pruebas` | Disponible, aplicada en EXP-7 y EXP-6b | Lista mínima de abajo |
| Conectores, tiempo real, voz, descargas, escritorio | `moa-integraciones` | Planificada | Declara con `moa-arquitectura` y avisa que el patrón no está documentado |
| Interfaz, design system, diagramas | `moa-diseno` | Planificada | Avisa que la skill no existe todavía |
| Compartir una app con Claude con gente de otra cuenta, o sacar un artifact a un repo reconstruible | `moa-empaquetado` | Disponible, probada con dos paquetes en una cuenta Free (E51, E63 a E66) | No exportes datos personales ni configuración de la cuenta; no prometas que la copia funciona en cualquier cuenta |

Si la persona nombra una skill de la v1 (por ejemplo `csp-form-handling`), busca su destino en `references/mapa-v1-v2.md`.

## Lista mínima antes de entregar un link

1. La declaración guardada coincide con lo que la página pide (en el servidor MCP, `read_declaration`). Si no se puede leer, dilo como "declaración enviada, no leída" y sigue con el punto 6.
2. Nada de `db`, conectores, Claude u otras personas se inserta como HTML.
3. La página tiene un mensaje para cuando una capacidad devuelve `null`.
4. La página dibuja algo antes de que resuelva `claude.use()`; no espera los namespaces para mostrarse (E131).
5. Si usa `sample`, la persona sabe que el uso cuenta en el plan de quien lo usa y que, según la ayuda oficial, esa parte no funciona por enlace público ni por invitación externa (E27, E29).
6. Cada capacidad que la página pide respondió al menos una vez en la copia del dueño, en la superficie donde se va a usar: abre la página y usa cada función. Informa por separado declaración enviada, declaración leída y capacidad que respondió (ejemplo real: EXP-6a, E48 a E51). Lo que no pudiste abrir, dilo como sin probar.

## Reglas

- No escribas código antes de conocer la superficie.
- No mezcles APIs de dos superficies en una página.
- No copies tablas de capacidades en esta skill: la fuente única es `../moa-arquitectura/references/capacidades-0.2.110.md`.
- Lo que no puedas verificar, dilo como pendiente.

## Dependencias

- **Skills:** `moa-arquitectura`, recomendada siempre. Las demás `moa-` son opcionales. Ninguna se carga sola: cada una tiene que estar habilitada en la superficie.
- **Herramientas:** ninguna propia; usa las de la superficie.
- **Paquetes:** ninguno.

## Referencias

| Archivo | Contenido |
|---|---|
| `references/mapa-v1-v2.md` | Skills de la v1 y dónde queda su contenido en la v2 |

## Procedencia

Master of Artifacts v2, revisión del 2026-12-16. Los ids de evidencia (E33, E34…) remiten a `evidencia/registro.md` del repositorio, que no se instala con la skill.
