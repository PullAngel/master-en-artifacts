# Errores frecuentes de plataforma

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| La publicación se rechaza por no ser HTML | Falta `<!DOCTYPE html>` o se mandó Markdown | Documento HTML completo (servidor MCP). En Claude Code, al revés: sin esqueleto (E14) |
| Conflicto de versión | Alguien publicó después de tu `base_version` | Releer, rehacer sobre la vigente, reintentar (`publicar-y-versionar.md`) |
| `edit_version` no publica nada | Un `old_text` no aparece exactamente una vez | Amplía el texto con contexto único; las ediciones se aplican en orden |
| `publish_version` se rechaza en un artifact de un tipo | Los tipos no aceptan esa herramienta (E26) | `publish_files` o `edit_version` con `path` sobre los archivos de contenido |
| Rechazo al republicar algo compartido | Falta `shared_live` | Pasa la palabra de lectura del artifact |
| Una librería no carga, sin error visible | Host fuera de la CSP | Usa un CDN permitido o sube el archivo al artifact |
| Íconos de una librería de mapas no aparecen | Imágenes remotas bloqueadas | Íconos en `data:` o como archivos propios |
| `fetch` a una API externa falla | La página solo llega a sus propios archivos | Un conector con `mcp`, o datos subidos al artifact |
| Un botón no hace nada en un formulario | El formulario intenta enviarse | `preventDefault()` en `submit` |
| `alert` o `confirm` no aparecen | Bloqueados por el marco | Diálogo propio en la página |
| El link compartido no abre para gente de afuera | Un archivo no pasó la revisión, o el mecanismo no lo permite | Revisa `html-y-sandbox.md` (revisión) y el mecanismo de compartir (E27 a E30) |
| La página quedó en blanco | Un error de script corta todo | Script al final del `<body>`, declarar antes de usar, probar en un navegador |
| El hash se pierde o no navega | Formato no admitido o nombre reservado | Solo `#nombre-simple`, fuera de la lista reservada |
| Datos de `localStorage` desaparecen en otro dispositivo | Es local a un navegador | Si tiene que durar o compartirse, `db` |
| Una capacidad devuelve `null` | No servida, no concedida o falló; no se distingue (E20) | Camino sin esa función; revisar declaración con `read_declaration` |
