# Superficies de Claude Artifacts

Hay cuatro formas de que exista un artifact. Cada una publica, declara y guarda datos distinto. No mezcles código de dos superficies en una misma página.

Revisado: 2026-12-16. Etiquetas e ids: ver `evidencia/registro.md` del repositorio (no se instala con la skill).

## Resumen

| | Servidor MCP de artifacts | Herramienta Artifact de Claude Code | Artifact legacy | Tipo nativo |
|---|---|---|---|---|
| Cómo reconocerla | La sesión tiene herramientas como `publish_version`, `publish_files`, `declare_capabilities`, `describe_capabilities` | Claude Code ofrece herramientas llamadas `Artifact`, `ArtifactData`, `ArtifactComments`, `ArtifactCheck` (E23) | El código usa `window.claude.complete` o `window.storage` | Se creó desde un tipo (documento, hoja, pizarra, slides, diseño, dashboard, widget…) |
| Claude en la página | `claude.use('sample')` | `claude.use('sample')` | `window.claude.complete(prompt)` | Depende del tipo |
| Datos | `db`, `artifact`, `assets` | Las mismas capacidades | `window.storage` | Archivos del tipo, `db` o Claude Docs |
| Declaración | Llamada aparte que reemplaza todo (E21) | Dentro de la llamada de publicar (E14, ingeniería inversa) | No existe | Según el tipo |
| Página | Documento HTML completo con `<!DOCTYPE html>` y `<title>` | Solo el cuerpo: la herramienta lo envuelve en un esqueleto (E14, ingeniería inversa) | HTML o React del chat | No es una página HTML suelta |
| Contrato | 0.2.110 observado (E3) | 0.2.99 en la filtración (E15); verificar | Ninguno | Según el tipo |
| Estado | Vigente | Vigente | Legacy: anda si es anterior al 2026-09-16, no se crea más (E2) | Vigente; algunos en beta (E17) |
| Evidencia | runtime-observado | ingeniería inversa, salvo nombres de herramientas | oficial | runtime-observado y oficial |

## Servidor MCP de artifacts

1. Lee la guía de páginas del servidor (`guide`) antes de la primera publicación de la sesión.
2. Pide el contrato con `describe_capabilities` y compáralo con `capacidades-0.2.110.md`.
3. Escribe un documento HTML completo.
4. Publica con `publish_files` si la página ya está en archivos; si no, con `publish_version`. Para cambios chicos, `edit_version`: aplica las ediciones en orden y, si una falla, no publica nada (E26).
5. Declara capacidades en el orden que pide el cambio (E21):
   - página nueva: publicar sin capacidades (en la primera publicación `publish_files` solo acepta `downloads`, `db`, `assets` y `user` con sus valores por defecto y rechaza lo demás), después declarar entera con `declare_capabilities` (E21, E151);
   - sumar una capacidad: declarar, después publicar;
   - quitar una capacidad: publicar, después declarar.
   Declarar crea una versión nueva del artifact aunque la página no cambie (E48): la `base_version` de la próxima edición es la que devolvió la declaración, no la de la publicación.
6. Confirma con `read_declaration`. Si la lectura falla o no está disponible, anota "declaración enviada, no leída" con el mensaje exacto y prueba la capacidad en la página: la lectura que falta no invalida la prueba funcional, pero deja sin comprobar las reglas guardadas (E50, E51).
7. Si la respuesta dice que la versión base ya no es la vigente, vuelve a leer antes de reintentar. Un artifact compartido pide indicar con quién está compartido al republicar.
8. `publish_version` rechaza artifacts creados desde un tipo (E26).

## Herramienta Artifact de Claude Code

Todo lo que sigue, salvo los nombres de las herramientas, viene de ingeniería inversa (E14). Antes de confiar, compáralo con la descripción de la herramienta en tu sesión.

- La página se escribe sin `<!DOCTYPE>`, `<html>`, `<head>` ni `<body>`: la herramienta la envuelve.
- Las capacidades van dentro de la llamada de publicar. Si no se mandan, se mantiene la declaración anterior.
- La lista de hosts permitidos para scripts es más corta que la del servidor MCP.
- Una página que se republica sola tiene que respetar el esqueleto que exige la herramienta.

## Artifact legacy

- Usa `window.claude.complete(prompt)`, que recibe y devuelve texto, y `window.storage` con claves y una marca de compartido.
- Oficial (E2, E31): los creados antes del 2026-09-16 siguen andando y no se pueden crear nuevos. Solo texto, hasta 20 MB por artifact; el almacenamiento funciona después de publicar y despublicar borra los datos.
- No escribas código nuevo con estas APIs. Para cambiar uno, mígralo a una página actual con la skill `references/legacy/`.

## Tipo nativo

- Se crea desde un tipo y su contenido vive en archivos del tipo, en `db` o en Claude Docs. Lo dice `describe_type` para cada tipo.
- No se edita como una página HTML. Detalle en `tipos-nativos.md`.

## Errores típicos

- Escribir `<!DOCTYPE html>` para Claude Code o no escribirlo para el servidor MCP.
- Declarar capacidades con la herramienta de una superficie y publicar con la de otra.
- Copiar código legacy dentro de una página actual.
- Tratar 0.2.110 como el contrato de todas las superficies.
