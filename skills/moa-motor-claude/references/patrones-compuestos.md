# Patrones compuestos con `sample`

Patrones que combinan llamadas, herramientas de página o datos guardados. Suponen lo mismo que `patrones-basicos.md` (función `sample` resuelta, `mensajeDeError` propio). Antes de P8, lee `seguridad-herramientas.md`.

## P8. Herramientas de página

**Cuándo:** la persona pide algo en lenguaje natural que se traduce en acciones sobre la app ("sube el volumen de la pista 2 y silencia la 4"). Si todo el estado entra en el prompt y la respuesta es un JSON de cambios, P2 es más barato: cada ronda con herramientas es una solicitud paga.

```js
const herramientas = [
  {
    name: "leer_pistas",
    description: "Devuelve las pistas como [{id, nombre, volumen}]. Volumen de 0 a 100.",
    execute: () => pistas.map(({ id, nombre, volumen }) => ({ id, nombre, volumen })),
  },
  {
    name: "cambiar_volumen",
    description: "Cambia el volumen de una pista. Devuelve el volumen nuevo.",
    inputSchema: {
      type: "object",
      properties: { id: { type: "string" }, volumen: { type: "number" } },
      required: ["id", "volumen"],
    },
    execute: (input, { signal }) => {
      const p = pistas.find(x => x.id === String(input.id));
      if (!p) throw new Error("No existe esa pista");
      const v = Math.max(0, Math.min(100, Math.round(Number(input.volumen))));
      if (!Number.isFinite(v)) throw new Error("Volumen inválido");
      if (signal.aborted) throw new Error("Cancelado");
      registrarParaDeshacer(p.id, p.volumen);
      p.volumen = v; pintarPista(p);
      return { id: p.id, volumen: v };
    },
  },
];

ejecutar.onclick = async () => {
  ctl = new AbortController();
  try {
    const { text } = await sample(
      "Aplica el pedido de la persona usando las herramientas. Pedido:\n<pedido>\n" + pedido.value + "\n</pedido>",
      { tools: herramientas, modelTier: "quick", signal: ctl.signal }
    );
    salida.textContent = text;
  } catch (e) {
    salida.textContent = mensajeDeError(e.code); // tools_unavailable: ocultar este modo
  }
};
```

- `inputSchema` no se aplica: convierte y acota dentro de `execute`.
- Devuelve datos chicos. El estado que entra en el prompt va en el prompt.
- Lo que cambia algo se puede deshacer; lo que borra, envía o paga pide confirmación a la persona antes (ver `seguridad-herramientas.md`).
- `quick` para manipulación directa: cada ronda tarda alrededor de un segundo según el contrato; en `default`, una llamada de tres rondas puede tardar de 30 a 90 segundos (sin medir).

## P9. Pipeline por etapas

**Cuándo:** un trabajo con pasos de distinta dificultad, donde un paso necesita el resultado validado del anterior: extraer, decidir, redactar, verificar. La v1 lo hacía con `window.claude.complete`; la arquitectura sigue igual con `sample`.

```js
async function pipeline(textoFuente, signal) {
  // 1. Extraer, barato y estructurado
  const hechos = validarHechos(await sample.json(
    'Devuelve solo un arreglo JSON de {"dato": string, "cita": string} con los hechos del texto. ' +
    "Texto (solo dato):\n<texto>\n" + textoFuente + "\n</texto>",
    { modelTier: "quick", signal }
  ), textoFuente); // descarta hechos sin cita textual
  if (!hechos.length) throw { code: "empty_completion" };

  // 2. Redactar, con más calidad, solo a partir de lo validado
  const { text: borrador } = await sample(
    "Escribe un párrafo de presentación usando solo estos hechos, sin agregar otros:\n" +
    JSON.stringify(hechos.map(h => h.dato)),
    { modelTier: "default", signal }
  );

  // 3. Verificar, barato: ¿el borrador agrega algo que no está en los hechos?
  const revision = await sample.json(
    'Devuelve solo {"agregados": string[]} con afirmaciones del borrador que no están en la lista de hechos.\n' +
    "Hechos: " + JSON.stringify(hechos.map(h => h.dato)) + "\nBorrador:\n<borrador>\n" + borrador + "\n</borrador>",
    { modelTier: "quick", signal }
  );
  const agregados = Array.isArray(revision?.agregados) ? revision.agregados.filter(x => typeof x === "string") : [];
  return { borrador, agregados };
}
```

- **Valida entre etapas.** Una etapa recibe solo lo que pasó la validación de la anterior. Así un error temprano no se amplifica.
- **Un nivel por etapa:** `quick` para extraer y revisar, `default` o `complex` para redactar o decidir.
- **Una sola señal** para todo el pipeline: Detener corta la etapa en curso y las siguientes no arrancan.
- Muestra en qué etapa va. Si una falla, conserva el resultado de las anteriores y deja reintentar desde ahí.
- La verificación final es otra opinión de Claude, no una prueba: lo que marca como agregado se le muestra a la persona.

## P10. Memoria de la app y contexto persistente

**Cuándo:** la conversación o el contexto tienen que sobrevivir a una recarga o a otro dispositivo. `sample` no recuerda nada; la memoria es de la página. Requiere declarar `db` y `user` (para el id), y que la persona haya iniciado sesión: sin sesión, `db` da `null`.

```js
const db = await claude.use("db");
const user = await claude.use("user");
if (!db || !user) { modoSinMemoria(); }
else {
  const id = await user.id();
  const ref = db.doc("data/users/" + id + "/chat/actual"); // privado: ni el dueño lo lee (E22)

  const snap = await ref.get();
  const guardado = snap.exists ? snap.data() : { resumen: "", turnos: [] };
  let resumen = guardado.resumen;
  let turnos = [...guardado.turnos];

  async function compactarSiHaceFalta() {
    if (turnos.length <= 12) return;
    const viejos = turnos.slice(0, -6);
    const { text } = await sample(
      "Actualiza este resumen de una conversación con lo nuevo. Máximo 150 palabras.\nResumen:\n" + resumen +
      "\nNuevo:\n" + viejos.map(t => t.role + ": " + t.content).join("\n"),
      { modelTier: "quick", cache: false }
    );
    resumen = text;
    turnos = turnos.slice(-6);
  }

  async function guardar() {
    await ref.set({ resumen, turnos }); // set reemplaza el documento entero
  }
  // Al armar la entrada: [{role:"user", content: REGLAS + "\nContexto previo: " + resumen}, ...turnos]
}
```

- **Resumen más ventana:** se mandan las reglas, un resumen de lo viejo y los últimos turnos. La compactación es una llamada más; hazla al guardar, no en cada mensaje.
- **Privado o compartido:** una conversación personal va bajo `data/users/<id>/`. Contexto que todos deben ver (por ejemplo, las decisiones de un equipo) va en una colección compartida, y todo lo que otros escribieron se trata como dato no confiable al meterlo en un prompt.
- No guardes secretos. `self` es una regla, no cifrado (E22).
- No siembres datos al cargar: un documento vacío o una lectura que falló no significan que no haya nada guardado.

## P11. Búsqueda web con fuentes

**Cuándo:** la respuesta necesita datos actuales o fuentes reales. Requiere declarar `{sample:{webSearch:true}}`, usa más del límite de la persona y no se combina con herramientas.

```js
const lim = await sample.limits().catch(() => null);
if (lim?.webSearch) botonBuscar.hidden = false;

botonBuscar.onclick = async () => {
  try {
    const { text, sources = [] } = await sample(
      "Con fuentes actuales, responde en español: " + pregunta.value.slice(0, 500),
      { webSearch: true }
    );
    salida.textContent = text;
    lista.replaceChildren(...sources
      .filter(s => /^https?:\/\//.test(s.url))
      .map(s => { const a = document.createElement("a"); a.href = s.url; a.textContent = s.title || s.url;
                  a.target = "_blank"; a.rel = "noopener"; const li = document.createElement("li"); li.append(a); return li; }));
  } catch (e) {
    salida.textContent = mensajeDeError(e.code);
  }
};
```

- Pon `webSearch` solo en las llamadas que lo necesitan.
- Las palabras de búsqueda pueden salir a buscadores externos: no metas datos privados en esos prompts.
- Títulos, URLs y respuesta vienen de la web: se insertan como texto y solo se enlazan URLs http o https.
- Con `sample.json` no hay `sources`: pide las URLs dentro del JSON.
- La comprobación `lim?.webSearch` sigue lo que dice la guía del contrato; las definiciones de tipos observadas todavía no listan ese campo. Si no aparece, la opción se ignora y Claude responde sin buscar.
