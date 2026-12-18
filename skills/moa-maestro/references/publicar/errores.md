# Errores frecuentes de plataforma

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| La publicación se rechaza por no ser HTML | Falta `<!DOCTYPE html>` o se mandó Markdown | Documento HTML completo (servidor MCP). En Claude Code, al revés: sin esqueleto (E14, ingeniería inversa: compáralo con la herramienta) |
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
| `publish_files` dice que no se llamó | El cliente no manda archivos fuera de la carpeta de trabajo (por ejemplo, bajo `/tmp`) | Copia el archivo a la carpeta de trabajo y vuelve a publicar. Visto una vez (E48) |
| Conflicto justo después de declarar capacidades | Declarar creó una versión nueva (E48) | Usa la versión que devolvió la declaración como `base_version` |
| `read_declaration` falla después de declarar sin error | Causa sin identificar; visto en una cuenta Free (E50) | Anota el mensaje exacto y prueba la capacidad en la página (E51). No republiques para "arreglarlo" |
| `sample` rechaza con `rate_limited` aunque `limits()` respondió | Límite de uso de la persona (`reason: "usage_limit"`); visto una vez (E49) | Mensaje claro; la persona decide cuándo reintentar. No es un error de la página |
| Una capacidad devuelve `null` | No servida, no concedida o falló; no se distingue (E20) | Camino sin esa función; revisar declaración con `read_declaration` |
