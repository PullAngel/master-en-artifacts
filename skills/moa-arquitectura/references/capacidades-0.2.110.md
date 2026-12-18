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

**Existe 0.2.111.** El 2026-12-18 el mismo servidor informó el contrato 0.2.111 con la misma lista de capacidades (E88). Esta tabla sigue con el título de 0.2.110 y solo corrige tres filas (`user`, `downloads` y `files`) con la consulta en vivo de esa fecha (E89, E91, E92), que confirmó lo que ya traía un documento aportado (E69, E72, E73). Pedido para un artifact que quedó en 0.2.110, el servidor da el texto de esa versión, y dice lo mismo en esas filas: eran un error del resumen anterior, no un cambio de contrato (E104). Es texto del servidor, no una prueba en una página. El resto de las filas no se amplió todavía: espera a EXP-8, el laboratorio de contrato.

## Antes de usar esta tabla

1. En el servidor MCP, llama `describe_capabilities` y compara el número de contrato con el de arriba.
2. Si es otro número, lo que devuelve el servidor manda. Avisa al usuario que esta referencia puede estar vieja y anota la diferencia para actualizar `evidencia/registro.md` del repo.
3. En la herramienta Artifact de Claude Code, el contrato se ve en esa herramienta. La filtración de diciembre de 2026 mostraba 0.2.99 (E15, ingeniería inversa). No asumas 0.2.110 ahí.

## Reglas generales (E20, E21)

- La página pide cada capacidad con `claude.use(nombre)`. Devuelve el namespace o `null`.
- `null` puede significar que la capacidad no se sirve, que no se concedió o que falló. No se pueden distinguir, y la respuesta puede tardar más de un minuto. Toda página necesita un camino para `null`.
- Los namespaces vienen congelados. El consentimiento, los límites de uso y los rechazos aparecen en la primera llamada, no en `use()`.
- Las capacidades se declaran aparte. Cada declaración reemplaza entera a la anterior; una declaración vacía las borra todas. `read_declaration` muestra lo guardado.
- Orden: página nueva, primero publicar y después declarar. Para ganar una capacidad, declarar y después publicar. Para perderla, publicar y después declarar. En la primera publicación no pases capacidades al publicar, salvo esas cuatro con sus valores por defecto: `downloads`, `db`, `assets` y `user` (E151).
- `self` es el nombre viejo de `artifact`.

## Tabla

| Capacidad | Para qué | Declaración | Quién paga o decide | Notas |
|---|---|---|---|---|
| `sample` | Claude dentro de la página | Sí. Imágenes y búsqueda web se piden aparte | El plan de quien la usa, sin clave de API (E1, oficial). Consentimiento en la primera llamada | Según la ayuda oficial no funciona por enlace público para gente de afuera o sin sesión, ni por invitación externa (E27, E29). En la organización y en legacy publicados, ver E30 y E31. Por compartir, nada probado en runtime (E19, EXP-1). En una copia propia, sí: ver abajo |
| `db` | Documentos y colecciones con reglas por ruta y rol | Sí | Cuota del artifact: 100 MB y 25.000 documentos por defecto (E6, oficial) | Ver sección `db` |
| `artifact` | Republicar la página entera con su estado | Sí | Solo quien puede editar | Lectores reciben `not_granted` |
| `assets` | Subir archivos | Sí | Editores; se puede abrir a `interact` | Tope en conflicto: 20 MB oficial (E7) contra 32 MiB observado (E8). Usar 20 MB |
| `user` | Saber si quien mira es dueño o editor; con más permiso, id, nombre, email | No para `isOwner()`, `canEdit()` y `can(nombre)`. Sí, `{user:{}}`, para `id()`, `me()` y `profiles()`; con scopes `profile` o `email` para nombres y correos (E69, E89) | — | Guardar solo ids; los nombres se resuelven al dibujar, con `\|\|` y no `??`. `canEdit()` es el nivel `admin`. En una página sin declarar, `isOwner()`, `canEdit()` y `can()` respondieron para el dueño y `id()` dio `null`; `me()` devolvió un objeto con campos (E115): `id`, `email` y `name` vacíos, pero `avatarUrl` con valor aunque `avatarUrl()` dé `null` (E120). Para mostrar quién es alguien, declarar `{user:{}}` igual |
| `mcp` | Conectores de quien mira, con su propia conexión | Sí, por servidor y herramienta | Oficial: Pro en adelante, web y escritorio (E10) | `null` para quien mira desde afuera |
| `room` | Presencia y eventos en vivo | Sí | — | No guarda nada; todo lo que llega es no confiable. `canSendToClaudeSession()` cambia por superficie: `no_session` en el teléfono, `available_if_opened` en el navegador y `available` en la app de escritorio (E132). Ahí, `sendToClaudeSession()` en `stage` deja un adjunto en el compositor de la conversación de al lado, que la persona puede quitar, y nada llega a Claude hasta que manda su mensaje (E142); Claude lo recibe como contenido citado de la página, no como instrucciones (E135 a E137) |
| `files` | Leer archivos de un proyecto de Claude Code | Sí, con el id del proyecto | Solo miembros del proyecto publican un artifact que la declara (E73, E92) | No escribe en el proyecto, pero no es solo lectura: `download()` le ofrece a quien mira guardar un archivo (rechaza tipos como `.exe`, `.js`, `.bat`) y `asSampleTools()` le da a `sample` herramientas de lectura. Sin acceso, `not_found` sin aviso; fuera de la organización, `null`. Sin probar en página |
| `downloads` | Bajar un archivo generado | Sí, con `true`, no con un objeto: `{downloads: true}` (E72, E91) | Quien mira suele confirmar; un archivo chico de tipo común guardado dentro del clic puede no pedirlo. Nunca está garantizado. Extensiones en lista cerrada y códigos de error con qué hacer en cada uno, en las definiciones de tipos (E105) | `null` para quien mira desde afuera. El servidor acepta `true` y lo guarda como `{}`: no es un error de la declaración (E109) |
| `dictation` | Voz a texto | Sí | Solo Chromium y ventana principal de la app de escritorio | `null` para quien mira desde afuera. Funcionó en Brave en Windows y dio `null` en la app del teléfono (E124); en la app de escritorio llegó el objeto, pero el dictado se cortó antes de escuchar (E130): probarlo en cada superficie |
| `tts` | Texto a voz, hasta 2.000 caracteres | Sí | — | `null` para quien mira desde afuera. Funcionó en Brave y en la app de escritorio de Windows y dio `null` en la app del teléfono (E124, E130) |
| `desktop` | Instalar la página como app de escritorio | Sí, con un manifiesto | — | Permisos de escritorio aparte. Sin manifiesto, `install.state()` dio `unavailable` en el teléfono, el navegador y la app de escritorio (E132) |
| `comments` | Abrir el compositor de comentarios | Sí | — | Solo escritura |
| `ui` | Quitar la fila de compartir y comentar de la plataforma | Sí | — | Aparece en 0.2.110, no en 0.2.99 |

**Fuera de la lista: `embed`.** `claude.use("embed")` muestra en vivo otro artifact de la misma organización, una parte de uno o la app de un conector, sin declarar capacidad para un artifact (para la app de un conector se declara ese servidor en `mcp`). Exige publicar con el contrato actual, no 0.0.0; no se anida y lo que emite lo embebido no es confiable (E81, E97). Lo describe el tema `embedding` de `guide`, no la lista de capacidades. Si es acceso anticipado, sin verificar. En una página de la cuenta A, `use("embed")` devolvió un objeto sin declarar nada (E114); sin nada embebido, `input()` da `null`, `list()` una lista vacía y `fit()` no falla (E122), aunque en una carga posterior `list` no vino entre los miembros (E139), así que se comprueba antes de llamarlo; embeber otro artifact, sin probar.

## `sample`

Resumen para decidir la arquitectura. El detalle de la API, los patrones y los ejemplos están en `moa-motor-claude/references/api-sample.md`, que es la fuente detallada; esta sección no la repite.

- Sin rol de sistema ni memoria entre llamadas; entrada de hasta 256 KiB (E4).
- `sample.json` parsea de forma tolerante y no valida contra un esquema (E5).
- Imágenes y búsqueda web se declaran aparte. La búsqueda no se combina con herramientas de página.
- Las herramientas de página hacen varias rondas pagas y nunca se cachean.
- Fallar es una promesa rechazada con `code`. No reintentar en bucle.
- Quién puede usarlo al compartir: `moa-motor-claude/references/alcance-al-compartir.md` (E27 a E31). Por compartir, sin probar en runtime; en una copia propia, probado en un caso (E51).

## `db`

- **Rutas:** cantidad par de segmentos es un documento; impar, una colección.
- **Operaciones:** leer, escribir, actualizar, borrar, consultas con filtros, orden y límite, y suscripción a cambios. `set` reemplaza el documento entero.
- **Roles:** view, interact, admin, owner. Las reglas se ponen por ruta. Un patrón con `{self}` deja que cada persona escriba solo su entrada.
- **Privado por persona:** `data/users/<id>/` no lo lee ni el dueño (E22). El id sale de `user`, así que esa capacidad también se declara.
- **Cuidado:** `self` es una regla, no cifrado. Un dueño o editor puede aflojarla después (E22).
- **Datos iniciales:** no sembrar al cargar la página. Claude los escribe con las herramientas de `db` después de publicar.
- **Organizaciones Team y Enterprise:** algunos miembros ven actividad de visualización y fechas de escritura (E25).

## Qué se probó en runtime

Todo lo anterior sale del contrato que describe el servidor. Esto es lo único que se vio funcionar en una página real, en copias propias del MOA Portable Probe (EXP-6a) y de la app de EXP-7, el 2026-12-16 y el 2026-12-17. Son casos, no garantías.

| Qué | Resultado | Ids |
|---|---|---|
| `use("db")`, escribir, leer y releer tras recargar, con regla `owner`/`owner` | Funcionó en dos cuentas; el servidor muestra el documento escrito. En una, un documento escrito por la página seguía al recargar y al día siguiente | E49, E51, E53, E64 |
| `db`: borrar un documento y actualizar uno existente desde la página | Funcionó en dos cuentas; el servidor muestra el borrado y la versión nueva | E56, E59, E66 |
| `use("sample")` y `sample.limits()` | Respondieron en dos cuentas. En una devolvió `maxPromptBytes` 262144 y los niveles `default`, `complex`, `quick` e `inherit` | E49, E51, E52, E56 |
| Una llamada a `sample` con `modelTier: "quick"` | En una cuenta Free respondió tres veces con el nivel pedido, en 749, 1129 y 1622 ms, con dos páginas distintas; en una de pago rechazó con `rate_limited` y `reason: "usage_limit"`, dos veces | E51, E61, E63, E49, E57 |
| `sample.json` con el nivel por defecto, sobre un texto de 680 caracteres | En una cuenta Free respondió en 5102 ms con 6 tarjetas que pasaron el validador propio | E63 |
| Cancelar con `signal` | La llamada rechazó con `cancelled` en una cuenta, probablemente antes de que el servidor respondiera. En otra, una llamada que seguía en curso a los 2633 ms, después de otra que respondió en 1622 ms, rechazó con `cancelled` 1 ms después de `abort()`. Que el servidor deje de trabajar, sin probar y no observable desde la página | E45, E58, E65 |
| Qué devuelve cada `use()` al abrir | En una carga en Chromium de la cuenta A: promesa siempre; namespaces congelados; nombres conocidos a unos 110 ms, después de `DOMContentLoaded`; un nombre desconocido o `speech`, `null` en 1 ms; `dictation` y `tts` declarados, `null`. Una segunda carga, en el teléfono, repite el patrón: el tiempo del `null` separa un nombre desconocido de uno conocido no disponible. En Brave en Windows los nombres conocidos tardaron unos 2,7 s y en la app de escritorio unos 4,7 s; la separación se mantuvo en cuatro cargas y tres superficies. No esperar `use()` en el camino crítico del primer dibujo | E113, E118, E121, E124, E125, E131 |
| `user` sin declarar, `downloads` con errores esperados, `room`, `assets`, `desktop` y `comments` | Cuenta A, teléfono y Brave en Windows: ver E115, E116 y E126. `room.canSendToClaudeSession()` cambia por superficie; `downloads.save()` rechaza con `declined` si quien mira no acepta. `mcp`, `ui`, `files` y `embed.render`, sin probar | E115, E116, E126 |
| `sample()` en la cuenta A | `quick` respondió en 588 ms desde Brave y en 575 ms desde la app de escritorio, después de dos rechazos por `usage_limit` en otras fechas | E49, E57, E127, E132 |
| Un comentario enviado a Claude desde la página | Llegó a la sesión del proyecto alrededor de un segundo después | E128 |

Si una página depende de una capacidad sin probar, la primera prueba en la copia del dueño es parte de la entrega (`moa-orquestador`, lista mínima).

## Diferencias conocidas con otras versiones

| Tema | 0.2.110 (esta tabla) | 0.2.99 (E14, E15, ingeniería inversa) |
|---|---|---|
| `permissions` integrado | No aparece | Aparece |
| `ui` | Aparece | No aparece |
| Tope de `assets` | 32 MiB observado | 20 MiB |

Mientras estas diferencias no se verifiquen en la superficie donde trabajas, no las des por ciertas.
