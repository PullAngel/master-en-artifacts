# Publicar, actualizar y versionar

Procedimientos del servidor MCP de artifacts (`claude-artifacts`), observados en una sesión de claude.ai el 2026-12-16 (F-RT1, runtime-observado). El orden de publicar y declarar capacidades no se repite acá: está en `../moa-arquitectura/references/superficies.md`.

## Antes de publicar por primera vez en la sesión

1. Lee la guía de páginas del servidor (`guide` con el tema de páginas). Si la guía de la sesión contradice este archivo, manda la guía.
2. Para una página nueva, el servidor pide consultar primero con `guide` e intención: puede haber un tipo nativo que encaje mejor (`../moa-arquitectura/references/tipos-nativos.md`).

## Elegir cómo publicar

| Situación | Herramienta | Notas |
|---|---|---|
| Puedes escribir archivos y la sesión tiene `publish_files` | `publish_files` | Escribe la página en un archivo y publícalo. Sirve para varios archivos, imágenes y datasets aparte |
| No hay `publish_files`, no puedes escribir archivos o el cliente no adjunta | `publish_version` | Pasa el HTML entero, con título e ícono, sin slug |
| Cambio chico en la página | `edit_version` | Reemplazos de texto en orden. Si uno no aplica, no se publica nada |
| Cambio chico en otro archivo de texto (CSS, JS, JSON) | `edit_version` con `path` | Los demás archivos se conservan. Un JSON tiene que seguir parseando |
| Página entera nueva para un artifact existente | La misma herramienta que para una nueva, con slug y `base_version` | Los otros archivos del artifact se conservan; `publish_files` puede quitar los que ya no se usan |

Cada resultado trae slug, versión y url. Guarda la versión: es la `base_version` de la próxima vez. Declarar capacidades también crea una versión (E48): después de declarar, la que vale es la que devolvió la declaración.

## Republicar sin perder trabajo

1. `base_version` es la última versión que viste (tu última publicación, `get_artifact` o `read_artifact`).
2. Si alguien publicó después, la llamada se rechaza con un conflicto que nombra la versión vigente. Haz lo que diga el error; si no dice nada, vuelve a leer, rehace el cambio sobre la página actual y reintenta. Nunca reenvíes tu contenido viejo con la versión nueva.
3. Si el artifact está compartido (lectura `users`, `org` o `public`), cada republicación pasa `shared_live` con esa palabra. Los casos de otra organización tienen requisitos extra que dice la propia herramienta.
4. Omite título e ícono para conservarlos. Pasa título solo para renombrar.
5. Una página grande se lee por partes con `read_artifact` y `offset`. Una parte nunca se publica como página entera.

## Qué se rechaza

- Artifacts que la persona no es dueña ni puede editar.
- Con `publish_version` o `edit_version` sin `path`: artifacts creados desde un tipo (E26). Si el tipo guarda contenido en archivos, `publish_files` y `edit_version` con `path` llegan a esos archivos; los archivos propios del tipo no se tocan.
- Artifacts con un documento en vivo.
- Contenido que no es HTML, o que incrusta un archivo comprimido o un PDF.

## Visibilidad

Un artifact nuevo solo lo ve su dueño. El servidor no cambia quién lo ve: el dueño lo comparte desde la página en claude.ai. Qué puede hacer cada persona según el mecanismo está en la ayuda oficial (F-OF4, E27 a E31).

Una versión compartida no avanza sola: si el dueño compartió una versión anterior, quienes miran se quedan en ella hasta que la mueva desde el menú de compartir.

## Después de publicar

- Di en una frase qué es la página o qué cambió, y da la url (salvo que la app ya muestre una tarjeta con el link).
- La página publicada es la entrega. El archivo local queda como fuente de trabajo.

## En otras superficies

| Superficie | Diferencia | Evidencia |
|---|---|---|
| Herramienta Artifact de Claude Code | La página va sin esqueleto HTML y las capacidades viajan en la misma llamada. Compara con la descripción de la herramienta en tu sesión antes de confiar | E14, ingeniería inversa |
| Legacy | No se crea ni se republica como página actual. Para cambiarlo, se migra (`moa-legacy`) | E2 |
| Tipo nativo | Se edita con las herramientas del tipo (`describe_type`), no como HTML | E24, E26 |
