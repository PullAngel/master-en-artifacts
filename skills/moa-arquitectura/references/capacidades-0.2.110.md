# Capacidades de página, contrato 0.2.110

Fuente única de capacidades para toda la biblioteca `moa-`. Ninguna otra skill copia esta tabla: la enlaza.

| Campo | Valor |
|---|---|
| Contrato | 0.2.110 |
| Superficie | Servidor MCP de artifacts (`claude-artifacts`) en una sesión de claude.ai |
| Fecha de observación | 2026-12-16 |
| Método | Respuestas de `describe_capabilities`, `guide` y `list_types` en esa sesión |
| Etiqueta por defecto | runtime-observado (E3). Lo que además confirma la ayuda oficial lleva "oficial" y su id |
| Validez | Solo esa superficie en esa fecha. No es una garantía para Claude Code, artifacts legacy ni otras versiones |

Este archivo resume con palabras propias lo que se observó. No reproduce la documentación que devuelve el servidor.

## Antes de usar esta tabla

1. En el servidor MCP, llama `describe_capabilities` y compara el número de contrato con el de arriba.
2. Si es otro número, lo que devuelve el servidor manda. Avisa al usuario que esta referencia puede estar vieja y anota la diferencia para actualizar `evidencia/registro.md` del repo.
3. En la herramienta Artifact de Claude Code, el contrato se ve en esa herramienta. La filtración de diciembre de 2026 mostraba 0.2.99 (E15, ingeniería inversa). No asumas 0.2.110 ahí.

## Reglas generales (E20, E21)

- La página pide cada capacidad con `claude.use(nombre)`. Devuelve el namespace o `null`.
- `null` puede significar que la capacidad no se sirve, que no se concedió o que falló. No se pueden distinguir, y la respuesta puede tardar más de un minuto. Toda página necesita un camino para `null`.
- Los namespaces vienen congelados. El consentimiento, los límites de uso y los rechazos aparecen en la primera llamada, no en `use()`.
- Las capacidades se declaran aparte. Cada declaración reemplaza entera a la anterior; una declaración vacía las borra todas. `read_declaration` muestra lo guardado.
- Orden: página nueva, primero publicar y después declarar. Para ganar una capacidad, declarar y después publicar. Para perderla, publicar y después declarar.
- `self` es el nombre viejo de `artifact`.

## Tabla

| Capacidad | Para qué | Declaración | Quién paga o decide | Notas |
|---|---|---|---|---|
| `sample` | Claude dentro de la página | Sí. Imágenes y búsqueda web se piden aparte | El plan de quien mira, sin clave de API (E1, oficial). Consentimiento en la primera llamada | Comportamiento desde otra cuenta en un artifact compartido o público: pendiente (E19, EXP-1) |
| `db` | Documentos y colecciones con reglas por ruta y rol | Sí | Cuota del artifact: 100 MB y 25.000 documentos por defecto (E6, oficial) | Ver sección `db` |
| `artifact` | Republicar la página entera con su estado | Sí | Solo quien puede editar | Lectores reciben `not_granted` |
| `assets` | Subir archivos | Sí | Editores; se puede abrir a `interact` | Tope en conflicto: 20 MB oficial (E7) contra 32 MiB observado (E8). Usar 20 MB |
| `user` | Saber si quien mira es dueño o editor; con más permiso, id, nombre, email | Sí, con scopes `profile` o `email` para nombres y correos | — | Guardar solo ids |
| `mcp` | Conectores de quien mira, con su propia conexión | Sí, por servidor y herramienta | Oficial: Pro en adelante, web y escritorio (E10) | `null` para quien mira desde afuera |
| `room` | Presencia y eventos en vivo | Sí | — | No guarda nada; todo lo que llega es no confiable |
| `files` | Leer archivos de un proyecto de Claude Code | Sí, con el id del proyecto | — | Solo lectura |
| `downloads` | Bajar un archivo generado | Sí | Quien mira confirma cada descarga | `null` para quien mira desde afuera |
| `dictation` | Voz a texto | Sí | Solo Chromium y ventana principal de la app de escritorio | `null` para quien mira desde afuera |
| `tts` | Texto a voz, hasta 2.000 caracteres | Sí | — | `null` para quien mira desde afuera |
| `desktop` | Instalar la página como app de escritorio | Sí, con un manifiesto | — | Permisos de escritorio aparte |
| `comments` | Abrir el compositor de comentarios | Sí | — | Solo escritura |
| `ui` | Quitar la fila de compartir y comentar de la plataforma | Sí | — | Aparece en 0.2.110, no en 0.2.99 |

## `sample`

- **Llamadas:** `await sample(entrada, opciones)` devuelve texto y metadatos (truncado, nivel aplicado). `sample.json(...)` devuelve el valor ya parseado. `sample.limits()` informa topes.
- **Entrada:** un texto o una lista de turnos que empieza y termina en el usuario. No hay rol de sistema ni memoria entre llamadas. Tope observado: 256 KiB (E4).
- **JSON:** el parseo es tolerante pero **no** valida contra un esquema (E5). La validación es de la página.
- **Opciones observadas:** streaming con `onText`; `signal` con un `AbortController` por llamada; herramientas de página (`tools`); imágenes; nivel de modelo (`quick`, `default`, `complex`, `inherit`); modelo concreto solo si el usuario lo nombra; esfuerzo; caché (por defecto repite la respuesta unos minutos; en un chat va desactivada); búsqueda web.
- **Herramientas de página:** cada llamada con herramientas hace varias rondas pagas y no se cachea. El contenido de los datos puede inducir qué herramienta se llama, así que toda herramienta que borra, envía o cambia algo pide confirmación a la persona.
- **Búsqueda web:** se declara aparte y no se combina con herramientas.
- **Errores:** llegan con código (por ejemplo `not_granted`, `rate_limited`, `refused`, `invalid_json`, `prompt_too_large`, `cancelled`). No reintentar en un bucle. Mostrar un mensaje claro cuando el plan de quien mira llegó a su límite.
- **Tiempos según el servidor:** `quick` en uno o dos segundos; los otros niveles pueden tardar varios segundos antes del primer texto. Sin medir.

## `db`

- **Rutas:** cantidad par de segmentos es un documento; impar, una colección.
- **Operaciones:** leer, escribir, actualizar, borrar, consultas con filtros, orden y límite, y suscripción a cambios. `set` reemplaza el documento entero.
- **Roles:** view, interact, admin, owner. Las reglas se ponen por ruta. Un patrón con `{self}` deja que cada persona escriba solo su entrada.
- **Privado por persona:** `data/users/<id>/` no lo lee ni el dueño (E22). El id sale de `user`, así que esa capacidad también se declara.
- **Cuidado:** `self` es una regla, no cifrado. Un dueño o editor puede aflojarla después (E22).
- **Datos iniciales:** no sembrar al cargar la página. Claude los escribe con las herramientas de `db` después de publicar.
- **Organizaciones Team y Enterprise:** algunos miembros ven actividad de visualización y fechas de escritura (E25).

## Diferencias conocidas con otras versiones

| Tema | 0.2.110 (esta tabla) | 0.2.99 (E14, E15, ingeniería inversa) |
|---|---|---|
| `permissions` integrado | No aparece | Aparece |
| `ui` | Aparece | No aparece |
| Tope de `assets` | 32 MiB observado | 20 MiB |

Mientras estas diferencias no se verifiquen en la superficie donde trabajas, no las des por ciertas.
