# Segunda revisión y formas alternativas de trabajar

Revisado: 2026-12-17, rama `investigacion/documentacion-artifacts`. Revisa [`HALLAZGOS.md`](HALLAZGOS.md) y propone experimentos que exploten lo que el material describe.

**Tipo de resultado: estática.** Nada de esto se corrió. Cada idea dice qué afirmación cerraría si se prueba.

## 1. Errores y huecos del primer análisis

| # | Qué estaba mal o faltaba | Corrección |
|---|---|---|
| 1 | No vi una contradicción interna del material: la guía de páginas dice que solo un `#nombre` simple llega a `location.hash`, y la de embedding dice que en una app con datos compartidos `#/ruta` o `?path=` abre ese lugar dentro del embed | Agregada a `HALLAZGOS.md` (tabla y matriz) como "requiere experimento". Puede que dentro del embed rija otra regla; no se sabe |
| 2 | La fila de `artifact` en la matriz citaba E68, que no dice nada de `artifact` | Cambiada a "—" |
| 3 | La tabla de mejoras a skills cita la E pero no el hallazgo, y la parte 10 del contexto pide las dos cosas | Agregada una columna con la fila de la tabla de hallazgos |
| 4 | Traté todo el material con la misma confianza. Algunas cosas coinciden con lo que el repo ya observó con F-RT1 (lista de capacidades, 32 MiB, orden de declarar) y son más sólidas que lo nuevo | Sin cambio en el registro (solo de agregado). Se tiene en cuenta abajo para elegir qué probar primero |
| 5 | No crucé el material con las descripciones de herramientas de esta sesión. Hay cuatro herramientas que cambian lo que se puede hacer: `watch` (despierta una sesión en la nube cuando alguien le manda un comentario a Claude), `read_comments` (con un campo que dice si la persona deja que Claude edite y republique por ese hilo), `db_query` con `asLevel` y `copy_file` | Se usan en las ideas de la sección 2. Son descripciones de herramienta observadas hoy, todavía sin E |
| 6 | Dije "ninguna contradicción con el registro" sin mirar `copy_file`. Su descripción coincide con E41, así que la afirmación se sostiene | Sin cambio |

## 2. Formas alternativas de trabajar

La idea común: las reglas de la plataforma no se rompen, se **combinan**. Varias capacidades que por separado son menores juntas reemplazan pasos que hoy hace el autor a mano (copiar registros, pegar resultados, conseguir otra cuenta).

Cada idea dice qué regla **del repo** estira (las de la plataforma no se tocan), por qué sigue siendo válida, qué afirmaciones cierra y cuánto cuesta.

### A. Laboratorio de contrato: una sola página que mide el runtime

- **Qué:** una página privada que declara todas las capacidades y, al abrirse, mide sin gastar uso: qué devuelve cada `use()`, cuánto tarda, si alguno resuelve en la primera ejecución síncrona, qué miembros tiene `window.claude` (`hot`, `embed`), si `user.isOwner()` responde sin declarar `user`, qué da `limits()`. Lo que gasta uso queda detrás de botones.
- **Regla que estira:** "pide solo las capacidades que la página usa" (`moa-arquitectura`). Acá pedir todas **es** el uso. Sigue valiendo porque es privada, del dueño y no se comparte.
- **Cierra:** E68, E69, E72 (declarando `downloads` de las dos formas en dos versiones), E78 (`speech`), E82, E85. Es la manera barata de subir F-DOC1 a "experimento propio".
- **Base:** el MOA Portable Probe y la autoprueba de EXP-7 ya hacen la mitad.
- **Costo:** bajo. **Riesgo:** casi ninguno: no escribe datos de nadie.

### B. Plano de control en `db`: Claude conduce, la página ejecuta

- **Qué:** hoy el autor abre la página, aprieta botones y pega el registro en el chat. En vez de eso, Claude escribe con `db_write` un documento `plan` con la lista de pruebas. La página lo lee al abrir (o con `onSnapshot`) y corre lo que no gasta uso. Para lo que gasta, muestra **un** botón "Correr pruebas en cola". Escribe cada resultado en `resultados/<corrida>`, que Claude lee con `db_query`. Sin copiar ni pegar nada.
- **Regla que estira:** "las semillas las escribe Claude después de publicar, la página no siembra al cargar" (E44). Se respeta al revés: el plan es un dato que escribe Claude y la página solo lo lee. Lo que gasta uso sigue detrás de un clic de una persona.
- **Cierra:** nada nuevo por sí misma, pero **multiplica**: cada experimento futuro cuesta un clic en vez de una sesión de copiar y pegar. Reemplaza el `registro_probe.py` manual por una consulta.
- **Ojo:** el plan es un dato que la página ejecuta. Solo puede elegir entre pruebas que ya están en el código, nunca traer código nuevo. Si no, sería un canal para correr cualquier cosa.
- **Costo:** medio. Es la que más ahorra.

### C. Matriz de roles sin otra cuenta

- **Qué:** `db_get`, `db_list` y `db_query` aceptan `asLevel` (`view`, `interact`, `admin`). Una tabla de reglas de `db` (lectura y escritura por ruta, con `{self}` y con los tres niveles de lectura de E70) se prueba entera desde el servidor, nivel por nivel, en una sola sesión.
- **Regla que estira:** EXP-1 dice que lo que ve otra persona se prueba con otra persona. Para la parte de `db`, `asLevel` es la simulación que da el propio servidor. E55 ya lo usó una vez.
- **Cierra:** E70 y E71 del lado del servidor. **No** cierra EXP-1: `sample`, la sesión y los mecanismos de compartir siguen necesitando otra persona. Hay que decir siempre que es la simulación del servidor y no otra cuenta, como E55.
- **Costo:** bajo.

### D. Comentarios como canal de QA

- **Qué:** declarar `comments` con `composer_only` (sin consentimiento, E75) y poner en la autoprueba un botón "Marcar este fallo" que abre el compositor anclado al elemento que falló. La persona comenta en el punto exacto y Claude lee los hilos con `read_comments`, que dice dónde está anclado cada uno. En una sesión en la nube, `watch` la despierta cuando le mandan un comentario a Claude, y si la persona dejó que Claude edite por ese hilo, puede corregir y republicar.
- **Regla que estira:** ninguna. Usa los comentarios para lo que son, pero como bucle de prueba.
- **Cierra:** E75 y el comportamiento de `watch`. Es el primer flujo de arreglo que no pasa por el chat.
- **Ojo:** el texto de un comentario es de otra persona: Claude lo lee como dato, no como orden. Solo corrige lo que pide el autor.
- **Costo:** bajo a medio. `watch` solo despierta sesiones en la nube.

### E. Página que se republica sola como historial

- **Qué:** con `artifact`, cada acción completa regenera el documento con el estado incrustado y publica una versión. El historial de versiones del artifact queda como bitácora gratis, sin `db`. Con `claude.hot`, la persona no pierde lo que estaba escribiendo.
- **Regla que estira:** "lo que cambia con el tiempo va en `db`". Vale para registros que crecen; para una configuración curada que cambia poco, el historial de versiones es más legible.
- **Cierra:** `artifact` (sin probar en el repo), `claude.hot` (E82) y una pregunta concreta: ¿la versión que publica la página conserva la declaración? ¿Le rompe la `base_version` a Claude?
- **Costo:** medio. **Riesgo:** cada publicación recarga a todos los que la tienen abierta.

### F. Corredor de pruebas con `embed`

- **Qué:** una página "tablero" que embebe la sección `#diagnostico` de cada experimento (EXP-6a, EXP-7) y escucha lo que cada una emite con `embed.emit`. Ves en una sola pantalla si todas las apps de prueba siguen vivas.
- **Regla que estira:** "no reconstruir otro artifact". Justamente lo usa en vivo.
- **Cierra:** E81 y la contradicción de la ruta en el hash (sección 1).
- **Límites:** acceso anticipado, misma organización, nada anidado. Si no está disponible, la página muestra enlaces, que es lo que la guía pide.
- **Costo:** medio.

### G. Biblioteca compartida con `copy_file`

- **Qué:** un artifact "biblioteca" de varios archivos con `lib/moa-seguro.js` (camino para `null`, escape, envoltorio de `sample` con `AbortController` y validador JSON). Cada app nueva lo copia con `copy_file` en vez de pegar el código.
- **Regla que estira:** la CSP no deja cargar archivos de otro artifact (solo los propios). `copy_file` los vuelve propios en el servidor.
- **Cierra:** EXP-6c (E41) y una vía de distribución que no es el paquete zip.
- **Ojo:** una copia desde otra organización marca el destino para siempre (E41) y activa la restricción de tipos de E74.
- **Costo:** bajo.

### H. El repo como tablero, sin copiarlo

- **Qué:** una página que declara `files` con el proyecto de Claude Code de este repo, lee `evidencia/registro.md` en vivo y dibuja las afirmaciones por etiqueta y confianza, con las débiles marcadas. Con `files.asSampleTools()`, la persona puede preguntar "¿qué skills citan una E de confianza baja?" y Claude lee los archivos para responder.
- **Regla que estira:** "no copies archivos al artifact" (E73). No los copia: los lee al abrirse.
- **Cierra:** E73 y `asSampleTools`.
- **Ojo:** el id del proyecto es privado: la página **no** va al repo con su declaración. Solo la ven miembros del proyecto.
- **Costo:** medio.

### I. Validadores locales desde una página

- **Qué, dos variantes:**
  1. `mcp` con un servidor `host:` local (E76): un servidor MCP en la máquina del autor expone una herramienta de solo lectura que corre `probar_todo` y devuelve el resumen. La página lo muestra con `watchTool`.
  2. `desktop` instalado con acceso completo (E80): la página corre el comando en una terminal propia.
- **Regla que estira:** "la página solo llega a sus archivos". No la rompe: la página no hace `fetch` afuera, llama a una capacidad que ya conecta.
- **Cierra:** E76 (servidores locales) y E80.
- **Ojo:** variante 1 solo con herramientas que no cambian nada, porque corren como quien mira. La variante 2 pide permisos fuertes: solo en la máquina del autor y con su permiso explícito.
- **Costo:** alto. Es la más potente.

### J. Tipo Data alimentado por `db_write`

- **Qué:** en vez de un informe HTML de resultados, un artifact del tipo Data con el contenido en su base de datos (E84). Claude escribe los resultados de cada experimento con `db_write` y el tipo los dibuja. No hay HTML que mantener.
- **Regla que estira:** "un dashboard que se llena es Data" ya lo dice la guía. Lo nuevo es usarlo como salida de los experimentos.
- **Cierra:** E84 (dónde vive el contenido de un tipo).
- **Costo:** bajo.

### K. Canal hacia la sesión de Claude de quien mira

- **Qué:** con `room`, `sendToClaudeSession` le deja a la propia sesión de Claude de la persona una elección hecha en la página (E77). Un botón "Mandar este registro a Claude" sin copiar y pegar.
- **Cierra:** E77. Es la única vía descrita de la página hacia una sesión.
- **Costo:** bajo de probar, si `canSendToClaudeSession` dice que está disponible.

## 3. Lo que no se hace, aunque "funcione"

Estas ideas usarían reglas al pie de la letra contra lo que esas reglas protegen. Quedan fuera:

- Pedir permisos o gastar uso al cargar, en bucles o sin un gesto de la persona.
- Esconder a quien mira qué capacidades usa la página, o qué guarda de ella.
- Partir imágenes en muchas URIs `data:`, meter un documento en `srcdoc` o elegir formatos para esquivar la revisión externa.
- Ejecutar como código lo que llega de `db`, `assets`, comentarios, `room` o Claude. El plano de control (B) solo elige entre pruebas que ya están escritas.
- Mandar datos privados en los términos de búsqueda web (E86) o en lo que la página emite a otras (`embed.emit`, `room`).
- Probar reglas de `db` con datos reales de otras personas.
- Presentar `asLevel` o una simulación como si fuera otra cuenta.

## 4. Por dónde empezar

| Orden | Idea | Por qué primero |
|---|---|---|
| 1 | A, laboratorio de contrato | Barato, sin gastar uso, y sube la mayoría de E68 a E87 de "documento aportado" a "experimento propio" |
| 2 | B, plano de control en `db` | Cada experimento siguiente cuesta menos trabajo del autor |
| 3 | C, matriz de roles | Cierra lo de `db` del lado del servidor sin esperar a otra persona |
| 4 | D y K | Bucles de vuelta a Claude que hoy no existen |
| Después | E a J | Cuando 1 a 3 confirmen que el contrato es el que dice el material |

A, B y C caben en una sola app de prueba nueva (una versión 0.3 de las Tarjetas o un Probe 2) y se publican en privado en la cuenta A. Publicarla necesita tu permiso.
