// Simulación de EXP-8 (Laboratorio de contrato) en Node, sin dependencias.
//
// Uso: node herramientas/simular_laboratorio.mjs
//
// Corre el <script> de la página con un DOM mínimo, un reloj falso y varios
// window.claude falsos. Comprueba lo que la página promete: que al abrir no
// gasta uso ni escribe, que no se rompe sin window.claude, que mide cada
// use() aunque alguno no resuelva nunca, que no muestra ids ni datos de
// perfil, y que cada botón llama solo a lo suyo. Es una simulación: no dice
// nada de qué devuelve claude.ai de verdad. Eso lo dice EXP-8 en una página.
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import vm from "node:vm";

const html = readFileSync(process.env.LABORATORIO_HTML || fileURLToPath(new URL("../evidencia/experimentos/exp-8-laboratorio/archivos/index.html", import.meta.url)), "utf8");
const codigo = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);
const esperar = () => new Promise((r) => setImmediate(r));
let fallas = 0;
// Gesto de quien mira: verdadero solo mientras corre la parte sincrónica de un clic.
const GESTO = { on: false };
const ok = (cond, que) => { console.log((cond ? "ok    " : "FALLA ") + que); if (!cond) fallas++; };

function crearPagina(claude) {
  const porId = new Map();
  const timers = [];
  const oyentes = { doc: {}, win: {} };
  let ahora = 0;
  function el(tag) {
    const e = {
      tagName: tag, children: [], value: "", disabled: false, _txt: "", _oy: {},
      get textContent() { return this._txt + this.children.map((c) => c.textContent).join(""); },
      set textContent(v) { this._txt = String(v); this.children = []; },
      append(...h) { this.children.push(...h); },
      replaceChildren(...h) { this._txt = ""; this.children = h; },
      addEventListener(t, f) { (this._oy[t] ||= []).push(f); },
    };
    return e;
  }
  for (const id of ids) { const e = el("x"); e.id = id; porId.set(id, e); }
  const ventana = { addEventListener: (t, f) => (oyentes.win[t] ||= []).push(f) };
  if (claude !== undefined) ventana.claude = claude;
  const ctx = {
    window: ventana,
    document: { getElementById: (id) => porId.get(id) || null, createElement: (t) => el(t), addEventListener: (t, f) => (oyentes.doc[t] ||= []).push(f) },
    performance: { now: () => ahora },
    navigator: { userAgent: "Mozilla/5.0 Chrome/140", clipboard: { writeText: async (t) => { ctx.copiado = t; } } },
    setTimeout: (fn, ms) => { const t = { fn, en: ahora + (ms || 0), vivo: true }; timers.push(t); return t; },
    clearTimeout: (t) => { if (t) t.vivo = false; },
    Promise, JSON, Math, Date, Array, Object, String, Number, Reflect, Set, Map, console,
  };
  vm.createContext(ctx);
  vm.runInContext(codigo, ctx);
  const tick = async () => { for (let i = 0; i < 30; i++) await esperar(); };
  return {
    $: (id) => porId.get(id), ctx,
    texto: () => porId.get("registro").textContent,
    tick,
    async dom() { for (const f of oyentes.doc.DOMContentLoaded || []) f(); await tick(); },
    async clic(id) { for (const f of porId.get(id)._oy.click || []) { GESTO.on = true; const r = f(); GESTO.on = false; await r; } await tick(); },
    async avanzar(ms) {
      const fin = ahora + ms;
      for (;;) {
        const t = timers.filter((x) => x.vivo && x.en <= fin).sort((a, b) => a.en - b.en)[0];
        if (!t) break;
        ahora = t.en; t.vivo = false; t.fn(); await tick();
      }
      ahora = fin;
    },
    exportar() { let r; for (const f of oyentes.win["claude:export"] || []) f({ detail: { setRows: (s, filas) => { r = { s, filas }; } } }); return r; },
  };
}

// window.claude falso: registra cada llamada que podría gastar uso o escribir.
function crearClaude({ hot = false, colgado = [], lentos = false, envio = "unavailable", envioRes = { to: "pane" }, envioFalla = null } = {}) {
  const gasto = [];
  const almacen = new Map();
  const ns = (o) => Object.freeze(o);
  const db = ns({ doc: (ruta) => ns({
    async get() { await esperar(); const v = almacen.get(ruta); return { exists: almacen.has(ruta), data: () => v, metadata: { fromCache: false } }; },
    async set(v) { gasto.push(["db.set", ruta]); almacen.set(ruta, v); },
    async delete() { gasto.push(["db.delete", ruta]); almacen.delete(ruta); },
  }) });
  const sample = Object.assign(async (e, o) => { gasto.push(["sample", o && o.modelTier]); return { text: "listo", truncated: false, modelTierApplied: "quick" }; },
    { json: async () => { gasto.push(["sample.json"]); return {}; }, limits: async () => ({ modelTiers: ["quick"], webSearch: false }) });
  const artifact = ns({ publish: async () => gasto.push(["publish"]) });
  const tablas = {
    sample: Object.freeze(sample), db, artifact, self: artifact,
    assets: ns({ list: async () => ({ assets: [{ id: "a1" }], usage: { bytes: 10 } }), upload: async () => gasto.push(["assets.upload"]) }),
    room: ns({ emit() {}, on() {}, presence() {}, onPeers() {}, canSendToClaudeSession: async () => envio,
      sendToClaudeSession(data, opciones) {
        if (!GESTO.on) return Promise.reject({ code: "claude_unavailable", message: "sin gesto" });
        gasto.push(["room.sendToClaudeSession", data, opciones]);
        return envioFalla ? Promise.reject(envioFalla) : Promise.resolve(envioRes);
      } }),
    downloads: ns({ save: async (r) => {
      if (!/\.(md|txt|json|csv)$/.test(r.filename)) throw { code: "rejected_extension", message: "extensión" };
      if (!r.data) throw { code: "bad_request", message: "vacío" };
      gasto.push(["downloads.save", r.filename]); return { status: "saved" };
    } }),
    dictation: ns({ start: async () => {}, stop: async () => {}, onFinal() {}, onState() {} }),
    tts: ns({ speak: async () => gasto.push(["tts.speak"]), stop() {} }),
    desktop: ns({ install: ns({ state: async () => "unavailable" }) }),
    comments: ns({ openComposer: async () => gasto.push(["comments.openComposer"]) }),
    user: ns({ isOwner: async () => true, canEdit: async () => true, can: async () => null, id: async () => "user_0123456789abcdef", me: async () => ({ id: "user_0123456789abcdef", name: "Persona Privada", email: "privada@example.com", avatarUrl: "", isOwner: true, color: null }), name: async () => "Persona Privada", email: async () => "privada@example.com", avatarUrl: async () => null }),
    embed: ns({ input: () => null, list: async () => [{ id: "e1", title: "Título privado" }], fit: async () => undefined, render: async () => gasto.push(["embed.render"]), picture: async () => gasto.push(["embed.picture"]) }),
  };
  const usados = [];
  const pendientes = [];
  let snap = null;
  const claude = {
    use(n) {
      usados.push(n);
      if (colgado.includes(n)) return new Promise(() => {});
      if (lentos && (n in tablas || ["dictation", "tts", "ui", "mcp", "files"].includes(n))) return new Promise((r) => pendientes.push(() => r(n in tablas && !["dictation", "tts"].includes(n) ? tablas[n] : null)));
      return new Promise((r) => setImmediate(() => r(n in tablas ? tablas[n] : null)));
    },
  };
  if (hot) {
    claude.hot = Object.freeze({
      data: {},
      snapshot(fn) { snap = fn; },
      ready(fn) { setImmediate(() => fn({ nota: "texto que sobrevive" })); },
    });
  }
  return { claude: Object.freeze(claude), gasto, usados, almacen, pendientes, get snap() { return snap; } };
}

// 1. Sin window.claude: la página carga y lo dice.
{
  const p = crearPagina(undefined);
  await p.tick();
  ok(/window\.claude \| no existe/.test(p.texto()), "sin window.claude: lo registra y no se rompe");
  ok(/no hay window\.claude\.use/.test(p.texto()), "sin window.claude: no intenta use()");
}

// 2. Carga normal: mide todo, no gasta ni escribe, no muestra datos privados.
{
  const f = crearClaude({ colgado: ["speech"] });
  const p = crearPagina(f.claude);
  await p.dom();
  await p.avanzar(20000);
  const t = p.texto();
  ok(f.usados.length >= 20, "pide use() para los 20 nombres (" + f.usados.length + " llamadas)");
  ok(/Versión de la página: 0\.1\.4/.test(t), "registra la versión 0.1.4");
  ok(f.gasto.length === 0, "al abrir no llama a Claude, no escribe en db, no descarga ni habla (" + JSON.stringify(f.gasto) + ")");
  ok(/use\("no-existe-lab"\) \| null/.test(t), "un nombre desconocido queda como null");
  ok(/use\("db"\) \| object, congelado/.test(t), "registra que un namespace está congelado");
  ok(/use\("self"\) y use\("artifact"\) \| mismo objeto/.test(t), "compara self con artifact");
  ok(/use\("db"\) dos veces \| mismo objeto/.test(t), "comprueba la memoización de use()");
  ok(/user\.isOwner\(\) \| true/.test(t), "registra user.isOwner()");
  ok(/devolvió un id \(21 caracteres, no se muestra\)/.test(t), "user.id(): registra el largo, no el id");
  ok(!/user_0123|Persona Privada|privada@example/.test(t), "el registro no trae id, nombre ni correo");
  ok(/user\.me\(\) sin declarar \| campos: avatarUrl=texto vacío, color=null, email=texto con valor, id=texto con valor, isOwner=true, name=texto con valor/.test(t), "me(): dice por campo si viene vacío o con valor");
  ok(/user\.email\(\) sin declarar \| texto con valor/.test(t) && /user\.avatarUrl\(\) sin declarar \| null/.test(t), "name(), email() y avatarUrl(): solo la clase del valor");
  ok(/antes de DOMContentLoaded|después de DOMContentLoaded/.test(t), "registra el orden respecto de DOMContentLoaded");
  await p.avanzar(80000);
  ok(/use\("speech"\) \| esperando: sin resolver a los 90 s/.test(p.texto()), "un use() que no resuelve queda marcado a los 90 s");
  ok(/window\.claude\.hot \| no existe/.test(p.texto()), "sin hot: lo registra");
  const ex = p.exportar();
  ok(ex && ex.s === "#tabla" && ex.filas.length > 18, "claude:export entrega todas las filas");

  // 3. Botones: cada uno llama solo a lo suyo.
  await p.clic("b-lecturas");
  ok(f.gasto.length === 0, "Lecturas no gasta ni escribe");
  ok(/sample\.limits\(\) \|/.test(p.texto()) && /desktop\.install\.state\(\) \| unavailable/.test(p.texto()), "Lecturas registra límites y estado de instalación");
  await p.clic("b-db");
  ok(JSON.stringify(f.gasto) === JSON.stringify([["db.set", "lab/_prueba"], ["db.delete", "lab/_prueba"]]), "Probar db escribe y borra solo lab/_prueba");
  ok(/db get tras borrar \| \{"exists":false\}/.test(p.texto()), "Probar db confirma el borrado");
  f.gasto.length = 0;
  await p.clic("b-bajar");
  ok(f.gasto.length === 1 && f.gasto[0][1] === "exp8-registro.md", "Descarga ofrece un .md, una vez");
  f.gasto.length = 0;
  await p.clic("b-errores");
  ok(f.gasto.length === 0 && /se espera rejected_extension\) \| rechazó: rejected_extension/.test(p.texto()) && /se espera bad_request\) \| rechazó: bad_request/.test(p.texto()), "Errores esperados registra los dos códigos y no guarda nada");
  f.gasto.length = 0;
  await p.clic("b-embed");
  ok(f.gasto.length === 0 && /embed\.list\(\) \| lista de 1; campos del primero: id, title \(valores no se muestran\)/.test(p.texto()) && /embed\.fit\(\) \| undefined/.test(p.texto()), "Explorar embed: list, input y fit sin render ni picture, sin valores");
  ok(!/Título privado/.test(p.texto()), "Explorar embed: no muestra títulos de la lista");
  f.gasto.length = 0;
  await p.clic("b-claude");
  ok(f.gasto.length === 1 && f.gasto[0][0] === "sample" && f.gasto[0][1] === "quick", "Probar Claude hace una sola llamada quick");
  f.gasto.length = 0;
  await p.clic("b-guardar");
  const claves = [...f.almacen.keys()].filter((k) => k.startsWith("lab/registro"));
  const g = f.almacen.get(claves[0]);
  ok(claves.length === 1 && /^lab\/registro-\d{14}$/.test(claves[0]) && g && typeof g.texto === "string" && g.texto.includes("EXP-8") && !/user_0123/.test(g.texto), "Guardar registro escribe un documento nuevo por corrida, sin datos privados (" + claves.join(", ") + ")");
  ok(/guardar registro en lab\/registro-\d{14} \| guardado/.test(p.texto()), "Guardar registro anota guardado, no undefined");
  await p.clic("b-copiar");
  ok(p.ctx.copiado && p.ctx.copiado.startsWith("# EXP-8"), "Copiar registro copia el Markdown");
}

// 4. Con hot: registra snapshot y repone la nota.
{
  const f = crearClaude({ hot: true });
  const p = crearPagina(f.claude);
  await p.dom();
  await p.avanzar(1000);
  const t = p.texto();
  ok(/window\.claude\.hot \| object/.test(t), "con hot: registra sus miembros");
  ok(/hot\.snapshot \| registrado/.test(t) && typeof f.snap === "function", "con hot: registra snapshot");
  ok(/hot\.ready \| llamó; datos: nota; nota repuesta \(19 caracteres\)/.test(t) && p.$("nota").value === "texto que sobrevive", "con hot: repone la nota");
  ok(f.gasto.length === 0, "con hot: al abrir tampoco gasta");
}

// 5. Oráculo de tiempo: los nombres desconocidos resuelven al instante y los conocidos tarde.
{
  const f = crearClaude({ lentos: true });
  const p = crearPagina(f.claude);
  await p.dom();
  ok(!/oráculo de tiempo/.test(p.texto()), "oráculo: no se escribe hasta que resuelven todos");
  await p.avanzar(100);
  for (const r of f.pendientes.splice(0)) r();
  await p.tick(); await p.tick();
  const t = p.texto();
  ok(/oráculo de tiempo del null \| rápidos \(<20 ms\): no-existe-2, no-existe-3, no-existe-lab, speech \(máx 0 ms\); lentos: dictation, files, mcp, tts, ui \(mín 100 ms\); se separan: sí/.test(t), "oráculo: separa desconocidos de conocidos no disponibles");
  ok(f.gasto.length === 0, "oráculo: no gasta");
}

// 6. EXP-14: el envío a la conversación de Claude de quien mira.
{
  const f = crearClaude({ envio: "no_session" });
  const p = crearPagina(f.claude);
  await p.dom(); await p.avanzar(1000);
  ok(p.$("b-enviar").disabled === true, "EXP-14: el botón de envío empieza deshabilitado");
  await p.clic("b-enviar");
  ok(f.gasto.length === 0 && /EXP-14 sendToClaudeSession\(\) stage \| no se envió: falta comprobar/.test(p.texto()), "EXP-14: sin comprobar no envía nada");
  await p.clic("b-comprobar");
  ok(p.$("b-enviar").disabled === true && /EXP-14 botón de envío \| no se ofrece con no_session/.test(p.texto()), "EXP-14: con no_session el botón sigue deshabilitado");
  ok(f.gasto.length === 0, "EXP-14: comprobar no envía ni gasta");
}
{
  const f = crearClaude({ envio: "available_if_opened" });
  const p = crearPagina(f.claude);
  await p.dom(); await p.avanzar(1000);
  await p.clic("b-comprobar");
  ok(p.$("b-enviar").disabled === false && /EXP-14 botón de envío \| habilitado con available_if_opened/.test(p.texto()), "EXP-14: con available_if_opened se habilita y lo anota");
  await p.clic("b-enviar"); await p.avanzar(10);
  const e = f.gasto.filter((x) => x[0] === "room.sendToClaudeSession");
  ok(e.length === 1 && e[0][2] && e[0][2].deliver === "stage" && e[0][2].attachPresence === false, "EXP-14: con available_if_opened envía una vez, en stage y sin presencia");
  const claves = [...f.almacen.keys()].filter((k) => k.startsWith("lab/envio-"));
  const g = f.almacen.get(claves[0]);
  ok(claves.length === 1 && /^lab\/envio-\d{14}$/.test(claves[0]) && g && g.comprobacion === "available_if_opened" && /^to: pane; id: no$/.test(g.resultado) && !/Prueba inocua/.test(JSON.stringify(g)), "EXP-14: guarda solo el resultado del envío, sin el texto enviado (" + claves.join(", ") + ")");
}
{
  const f = crearClaude({ envio: "available" });
  const p = crearPagina(f.claude);
  await p.dom(); await p.avanzar(1000);
  await p.clic("b-comprobar");
  ok(p.$("b-enviar").disabled === false, "EXP-14: con available se habilita");
  await p.clic("b-enviar");
  const e = f.gasto.filter((x) => x[0] === "room.sendToClaudeSession");
  ok(e.length === 1, "EXP-14: un clic, un envío, dentro del gesto");
  const [, datos, opciones] = e[0] || [];
  ok(opciones && opciones.deliver === "stage" && opciones.attachPresence === false, "EXP-14: deja el envío en el compositor y sin presencia");
  const json = JSON.stringify(datos || {});
  ok(datos && Object.keys(datos).sort().join(",") === "experimento,label,mensaje,version" && Buffer.byteLength(json) < 4096 && !/[\u0000-\u0008\u000b-\u001f\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff]/.test(json), "EXP-14: datos fijos, claves simples, menos de 4 KiB y sin caracteres invisibles (" + Buffer.byteLength(json) + " bytes)");
  ok(/EXP-14 sendToClaudeSession\(\) stage \| to: pane; id: no/.test(p.texto()), "EXP-14: registra a dónde fue");
  ok(!/Prueba inocua/.test(p.texto()), "EXP-14: el registro no copia el texto enviado");
  ok(p.$("b-enviar").disabled === true, "EXP-14: el botón queda deshabilitado después de enviar");
  await p.clic("b-enviar");
  ok(f.gasto.filter((x) => x[0] === "room.sendToClaudeSession").length === 1, "EXP-14: un segundo clic no vuelve a enviar");
}
{
  const f = crearClaude({ envio: "available", envioRes: { to: "session", id: "envio_secreto_123" } });
  const p = crearPagina(f.claude);
  await p.dom(); await p.avanzar(1000);
  await p.clic("b-comprobar"); await p.clic("b-enviar");
  ok(/to: session; id: sí \(no se muestra\)/.test(p.texto()) && !/envio_secreto_123/.test(p.texto()), "EXP-14: anota que hubo id sin mostrarlo");
}
{
  const f = crearClaude({ envio: "available", envioFalla: { code: "claude_unavailable", message: "nada al lado" } });
  const p = crearPagina(f.claude);
  await p.dom(); await p.avanzar(1000);
  await p.clic("b-comprobar"); await p.clic("b-enviar");
  ok(/EXP-14 sendToClaudeSession\(\) stage \| rechazó: claude_unavailable/.test(p.texto()), "EXP-14: registra el código cuando la plataforma rechaza");
  await p.avanzar(10);
  const g = [...f.almacen.entries()].find(([k]) => k.startsWith("lab/envio-"));
  ok(g && /claude_unavailable/.test(g[1].resultado) && g[1].comprobacion === "available", "EXP-14: el rechazo también queda guardado");
}

console.log(fallas ? fallas + " falla(s)" : "OK");
process.exit(fallas ? 1 : 0);
