# Comprobar desde el servidor después de publicar

Revisado: 2026-12-16, servidor de artifacts de claude.ai, contrato 0.2.110. Ids: `evidencia/registro.md` del repo.

Lecturas que Claude hace sin abrir la página. Son pruebas reales en claude.ai, en la cuenta de la sesión. No prueban que la página funcione: prueban que lo publicado y lo declarado son lo que tenía que ser.

## Orden

| # | Lectura | Qué comparar | Si falla |
|---|---|---|---|
| 1 | `read_declaration` | Capacidades y reglas de `db` iguales a las que se declararon | Anota "declaración enviada, no leída" con el mensaje exacto y sigue: la prueba en la página vale igual (E50, E51) |
| 2 | `list_files` | Cada archivo con el sha256 y el tamaño esperados | Si no trae hash, léelo con `read_file` y calcúlalo (E40, E54) |
| 3 | `db_rules_get` | Las reglas que aplica el servidor | Solo para quien edita (E40). Si no está, anótalo como sin comprobar |
| 4 | `db_write` de cada semilla, después `db_get` | La semilla escrita y leída igual | No la escribas desde la página para "arreglarlo" (E44) |
| 5 | Después de que la persona probó: `db_list` o `db_get` | Los documentos que la página tenía que escribir están, y los de prueba no | Si falta algo, pide el registro de la autoprueba antes de suponer una causa |

## Cuidado

- Estas lecturas son las del servidor MCP de artifacts. En un chat normal de claude.ai, la herramienta de artifacts puede no tener una acción para leer la declaración o las reglas, y aceptar archivos solo desde su propia carpeta de salida (E60). Ahí: compara el hash del archivo publicado, anota la declaración y las reglas como "no leídas" sin inventar el resultado, y prueba las capacidades desde la página.

- Declarar crea una versión nueva (E48). Usa esa versión para cualquier edición siguiente.
- Lee estructura y marcas, no contenido de personas. Si la persona escribió texto propio, comprueba que el documento existe y su forma, sin copiar el texto.
- `db_write` solo escribe en artifacts propios que no son públicos (E40).
- Nada de esto se hace en un artifact de otra persona sin que lo pida su dueño.
