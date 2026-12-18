---
name: moa-plataforma-paginas
description: Crea, publica y actualiza páginas de Claude Artifacts sin chocar con la plataforma: versiones, conflictos, HTML, CSP, sandbox, claude:search, miniatura, datasets y errores.
---

# moa-plataforma-paginas

Procedimientos prácticos para que una página se publique, se actualice y funcione dentro del marco de la plataforma. Las decisiones de superficie, capacidades y estado no son de esta skill: están en `moa-arquitectura`.

## Cuándo usarla

- Vas a escribir el HTML de una página o a publicarla por primera vez.
- Vas a cambiar una página existente, chica o grande.
- Algo no carga, no se ve o no se publica.

## Procedimiento

1. **Superficie.** Confirma en cuál trabajas (`references/arquitectura/superficies.md`). Este procedimiento es para el servidor MCP de artifacts; las diferencias con Claude Code, legacy y tipos nativos están al final de `references/publicar/publicar-y-versionar.md`.
2. **Guía de la sesión.** Antes de la primera publicación, lee la guía de páginas del servidor. Si contradice estas referencias, manda la guía y avisa que esta skill puede estar vieja.
3. **Escribe el documento** con `references/publicar/html-y-sandbox.md`: esqueleto, CSP, lo que el marco bloquea y sus alternativas.
4. **Metadatos y datos.** `claude:search` siempre; miniatura solo si la piden; datasets grandes como archivos (`references/publicar/metadatos-y-datasets.md`).
5. **Publica** con la herramienta que corresponde (`references/publicar/publicar-y-versionar.md`). Si la página usa capacidades, sigue el orden de publicar y declarar de `superficies.md`.
6. **Actualiza** con `edit_version` para cambios chicos y con republicación entera para reestructuras. Ante un conflicto, relee antes de reintentar.
7. **Si algo falla**, busca el síntoma en `references/publicar/errores.md`.
8. **Entrega** con una frase sobre qué es o qué cambió, y el link.

## Reglas

- Ningún recurso de un host fuera de la lista de la CSP. Ningún `fetch` fuera de los archivos propios.
- Nada de diálogos nativos, descargas directas ni lectura del portapapeles: alternativas en la página o una capacidad.
- `localStorage` solo para comodidades de una persona; lo que tiene que durar va en `db`.
- Cada edición del HTML deja `claude:search` presente y verdadero.
- Lo que llega de afuera se inserta como texto, nunca como HTML.
- Publicar sin error no significa que alguien de afuera pueda abrirla: hay una revisión posterior y reglas por mecanismo de compartir.
- No conviertas la guía de una sesión en garantía para otras superficies o fechas.

## Referencias

| Archivo | Contenido | Cuándo leerlo |
|---|---|---|
| `references/publicar/publicar-y-versionar.md` | Qué herramienta usar, conflictos, `shared_live`, rechazos, otras superficies | Pasos 1, 5 y 6 |
| `references/publicar/html-y-sandbox.md` | Documento, CSP, bloqueos del marco, estado local, hash, revisión externa | Paso 3 |
| `references/publicar/metadatos-y-datasets.md` | `claude:search`, miniatura, datasets con progreso | Paso 4 |
| `references/publicar/errores.md` | Síntomas, causas y arreglos | Paso 7 |

## Dependencias

- **Skills:** `moa-arquitectura` para superficie, capacidades y orden de declaración. Sin ella, esta skill publica páginas estáticas pero no decide capacidades.
- **Herramientas (servidor MCP):** `guide`, `publish_files` o `publish_version`, `edit_version`, `get_artifact`, `read_artifact`, `list_files`.
- **Paquetes:** ninguno.

## Procedencia

Master of Artifacts v2, 2026-12-16. Resume con palabras propias la guía de páginas del servidor MCP de artifacts (F-RT1, runtime-observado). Reemplaza en contenido a `csp-allowed-hosts`, `csp-blocked-apis`, `csp-form-handling`, `csp-carousel-native`, `csp-hash-routing`, `csp-dialogs`, `search-meta`, `thumbnail`, `files-datasets`, `publish-files-vs-version` y `artifacts-versioning` de la v1, sin borrarlas. Los ids E remiten a `evidencia/registro.md` del repositorio, que no se instala con la skill.
