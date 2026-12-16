---
name: moa-orquestador
description: Punto de entrada para crear, revisar, migrar o empaquetar un Claude Artifact. Ordena el pedido, identifica la superficie y dice qué skill moa- tiene el detalle.
---

# moa-orquestador

Punto de entrada de Master of Artifacts v2. Ordena el pedido antes de escribir código y dice qué skill tiene el detalle. No tiene reglas técnicas propias: cada regla vive en una sola skill.

## Cómo se compone con otras skills

- Claude elige una skill por su `description`. Esta skill no puede llamar a otra por código ni garantizar que se cargue.
- Para usar otra skill de la biblioteca:
  1. Mira si aparece en la lista de skills disponibles de la sesión.
  2. Si aparece, cárgala con el mecanismo de tu superficie: en Claude Code, con la herramienta de skills por su nombre; en claude.ai, leyendo su `SKILL.md` en la carpeta de skills que muestra la sesión.
  3. Si no aparece, no inventes su contenido. Usa la columna "Si no está instalada" de la tabla y avisa qué skill falta.
- Las referencias de otra skill se leen después de cargarla, con rutas relativas a la carpeta de esa skill.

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
4. **Deriva** a la skill de la tabla y sigue su procedimiento.
5. **Antes de entregar un link**, repasa la lista mínima de abajo hasta que exista `moa-pruebas`.

## Tabla de ruteo

| Pedido | Skill | Estado | Si no está instalada |
|---|---|---|---|
| App nueva, elegir capacidades, dónde guardar datos, tipo o página | `moa-arquitectura` | Disponible | Pide instalarla; no decidas capacidades de memoria |
| Publicar, editar, sandbox, CSP, metadatos, miniatura, datasets | `moa-plataforma-paginas` | Planificada | Usa las skills D1–D6 y E1–E4 de la v1 (ver alias) y la guía del servidor antes de publicar |
| Claude dentro de la página (`sample`) | `moa-motor-claude` | Planificada | Usa la sección `sample` de la referencia de capacidades de `moa-arquitectura` |
| Código con `window.claude.complete` o `window.storage` | `moa-legacy` | Planificada | Usa las skills A y B de la v1 solo para entender el código viejo; el código nuevo va con `claude.use()` |
| Guardar, compartir, roles, subidas | `moa-datos` | Planificada | Usa `donde-vive-el-estado.md` de `moa-arquitectura` |
| Revisar seguridad o endurecer | `moa-seguridad` | Planificada | Usa G1–G4 de la v1, solo sobre artifacts propios |
| Verificar antes de entregar | `moa-pruebas` | Planificada | Lista mínima de abajo |
| Conectores, tiempo real, voz, descargas, escritorio | `moa-integraciones` | Planificada | Declara con `moa-arquitectura` y avisa que el patrón no está documentado |
| Interfaz, design system, diagramas | `moa-diseno` | Planificada | Sin respaldo en la v1 más allá de `artifacts-csp-design` |
| Sacar un artifact a un repo reconstruible | `moa-empaquetado` | Planificada | Avisa que no existe todavía; no exportes datos personales ni configuración de la cuenta |

Si la persona usa un código de la v1 (A1, D3, G2…), tradúcelo con `references/mapa-de-alias.md`.

## Lista mínima antes de entregar un link

1. La declaración guardada coincide con lo que la página pide (en el servidor MCP, `read_declaration`).
2. Nada de `db`, conectores, Claude u otras personas se inserta como HTML.
3. La página tiene un mensaje para cuando una capacidad devuelve `null`.
4. Si usa `sample`, la persona sabe que consume el plan de quien mira.

## Reglas

- No escribas código antes de conocer la superficie.
- No mezcles APIs de dos superficies en una página.
- No copies tablas de capacidades en esta skill: la fuente única es `../moa-arquitectura/references/capacidades-0.2.110.md`.
- Lo que no puedas verificar, dilo como pendiente.

## Dependencias

- **Skills:** `moa-arquitectura`, recomendada siempre. Las demás `moa-` son opcionales y se cargan según la tabla. Las 28 skills de la v1 siguen en el repo como respaldo.
- **Herramientas:** ninguna propia; usa las de la superficie.
- **Paquetes:** ninguno.

## Referencias

| Archivo | Contenido |
|---|---|
| `references/mapa-de-alias.md` | Códigos A–H y skills de la v1, con su destino en la v2 |

## Procedencia

Auditoría Master of Artifacts v2 (2026-12-16). Los ids de evidencia remiten a `evidencia/registro.md` del repositorio, que no se instala con la skill.
