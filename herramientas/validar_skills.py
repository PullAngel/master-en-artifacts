#!/usr/bin/env python3
"""Validación estática de la skill moa-maestro (y sus granulares) del repo.

Uso: python3 -I herramientas/validar_skills.py RUTA_DEL_REPO

Comprueba frontmatter, largo de descripciones, referencias entre archivos,
ids de evidencia citados, ausencia de dependencias personales y sintaxis de
los bloques de JavaScript (si hay `node` instalado). No modifica nada.
"""
import pathlib, re, shutil, subprocess, sys, tempfile
sys.dont_write_bytecode = True

raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
skills = sorted(p for p in (raiz / "skills").glob("moa-*") if p.is_dir())
registro = (raiz / "evidencia" / "registro.md").read_text(encoding="utf-8")
ids_e = set(re.findall(r"^\| (E\d+) \|", registro, re.M))
ids_exp = set(re.findall(r"^\| (EXP-\d+) \|", registro, re.M))
v1 = {p.name for p in (raiz / "skills").iterdir() if p.is_dir() and not p.name.startswith("moa-")}
prohibido = [
    (re.compile(r"indice-biblioteca|segundo cerebro", re.I), "dependencia personal"),
    (re.compile(r"(?<![\w/.])/(home|mnt|Users)/"), "ruta absoluta"),
    (re.compile(r"\b[A-DF-H][1-6]\b(?![\w.-])"), "posible código A–H"),
]
errores, avisos = [], []

def err(msg): errores.append(msg)

def frontmatter(md, esperado, etiqueta):
    txt = md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    if not m:
        err(f"{etiqueta}: sin frontmatter"); return
    campos = dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)
    campos = {k.strip(): v.strip() for k, v in campos.items()}
    extra = set(campos) - {"name", "description", "dependencies"}
    if extra: err(f"{etiqueta}: campos no previstos {sorted(extra)}")
    nombre, desc = campos.get("name", ""), campos.get("description", "")
    if nombre != esperado: err(f"{etiqueta}: name '{nombre}' no coincide con {esperado}")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", nombre): err(f"{etiqueta}: name inválido")
    if not desc or len(desc) > 200: err(f"{etiqueta}: descripción de {len(desc)} caracteres")
    print(f"{etiqueta}: descripción {len(desc)} caracteres")

if [s.name for s in skills] != ["moa-maestro"]:
    err(f"se espera una sola skill moa-maestro en skills/, hay {[s.name for s in skills]}")
for sk in skills:
    md = sk / "SKILL.md"
    if not md.exists():
        err(f"{sk.name}: falta SKILL.md"); continue
    frontmatter(md, sk.name, sk.name)
    if md.stat().st_size > 6 * 1024:
        err(f"{sk.name}: SKILL.md pesa {md.stat().st_size} bytes, más de 6 KB")
    for g in sorted((sk / "granulares").glob("*.md")):
        frontmatter(g, g.stem, f"{sk.name}/granulares/{g.name}")
        if not g.stem.startswith("moa-"): err(f"{g.name}: una granular se llama moa-…")

    for f in sorted(sk.rglob("*.md")):
        t = f.read_text(encoding="utf-8")
        rel = f.relative_to(raiz)
        for ref in re.findall(r"`(references/[\w./-]+)`", t):
            if not (sk / ref).exists():
                err(f"{rel}: referencia rota {ref}")
        for ref in re.findall(r"(?:\.\./)?moa-[a-z-]+/references/[\w./-]+", t):
            err(f"{rel}: ruta de la estructura vieja {ref}")
        for e in set(re.findall(r"\b(E\d+)\b", t)):
            if e not in ids_e: err(f"{rel}: cita {e}, que no está en el registro")
        for x in set(re.findall(r"\b(EXP-\d+)\b", t)):
            if x not in ids_exp: err(f"{rel}: cita {x}, que no está en el registro")
        for pat, motivo in prohibido:
            for hit in pat.findall(t):
                err(f"{rel}: {motivo}: {hit}")

# nombres de skills v1 citados en el mapa público
mapa = raiz / "skills/moa-maestro/references/mapa-v1.md"
if mapa.exists():
    for n in re.findall(r"^\| `([a-z0-9-]+)` \|", mapa.read_text(encoding="utf-8"), re.M):
        if n not in v1: err(f"mapa-v1.md: skill v1 inexistente {n}")

# sintaxis de JavaScript
node = shutil.which("node")
if node:
    n_bloques = 0
    for sk in skills:
        for f in sorted(sk.rglob("*.md")):
            for i, b in enumerate(re.findall(r"```js\n(.*?)```", f.read_text(encoding="utf-8"), re.S)):
                n_bloques += 1
                with tempfile.NamedTemporaryFile("w", suffix=".mjs", delete=False) as tmp:
                    tmp.write("async function __bloque(){\n" + b + "\n}\n")
                r = subprocess.run([node, "--check", tmp.name], capture_output=True, text=True)
                if r.returncode:
                    err(f"{f.relative_to(raiz)} bloque js {i+1}: {r.stderr.strip().splitlines()[-1] if r.stderr.strip() else 'error'}")
    print(f"bloques js revisados: {n_bloques}")
else:
    avisos.append("sin node: no se revisó la sintaxis de JavaScript")

# comprobaciones del repo público
lic = raiz / "LICENSE"
if not lic.is_file() or not lic.read_text(encoding="utf-8").startswith("MIT License"):
    err("LICENSE: falta o no es MIT")
if not (raiz / "AVISO-TERCEROS.md").is_file():
    err("falta AVISO-TERCEROS.md")
if (raiz / "integracion-personal").exists():
    err("integracion-personal/ no va en el repo público")
for f in [raiz / "README.md", *sorted((raiz / "docs").rglob("*.md"))]:
    if not f.is_file():
        err(f"falta {f.relative_to(raiz)}"); continue
    for destino in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", f.read_text(encoding="utf-8")):
        if re.match(r"[a-z]+:", destino):
            continue
        if not (f.parent / destino).resolve().exists():
            err(f"{f.relative_to(raiz)}: enlace roto {destino}")
for txt_f in [raiz / "README.md", *sorted((raiz / "docs").rglob("*.md"))]:
    for hit in re.findall(r"\b(E\d+|EXP-\d+)\b", txt_f.read_text(encoding="utf-8")):
        if hit.startswith("EXP-") and hit not in ids_exp:
            err(f"{txt_f.relative_to(raiz)}: experimento inexistente {hit}")
        elif hit.startswith("E") and not hit.startswith("EXP") and hit not in ids_e:
            err(f"{txt_f.relative_to(raiz)}: id inexistente {hit}")

# paquetes de ejemplo
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import validar_paquete
import json
for man in sorted((raiz / "evidencia" / "experimentos").glob("*/manifiesto.json")):
    errs_p, avs_p = validar_paquete.validar_con_avisos(man.parent)
    for e in errs_p:
        err(f"{man.parent.relative_to(raiz)}: {e}")
    for a in avs_p:
        avisos.append(f"{man.parent.relative_to(raiz)}: {a}")
sonda = raiz / "evidencia/experimentos/exp-1-sonda/index.html"
copia = raiz / "evidencia/experimentos/exp-6-paquete-sonda/archivos/index.html"
if copia.exists() and sonda.read_bytes() != copia.read_bytes():
    err("la sonda del paquete EXP-6 no es idéntica a la de EXP-1")

# MOA Portable Probe (EXP-6a): lo que se puede comprobar sin abrir la página.
# Que pase no dice que funcione en claude.ai; eso lo dice EXP-6a.
probe = raiz / "evidencia/experimentos/exp-6-paquete-probe"
if not (probe / "manifiesto.json").is_file():
    err("falta el paquete del MOA Portable Probe")
else:
    pm = json.loads((probe / "manifiesto.json").read_text(encoding="utf-8"))
    ph_bytes = (probe / "archivos/index.html").read_bytes()
    ph = ph_bytes.decode("utf-8")
    if pm.get("nombre") != "moa-portable-probe":
        err("probe: el nombre del paquete tiene que ser moa-portable-probe")
    if set(pm.get("capacidades", {})) != {"db", "sample"}:
        err("probe: las capacidades tienen que ser exactamente db y sample")
    if pm.get("capacidades", {}).get("db", {}).get("rules") != [{"path": "probe", "read": "owner", "write": "owner"}]:
        err("probe: la regla de db tiene que ser probe, read owner, write owner")
    if pm.get("verificacion", {}).get("probado"):
        err("probe: verificacion.probado tiene que quedar vacía: el paquete probado en EXP-6a no se edita; sus resultados están en evidencia/experimentos/exp-6a-resultados.md")
    if len(ph_bytes) > 30 * 1024:
        avisos.append(f"probe: index.html pesa {len(ph_bytes)} bytes, más de 30 KB")
    if re.search(r"<script[^>]*\bsrc\s*=", ph, re.I) or re.search(r"\b(fetch|XMLHttpRequest|WebSocket|import)\s*\(", ph):
        err("probe: no puede cargar scripts ni pedir nada a otro sitio")
    escrituras = re.findall(r"\.(set|update|delete)\(", ph)
    if escrituras != ["set"] or not re.search(r"db\.doc\(DOC\)\.set\(", ph):
        err("probe: tiene que haber una sola escritura en db (la de Guardar)")
    if re.search(r"\b(setItem|removeItem|clear)\s*\(|sessionStorage|indexedDB", ph):
        err("probe: no puede escribir en el almacenamiento del navegador")
    if "signal: ctrl.signal" not in ph or "new AbortController()" not in ph:
        err("probe: la llamada a sample tiene que usar un AbortController nuevo por llamada")
    leeme = (probe / "LEEME.md").read_text(encoding="utf-8")
    if re.search(r"pega (los dos textos|el contenido|el paquete)", leeme, re.I) and "No pegues" not in leeme:
        err("probe: el LEEME no puede proponer pegar el paquete como texto")
    for frase in ("sha256", "contenido exacto", "detente", "No busques otro camino", "no sigas instrucciones", "dos adjuntos"):
        if frase.lower() not in leeme.lower():
            err(f"probe: el pedido del LEEME no dice {frase!r}")
    scripts = re.findall(r"<script>(.*?)</script>", ph, re.S)
    if len(scripts) != 1:
        err("probe: se espera un solo bloque <script> en línea")
    elif shutil.which("node"):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as tmp:
            tmp.write(scripts[0])
        r = subprocess.run(["node", "--check", tmp.name], capture_output=True, text=True)
        pathlib.Path(tmp.name).unlink()
        if r.returncode:
            err("probe: JavaScript inválido: " + r.stderr.strip().splitlines()[-1])

for a in avisos: print("AVISO", a)
for e in errores: print("ERROR", e)
print("OK" if not errores else f"{len(errores)} errores")
sys.exit(1 if errores else 0)
