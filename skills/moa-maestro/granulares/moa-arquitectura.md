---
name: moa-arquitectura
description: Decide la arquitectura de un Claude Artifact antes del código. Superficie (MCP, Claude Code, legacy o tipo nativo), capacidades de claude.use(), cómo declararlas y dónde vive el estado.
---

# moa-arquitectura

Decide cómo se arma un artifact antes de escribir código. Es la fuente única de la biblioteca `moa-` para superficies, capacidades y estado.

## Cuándo usarla

- Antes de escribir una página nueva.
- Antes de sumar algo que depende del entorno: Claude, datos guardados, archivos, conectores, voz, descargas, tiempo real.
- Al recibir un artifact existente para extenderlo o portarlo.

## Procedimiento

1. **Superficie.** Identifícala con `references/arquitectura/superficies.md`. Si no hay señales claras, pregunta en qué superficie trabaja la persona.
2. **Contrato.** Averigua qué contrato sirve la superficie en esta sesión:
   - Servidor MCP de artifacts: llama `describe_capabilities` y anota el número.
   - Herramienta Artifact de Claude Code: mira la descripción de la herramienta; no asumas 0.2.110.
   - Artifact legacy: no tiene contrato.
   `references/arquitectura/capacidades-0.2.110.md` es una observación de una superficie en una fecha, no una garantía. Si el contrato de la sesión es otro, manda lo que devuelve la sesión.
3. **Capacidades.** Traduce cada funcionalidad pedida a una capacidad con `references/arquitectura/capacidades-0.2.110.md`. Para cada una anota si se declara, quién paga o decide, y qué muestra la página si `claude.use()` devuelve `null`.
4. **Estado.** Decide dónde vive cada dato con `references/arquitectura/donde-vive-el-estado.md` y arma la tabla dato, lugar, quién lee, quién escribe.
5. **Tipo o página.** Si el pedido encaja en un tipo nativo, lee `references/arquitectura/tipos-nativos.md` antes de proponer HTML.
6. **Muestra la decisión** antes del código, en pocas líneas: superficie, contrato observado, capacidades, mapa de estado, y qué no va a funcionar para quién.
7. **Publica y declara** en el orden de tu superficie (`references/arquitectura/superficies.md`). En el servidor MCP, confirma con `read_declaration`; si falla, anótalo y prueba la capacidad en la página (E50, E51).

## Reglas

- Toda página tiene un camino para `null`: `claude.use()` no dice por qué falló.
- Pide solo las capacidades que la página usa. Cada una suma un permiso que alguien tiene que aceptar.
- No combines `window.claude.complete` o `window.storage` con `claude.use()`.
- Lo que llega de `db`, conectores, Claude, archivos u otras personas se muestra como texto, nunca como HTML.
- Un dato personal no va en un lugar que otros pueden leer.
- Si `sample` está en el diseño, separa dos preguntas. Capacidad: la página puede usar Claude y el uso cuenta en el plan de quien la usa (E1). Alcance: según la ayuda oficial, esa parte no funciona por enlace público para gente de afuera o sin sesión, ni por invitación externa por email (E27, E29); en la organización la ayuda no lo dice (E30). Nada de eso está probado en runtime (E19). Si la app es para gente de afuera, dilo en la decisión y ofrece un camino sin Claude.
- Lo marcado como ingeniería inversa o pendiente no se presenta como garantía.

## Referencias

| Archivo | Contenido | Cuándo leerlo |
|---|---|---|
| `references/arquitectura/superficies.md` | Las cuatro superficies, cómo reconocerlas, cómo publicar y declarar | Pasos 1 y 7 |
| `references/arquitectura/capacidades-0.2.110.md` | Fuente única de capacidades, observada el 2026-12-16 | Pasos 2 y 3 |
| `references/arquitectura/donde-vive-el-estado.md` | Lugares para el estado y cómo elegir | Paso 4 |
| `references/arquitectura/tipos-nativos.md` | Tipos de artifact, planes, cuándo usar un tipo | Paso 5 |

Otras skills `moa-` no copian `capacidades-0.2.110.md`: lo leen desde esta carpeta (`../moa-arquitectura/references/`) cuando esta skill está habilitada y el entorno deja leer sus archivos. Si no, nombran `moa-arquitectura` y piden habilitarla.

## Dependencias

- **Herramientas:** las de la superficie. En el servidor MCP: `describe_capabilities`, `declare_capabilities`, `read_declaration`, `publish_files` o `publish_version`, `describe_type`. En Claude Code: la herramienta `Artifact`.
- **Skills:** ninguna obligatoria. Si querés todas las áreas juntas, instalá `moa-maestro` en lugar de las granulares.
- **Paquetes:** ninguno.

## Procedencia

Auditoría Master of Artifacts v2 (2026-12-16). Reemplaza en contenido a `capabilities-check` de la v1 sin borrarla. Los ids E remiten a `evidencia/registro.md` del repositorio, que no se instala con la skill.
