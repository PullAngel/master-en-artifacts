# Exportar: inventario de un artifact propio

Revisado: 2026-12-16, contrato 0.2.110, servidor de artifacts de claude.ai (F-RT1). Ids: `evidencia/registro.md` del repo.

Todo este paso es de lectura. No publica ni cambia nada en el artifact original.

## Qué leer y con qué

| Qué | Herramienta | Notas |
|---|---|---|
| Lista de archivos con tamaño, tipo y sha256 | `list_files` | La descripción de la herramienta dice que un artifact de un solo archivo lista `index.html` sin tamaño ni hash (E40), pero en dos casos reales los dio (E54). Si faltan, calcula el hash del texto leído |
| Contenido de cada archivo | `read_file` con `paths` | Devuelve cada archivo entero. Hasta 32 rutas por llamada |
| Archivos que vienen de otro artifact | `list_files` (campo `ref`) | Según la descripción de la herramienta, `read_file` no los lee (E42, sin probar). Anótalos como dependencia externa; el paquete no los incluye |
| Contrato y capacidades declaradas | `read_declaration` | Incluye las reglas de `db` cuando las hay (E44). No sirve en artifacts hechos desde un tipo |
| Reglas de `db` tal como se aplican | `db_rules_get` | Solo para editores. Sirve para comparar con la declaración |
| Estructura de `db` | `db_list` | Solo para ver qué colecciones existen y escribir semillas de ejemplo. No copies documentos |
| Assets | `list_assets`, `read_asset` | Solo el dueño, y nada si alguien de fuera de la organización escribió en el artifact (E40) |

Si una herramienta no está en la superficie, dilo y marca ese dato como "sin exportar" en el manifiesto. No lo inventes.

## Lo que no viaja

| Elemento | Por qué | Qué va en su lugar |
|---|---|---|
| Documentos de `db` | Son datos de las personas que usaron la app | Semillas de ejemplo, escritas a mano o aprobadas por la persona |
| `data/users/<id>/` | Privado incluso para el dueño (E22) | Nada |
| Assets que subieron otras personas | No son de quien comparte | Nada, o un asset de ejemplo propio |
| Comentarios | Conversación de otras personas | Nada |
| Direcciones `/_blob/` de assets | Pertenecen al artifact original y cambian al reconstruir | El archivo del asset y la cadena que lo usa en la página (ver `reconstruir.md`) |
| Capacidad `files` con un id de proyecto | Apunta a un proyecto de otra cuenta | Se quita de la declaración y se avisa |
| Ids de cuenta, organización, conector o artifact | No sirven en otra cuenta y exponen al autor | Nada |
| Claves o secretos dentro del código | No deberían estar; si están, el paquete no sale | Avisa a la persona y para |

## Antes de seguir

- Busca en el código cadenas que parezcan direcciones de correo, ids o claves, y pregúntale a la persona qué son.
- Si la página siembra datos al cargar, señálalo: es un error de diseño (E44) y conviene corregirlo antes de empaquetar.
- Anota la versión del contrato que devolvió `read_declaration`.
