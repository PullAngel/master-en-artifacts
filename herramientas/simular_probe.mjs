// Simulación del MOA Portable Probe en Node, sin dependencias.
//
// Uso: node herramientas/simular_probe.mjs
//
// Corre el <script> de la página con un DOM mínimo, relojes falsos y un
// window.claude falso que imita el contrato 0.2.110 tal como está documentado.
// Es una simulación: no dice nada de cómo se comporta claude.ai, ni de una cuenta
// Free, ni de si la plataforma corta de verdad una llamada cancelada.
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import vm from "node:vm";

// PROBE_HTML permite simular otra copia (por ejemplo, una con un error plantado).
const ruta = process.env.PROBE_HTML || fileURLToPath(new URL("../evidencia/experimentos/exp-6-paquete-probe/archivos/index.html", import.meta.url));
const html = readFileSync(ruta, "utf8");
const codigo = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);

function crearPagina({ claude, almacen = new Map(), localRompe = false } = {}) {
  const porId = new Map();
  const timers = [];
  let ahora = 0;
  function elemento(tag) {
    const el = {
      tagName: tag, children: [], dataset: {}, value: "", checked: false, disabled: false, type: "",
      _txt: "", _clases: new Set(),
      get textContent() { return this._txt; }, set textContent(v) { this._txt = String(v); },
      get className() { return [...this._clases].join(" "); }, set className(v) { this._clases = new Set(String(v).split(/\s+/).filter(Boolean)); },
      classList: null,
      append(...hijos) { for (const h of hijos) this.children.push(h); },
      select() { this.seleccionado = true; },
      set id(v) { this._id = v; porId.set(v, this); }, get id() { return this._id; },
    };
    el.classList = { add: (c) => el._clases.add(c), remove: (c) => el._clases.delete(c), contains: (c) => el._clases.has(c) };
    return el;
  }
  for (const id of ids) {
    const el = elemento("x"); el.id = id;
    const m = html.match(new RegExp('id="' + id + '"[^>]*'));
    if (m && /class="[^"]*oculto/.test(html.slice(html.lastIndexOf("<", m.index), m.index + m[0].length))) el.classList.add("oculto");
    if (m && /\sdisabled/.test(m[0])) el.disabled = true;
    const txt = html.match(new RegExp('id="' + id + '"[^>]*>([^<]*)<'));
    if (txt) el.textContent = txt[1];
  }
  const ls = {
    getItem(k) { if (localRompe) throw new Error("SecurityError"); return almacen.has(k) ? almacen.get(k) : null; },
    setItem(k, v) { escriturasLocales++; if (localRompe) throw new Error("SecurityError"); almacen.set(k, String(v)); },
    removeItem(k) { escriturasLocales++; almacen.delete(k); },
    clear() { escriturasLocales++; almacen.clear(); },
  };
  const errores = [];
  const ventana = { addEventListener: (tipo, fn) => errores.push([tipo, fn]) };
  if (claude !== undefined) Object.defineProperty(ventana, "claude", typeof claude === "function" ? { get: claude } : { value: claude });
  const contexto = {
    window: ventana,
    document: { getElementById: (id) => porId.get(id) || null, createElement: (t) => elemento(t) },
    performance: { now: () => ahora },
    localStorage: ls,
    navigator: { clipboard: { writeText: async () => {} } },
    crypto: { getRandomValues: (b) => { for (let i = 0; i < b.length; i++) b[i] = (i * 37 + 11) & 255; return b; } },
    setTimeout: (fn, ms) => { const t = { fn, en: ahora + ms, vivo: true }; timers.push(t); return t; },
    clearTimeout: (t) => { if (t) t.vivo = false; },
    setInterval: (fn, ms) => { const t = { fn, en: ahora + ms, cada: ms, vivo: true }; timers.push(t); return t; },
    clearInterval: (t) => { if (t) t.vivo = false; },
    AbortController, Promise, JSON, Math, Date, Uint8Array, Array, Object, String, RegExp, Number, console,
  };
  vm.createContext(contexto);
  vm.runInContext(codigo, contexto);
  return {
    $: (id) => porId.get(id),
    almacen, errores,
    async avanzar(ms) {
      const fin = ahora + ms;
      for (;;) {
        const t = timers.filter((x) => x.vivo && x.en <= fin).sort((a, b) => a.en - b.en)[0];
        if (!t) break;
        ahora = t.en;
        if (t.cada) t.en += t.cada; else t.vivo = false;
        t.fn();
        await esperar();
      }
      ahora = fin;
      await esperar();
    },
  };
}
// Cuenta toda escritura en localStorage de todas las páginas simuladas: tiene que quedar en 0.
let escriturasLocales = 0;
const esperar = async () => { for (let i = 0; i < 10; i++) await Promise.resolve(); };

// window.claude falso: registra cada llamada a use() y a la base de datos.
function claudeFalso({ db = "ok", lectura = { exists: false, fromCache: false }, sample = "ok" } = {}) {
  const reg = { use: [], get: 0, set: [], sample: [], limits: 0 };
  let guardado = lectura.datos || null;
  const nsDb = {
    doc(p) {
      if (p.split("/").length % 2) throw new TypeError("ruta impar");
      return {
        get() {
          reg.get++;
          if (lectura === "nunca") return new Promise(() => {});
          if (lectura === "falla") return Promise.reject({ code: "unavailable", message: "sin red" });
          const exists = guardado != null;
          return Promise.resolve({ exists, data: () => Object.freeze(guardado), metadata: { fromCache: !!lectura.fromCache, hasPendingWrites: false } });
        },
        set(d) { reg.set.push(JSON.parse(JSON.stringify(d))); guardado = d; return Promise.resolve(); },
      };
    },
  };
  function fnSample(texto, opts) {
    reg.sample.push({ texto, opts });
    if (sample === "niega") return Promise.reject({ code: "not_granted", message: "rechazado" });
    if (sample === "lento") {
      return new Promise((ok, mal) => {
        opts.signal.addEventListener("abort", () => mal({ code: "cancelled", message: "aborted" }));
      });
    }
    return Promise.resolve({ text: "listo", truncated: false, modelTierApplied: "quick" });
  }
  fnSample.limits = () => { reg.limits++; return Promise.resolve({ maxPromptBytes: 262144 }); };
  return {
    reg,
    claude: {
      use(n) {
        reg.use.push(n);
        if (n === "db") return db === "null" ? Promise.resolve(null) : db === "falla" ? Promise.reject(new Error("falló use")) : Promise.resolve(nsDb);
        if (n === "sample") return Promise.resolve(sample === "null" ? null : fnSample);
        return Promise.resolve(null);
      },
    },
  };
}

let fallos = 0, n = 0;
function comprobar(nombre, cond, detalle = "") {
  n++;
  if (cond) console.log("ok   ", nombre);
  else { fallos++; console.log("FALLA", nombre, detalle); }
}
const click = async (p, id) => { await p.$(id).onclick(); await esperar(); };

// 1. Sin window.claude: todo lo local funciona y no hay llamadas.
{
  const p = crearPagina();
  await p.avanzar(100);
  comprobar("sin claude: window.claude = no", p.$("presente").textContent === "no");
  comprobar("sin claude: use(db) lo dice", p.$("usodb").textContent === "sin window.claude.use");
  comprobar("sin claude: Guardar desactivado", p.$("guardar").disabled === true);
  const cb = p.$("paso-l1"); cb.checked = true; cb.onchange();
  p.$("etapa-local").value = "aprobado"; p.$("etapa-local").onchange();
  p.$("generar").onclick();
  const r = p.$("registro").value;
  comprobar("sin claude: registro con paso marcado", r.includes("- [x] Marcar y desmarcar pasos funciona"));
  comprobar("sin claude: registro con resultado por etapa", r.includes("| 2. Funcionamiento local | aprobado |"));
  comprobar("sin claude: la lista no se guarda en localStorage", p.almacen.size === 0);
}

// 2. Carga con db sin documento: solo use("db") y una lectura; nada de sample ni escrituras.
const almacen = new Map();
let datosGuardados;
{
  const f = claudeFalso();
  const p = crearPagina({ claude: f.claude, almacen });
  await p.avanzar(15000);
  comprobar("carga: solo use('db')", JSON.stringify(f.reg.use) === '["db"]', JSON.stringify(f.reg.use));
  comprobar("carga: una lectura", f.reg.get === 1);
  comprobar("carga: ninguna escritura", f.reg.set.length === 0);
  comprobar("carga: ninguna llamada a sample ni limits", f.reg.sample.length === 0 && f.reg.limits === 0);
  comprobar("carga: Guardar habilitado tras leer del servidor", p.$("guardar").disabled === false);
  await click(p, "guardar");
  comprobar("guardar: una escritura", f.reg.set.length === 1);
  const d = f.reg.set[0];
  comprobar("guardar: documento con control y sin notas", d.control && typeof d.control.valor === "string" && !("notas" in d));
  comprobar("guardar: muestra el valor de control", p.$("control").textContent.startsWith(d?.control?.valor));
  comprobar("guardar: no escribe en localStorage", almacen.size === 0);
  datosGuardados = d;
}

// 3. Recarga con el documento guardado: compara el valor de control.
{
  const f = claudeFalso({ lectura: { fromCache: false, datos: datosGuardados } });
  const p = crearPagina({ claude: f.claude, almacen });
  await p.avanzar(1000);
  comprobar("recarga: muestra el valor guardado", p.$("control").textContent.startsWith(datosGuardados.control.valor));
  comprobar("recarga: la comparación es a mano", p.$("comparacion").textContent.startsWith("compara a mano"));
  comprobar("recarga: la lista empieza vacía", p.$("paso-l1").checked === false);
  comprobar("recarga: ninguna escritura", f.reg.set.length === 0);
}

// 4. Lectura desde caché: no se habilita Guardar.
{
  const f = claudeFalso({ lectura: { fromCache: true } });
  const p = crearPagina({ claude: f.claude });
  await p.avanzar(1000);
  comprobar("caché: Guardar desactivado", p.$("guardar").disabled === true);
  comprobar("caché: Volver a leer habilitado", p.$("releer").disabled === false);
}

// 5. Lectura que nunca responde: a los 10 s lo dice y no escribe.
{
  const f = claudeFalso({ lectura: "nunca" });
  const p = crearPagina({ claude: f.claude });
  await p.avanzar(9000);
  comprobar("sin respuesta: a los 9 s sigue leyendo", p.$("lectura").textContent.startsWith("leyendo"));
  await p.avanzar(2000);
  comprobar("sin respuesta: a los 10 s avisa", p.$("lectura").textContent.startsWith("sin respuesta en 10 s"));
  comprobar("sin respuesta: Guardar desactivado", p.$("guardar").disabled === true);
  comprobar("sin respuesta: ninguna escritura", f.reg.set.length === 0);
}

// 6. Lectura que falla, use("db") null y use("db") que rechaza.
{
  const f = claudeFalso({ lectura: "falla" });
  const p = crearPagina({ claude: f.claude });
  await p.avanzar(1000);
  comprobar("lectura falla: muestra el código", p.$("lectura").textContent.includes("código: unavailable"));
  const g = claudeFalso({ db: "null" });
  const q = crearPagina({ claude: g.claude });
  await q.avanzar(1000);
  comprobar("db null: lo muestra", q.$("usodb").textContent.startsWith("null"));
  const cq = q.$("paso-p1"); cq.checked = true; cq.onchange(); q.$("generar").onclick();
  comprobar("db null: la lista y el registro funcionan", q.$("registro").value.includes("- [x] La lectura inicial respondió") && q.$("guardar").disabled === true);
  const h = claudeFalso({ db: "falla" });
  const r = crearPagina({ claude: h.claude });
  await r.avanzar(1000);
  comprobar("db rechaza: lo muestra", r.$("usodb").textContent.startsWith("falló"));
}

// 7. Claude: comprobar, límites y una palabra.
{
  const f = claudeFalso();
  const p = crearPagina({ claude: f.claude });
  await p.avanzar(1000);
  await click(p, "comprobar");
  comprobar("comprobar: función", p.$("usosample").textContent.startsWith("función"));
  comprobar("comprobar: no llamó a sample ni limits", f.reg.sample.length === 0 && f.reg.limits === 0);
  await click(p, "verlimites");
  comprobar("límites: solo al apretar, una vez", f.reg.limits === 1 && p.$("limites").textContent.includes("262144"));
  await click(p, "probar");
  comprobar("probar: pide confirmación sin llamar", !p.$("confirmar").classList.contains("oculto") && f.reg.sample.length === 0);
  await click(p, "nollamar");
  comprobar("no llamar: no llama", f.reg.sample.length === 0);
  await click(p, "probar");
  await click(p, "llamar");
  const o = f.reg.sample[0] && f.reg.sample[0].opts;
  comprobar("llamar: quick, sin caché, con signal", o && o.modelTier === "quick" && o.cache === false && o.signal instanceof AbortSignal);
  comprobar("llamar: muestra la palabra", p.$("resultado").textContent.startsWith("texto: listo"));
  comprobar("llamar: cuenta una llamada de uso", p.$("usopagina").textContent === "1");
}

// 8. Detener una llamada lenta.
{
  const f = claudeFalso({ sample: "lento" });
  const p = crearPagina({ claude: f.claude });
  await click(p, "comprobar");
  await click(p, "probar");
  await click(p, "llamar");
  await p.avanzar(2000);
  comprobar("lenta: sigue pensando", p.$("resultado").textContent.startsWith("Pensando"));
  await click(p, "detener");
  comprobar("detener: abortó la señal", f.reg.sample[0]?.opts?.signal?.aborted === true);
  comprobar("detener: deja de esperar y lo dice", p.$("resultado").textContent.startsWith("Detenida en la página"));
  comprobar("detener: anota el rechazo posterior", p.$("resultado").textContent.includes("código: cancelled"));
  comprobar("detener: Probar vuelve a estar habilitado", p.$("probar").disabled === false);
  await click(p, "probar");
  await click(p, "llamar");
  comprobar("segunda llamada: controlador nuevo", f.reg.sample[1]?.opts?.signal !== f.reg.sample[0]?.opts?.signal && !f.reg.sample[1]?.opts?.signal?.aborted);
}

// 9. Permiso negado y sample null.
{
  const f = claudeFalso({ sample: "niega" });
  const p = crearPagina({ claude: f.claude });
  await click(p, "comprobar"); await click(p, "probar"); await click(p, "llamar");
  comprobar("negado: muestra not_granted", p.$("resultado").textContent.includes("código: not_granted"));
  const g = claudeFalso({ sample: "null" });
  const q = crearPagina({ claude: g.claude });
  await click(q, "comprobar");
  comprobar("sample null: lo muestra y no habilita Probar", q.$("usosample").textContent.startsWith("null") && q.$("probar").disabled === true);
}

// 10. Aviso de datos personales en las notas.
{
  const p = crearPagina();
  p.$("notas").value = "escribir a alguien" + "@" + "ejemplo.org mañana";
  p.$("generar").onclick();
  comprobar("datos: avisa", !p.$("avisodatos").classList.contains("oculto") && p.$("avisodatos").textContent.includes("correo"));
  p.$("notas").value = "Todo anduvo en 3 mensajes";
  p.$("generar").onclick();
  comprobar("datos: sin falsos avisos en notas simples", p.$("avisodatos").classList.contains("oculto"));
}

// 11. window.claude que lanza al leerlo, y localStorage que falla.
{
  const p = crearPagina({ claude: () => { throw new Error("bloqueado"); }, localRompe: true });
  await p.avanzar(100);
  comprobar("claude lanza: lo muestra", p.$("presente").textContent === "falló al leerlo" && p.$("errores").textContent.includes("bloqueado"));
  comprobar("local falla: lo muestra", p.$("local").textContent !== "disponible");
  p.$("generar").onclick();
  comprobar("local falla: el registro igual se arma", p.$("registro").value.startsWith("# EXP-6a"));
}

// 12. Recorrido completo con un registro de punta a punta, para probar herramientas/registro_probe.py.
// PROBE_REGISTRO_OUT guarda ese registro en un archivo. Sigue siendo una simulación.
{
  const f = claudeFalso();
  const p = crearPagina({ claude: f.claude });
  await p.avanzar(1000);
  await click(p, "guardar");
  await click(p, "comprobar"); await click(p, "verlimites"); await click(p, "probar"); await click(p, "llamar");
  p.$("cuenta").value = "B (Free)"; p.$("cuenta").onchange();
  for (const id of ["l1", "l2", "p1", "p2", "c1", "c2", "c4"]) { const c = p.$("paso-" + id); c.checked = true; c.onchange(); }
  for (const e of ["local", "persistencia", "claude"]) { p.$("etapa-" + e).value = "aprobado"; p.$("etapa-" + e).onchange(); }
  p.$("etapa-reconstruccion").value = "parcial"; p.$("etapa-reconstruccion").onchange();
  p.$("generar").onclick();
  const r = p.$("registro").value;
  comprobar("recorrido: registro con las cuatro etapas y la llamada", r.includes("| 4. Claude | aprobado |") && r.includes("- Llamada: texto: listo"));
  if (process.env.PROBE_REGISTRO_OUT) (await import("node:fs")).writeFileSync(process.env.PROBE_REGISTRO_OUT, r);
}

comprobar("ninguna escritura en localStorage en toda la simulación", escriturasLocales === 0, String(escriturasLocales));

console.log(`\nSimulación: ${n - fallos} de ${n} comprobaciones pasaron.`);
process.exit(fallos ? 1 : 0);
