# Consejo sobre el plan de skill única

Fecha: 2026-12-18. Revisión del [plan de skill única](PLAN-SKILL-UNICA.md) antes de aplicarlo, con un método de consejo de cinco asesores tomado de una skill pública de terceros (se leyó solo su texto como método; no se ejecutó nada). Cinco perspectivas respondieron por separado (contraria, primeros principios, expansiva, lectora de afuera, ejecutora); después cinco revisores leyeron las respuestas anonimizadas y una síntesis cerró. Todo lo de abajo es paráfrasis; son opiniones de modelos, no evidencia del registro.

## Dónde coincide el consejo

- Una sola skill, corta. Nadie defendió tres.
- Medir con 3 chats y éxito 2/2 y 0/1 no prueba nada. Hace falta un set fijo con casos positivos, negativos y ambiguos (incluido inglés), varias corridas, y la tabla publicada.
- La descripción sola no gana contra el criterio del modelo (E158, E159). Hay una palanca determinista: una línea en las preferencias de la cuenta o en las instrucciones del proyecto que diga cargar la skill antes de crear o editar un artifact. La descripción queda como red.
- El valor está en los errores que la documentación del servidor no avisa, con el 422 de la primera publicación primero (E151, E157). Lo que Claude ya hace bien con las guías del servidor sobra.
- Para quien llega al repo: un antes y después concreto vale más que el número de afirmaciones; v1 no puede ser lo primero que se ve.

## Dónde choca

- "Cargarla siempre, aunque sea simple" contra "una página sin datos ni Claude es solo un HTML". Cuatro de cinco revisores eligieron como más sólida la respuesta que marcó esta contradicción: si en un caso simple la skill no aporta, el modelo hizo bien en saltearla.
- Granulares: una postura las posterga hasta que alguien las pida; el autor las pidió. Salen de la misma fuente, así que el costo es bajo si no se promocionan.
- Ampliar (sonda colectiva, banco de activación aparte, sección de amenazas) contra recortar. Los cinco revisores marcaron la ampliación como el mayor punto ciego por ir contra "sin sobreingeniería" y no resolver la activación.

## Puntos ciegos que encontró la revisión

- Falta una línea base: qué hace mal Claude sin la skill. Ese inventario define el contenido.
- Choque con la guía oficial: una skill que se carga siempre compite con las guías del servidor y, cuando cambien, puede empeorar el resultado. Hay que medir calidad del artifact, no solo activación.
- Costo de contexto de cargarla siempre, sin medir.
- La activación depende de superficie y modelo: cada medición lleva superficie, modelo y fecha.
- Publicar comportamiento no documentado del runtime y hallazgos de red team pide criterio de divulgación responsable y revisar términos de uso.
- Una skill pública es instrucción que corre en el Claude de otra persona: release con sha256, sin scripts en la skill y una nota de revisión.

## Recomendación

Aplicar el plan con estos ajustes (detalle en el plan, sección "Ajustes del consejo"):

1. `moa-maestro` única y corta; la regla anti-sobreingeniería se mantiene y la descripción deja de prometer "siempre".
2. Activación en dos capas: línea de preferencias como paso de instalación, descripción en palabras de usuario como red.
3. Contenido de la skill: solo errores y trucos probados, cada uno con versión de contrato y fecha; las hipótesis se quedan en el registro.
4. Medición con línea base: set fijo, sin skill, con skill y con preferencia, etiquetado por superficie y modelo.
5. Granulares como salida secundaria del empaquetador, en una sección avanzada.
6. Publicación: release con un zip y su sha256, README bilingüe arriba, antes y después del 422, tabla de activación medida, v1 en una carpeta de archivo. Nada de red team publicado sin divulgación previa.

## Lo primero

Correr la línea base sin la skill: el set fijo de pedidos en conversaciones nuevas, anotando cada falla. Decide qué entra en la skill antes de mover un archivo.
