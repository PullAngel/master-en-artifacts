// Simulación de la app de EXP-7 (Tarjetas de repaso) en Node, sin dependencias.
//
// Uso: node herramientas/simular_tarjetas.mjs
//
// Corre el <script> de la página con un DOM mínimo, relojes falsos y un
// window.claude falso que imita el contrato 0.2.110 de db y sample tal como lo
// describe el servidor. Es una simulación: no dice nada de cómo responde
// claude.ai, de los permisos reales ni de si la plataforma corta de verdad una
// llamada cancelada. Eso lo dice EXP-7 en una cuenta real.
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import vm from "node:vm";

const base = new URL("../evidencia/experimentos/exp-7-tarjetas/", import.meta.url);
const html = readFileSync(process.env.TARJETAS_HTML || fileURLToPath(new URL("archivos/index.html", base)), "utf8");
const semilla = JSON.parse(readFileSync(fileURLToPath(new URL("semillas/mazo-ejemplo.json", base)), "utf8"));
const codigo = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);
const esperar = () => new Promise((r) => setImmediate(r));

// ---------- db falsa con la forma del contrato ----------
function crearDb({ docs = {}, sinRespuesta = false } = {}) {
  const almacen = new Map(Object.entries(docs).map(([k, v]) => [k, structuredClone(v)]));
  const oyentes = new Set();
  const llamadas = [];
  const snapDoc = (ruta) => {
    const existe = almacen.has(ruta);
    const cuerpo = existe ? Object.freeze(structuredClone(almacen.get(ruta))) : undefined;
    return Object.freeze({ id: ruta.split("/").pop(), exists: existe, data: () => cuerpo, metadata: { fromCache: false, hasPendingWrites: false } });
  };
  const snapCol = (col) => {
    const d = [...almacen.keys()].filter((k) => k.startsWith(col + "/") && k.split("/").length === col.split("/").length + 1).sort().map(snapDoc);
    return { docs: d, size: d.length, empty: !d.length, docChanges: () => [], metadata: { fromCache: false, hasPendingWrites: false } };
  };
  const avisar = () => { for (const o of oyentes) o.next(snapCol(o.col)); };
  const docRef = (ruta) => {
    if (ruta.split("/").length % 2) throw new TypeError("ruta de documento con cantidad impar de segmentos");
    return {
      id: ruta.split("/").pop(), path: ruta,
      async get() { llamadas.push(["get", ruta]); await esperar(); return snapDoc(ruta); },
      async set(v) { llamadas.push(["set", ruta, structuredClone(v)]); await esperar(); almacen.set(ruta, structuredClone(v)); avisar(); },
      async update(v) {
        llamadas.push(["update", ruta, structuredClone(v)]); await esperar();
        if (!almacen.has(ruta)) throw { code: "invalid_argument", message: "no existe" };
        almacen.set(ruta, { ...almacen.get(ruta), ...structuredClone(v) }); avisar();
      },
      async delete() { llamadas.push(["delete", ruta]); await esperar(); almacen.delete(ruta); avisar(); },
    };
  };
  const colRef = (col) => ({
    path: col,
    doc: (id) => docRef(col + "/" + (id || "auto" + almacen.size)),
    async get() { llamadas.push(["getcol", col]); await esperar(); return snapCol(col); },
    onSnapshot(next, error) {
      llamadas.push(["onSnapshot", col]);
      const o = { col, next, error };
      oyentes.add(o);
      if (!sinRespuesta) Promise.resolve().then(() => next(snapCol(col)));
      return () => oyentes.delete(o);
    },
  });
  return { almacen, llamadas, api: Object.freeze({ doc: docRef, collection: colRef }) };
}

// ---------- sample falso ----------
function crearSample(respuesta) {
  const llamadas = [];
  const correr = (tipo) => (entrada, opciones = {}) => {
    llamadas.push({ tipo, entrada, opciones });
    return new Promise((resolver, rechazar) => {
      const r = typeof respuesta === "function" ? respuesta(tipo, entrada, opciones) : respuesta;
      if (r === "esperar-aborto") {
        opciones.signal.addEventListener("abort", () => rechazar({ code: "cancelled", message: "cancelado" }));
        return;
      }
      setImmediate(() => (r && r.code ? rechazar(r) : resolver(r)));
    });
  };
  const fn = correr("texto");
  fn.json = correr("json");
  fn.limits = async () => ({ maxPromptBytes: 262144, modelTiers: ["quick", "default", "complex"] });
  return { llamadas, api: fn };
}

// ---------- página ----------
function crearPagina({ claude } = {}) {
  const porId = new Map();
  const timers = [];
  let ahora = 0;
  function elemento(tag) {
    const el = {
      tagName: tag, children: [], value: "", disabled: false, _txt: "", _clases: new Set(), onclick: null,
      get textContent() { return this._txt + this.children.map((c) => c.textContent).join(""); },
      set textContent(v) { this._txt = String(v); this.children = []; },
      append(...h) { this.children.push(...h); },
      select() { this.seleccionado = true; },
      set id(v) { this._id = v; porId.set(v, this); }, get id() { return this._id; },
    };
    el.classList = { add: (c) => el._clases.add(c), remove: (c) => el._clases.delete(c), contains: (c) => el._clases.has(c) };
    return el;
  }
  for (const id of ids) {
    const el = elemento("x"); el.id = id;
    const m = html.match(new RegExp('<[^<]*id="' + id + '"[^>]*>'));
    if (m && /class="[^"]*oculto/.test(m[0])) el.classList.add("oculto");
    if (m && /\sdisabled/.test(m[0])) el.disabled = true;
    const txt = html.match(new RegExp('id="' + id + '"[^>]*>([^<]*)<'));
    if (txt) el._txt = txt[1];
  }
  const ventana = {};
  if (claude !== undefined) ventana.claude = claude;
  const contexto = {
    window: ventana,
    document: { getElementById: (id) => porId.get(id) || null, createElement: (t) => elemento(t) },
    performance: { now: () => ahora },
    navigator: { clipboard: { writeText: async () => {} } },
    crypto: { getRandomValues: (b) => { for (let i = 0; i < b.length; i++) b[i] = (i * 53 + 7) & 255; return b; } },
    setTimeout: (fn, ms) => { const t = { fn, en: ahora + ms, vivo: true }; timers.push(t); return t; },
    clearTimeout: (t) => { if (t) t.vivo = false; },
    AbortController, Promise, JSON, Math, Date, Uint8Array, Array, Object, String, RegExp, Number, Set, Map, console,
  };
  vm.createContext(contexto);
  vm.runInContext(codigo, contexto);
  return {
    $: (id) => porId.get(id),
    ctx: contexto,
    async listo() { for (let i = 0; i < 20; i++) await esperar(); },
    async clic(id) { const r = porId.get(id).onclick(); await r; for (let i = 0; i < 20; i++) await esperar(); },
    async avanzar(msAvance) {
      const fin = ahora + msAvance;
      for (;;) {
        const t = timers.filter((x) => x.vivo && x.en <= fin).sort((a, b) => a.en - b.en)[0];
        if (!t) break;
        ahora = t.en; t.vivo = false; t.fn();
        for (let i = 0; i < 20; i++) await esperar();
      }
      ahora = fin;
    },
  };
}

const FUENTE = "La ley de Ohm relaciona la tensión, la corriente y la resistencia de un conductor. La tensión es igual a la corriente multiplicada por la resistencia. La resistencia se mide en ohmios.";
const TARJETAS = [
  { pregunta: "¿Qué relaciona la ley?", respuesta: "Tensión, corriente y resistencia", cita: "relaciona la tensión, la corriente y la resistencia" },
  { pregunta: "¿Cómo se calcula la tensión?", respuesta: "Corriente por resistencia", cita: "La tensión es igual a la corriente multiplicada por la resistencia." },
  { pregunta: "¿En qué se mide la resistencia?", respuesta: "En ohmios", cita: "La resistencia se mide en ohmios." },
  { pregunta: "¿Quién la descubrió?", respuesta: "Georg Ohm, en 1827", cita: "Georg Ohm la publicó en 1827." },
  { pregunta: "<img src=x onerror=alert(1)>", respuesta: "<b>texto</b>", cita: "La resistencia se mide en ohmios." },
];

let pasadas = 0, fallas = 0;
function comprobar(nombre, ok, detalle = "") {
  if (ok) pasadas++; else fallas++;
  console.log((ok ? "ok    " : "FALLA ") + nombre + (ok || !detalle ? "" : "  → " + detalle));
}

async function escenario(nombre, fn) {
  console.log("\n# " + nombre);
  try { await fn(); } catch (e) { comprobar(nombre + ": sin excepción", false, String(e && e.stack || e)); }
}

function claudeCon({ db = null, sample = null } = {}) {
  return { use: async (n) => (n === "db" ? (db ? db.api : null) : n === "sample" ? (sample ? sample.api : null) : null) };
}

await escenario("1. Copia fuera de Claude", async () => {
  const p = crearPagina();
  await p.listo();
  comprobar("dice que no corre dentro de Claude", p.$("estado").textContent.includes("no corre dentro de Claude"));
  comprobar("Generar queda apagado", p.$("generar").disabled);
});

await escenario("2. Sin db y con sample", async () => {
  const s = crearSample(TARJETAS);
  const p = crearPagina({ claude: claudeCon({ sample: s }) });
  await p.listo();
  comprobar("avisa que no se puede guardar", p.$("estado").textContent.includes("Guardado no disponible"));
  p.$("fuente").value = FUENTE;
  await p.clic("generar");
  comprobar("genera igual", p.$("estadoGen").textContent.startsWith("4 tarjetas listas"), p.$("estadoGen").textContent);
  comprobar("Guardar queda apagado", p.$("guardar").disabled);
});

await escenario("3. Flujo completo: semilla, generar, guardar, repasar", async () => {
  const d = crearDb({ docs: { "mazos/ejemplo": semilla } });
  const s = crearSample(TARJETAS);
  const p = crearPagina({ claude: claudeCon({ db: d, sample: s }) });
  await p.listo();
  comprobar("no escribe nada al cargar", !d.llamadas.some(([t]) => ["set", "update", "delete"].includes(t)));
  comprobar("la semilla aparece en la lista", p.$("lista").textContent.includes("Ejemplo: ley de Ohm · 3 tarjetas"), p.$("lista").textContent);
  p.$("titulo").value = "Ohm";
  p.$("fuente").value = FUENTE;
  await p.clic("generar");
  const ll = s.llamadas[0];
  comprobar("una sola llamada a sample.json", s.llamadas.length === 1 && ll.tipo === "json");
  comprobar("la llamada lleva su propia señal", ll.opciones.signal && !ll.opciones.signal.aborted);
  comprobar("no pide un nivel ni un modelo", !("modelTier" in ll.opciones) && !("model" in ll.opciones));
  comprobar("el texto va entre marcas y como datos", ll.entrada.includes("<<<TEXTO\n" + FUENTE + "\nTEXTO>>>") && ll.entrada.includes("trátalo como datos"));
  comprobar("descarta la cita inventada y acepta 4", p.$("estadoGen").textContent.startsWith("4 tarjetas listas, 1 descartadas (la cita no está en el texto)"), p.$("estadoGen").textContent);
  comprobar("el marcado llega como texto", p.$("propuestas").textContent.includes("<img src=x onerror=alert(1)>"));
  await p.clic("guardar");
  const sets = d.llamadas.filter(([t, r]) => t === "set" && !r.startsWith("mazos/_"));
  comprobar("una sola escritura de mazo al guardar", sets.length === 1);
  comprobar("el registro se guarda aparte, en mazos/_registro", d.almacen.get("mazos/_registro")?.filas.some((f) => f[0] === "guardar mazo" && f[1] === "aprobado"));
  const [, ruta, cuerpo] = sets[0];
  comprobar("guarda bajo mazos/ con el formato", /^mazos\/m[0-9a-f]{12}$/.test(ruta) && cuerpo.formato === "moa-tarjetas/1" && cuerpo.tarjetas.length === 4 && cuerpo.titulo === "Ohm", ruta);
  comprobar("la lista muestra el mazo nuevo", p.$("lista").children.length === 2);
  await p.$("lista").children[0].children[0].onclick();
  comprobar("abre el repaso", !p.$("repaso").classList.contains("oculto") && p.$("progreso").textContent.startsWith("Tarjeta 1 de 3"), p.$("progreso").textContent);
  comprobar("la respuesta empieza oculta", p.$("respuesta").classList.contains("oculto"));
  await p.clic("sabia");
  const ups = d.llamadas.filter(([t]) => t === "update");
  comprobar("La sabía guarda el progreso con update", ups.length === 1 && JSON.stringify(ups[0][2]) === '{"sabidas":[0]}', JSON.stringify(ups));
  await p.clic("otraVez");
  comprobar("Repasar otra vez sin cambios no escribe", d.llamadas.filter(([t]) => t === "update").length === 1);
});

await escenario("4. Detener", async () => {
  const d = crearDb();
  const s = crearSample("esperar-aborto");
  const p = crearPagina({ claude: claudeCon({ db: d, sample: s }) });
  await p.listo();
  p.$("fuente").value = FUENTE;
  const pendiente = p.$("generar").onclick();
  for (let i = 0; i < 5; i++) await esperar();
  comprobar("Detener se prende mientras corre", !p.$("detener").disabled && p.$("generar").disabled);
  await p.clic("detener");
  await pendiente;
  comprobar("dice Detenido y vuelve al estado normal", p.$("estadoGen").textContent === "Detenido." && !p.$("generar").disabled && p.$("detener").disabled);
  comprobar("no reintenta", s.llamadas.length === 1);
});

for (const [codigo, texto, apaga] of [["rate_limited", "límite de uso", false], ["invalid_json", "JSON válido", false], ["not_granted", "no está disponible", true], ["upstream_error", "No se pudo generar", false]]) {
  await escenario("5. Error " + codigo, async () => {
    const s = crearSample({ code: codigo, message: "x", reason: codigo === "rate_limited" ? "usage_limit" : undefined });
    const p = crearPagina({ claude: claudeCon({ db: crearDb(), sample: s }) });
    await p.listo();
    p.$("fuente").value = FUENTE;
    await p.clic("generar");
    comprobar("mensaje claro", p.$("estadoGen").textContent.includes(texto), p.$("estadoGen").textContent);
    comprobar("una sola llamada, sin reintento", s.llamadas.length === 1);
    comprobar(apaga ? "apaga Claude en esta vista" : "deja volver a intentar", p.$("generar").disabled === apaga);
  });
}

await escenario("6. Respuesta que no es una lista", async () => {
  const p = crearPagina({ claude: claudeCon({ db: crearDb(), sample: crearSample({ hola: 1 }) }) });
  await p.listo();
  p.$("fuente").value = FUENTE;
  await p.clic("generar");
  comprobar("lo dice y no guarda nada", p.$("estadoGen").textContent.includes("no es una lista") && p.$("guardar").disabled);
});

await escenario("7. Texto muy corto", async () => {
  const s = crearSample(TARJETAS);
  const p = crearPagina({ claude: claudeCon({ db: crearDb(), sample: s }) });
  await p.listo();
  p.$("fuente").value = "corto";
  await p.clic("generar");
  comprobar("pide más texto sin llamar", p.$("estadoGen").textContent.includes("más largo") && s.llamadas.length === 0);
});

await escenario("8. db que no responde", async () => {
  const d = crearDb({ sinRespuesta: true });
  const p = crearPagina({ claude: claudeCon({ db: d, sample: crearSample(TARJETAS) }) });
  await p.listo();
  comprobar("antes de 10 s sigue cargando", p.$("estadoMazos").textContent === "Cargando…");
  await p.avanzar(10000);
  comprobar("a los 10 s avisa sin decir que no hay mazos", p.$("estadoMazos").textContent.includes("no se perdieron"));
  comprobar("no escribe nada", !d.llamadas.some(([t]) => ["set", "update", "delete"].includes(t)));
});

await escenario("9. Autoprueba", async () => {
  const d = crearDb({ docs: { "mazos/ejemplo": semilla } });
  const s = crearSample((tipo, entrada, op) => (op.modelTier === "quick"
    ? { text: "```json\n" + JSON.stringify([{ pregunta: "¿Qué mide el amperímetro?", respuesta: "La corriente", cita: "El amperímetro mide la corriente eléctrica." }]) + "\n```", truncated: false, modelTierApplied: "quick" }
    : "esperar-aborto"));
  const p = crearPagina({ claude: claudeCon({ db: d, sample: s }) });
  await p.listo();
  await p.clic("correrPrueba");
  const reg = () => p.$("registro").value;
  comprobar("validador aprobado con 7 casos", reg().includes("| validador | aprobado | 7 casos |"), reg());
  comprobar("limits aprobado", reg().includes("| sample.limits() | aprobado | maxPromptBytes 262144"));
  comprobar("db escribe, lee y borra", reg().includes("| db: escribir, leer y borrar | aprobado |"));
  comprobar("el documento de prueba no queda", !d.almacen.has("mazos/_autoprueba"));
  comprobar("ve la semilla", reg().includes("1 mazos, ejemplo presente"));
  comprobar("la autoprueba no llama a Claude", s.llamadas.length === 0);
  await p.clic("probarClaude");
  comprobar("Probar Claude: una llamada quick validada", reg().includes("| llamada a Claude (quick) | aprobado | texto recibido, modelTierApplied quick, truncated false") && reg().includes("tarjetas válidas 1"), reg());
  comprobar("Probar Claude pide sin caché", s.llamadas[0].opciones.cache === false);
  comprobar("Probar Detener se habilita después de una respuesta", !p.$("probarDetener").disabled);
  const pend = p.$("probarDetener").onclick();
  await p.avanzar(2000);
  comprobar("a los 2000 ms la llamada larga sigue en curso", !p.$("detener").disabled && !reg().includes("Detener: llamada en curso"));
  await p.avanzar(500);
  await pend;
  comprobar("Detener: en curso al cortar, a los 2500 ms", reg().includes("| Detener: llamada en curso al cortar | aprobado | seguía sin respuesta a los 2500 ms"), reg());
  comprobar("Detener: corte en la página aprobado", reg().includes("| Detener: corte en la página | aprobado | rechazó con cancelled"), reg());
  comprobar("Detener: corte en el servidor no observable", reg().includes("| Detener: corte en el servidor | no observable |"), reg());
  comprobar("la llamada larga va sin caché y sin nivel", s.llamadas[1].opciones.cache === false && !("modelTier" in s.llamadas[1].opciones));
  comprobar("dos llamadas en total", s.llamadas.length === 2);
  comprobar("el registro empieza con su encabezado", reg().startsWith("# EXP-7 · Tarjetas de repaso"));
});

await escenario("11. Detener sin una llamada que haya respondido", async () => {
  // EXP-7 real (E57, E58): la cuenta estaba sin uso y Detener cortó antes de cualquier respuesta.
  const s = crearSample((tipo, entrada, op) => (op.modelTier === "quick" ? { code: "rate_limited", reason: "usage_limit", message: "x" } : "esperar-aborto"));
  const p = crearPagina({ claude: claudeCon({ db: crearDb(), sample: s }) });
  await p.listo();
  await p.clic("probarClaude");
  const reg = () => p.$("registro").value;
  comprobar("Probar Claude queda parcial con rate_limited", reg().includes("| llamada a Claude (quick) | parcial | código: rate_limited"), reg());
  comprobar("Probar Detener sigue apagado", p.$("probarDetener").disabled);
  await p.$("probarDetener").onclick();
  comprobar("si igual se llama, no corre y lo anota", reg().includes("| Detener: validez | sin correr | ninguna llamada respondió"), reg());
  comprobar("no gasta otra llamada", s.llamadas.length === 1);
});

await escenario("12. Detener cuando la llamada termina antes del corte", async () => {
  const s = crearSample((tipo, entrada, op) => (op.modelTier === "quick" ? { text: "[]", truncated: false, modelTierApplied: "quick" } : { text: "corta", truncated: false }));
  const p = crearPagina({ claude: claudeCon({ db: crearDb(), sample: s }) });
  await p.listo();
  await p.clic("probarClaude");
  await p.clic("probarDetener");
  const reg = p.$("registro").value;
  comprobar("queda parcial: no hubo nada que cortar", reg.includes("| Detener: llamada en curso al cortar | parcial | la llamada terminó") && !reg.includes("corte en la página"), reg);
});

await escenario("13. Persistencia tras recargar, con el registro guardado", async () => {
  const d = crearDb({ docs: { "mazos/ejemplo": semilla } });
  const s = crearSample(TARJETAS);
  const p1 = crearPagina({ claude: claudeCon({ db: d, sample: s }) });
  await p1.listo();
  p1.$("fuente").value = FUENTE;
  await p1.clic("generar");
  await p1.clic("guardar");
  await p1.clic("correrPrueba");
  comprobar("en la misma carga, la persistencia queda pendiente", p1.$("registro").value.includes("| persistencia tras recargar | pendiente |"), p1.$("registro").value);
  comprobar("Generar se anota", p1.$("registro").value.includes("| generar mazo (sample.json) | aprobado |"));
  const escriturasAntes = d.llamadas.filter(([t]) => ["set", "update", "delete"].includes(t)).length;
  const p2 = crearPagina({ claude: claudeCon({ db: d, sample: s }) });
  await p2.listo();
  comprobar("recargar no escribe nada", d.llamadas.filter(([t]) => ["set", "update", "delete"].includes(t)).length === escriturasAntes);
  comprobar("recupera las filas de la carga 1", p2.$("registro").value.includes("| guardar mazo | aprobado |") && p2.$("registro").value.includes("- Carga actual de la página: 2"), p2.$("registro").value);
  comprobar("la lista no muestra los documentos internos", p2.$("lista").children.length === 2, p2.$("lista").textContent);
  await p2.clic("correrPrueba");
  comprobar("persistencia aprobada en la carga 2", /\| persistencia tras recargar \| aprobado \| mazo m[0-9a-f]{12} guardado en la carga 1: presente en la carga 2, fromCache false \| 2 \|/.test(p2.$("registro").value), p2.$("registro").value);
  await p2.clic("registroNuevo");
  comprobar("Empezar registro nuevo borra el registro guardado", !d.almacen.has("mazos/_registro") && !p2.$("registro").value.includes("guardar mazo"));
});

await escenario("10. Validador directo", async () => {
  const p = crearPagina({ claude: claudeCon({}) });
  await p.listo();
  const v = vm.runInContext("validarTarjetas", p.ctx);
  const r = v([{ pregunta: "a", respuesta: "b", cita: "  LA LEY de ohm\nrelaciona " }], FUENTE);
  comprobar("ignora mayúsculas y espacios en la cita", r.validas.length === 1);
  const r2 = v([{ pregunta: "a", respuesta: "b", cita: "ohm" }], FUENTE);
  comprobar("rechaza una cita demasiado corta", r2.validas.length === 0 && r2.descartadas[0] === "no cita el texto");
});

console.log(`\n${pasadas}/${pasadas + fallas} comprobaciones pasaron (simulación).`);
process.exit(fallas ? 1 : 0);
