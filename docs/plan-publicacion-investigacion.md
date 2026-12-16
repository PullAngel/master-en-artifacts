# Plan para publicar la investigación

Estado: planificación, 2026-12-16. Este archivo prepara el proyecto para que un artículo sobre la investigación pueda ser riguroso. No es el artículo.

## Qué se quiere poder contar

Cómo se investigó el entorno de Claude Artifacts, qué se observó directamente, qué confirma la documentación oficial, qué se comprobó con experimentos y qué sigue siendo hipótesis o reconstrucción. Incluye el análisis del documento de instrucciones observado en el entorno de Artifacts.

## Clases de material

Cada pieza lleva una de estas clases. Nunca se presenta una clase como otra.

| Clase | Ejemplo | Cómo se cita |
|---|---|---|
| Oficial | Artículos de support.claude.com | Enlace y fecha de lectura |
| Observado directamente | Respuestas de `describe_capabilities` o `guide` en una sesión | Superficie, contrato, fecha. Resumen propio |
| Experimento | Resultados de EXP-1 a EXP-5 | Procedimiento, cuentas y planes usados, fecha, resultado tal cual |
| Inferencia | "El contrato contempla páginas de otra organización" (E37) | Marcada como inferencia, con la evidencia de la que sale |
| Reconstrucción o ingeniería inversa | Diferencias con 0.2.99 tomadas de una filtración | Marcada como tal; nunca como documentación |
| Anotación del autor | Opiniones, conclusiones, decisiones de diseño | Separada visualmente del material citado |

Un documento experimental o una sesión observada no se presentan como documentación oficial completa.

## Procedencia mínima por pieza

Cada afirmación que llegue al artículo tiene en `evidencia/registro.md`:

- id (E…), fuente (F-…), fecha de lectura u observación;
- etiqueta y confianza;
- si viene de un experimento, el id del experimento y su fecha.

Lo que no está en el registro no se afirma en el artículo.

## Material crudo

El material crudo (transcripciones de sesiones, respuestas completas de herramientas, el archivo de instrucciones observado) **no está en el repo** y no entra sin pasar esta revisión:

1. **Credenciales:** tokens, claves, cookies, encabezados de autorización.
2. **Identificadores privados:** ids de cuenta, organización, sesión, proyecto, artifact, slugs, ids de mensaje, correos.
3. **Datos de sesión:** URLs firmadas, rutas internas, nombres de host internos, marcas que el entorno usa para sí.
4. **Información sensible:** datos de personas, contenido de conversaciones ajenas al tema.
5. **Documentación de terceros:** el texto completo de instrucciones o guías del servidor de Anthropic no se publica. Se publican hallazgos resumidos con palabras propias y, si hace falta, citas breves identificadas como tales.

Cada pieza revisada se guarda con dos partes separadas: el fragmento original (marcado como cita, con fecha y superficie) y la anotación del autor. Así se puede distinguir siempre qué es del entorno y qué es conclusión.

Estructura propuesta, cuando haya material revisado:

```
investigacion/
  README.md            método, clases de material, cómo leer
  fuentes/             solo fragmentos revisados, uno por archivo, con encabezado de procedencia
  anotaciones/         notas del autor, enlazadas a fragmentos por id
  experimentos/        resultados de EXP-1 a EXP-5 con fecha y cuentas usadas (sin ids privados)
```

## Decisiones que necesitan al autor

| Decisión | Por qué importa |
|---|---|
| Si se publican citas textuales del documento de instrucciones, y cuánto | Riesgo de reproducir documentación privada de Anthropic. Propuesta: solo resúmenes y citas breves |
| Si se mantiene F-LEAK como fuente citada | Enlaza a material filtrado de terceros. Propuesta: mencionarlo como pista de versión sin enlazar, o quitarlo de la versión pública del registro |
| Si el artículo describe el método de obtención del documento observado | Tiene que quedar claro que se obtuvo de herramientas disponibles en la propia sesión, sin eludir protecciones |
| Fecha de corte | Todo lo observado vale para esa fecha; el contrato cambia |

## Lo que hoy puede trabar la publicación

- `evidencia/registro.md` mezcla en una misma tabla fuentes oficiales y una filtración (F-LEAK). Para publicar, conviene separarlas o quitar el enlace.
- Las skills citan ids E del registro: si el registro cambia de forma, hay que mantener los ids estables.
- EXP-1 está sin correr: cualquier afirmación del artículo sobre Claude en artifacts compartidos tiene que decir "según la ayuda oficial" y "sin probar".
- El Doc de auditoría de la v2 es privado y menciona la organización personal del autor. No se publica tal cual.
