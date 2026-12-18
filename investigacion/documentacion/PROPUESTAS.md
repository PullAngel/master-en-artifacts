# Propuestas: experimentos ingeniosos y skills fuera de la caja

Fecha: 2026-12-18. Estado: propuestas, sin implementar salvo donde se dice. Completan las ideas A a K de `SEGUNDA-REVISION.md` con lo que apareció en las consultas en vivo de hoy (E104 a E108). Cada propuesta dice qué evidencia necesita antes de existir y un juicio franco.

## Lo que cambió el panorama hoy

Tres hallazgos abaratan mucho la investigación:

1. **El servidor tiene memoria de versiones (E104).** Pedir `describe_capabilities` para un artifact concreto devuelve el texto del contrato en que quedó ese artifact. Cada artifact viejo de la cuenta es una ventana a una versión anterior. Comparar versiones deja de depender de haber guardado el texto.
2. **Las definiciones de tipos son el contrato completo (E105).** Con tipos activados, cada capacidad trae sus códigos de error, límites y formas de respuesta. Es mucho más que el texto corto que veníamos resumiendo.
3. **El registro puede volver solo (EXP-8).** Una página escribe en `db` y Claude lo lee con `db_get`, también con `asLevel` más bajo. Nadie copia y pega, y la lectura del servidor corrobora lo que vio la persona.

## Experimentos

| # | Idea | Cómo convierte la hipótesis en algo observable | Uso que gasta | Necesita antes |
|---|---|---|---|---|
| P1 | **Arqueología de versiones** | Para cada artifact de la cuenta publicado en otro contrato, pedir la lista y cada capacidad, y anotar con palabras propias qué cambió. Solo se guarda el resumen y un sha256 del texto, nunca el texto | Ninguno: lecturas de una sesión | Nada. Lista, `user`, `downloads` y `files` comparados: sin cambios de fondo (E104, E111). Falta el resto de las capacidades |
| P2 | **Sensor de cambios de contrato** | Guardar en el repo el sha256 del texto de cada capacidad y tema de `guide` por versión. Una tarea programada repite la consulta y avisa qué hash cambió y qué afirmaciones E hay que releer | Ninguno | **Script hecho**: `herramientas/huellas_contrato.py` (tomar, comparar, validar, autoprueba) y primeras huellas en `evidencia/contrato/huellas.json` (E111). Falta decidir dónde corre la tarea periódica |
| P3 | **Tipos como oráculo de la simulación** | Leer las definiciones de tipos de cada capacidad y derivar de ellas el `window.claude` falso de las simulaciones: miembros, códigos de error, formas de respuesta. Las simulaciones dejan de ser suposiciones escritas a mano | Ninguno | E105 para el resto de las capacidades (los tipos son largos: una lectura por capacidad) |
| P4 | **Pruebas negativas baratas** | Llamar a propósito con argumentos que deben fallar antes de pedir nada (una extensión prohibida, datos vacíos) y anotar el código que vuelve. Confirma códigos de error sin consentimiento ni uso | Ninguno | **Hecho en EXP-8**: botón "Errores esperados" con `downloads` |
| P5 | **Matriz de roles en una sola cuenta** | Con el registro de EXP-8 en `db`, Claude relee con `asLevel` `view`, `interact` y `admin` y anota qué ve cada nivel. Es la idea C aplicada al laboratorio | Ninguno | **Primera parte hecha sin EXP-8** sobre la app de EXP-7 (E110): una regla `owner` esconde los datos a `admin`, `interact` y `view`. Repetida sobre `lab/registro` de EXP-8: igual, ningún nivel lo ve (E117). **Hecho** |
| P6 | **Claude en la sala** | Las reglas de `room` dicen que la sesión que publicó puede estar presente con tipo `agent` (E107). Un botón del laboratorio muestra `onPeers` con los tipos de cada par; Claude abre la sesión que publicó y se mira si aparece. Si aparece, la página y Claude pueden hablar en vivo | Ninguno | Correr EXP-8; saber si unirse a la sala pide algo |
| P7 | **Canal de la persona hacia su Claude** | `room.sendToClaudeSession` dentro de un clic, si `canSendToClaudeSession()` dice disponible. El botón Lecturas de EXP-8 ya mide esa disponibilidad; el envío real sería un paso aparte | Ninguno para medir | **Medido en EXP-8**: `no_session` en el teléfono, `available_if_opened` en el navegador, `available` en la app de escritorio (E132). **Envío real hecho en EXP-14** (E135 a E137): en modo `stage` el adjunto llega al compositor de la conversación de al lado y Claude lo recibe como contenido citado de la página, no como instrucciones, solo si la persona manda su mensaje. Falta: quitar el adjunto, `send` y el navegador. EXP-14: protocolo en `evidencia/experimentos/exp-14-enviar-a-claude/`, página 0.1.3 del laboratorio simulada, sin publicar ni enviar. Se numeró EXP-14 porque EXP-9 a EXP-13 son del plan de red team; se relaciona con su EXP-12 (`room`), en el caso benigno de una sola persona |
| P8 | **Emulador local** | El servidor ofrece archivos de un emulador de artifacts condicionados a una skill que no estaba en esta sesión (E106). Si la sesión de Claude Code de la PC la tiene, cada página del repo podría correr con el runtime real sin publicarse | Ninguno | Que Angel mire si su sesión de la PC lista una skill del emulador |
| P9 | **Republicar como reloj** | En EXP-8, escribir una nota, republicar sin cambios y ver si `claude.hot` la repone. Mide la idea E y E98 con un solo paso | Una republicación | **Hecho** (E119): la página abierta en el teléfono se reemplazó sola y `hot` repuso la nota |

## Skills nuevas

Ninguna se crea en `skills/` todavía. La más sólida queda como borrador en `investigacion/propuestas/moa-sismografo/BORRADOR.md`.

### 1. `moa-sismografo`: el contrato vigilado

- **Qué haría:** guarda huellas (sha256) del texto del servidor por capacidad y versión, compara en cada consulta, y cuando algo cambia dice qué afirmaciones del registro y qué filas de qué skills hay que revisar. También responde "¿qué cambió entre la versión en la que publiqué esta app y la de hoy?" para un artifact concreto, usando E104.
- **Por qué es poderosa:** hoy las skills se pudren en silencio cuando el contrato cambia. Con esto, el repo se entera solo y sabe exactamente qué releer. Es lo que convierte un conjunto de notas en algo vivo.
- **Necesita:** E104 (ya está), una prueba de que el hash de un texto es estable entre dos consultas seguidas y una decisión sobre dónde corre la tarea periódica.
- **Juicio: sólida.** Bajo riesgo, no gasta uso, no toca datos de nadie. El único punto débil es que si el servidor reordena el texto sin cambiar el fondo, da falsas alarmas; se mitiga comparando también la lista de identificadores de API.

### 2. `moa-laboratorio`: probar antes de construir

- **Qué haría:** para cualquier idea de app, arma una página sonda que declara exactamente las capacidades que la app va a usar, mide al abrir lo que el runtime realmente da en esa cuenta y superficie, guarda el registro en `db` y Claude lo lee para decidir si la app es viable antes de escribirla. Generaliza EXP-8.
- **Por qué es poderosa:** hoy se construye y se descubre en la página que algo daba `null`. Esto invierte el orden y ahorra el uso de las pruebas fallidas.
- **Necesita:** correr EXP-8 al menos una vez en la cuenta A, y una vez en la B o en el teléfono, para saber que la sonda mide lo que dice.
- **Juicio: sólida si EXP-8 sale bien.** Si `use()` resultara caprichoso entre cargas, la sonda daría falsa seguridad.
- **Hecho el 2026-12-18:** pasó a `skills/moa-laboratorio/` después de EXP-8 en tres superficies (E112 a E134). `use()` no fue caprichoso entre cargas: el oráculo de tiempo se sostuvo en cuatro cargas (E131). Dos ajustes salieron de la corrida y quedaron también en `moa-pruebas` y `moa-orquestador`: probar en la superficie destino y no esperar `use()` para el primer dibujo. La plantilla genérica de la sonda todavía no corrió tal cual.

### 3. `moa-espejo`: simulaciones derivadas del contrato

- **Qué haría:** lee las definiciones de tipos de cada capacidad y genera el `window.claude` falso para las simulaciones en Node, con sus códigos de error y formas reales. Cada app `moa-` sale con una simulación sin escribirla a mano.
- **Por qué es poderosa:** las tres simulaciones del repo se escribieron a mano y pueden mentir igual que la persona que las escribió. Con esto, la simulación queda atada al contrato y se regenera cuando cambia (y se engancha con el sismógrafo).
- **Necesita:** E105 para todas las capacidades, y resolver cómo guardar lo derivado sin copiar los tipos literales (guardar solo nombres de miembros y códigos, que son identificadores de API).
- **Juicio: media.** Los tipos dicen la forma, no el comportamiento: una simulación derivada sigue sin saber si un permiso se pide o no. Sirve para atrapar errores de forma, no de plataforma.

### 4. `moa-cuerpo`: un artifact como periférico de Claude (fuera de la caja)

- **Qué haría:** una página que es el cuerpo de una sesión de Claude. Claude escribe órdenes en `db` (idea B), la página ejecuta lo que solo una página puede hacer (dictar, hablar, ofrecer una descarga, juntar presencia en una sala, pedir un archivo), y devuelve el resultado por `db` o por la sala. Del otro lado, la persona manda elecciones a su Claude con `sendToClaudeSession`.
- **Por qué es poderosa:** convierte los artifacts de "páginas que Claude escribe" en "dispositivos que Claude usa". Abre apps de voz, kioscos y tableros en vivo manejados por una conversación.
- **Necesita:** P6 y P7 respondidos, saber cuánto tarda Claude en ver una escritura en `db`, y reglas claras de qué órdenes puede ejecutar la página sin que la persona apriete algo (casi ninguna: todo lo que habla, descarga o graba pide un gesto).
- **Juicio: floja hoy, la de mayor techo.** Hay demasiadas incógnitas y casi todo lo interesante pide un clic de la persona, lo que limita la autonomía. Vale como dirección de investigación, no como skill todavía.

### 5. `moa-autoevidencia`: cada app es un sensor (fuera de la caja)

- **Qué haría:** las apps construidas con las skills traen una ruta oculta de laboratorio (por ejemplo `#/lab`) que la persona dueña puede abrir para que la app registre en su `db` qué le dio el runtime ese día. Claude junta esos registros de todas las apps de la cuenta y alimenta el registro de evidencia.
- **Por qué es poderosa:** el registro deja de depender de experimentos sueltos: cada app publicada aporta observaciones reales, en superficies distintas y a lo largo del tiempo.
- **Necesita:** EXP-8, y un criterio de privacidad estricto (solo tipos y tiempos, nunca datos de la persona, nunca ids).
- **Juicio: media.** Muy rendidora en datos, pero agrega código a cada app y una superficie más que mantener. Mejor como opción de `moa-pruebas` que como skill propia.

## Orden sugerido

1. Correr EXP-8 en la cuenta A (P4, P5, P6, P7 y P9 salen de la misma corrida).
2. P1 y P2 en paralelo, porque no gastan uso.
3. Con EXP-8 corrido, decidir si `moa-laboratorio` y `moa-sismografo` pasan a `skills/`. `moa-laboratorio` pasó el 2026-12-18; `moa-sismografo` sigue en borrador.
