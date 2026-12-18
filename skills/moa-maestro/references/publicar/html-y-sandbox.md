# HTML, CSP y sandbox

Reglas que aplica el servidor MCP de artifacts a una página, resumidas con palabras propias desde la guía de la sesión del 2026-12-16 (F-RT1, runtime-observado). Si la guía de tu sesión dice otra cosa, manda la guía.

## Documento

- Un documento HTML completo que empieza con `<!DOCTYPE html>`. Lo que no se lee como HTML se rechaza. Markdown se convierte a una página HTML antes.
- `<title>` obligatorio; en un artifact nuevo, el mismo texto que el título de la publicación.
- Viewport con `width=device-width`. `viewport-fit=cover` solo si la página agrega relleno con `env(safe-area-inset-*)`.
- Hasta 16 MiB por página.
- En Claude Code la herramienta pone el esqueleto (E14, ingeniería inversa): no escribas `<!DOCTYPE>` ni `<html>` ahí.

## Qué puede cargar (CSP)

Todo lo que no está en esta lista, salvo los archivos propios del artifact, lo bloquea el navegador sin error visible en la página.

| Recurso | Permitido |
|---|---|
| Scripts | En línea; `cdnjs.cloudflare.com` (preferido), `cdn.jsdelivr.net/npm/`, `cdn.jsdelivr.net/pyodide/`, `cdn.jsdelivr.net/gh/python-visualization/`, `unpkg.com`, `cdn.tailwindcss.com`, `code.jquery.com`, `cdn.plot.ly` |
| Hojas de estilo | En línea; `fonts.googleapis.com`, `cdnjs.cloudflare.com`, `cdn.jsdelivr.net/npm/`, `unpkg.com` |
| Fuentes | `fonts.gstatic.com` vía Google Fonts; los mismos CDN de estilos; `data:` |
| Imágenes y medios | Solo `data:` y `blob:`. Una imagen remota no carga, aunque la pida una librería |
| `fetch`, XHR, WebSocket | Solo a los archivos propios del artifact. Ningún otro host |

La v1 (`csp-allowed-hosts`) suponía que `fetch` podía llegar a hosts externos: ya no es así.

Para librerías: una versión UMD fijada, con al menos dos semanas de publicada, y solo si hace trabajo real.

## Qué bloquea el marco

| Bloqueado o ignorado | Alternativa |
|---|---|
| `alert`, `confirm`, `prompt` | Diálogos construidos en la página |
| `window.print`, descargas iniciadas por la página | Botón Copiar, o la capacidad `downloads` |
| Leer el portapapeles | El pegado de la persona funciona; escribir con `navigator.clipboard.writeText` solo desde un clic |
| Cámara, micrófono, ubicación, movimiento, captura de pantalla, Web Share | Entrada de archivos y arrastrar; `dictation` para voz |
| Service workers, WebRTC, `<object>`, `<embed>`, iframes de otros sitios | Sin alternativa |
| `window.open` | Un `<a href>` normal, que se abre fuera de la página |

- `mailto:` y `tel:` fallan para muchas personas: deja el enlace y muestra la dirección o el número como texto. Nunca digas que un mensaje se envió.
- Un formulario no tiene adónde enviar: maneja `submit` con `preventDefault()`.
- Pantalla completa, bloqueo del puntero y reproducción de audio, solo desde un clic y con `catch`.
- Funcionan: entrada de archivos, archivos arrastrados, Web Workers desde archivos propios o `blob:`.
- Carrusel o galería horizontal: desplazamiento nativo con `scroll-snap`, botones Anterior y Siguiente y flechas del teclado.

Si algo bloqueado tiene una capacidad que lo provee (`downloads`, `dictation`, `db`), se decide en `references/arquitectura/`. Si ninguna lo provee, dile a la persona qué no va a funcionar; no lo simules.

## Estado local y rutas

- `localStorage`, `sessionStorage` e IndexedDB guardan en el navegador de una sola persona. Sobreviven a una republicación, no llegan a nadie más ni a Claude, y pueden faltar o lanzar error. Solo para comodidades (una pestaña recordada, un borrador sin enviar), con `try/catch`. Al cambiar la página, lo ya guardado tiene que seguir cargando.
- Entre la URL y `location.hash` solo pasa un `#nombre` simple: letras ASCII, dígitos y guiones. Nada de `#/ruta`, `#clave=valor`, `pushState` ni query string.
- Nombres reservados por claude.ai que no se usan como hash: `settings`, `sidebar`, `customize`, `upgrade`, `downloads` y los que empiezan con `comment-`.
- Rutas por hash solo si la página tiene varias vistas que valga la pena enlazar. Nada privado en el hash: queda en el historial y en los links copiados.

## Revisión para gente de afuera

Cada archivo de una versión se revisa después de publicar para poder abrirse fuera de la organización del dueño. Si un archivo no se puede revisar, nadie de afuera abre esa versión, ni por invitación ni por enlace público; la gente de adentro sí. No se pueden revisar:

- Un archivo con varios cientos de URIs `data:` distintas.
- Medios en AVIF, HEIC o M4A. Usa JPEG, PNG, GIF o WebP; MP4 o WebM; MP3 o WAV.
- Un documento con `<head>` dentro de un atributo, como `<iframe srcdoc>`. Pon la página interna en su propio archivo y cárgala con `src`.

Publicar sin error no significa que alguien de afuera pueda abrirla.

## Valores que vienen de afuera

Lo que llega de archivos, `db`, conectores, Claude u otras personas es texto: `textContent`, o escapa `& < > " '` antes de armar HTML o SVG. Solo se enlazan URLs `https://`. Detalle en `../moa-arquitectura/SKILL.md`, regla de inserción.
