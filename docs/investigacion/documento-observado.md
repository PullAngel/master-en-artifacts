# El documento de instrucciones observado: representación pública

Revisado: 2026-12-16. Fuente en el registro: F-OBS1. Afirmación relacionada: E43.

Este archivo explica qué es el documento, de dónde viene, cómo se analizó y qué se encontró. **No contiene el documento ni fragmentos de él**, y el documento no está en este repositorio. Todo lo que sigue está escrito con palabras propias.

**No es documentación oficial de Anthropic.** La documentación oficial es la ayuda pública de support.claude.com (F-OF1 a F-OF4). Este documento es material observado en una sesión: vale para esa superficie y esa fecha, y puede cambiar sin aviso.

## Procedencia

- **Qué es:** un archivo Markdown de unos 18 KB que el autor del proyecto aportó a esta investigación el 2026-12-16.
- **Cómo se obtuvo:** según el encabezado que escribió el autor, en una sesión de claude.ai con artifacts activos, usando Sonnet 5.5, y podría ser igual con otros modelos. Esta investigación no observó la obtención: es la descripción del autor.
- **Qué lo acompaña:** el propio autor lo tituló como un "posible" texto de instrucciones. Ese título es una hipótesis, no una afirmación verificada.

## Método de observación

1. Se leyó el archivo completo una vez, en una sesión de trabajo, sin copiarlo al repositorio.
2. Se describió su estructura (abajo) sin reproducir su redacción.
3. Se comparó su contenido con lo que devolvió, el mismo día, la herramienta `guide` (tema `pages`) del servidor de artifacts de una sesión de claude.ai (F-RT1).
4. Cada dato técnico que se usa en las skills se cruzó con la ayuda oficial cuando existía, y se registró con su id, su etiqueta y su confianza en `evidencia/registro.md`.

## Estructura, descrita con palabras propias

El archivo tiene dos partes.

**Parte 1: resumen del autor, en castellano.** Una introducción sobre qué cree que es el texto y seis temas numerados:

1. Flujo inicial y estructura básica de una página.
2. Indexación y privacidad (metadato de búsqueda).
3. Interfaz, navegación y almacenamiento.
4. Permisos, revisión externa y límites de archivos.
5. Ciclo de vida, herramientas y control de versiones.
6. Miniaturas.

**Parte 2: un texto en inglés con formato de guía.** Secciones sobre qué es una página, qué puede cargar, qué permite el marco donde se ve, quién puede verla, qué no pueden abrir personas de fuera de la organización, cómo se publica, qué se rechaza y cómo se agrega una miniatura opcional.

## Hallazgos

### Observación (lo que se vio)

- La parte 2 coincide casi palabra por palabra con la respuesta de `guide` (tema `pages`) observada el 2026-12-16 en el servidor de artifacts (E43).
- La parte 1 resume temas que también aparecen en esa respuesta; está redactada por el autor.
- Los temas cubren reglas de página que este repositorio ya documenta con palabras propias en `skills/moa-maestro/references/publicar/` (estructura HTML, sandbox y CSP, metadatos y datasets, publicación y versiones, errores).

### Inferencia (lo que se deduce, con riesgo de error)

- El texto parece ser la guía que una herramienta le entrega al modelo cuando la pide, más que un texto fijo de instrucciones de sistema. Se deduce de la coincidencia con `guide`; no se vio cómo se arma el contexto del modelo.
- Si es así, cualquier sesión con esa herramienta puede volver a leerlo, y su contenido depende de la versión del servidor (contrato 0.2.110 en la fecha observada).
- No hay forma de confirmar con este material si cambia según el modelo.

### Conclusión (cómo se usa en el proyecto)

- Se trata como evidencia runtime-observada de una superficie y una fecha, nunca como documentación oficial.
- Sus hallazgos útiles ya están en las skills, con palabras propias y con ids de evidencia. El repositorio no necesita el texto original.
- En una publicación se cita así: "guía que devolvió la herramienta `guide` del servidor de artifacts de claude.ai, observada el 2026-12-16", con el aviso de que puede cambiar.

## Lo que no se publica

- El documento, en todo o en parte.
- Fragmentos extensos o paráfrasis cercanas que permitan reconstruirlo.
- Identificadores de la sesión, de la cuenta o de artifacts que pudieran aparecer en material relacionado.
