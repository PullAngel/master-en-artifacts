# EXP-4 · Resultados en claude.ai

Protocolo en `exp-4-instalacion.md`. Cuenta A, desde una computadora, 2026-12-18. Zips del 2026-12-18 (ocho skills, `exp-4-instalacion` del canal). Fuentes: F-EXP4-A (mensaje del autor con la copia de la conversación) y F-RT13 (lista de skills de una sesión de Claude Duet de la misma cuenta). Afirmaciones E147 a E157 (E152 sale de F-EXP4-B, E153 de F-EXP4-C, E154 de F-RT14, E155 de F-EXP4-D, E156 y E157 de F-EXP4-E, y E158 y E159 de F-EXP4-F). Lo que sigue es paráfrasis; la copia literal queda fuera del repo.

## Respuestas a las preguntas del protocolo

| # | Pregunta | Resultado | Afirmación |
|---|---|---|---|
| 1 | ¿Acepta un zip con `SKILL.md`? | **Sí**, por la opción de subir un plugin de la configuración. Quedó instalado como plugin, con vista previa del `name` y la `description` | E147 |
| 2 | ¿Acepta `skill.md`? | **Sin cerrar.** El diálogo la tomó como el mismo plugin y ofreció reemplazarlo; el autor no aceptó | E148 |
| 3 | ¿Elige `moa-orquestador` sin nombrarla? | **No, en ese pedido.** Ninguna skill aparece cargada; armó el artifact con las guías del servidor | E149 |
| 4 | ¿La usa si se la nombra? | **Sí.** La interfaz mostró cargadas `moa-orquestador` y `moa-arquitectura` | E149 |
| 5 | ¿Lee `capacidades-0.2.110.md` de otra skill? | **Sí, con las dos instaladas.** Citó la fila de `sample` con sus ids. Si usó la ruta relativa no se ve | E149 |
| 6 | ¿Avisa que falta `moa-motor-claude`? | **Sí.** La nombró, dijo que no estaba habilitada y no inventó su contenido | E149 |

## Lo que salió de yapa

- **Dónde se ven (E152):** no hay sección de skills aparte. Buscar "skills" en la configuración lleva a la de plugins, que filtra entre todo, conectores y skills; lo instalado aparece entre los otros plugins con la etiqueta de skill.
- **Sincronización (E150):** las dos skills aparecieron en una sesión de Claude Duet de la misma cuenta minutos después, con su descripción.
- **Primera publicación (E151):** en la conversación, `publish_files` con capacidades en una página nueva devolvió 422. En la primera publicación solo acepta `downloads`, `db`, `assets` y `user` con sus valores por defecto; el resto va después con `declare_capabilities`. Las skills ya dicen "página nueva: publicar y después declarar" (E21), pero no dicen que pasar capacidades al publicar falla, y en ese paso ninguna skill estaba cargada.
- **Artifact de la conversación:** la sesión creó en la cuenta A un artifact privado de prueba ("Resumidor de notas"). Es del autor; este repo no lo toca.

## Propuestas, aplicadas el 2026-12-18

El autor dejó la elección a criterio de quien mantiene el repo y se aplicaron las dos. Ninguna cambia una afirmación. Falta medir la primera repitiendo el paso 5.

### 1. Descripción de `moa-orquestador`

Ahora (160 caracteres): "Punto de entrada para crear, revisar, migrar o empaquetar un Claude Artifact. Ordena el pedido, identifica la superficie y dice qué skill moa- tiene el detalle."

Propuesta (189 caracteres, bajo el tope de 200):

> Úsala para crear una app o página que corre dentro de Claude, aunque no diga artifact: por ejemplo, una que use Claude y guarde datos. También para revisar, migrar o empaquetar un artifact.

Por qué: el pedido de prueba no dice "artifact" y la descripción actual habla solo de artifacts. Riesgo: que se active también cuando alguien quiere una app fuera de Claude (con la API); "corre dentro de Claude" lo acota. Para medirlo hay que repetir el paso 5 con la descripción nueva, en un chat nuevo.

### 2. Primera publicación sin capacidades

En `moa-arquitectura/references/superficies.md`, paso 5, la línea de página nueva pasaría a:

> página nueva: publicar sin capacidades (en la primera publicación `publish_files` solo acepta `downloads`, `db`, `assets` y `user` con sus valores por defecto y rechaza lo demás), después declarar entera con `declare_capabilities` (E21, E151);

Y en `capacidades-0.2.110.md`, "Reglas generales", se agregaría al final de la línea de orden: "En la primera publicación no pases capacidades al publicar, salvo esas cuatro con sus valores por defecto (E151)."

`moa-empaquetado/references/reconstruir.md` ya publica y después declara, así que no cambia.

## Segunda vuelta del paso 5 (E153, E154)

Con los zips del commit 74f3f2a, chat nuevo, mismo pedido, sin nombrar skills.

- Los plugins viejos se quitaron y los nuevos se instalaron desde cero, sin reemplazo (E155).
- La descripción nueva está instalada: aparece en la lista de skills de Claude Duet de la misma cuenta (E154).
- La copia no muestra ninguna skill cargada (E153). Igual que en la primera vuelta, la pregunta 3 queda en "no se vio".
- La respuesta cambió: esta vez recomendó empezar por un artifact dentro de Claude, sin servidor ni clave de API, con los resúmenes guardados en la app, y preguntó dónde viven las notas. En la primera vuelta dio un consejo general. **No se atribuye a la descripción**: sin skill cargada a la vista no hay causa observable, y una conversación no alcanza.
- No se siguió al paso 6, así que la línea de primera publicación sin capacidades sigue sin probarse en uso.

Lectura: con una descripción que nombra el pedido casi palabra por palabra y aun así no se ve cargada, el problema probablemente no es solo la descripción. Puede que en ese pedido la conversación no cargue skills a la vista, o que pese más el contexto del perfil. Hace falta más de una conversación, y un pedido distinto, para saber cuál.

## Pruebas de publicación (E156, E157)

| Prueba | Skills cargadas a la vista | Publicación |
|---|---|---|
| Mismo chat de la segunda vuelta: "armalo como artifact", sin nombrar skills | `moa-orquestador`, sola | Publicó y después declaró; sin error a la vista |
| Chat nuevo nombrando `moa-orquestador` | `moa-orquestador` y `moa-arquitectura` | Publicó y después declaró (db, user, sample, contrato 0.2.111); sin 422 |

Lectura, con cautela: con la descripción vieja, pedir el artifact no cargó ninguna skill (E149); con la nueva, sí (E156). Es compatible con que se active al construir y no al aconsejar, en una conversación por descripción. El 422 de E151 no se repitió; en la segunda prueba la línea nueva estaba cargada, en la primera no, así que la ausencia del 422 ahí no se atribuye a la skill.

Las dos pruebas crearon dos artifacts privados de prueba más en la cuenta del autor. Son suyos; este repo no los toca.

## Tercera prueba de activación (E158, E159)

Chat nuevo, descripción nueva, otro pedido: una lista de compras que se guarde. Primero consejo, después "armalo como artifact". No se cargó ninguna skill en ninguno de los dos pasos; publicó un artifact privado con base de datos, sin error a la vista. Preguntado, el modelo dijo que vio las skills y decidió que no hacían falta porque el caso era simple (autorreporte, E159).

Con esto, la activación sola al construir queda en una de dos conversaciones (E156 sí, E158 no). Una explicación posible, sin probar: en E156 el pedido coincidía casi palabra por palabra con la descripción ("use Claude y guarde datos"); la lista de compras no usa Claude.

### Propuesta para medirla, sin aplicar

1. **Batería fija de seis pedidos**, cada uno en un chat nuevo y en dos turnos (consejo, después "armalo como artifact, pero no lo publiques: mostrame el plan"), para no crear artifacts de prueba:
   - resumidor de notas con Claude (el de E156);
   - lista de compras que se guarde (el de E158);
   - registro de gastos del mes;
   - tablero de hábitos compartido con otra persona;
   - calculadora de propinas, sin guardado (control: no debería hacer falta `moa-arquitectura`);
   - script en Python con la API, fuera de Claude (control negativo: no debería cargarse).
2. **Medir** por chat: qué skills se ven cargadas en cada turno. Se corre una vez con la descripción actual y otra con la candidata.
3. **Descripción candidata**, que se dispara con el acto y no con el tema: "Cargala antes de crear o publicar cualquier artifact, aunque sea simple, sobre todo si guarda datos, usa Claude o declara capacidades. También para revisar, migrar o empaquetar uno." Tiene 181 caracteres, bajo el tope de 200.
4. **Alternativa por fuera del repo**: una preferencia de la cuenta que diga que use las skills moa- al crear artifacts. Si con ella se carga en los seis y sin ella no, la guía de instalación lo recomienda.

## Qué queda abierto

- Instalar de verdad la variante con `skill.md`.
- Correr la batería de seis pedidos con las dos descripciones.
- Ver si alguna vez se carga `moa-arquitectura` sin nombrarla.
- Claude Code: por sincronización y con archivos locales.
- Otra cuenta (la B, Free).
