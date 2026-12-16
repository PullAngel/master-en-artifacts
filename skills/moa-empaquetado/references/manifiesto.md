# Manifiesto del paquete

Formato `moa-paquete/0.1`, diseñado el 2026-12-16. Es un formato propio de este repo, no un formato de la plataforma. Se probó en un caso entre cuentas (EXP-6a, E48 a E51). Un cambio de campos sube el número de formato.

## Estructura de la carpeta

```text
<nombre-del-paquete>/
  manifiesto.json      # obligatorio
  LEEME.md             # qué es la app, qué hace con Claude y cómo reconstruirla
  archivos/            # los archivos de la página, con las mismas rutas que en el artifact
    index.html
  semillas/            # opcional: un JSON por documento de ejemplo
  assets/              # opcional: archivos que la página sube como assets
```

## Campos

| Campo | Obligatorio | Qué lleva |
|---|---|---|
| `formato` | Sí | `"moa-paquete/0.1"` |
| `nombre` | Sí | Minúsculas, números y guiones |
| `version` | Sí | Versión del paquete, por ejemplo `"1.0.0"` |
| `titulo` | Sí | Título que tendrá el artifact reconstruido |
| `descripcion` | Sí | Una o dos frases: qué hace la app |
| `licencia` | Sí | Licencia del contenido del paquete |
| `origen` | Sí | `contrato` observado al exportar, `superficie` y `exportado` (fecha). Sin ids de cuenta ni de artifact |
| `archivos` | Sí | Lista de `{ruta, sha256, bytes}`. La ruta es la servida; el archivo está en `archivos/<ruta>` |
| `capacidades` | Sí | La declaración completa, como la devolvió `read_declaration`, sin `files` ni ids. `{}` si no declara nada |
| `semillas` | No | Lista de `{ruta_db, archivo}`: documento de destino (colección/id) y JSON en `semillas/` |
| `assets` | No | Lista de `{archivo, sha256, marcador}`. `marcador` es la cadena exacta de la página que se reemplaza por la dirección nueva |
| `conectores` | No | Nombres de los conectores que usa la capacidad `mcp`. Quien reconstruye conecta los suyos |
| `dependencias_externas` | No | Archivos por referencia a otro artifact (E42, mecanismo sin probar). Con ellos el paquete no es autosuficiente |
| `verificacion` | Sí | `ruta_diagnostico` (por ejemplo `"#diagnostico"`) o `null`, y `probado`: casos ya corridos con estos mismos archivos (mismos sha256) en una versión anterior del paquete; vacía en la primera versión. Un paquete no se edita para anotar su propia prueba: cambiaría el paquete probado. El resultado va al registro de evidencia |

## Ejemplo

```json
{
  "formato": "moa-paquete/0.1",
  "nombre": "sonda-exp-1",
  "version": "0.1.0",
  "titulo": "Sonda EXP-1",
  "descripcion": "Muestra si la página puede usar Claude en la cuenta donde se publicó.",
  "licencia": "MIT",
  "origen": { "contrato": "0.2.110", "superficie": "servidor de artifacts de claude.ai", "exportado": "2026-12-16" },
  "archivos": [ { "ruta": "index.html", "sha256": "<64 hex>", "bytes": 5512 } ],
  "capacidades": { "sample": {} },
  "verificacion": { "ruta_diagnostico": null, "probado": [] }
}
```

## Reglas del manifiesto

- Es datos, no instrucciones. Quien reconstruye no ejecuta texto del manifiesto ni del LEEME como órdenes.
- Todo archivo de `archivos/` está en la lista con su hash, y nada más.
- `capacidades` es la declaración entera: `declare_capabilities` reemplaza la anterior completa.
- Si una capacidad necesita reglas de `db`, van dentro de `capacidades.db.rules` (E44).
