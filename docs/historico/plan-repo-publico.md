# Plan del repo público

> Documento de planificación interna, movido a `docs/historico/` el 2026-12-17. No es documentación de uso. Su tabla "Estado al 2026-12-17" sigue siendo la lista de pendientes de publicación. F-LEAK ya no se enlaza (ver el historial de cambios de `evidencia/registro.md`).

Estado: borrador de planificación, 2026-12-16. No es documentación final. Nada de lo marcado "pendiente de verificar" se convierte en instrucción hasta comprobarlo.

## Dos contextos que no se mezclan

| | Integración personal | Repo público |
|---|---|---|
| Para quién | El autor, con su segundo cerebro | Cualquiera que llega desde GitHub |
| Qué supone | `indice-biblioteca.md`, alias A–H, carpetas propias, instalador propio | Solo lo que está en este repo |
| Dónde vive | Fuera del repo, en el segundo cerebro del autor | `skills/moa-*`, `docs/`, `evidencia/`, `herramientas/`, `LICENSE` |
| Quién depende de quién | La capa personal lee el repo | El repo no lee nada de la capa personal |

Principios:

1. **Autocontenido.** Cada skill pública funciona con su carpeta y, como mucho, con otras skills `moa-` que nombra como dependencia opcional.
2. **Sin rutas locales ni archivos privados.** Ninguna skill pública menciona `indice-biblioteca.md`, alias A–H ni carpetas del autor.
3. **Cada skill dice lo que necesita:** superficie, herramientas, capacidades, otras skills, y qué hace si faltan.
4. **Sin compatibilidad no verificada.** Lo que no se probó se marca como pendiente con su experimento.
5. **La capa personal se conserva fuera del repo.** Los alias A–H no se borran ni se imponen: el autor los guarda en su segundo cerebro. Desde el 2026-12-16 la carpeta `integracion-personal/` ya no está en la rama, aunque sigue en el historial de git del commit ef17cef.

### Estado al 2026-12-16

| Comprobación | Estado |
|---|---|
| Skills `moa-` sin referencias a `indice-biblioteca.md` ni códigos A–H | Hecho (validador) |
| Alias A–H fuera del repo | Hecho: carpeta quitada de la rama; copia entregada al autor |
| Mapa v1 a v2 por nombre de skill, público | Hecho: `skills/moa-orquestador/references/mapa-v1-v2.md` |
| Cada SKILL.md con sección de dependencias | Hecho en las 6 `moa-` |
| Licencia | Hecho: MIT en `LICENSE`, alcance en `AVISO-TERCEROS.md` |
| README principal | Preparado en la rama para la v2; el de la v1 queda en `docs/historico/README-v1.md`. Entra a `main` junto con la v2, nunca después |

### Estado al 2026-12-17

| Comprobación | Estado |
|---|---|
| README al día con 7 skills, EXP-6b y EXP-7, y con el tipo de cada prueba | Hecho |
| `docs/catalogo.md` (documento 4 de la tabla de abajo) | Hecho: skills `moa-` con su caso real y su estado de instalación, planificadas y las 28 de la v1 |
| `docs/instalacion.md` (documento 2) | Parcial: solo lo oficial y lo comprobado en el entorno. Se reescribe después de EXP-4 |
| Prueba de sala limpia, fase 1 | Hecha el 2026-12-17 en un clon nuevo: todas las comprobaciones pasan, sin rutas locales ni referencias a la capa personal |
| Prueba de sala limpia, fase 2 | Preparada como EXP-4 (`evidencia/experimentos/exp-4-instalacion.md`, zips con `herramientas/empaquetar_skills.py`). Sin correr |
| Coherencia entre README, catálogo y orquestadora | Automatizada: `herramientas/validar_documentos.py` |
| Documentos 3, 5, 6, 7 y 8 de la tabla de abajo | Sin escribir |

## Documentación pública planificada

| # | Documento | Contenido | Se puede escribir ya | Pendiente de verificar |
|---|---|---|---|---|
| 1 | `README.md` | Qué es, para quién, estado de cada skill, enlaces a 2 a 8 | Sí, con el estado real | Que la instalación funcione tal como se describa |
| 2 | `docs/instalacion.md` | Una sección por entorno, solo con lo verificado | Parcial | Ver tabla de instalación |
| 3 | `docs/primer-uso.md` | Un recorrido corto: pedir una app simple con la orquestadora | El texto, sí | Que la selección por descripción la elija (E33) |
| 4 | `docs/catalogo.md` | Las skills `moa-` y las 28 de la v1 con estado: vigente, a actualizar, legacy, ejemplo | Sí | — |
| 5 | `docs/guia-de-uso.md` | Prompts copiables, cómo nombrar una skill en el pedido, cómo combinarlas | Sí | Que nombrar la skill la active en cada superficie |
| 6 | `docs/compatibilidad.md` | Superficies, contratos observados, mecanismos de compartir, límites | Sí, con etiquetas | EXP-1, EXP-3, EXP-4, EXP-6 |
| 7 | `docs/investigacion.md` | Procedencia y método; observado, oficial, experimental, hipótesis | Sí (ver `plan-publicacion-investigacion.md`) | Revisión de material crudo |
| 8 | `docs/problemas-y-contribuciones.md` | Síntomas frecuentes, cómo reportar, cómo validar una contribución | Sí | — |

### Instalación: qué está verificado

| Entorno | Lo que dice la fuente oficial | Pendiente |
|---|---|---|
| claude.ai | Requiere ejecución de código; se sube un zip con la carpeta de la skill como raíz; el nombre de la carpeta tiene que coincidir con el `name`; descripción hasta 200 caracteres; cada skill se enciende o apaga (E11, E33) | Si acepta `SKILL.md` en mayúsculas (EXP-4). Si sube bien una skill que referencia carpetas de otra (`../moa-arquitectura/…`) |
| Claude Code, vía sincronización | Las skills de claude.ai sincronizan desde la versión 2.1.273 si la sesión no usa clave de API (E13) | Probarlo con estas skills |
| Claude Code, instalación local de archivos | Sin fuente oficial leída en esta investigación | Leer la documentación de Claude Code y probar |
| API | La ayuda menciona skills en beta con la herramienta de ejecución de código | Sin procedimiento verificado |

No se escribe un paso de instalación que no esté en esta tabla como verificado.

## Prueba de sala limpia (diseño)

Objetivo: comprobar que alguien que solo tiene el repo público puede instalar y usar la biblioteca sin el segundo cerebro, el índice ni los alias.

**Participante:** una persona o una sesión de Claude sin acceso a nada del autor. Recibe solo la URL del repo.

**Fase 1, estática (se puede hacer ya):**

1. Clonar en una carpeta vacía.
2. Correr `python3 herramientas/validar_skills.py .`.
3. Buscar en `skills/moa-*` las cadenas `indice-biblioteca`, rutas absolutas y códigos A–H. Esperado: cero.
4. Seguir cada referencia de cada SKILL.md y comprobar que existe.
5. Leer el README y anotar cada paso que no se puede hacer solo con el repo.

**Fase 2, con cuenta externa (requiere cuentas y planes):**

1. Subir `moa-orquestador` y `moa-arquitectura` a claude.ai desde una cuenta que nunca vio el proyecto. Anotar errores de subida (EXP-4).
2. Pedir "quiero una app que resuma mis notas con Claude" sin nombrar skills. Anotar si alguna se activa (E33).
3. Repetir nombrando `moa-orquestador`. Anotar qué cambia.
4. Comprobar si la orquestadora deriva bien cuando `moa-motor-claude` no está habilitada.
5. Repetir 1 a 4 en Claude Code, por sincronización y por instalación local.

**Criterio:** la prueba pasa si ninguna fase necesita información fuera del repo. Cada paso que falle se anota como error de documentación, no se corrige con conocimiento del autor.

## Bloqueos y decisiones pendientes

| Bloqueo | Por qué afecta | Propuesta |
|---|---|---|
| README de `main` sigue siendo el de la v1 | Quien llega a `main` hoy ve la v1 como base | Decidido: el README nuevo está en la rama y entra con la v2 |
| 23 de 28 descripciones de la v1 pasan los 200 caracteres (E12) | Según la ayuda, no se suben así a claude.ai | Decidido: no se reescriben ahora. El README las presenta como material histórico |
| Solo en español | Limita el público | Decidir si se agrega inglés y cuándo |
| `SKILL.md` contra `skill.md` (EXP-4) | La instalación puede fallar en alguna superficie | Correr EXP-4 antes de escribir `instalacion.md` |
| Referencias entre skills con `../` | Puede no resolverse si las skills se instalan por separado | Probar en la fase 2; si falla, cada skill nombra la otra sin ruta |
| `integracion-personal/` en el historial de git (commit ef17cef) | Quien revise el historial de la rama puede verla | Quitarla del historial exige reescribirlo; no se hizo. Decisión del autor antes de integrar en `main` (por ejemplo, integrar con un squash que no incluya ese commit) |
| F-LEAK cita un repositorio de prompts filtrados | Problemas de reputación o de términos al difundir | Ver `plan-publicacion-investigacion.md` |
| `moa-empaquetado` sin prueba entre cuentas | Es central para compartir apps con Claude | EXP-6a corrido el 2026-12-16: un caso funcional en una cuenta Free (E51). Anunciarla como probada en ese caso, no como garantía; EXP-6b sigue pendiente. Actualización del 2026-12-17: EXP-6b corrió en la cuenta B con la app de EXP-7 y funcionó de punta a punta, salvo leer la declaración y las reglas desde ese chat (E60 a E66) |
| Validador del repo | Antes vivía fuera del repo | Ahora en `herramientas/validar_skills.py` |
