---
name: cvflow-haiku-pipeline
description: Usa la lógica de CVflow (Base Profesional, perfiles, análisis de oferta, changelog de cambios y exportación) como pipeline de Artifact, con Haiku haciendo parsing y tailoring mediante complete() y con validación anti-fabricación. Úsala al construir una versión de CVflow dentro de Claude Artifacts.
---

# cvflow-haiku-pipeline

Orquesta la lógica de CVflow desde un Artifact. No reconstruyas esa lógica: orquéstala.

CVflow ya define la arquitectura: Base Profesional como fuente de verdad, perfiles configurables, análisis de oferta, changelog de cambios propuestos, validador anti-fabricación y exportación multi-formato.

## Instrucciones

1. Entrada: el usuario pega su Base Profesional (o la importa desde el JSON exportable de CVflow) y una oferta laboral.
2. Pipeline de tres llamadas a `window.claude.complete()` con prompts endurecidos (ver `artifacts-complete-hardening`):
   a) Parseo: Haiku extrae una estructura JSON normalizada de la oferta (requisitos, skills, seniority, keywords ATS).
   b) Fit: Haiku compara la oferta normalizada contra la Base Profesional y devuelve `{matchedSkills, missingSkills, fitScore, suggestedChanges}`.
   c) Tailoring: Haiku genera el changelog de cambios propuestos sobre la Base Profesional, con el texto final exacto de cada cambio. El Artifact NO aplica nada automáticamente: muestra el changelog y deja que el usuario acepte, rechace o edite cada propuesta, igual que hace CVflow.
3. Validación anti-fabricación: antes de renderizar una propuesta, verifica que toda tecnología mencionada en el texto generado exista en la Base Profesional. Si falta, descarta la propuesta y márcala como inválida.
4. Persistencia: guarda la Base Profesional y los perfiles con `window.storage` (`shared: false` por defecto; los datos personales no deben ser visibles para otros). Solo usa `shared: true` si el usuario pide explícitamente una versión pública de su CV.
5. Exportación: genera el texto final en Markdown o texto plano y ofrece un botón "Copiar"; no intentes descargas ni PDF (el sandbox las bloquea).
6. Búsqueda agéntica: si el servidor lista una capability de búsqueda web o acceso a datos, úsala para buscar ofertas o recursos a partir del CV. Si no existe, dilo explícitamente y no finjas que puedes buscar.

Privacidad: CVflow excluye estructuralmente teléfono, email, expectativa salarial y notas privadas de todo prompt (`redactBase()`). Esa disciplina debe replicarse en el Artifact.

## Combinaciones

- Con `artifacts-complete-hardening`: cada etapa del pipeline.
- Con `artifacts-storage-shared`: persistencia de Base y perfiles.
- Con `artifacts-versioning`: iterar sobre el changelog sin regenerar todo.

## Cuándo no usarla

- Cuando el consumo de tokens debe facturarse a la cuenta del creador: `complete()` factura al espectador autenticado y no permite redirigir la facturación. La única vía es pre-generar los resultados con tu cuenta; el Artifact se convierte entonces en un catálogo pre-generado, no en una app interactiva.
- Cuando el validador anti-fabricación no puede implementarse en el cliente (necesitas la Base Profesional completa en el navegador para verificar cada tecnología mencionada).
- Para datos sensibles sin `shared: false` y sin validar que la Base no se filtre al prompt más allá de lo necesario.

Deuda pendiente: esta skill fusiona borradores en bruto sin verificar (incluido el bloque H2). Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior) antes de darla por buena.
