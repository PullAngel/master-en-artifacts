# Consejo: cómo compartir un artifact completo y funcional sin hacer público el propio

Fecha: 2026-12-16. Rama: `v2/paso-1-base`. Ids de evidencia: `evidencia/registro.md`.

**Actualización del 2026-12-16, después del análisis:** EXP-6a se corrió. En una cuenta Free nueva, la reconstrucción independiente (O6) publicó la copia y `db` y `sample` respondieron para la cuenta dueña de la copia (E51); la declaración guardada no se pudo leer (E50). Es un caso, no una garantía. El texto de abajo queda como se escribió antes de esa prueba. Resultados en [`../evidencia/experimentos/exp-6a-resultados.md`](../evidencia/experimentos/exp-6a-resultados.md).

## Método y sus límites

Se aplicó el método del repo `aiwithremy/claude-skills-llm-council` (fuente F-REF1, leída el 2026-12-16): la pregunta se encuadra de forma neutral, cinco asesores responden cada uno desde su ángulo (Contrarian, First Principles, Expansionist, Outsider, Executor), se revisan entre sí de forma anónima (cuál es la respuesta más fuerte, cuál el mayor punto ciego, qué se les escapó a todas) y un presidente sintetiza bajo cinco títulos.

Límites de esta aplicación, dichos antes del resultado:

- Las cinco posturas y las revisiones las escribió una sola sesión de Claude, no cinco instancias independientes. El anonimato de la revisión no fue real. El método sirve acá como estructura para no cerrar la pregunta antes de tiempo, no como votación.
- Ninguna opción se probó en runtime. Las afirmaciones sobre qué funciona vienen de la ayuda oficial (E27 a E31) o de descripciones de herramientas (E40 a E42); todo lo demás queda como experimento (EXP-1, EXP-6).
- Se usó solo el método del repo citado. No se copió texto de ese repo.

## La pregunta encuadrada

El autor tiene en su cuenta de claude.ai un artifact que usa Claude (`sample`) y puede usar `db`. Quiere que otras personas, también de otras cuentas y organizaciones, usen esa app completa, incluida la parte con Claude, sin publicar su artifact y sin darles acceso a sus datos. Busca la forma con menos fricción para quien recibe.

Lo que ya se sabe (oficial, sin probar en runtime):

- Quien es dueño de la página puede usar Claude en ella, con cargo a su propio plan (E1).
- Por enlace público, la parte con Claude no funciona para gente sin sesión o de fuera de la organización (E27).
- Por invitación por email a gente de afuera, tampoco, salvo pedirle cambios a un Doc con su propio Claude (E29).
- Dentro de la organización, la ayuda no dice nada sobre la parte con Claude (E30).
- Los legacy publicados desde un chat piden registrarse y cuentan en el límite de quien usa, pero ya no se crean (E31).

## Opciones comparadas

| # | Opción | ¿Hace público el artifact propio? | Claude para quien recibe | Fricción para quien recibe | Evidencia | Sin probar |
|---|---|---|---|---|---|---|
| O1 | Uso en la propia cuenta | No | Solo el dueño | — | E1 | EXP-1h |
| O2 | Enlace público del artifact propio | Sí | No, según la ayuda | Mínima (abrir un link) | E27 | EXP-1a, 1b |
| O3 | Invitación por email externa | No es público, pero da acceso al artifact propio | No, según la ayuda (salvo Docs) | Baja | E29 | EXP-1c, 1d |
| O4 | Compartir en la organización | No | Sin dato oficial | Baja si ya son miembros; alta si hay que sumarlos | E30, E37 | EXP-1e |
| O5 | Legacy publicado | Sí | Pide registro | Baja, pero no se pueden crear nuevos | E31 | EXP-1f, 1g |
| O6 | Reconstrucción independiente (empaquetado inverso) | No: quien recibe nunca abre el artifact propio | Sí en teoría: queda como dueño de su copia (E1) | Media: un pedido a su propio Claude y un permiso | E1, E40 | EXP-6 |
| O7 | Copiar archivos desde un artifact al que fue invitado | No es público, pero requiere invitarlo | Sí en teoría, en su copia | Media; `index.html` no se copia | E41 | EXP-6c |
| O8 | Referencia a archivos de otro artifact (versión exportada) | Sin dato | Sin dato | Sin dato | E42 | Sin experimento: falta documentación |
| O9 | Versión sin Claude por enlace o invitación | Según el mecanismo | No hace falta | Mínima | E27, E29 | — |

O9 no responde la pregunta, pero sirve cuando la parte con Claude es un extra.

## Los cinco asesores

**Contrarian.** El empaquetado inverso no comparte la app: crea una copia que se separa desde el primer día. Las correcciones no llegan solas, cada copia gasta el plan de su dueño y nadie garantiza que quien recibe tenga las herramientas para publicar en su cuenta. Además, pedirle a tu propio Claude que lea un paquete ajeno es instalar código de un tercero: el mismo riesgo de inyección y exfiltración que la ayuda advierte para skills (E35). Y nada de esto está probado: el caso del dueño funciona en la cuenta del autor, no se sabe en una cuenta nueva con otro plan.

**First Principles.** Quien recibe no necesita el artifact del autor: necesita el comportamiento. Ese comportamiento es código, una declaración de capacidades, reglas de datos y, a lo sumo, datos de arranque no personales. La instancia (con sus datos y su historial) es lo que no se quiere compartir. Entonces la unidad de distribución es la fuente, no la instancia. Y el único caso en que la ayuda dice que Claude funciona es cuando quien usa es dueño (E1). Distribuir fuente para que cada uno sea dueño de su copia es la consecuencia directa, no un truco.

**Expansionist.** Si el paquete tiene un formato fijo (manifiesto, hashes, declaración, reglas, semillas, una ruta de diagnóstico), sirve para toda la biblioteca: cada ejemplo del repo se publica como paquete, el README trae un único texto para pegar en Claude y cualquiera reconstruye en un minuto. Con versiones en el manifiesto, una actualización es otro paquete y se puede comparar. El mismo formato sirve de respaldo personal del autor.

**Outsider.** "¿Por qué no puedo abrir el link y ya?" Eso hay que contestarlo en una línea antes de pedir nada. Después, el pedido tiene que ser uno solo: "pega esto en Claude". Palabras como manifiesto, declaración o semillas no tienen que aparecer para quien recibe; para esa persona existe "el paquete" y "el chequeo".

**Executor.** El primer paso es chico: empaquetar la propia sonda de EXP-1 (un `index.html` y `{sample:{}}`) y reconstruirla en la cuenta B. Esa sola prueba dice si un tercero puede publicar desde un paquete, si la declaración se aplica en su cuenta y si `sample` le responde como dueño. Recién después, una app con `db` y semillas.

## Revisión entre pares

(Respuestas anonimizadas como A a E durante la revisión; acá se muestran con su nombre.)

- **Más fuerte:** First Principles, por separar fuente de instancia; Executor como segunda, porque convierte la idea en una prueba que la puede tumbar.
- **Mayor punto ciego:** Expansionist da por hecho que quien recibe tiene herramientas para publicar archivos y declarar capacidades. Eso se observó en una sesión de claude.ai con el servidor de artifacts (F-RT1), no en todas las superficies ni planes.
- **Lo que se les escapó a todos:**
  - O4: si quienes reciben están en la misma organización Team o Enterprise, compartir por rol puede ser lo de menor fricción, y hoy no hay dato (E30). E37 sugiere que existe algún uso entre organizaciones, sin decir cuál.
  - "Sin acceso público" no es lo mismo que "sin acceso": una invitación privada sirve para mostrar la app aunque la parte con Claude no funcione.
  - Quien recibe tiene que tener un plan que permita crear artifacts que usen Claude; no se verificó qué planes.

## Síntesis del presidente

**Dónde coinciden.** Para gente de otra cuenta que necesita la parte con Claude, el único camino con respaldo en la ayuda es que esa persona sea dueña de su propia copia. Ninguna opción con enlace o invitación al artifact propio cumple las dos condiciones a la vez.

**Dónde chocan.** Contrarian ve una copia divergente con riesgos de seguridad; First Principles y Expansionist ven el diseño correcto. Los dos tienen razón: la reconstrucción resuelve el alcance y crea un problema de actualización y confianza que hay que manejar en el formato.

**Puntos ciegos que el consejo detectó.** Herramientas de publicación de quien recibe, plan necesario, comportamiento dentro de la organización, y la copia entre organizaciones invitadas (O7), que aparece en las descripciones de herramientas y no en la ayuda.

**Recomendación.** Tres caminos según quién recibe, no uno:

1. **Gente de otra cuenta que necesita Claude:** reconstrucción independiente desde un paquete (O6), entregada como archivos del repo o un zip más un único texto para pegar en su propio Claude. Quien recibe nunca abre el artifact del autor. El paquete no lleva datos personales, declara todo lo que usa, trae hashes para verificar los archivos y una ruta de diagnóstico para confirmar que Claude responde. Es el foco de `moa-empaquetado`. No está probado (EXP-6).
2. **Miembros de la misma organización:** compartir por rol puede ser más simple; queda abierto hasta EXP-1e.
3. **Solo mostrar:** invitación privada o versión sin Claude (O3, O9).

El empaquetado inverso no es la única forma de distribuir una app con Claude; es la que hoy tiene respaldo para gente de afuera sin exponer el artifact propio.

**Lo primero que hay que hacer.** EXP-6a: reconstruir la sonda en la cuenta B desde su paquete (desde el 2026-12-16, con el MOA Portable Probe en lugar de la sonda; ver `evidencia/registro.md`) y anotar qué herramientas tuvo, qué pidió confirmar y qué devolvió `sample`.

## Qué queda sin probar

| Pregunta | Experimento |
|---|---|
| ¿`sample` le responde al dueño de una copia reconstruida en otra cuenta y otro plan? | EXP-6a |
| ¿Se reconstruye una app con `db`, reglas y semillas sin pasar datos personales? | EXP-6b. Corrido en la cuenta B el 2026-12-16 y el 2026-12-17: sí para `db`, semilla, Claude y persistencia (E60 a E66); las reglas no se pudieron leer desde ese chat |
| ¿Funciona la copia de archivos desde un artifact de otra organización que invitó, y qué falta además de `index.html`? | EXP-6c |
| ¿Qué pasa dentro de la organización por rol? | EXP-1e |
| ¿Qué pasa por enlace público e invitación en la práctica? | EXP-1a a 1d |
| ¿Qué planes permiten crear artifacts que usan Claude? | Pendiente de fuente oficial |
| ¿Qué es la "versión exportada" de un archivo referenciado? | Sin experimento hasta tener documentación |
