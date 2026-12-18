# Tipos nativos de artifact

Un tipo nativo es un artifact que se crea desde una plantilla de la plataforma, no desde una página HTML suelta. Su contenido vive en archivos del tipo, en `db` o en Claude Docs.

Revisado: 2026-12-16. Ids: `evidencia/registro.md` del repo.

## Tipos observados (E24, runtime-observado)

`list_types` devolvió diez tipos en el servidor MCP de esta fecha: Android widget, Data (dashboard), Design, Design System, Docs, Science file, Sheets, Slides, Whiteboard y Widgets (iOS).

Dónde guarda cada uno su contenido no está en esta referencia: pídelo con `describe_type` antes de escribir.

## Disponibilidad por plan (oficial)

| Plantilla | Planes | Estado |
|---|---|---|
| Docs, Slides, Design | Todos | Disponible |
| Data | Pro en adelante | Disponible |
| Sheets, Whiteboards | Pro en adelante | Beta (E17) |
| Motion | Team y Enterprise | Beta (E17). No apareció en `list_types` de esta fecha |

## Cuándo usar un tipo y cuándo una página

- **Tipo:** cuando el pedido es un documento, una hoja, una pizarra, un deck, un diseño o un dashboard estándar, y lo importante es editarlo y compartirlo.
- **Página:** cuando la lógica es propia: un flujo, un juego, una herramienta con reglas o una app que llama a Claude con un comportamiento específico.
- **Si dudas:** pregunta si la persona quiere editar el contenido a mano después. Si sí, conviene un tipo.

## Reglas

- Crea el artifact desde el tipo y llena su contenido con las herramientas que indica `describe_type`. `publish_version` los rechaza (E26).
- No conviertas un tipo a HTML para editarlo. Un tipo no es una página.
- La beta "Ask Claude from inside an artifact" no está en Docs, Sheets, Whiteboards, Motion ni Data (E9). Es la beta de edición asistida, no una limitación de `sample`.
- Para portar un tipo se usan sus propios archivos, no una captura en HTML. El formato de `references/empaquetado/` todavía no cubre tipos (E40).
