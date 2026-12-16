#!/usr/bin/env python3
"""Validación estática de las skills moa- del repo.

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

for sk in skills:
    md = sk / "SKILL.md"
    if not md.exists():
        err(f"{sk.name}: falta SKILL.md"); continue
    txt = md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    if not m:
        err(f"{sk.name}: sin frontmatter"); continue
    campos = dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)
    campos = {k.strip(): v.strip() for k, v in campos.items()}
    extra = set(campos) - {"name", "description", "dependencies"}
    if extra: err(f"{sk.name}: campos no previstos {sorted(extra)}")
    nombre, desc = campos.get("name", ""), campos.get("description", "")
    if nombre != sk.name: err(f"{sk.name}: name '{nombre}' no coincide con la carpeta")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", nombre): err(f"{sk.name}: name inválido")
    if not desc or len(desc) > 200: err(f"{sk.name}: descripción de {len(desc)} caracteres")
    print(f"{sk.name}: descripción {len(desc)} caracteres")

    for f in sorted(sk.rglob("*.md")):
        t = f.read_text(encoding="utf-8")
        rel = f.relative_to(raiz)
        for ref in re.findall(r"`((?:\.\./moa-[a-z-]+/)?references/[\w.-]+\.md)`", t):
            if not (sk / ref).resolve().exists():
                err(f"{rel}: referencia rota {ref}")
        for ref in re.findall(r"`(moa-[a-z-]+)/references/([\w.-]+\.md)`", t):
            if not (raiz / "skills" / ref[0] / "references" / ref[1]).exists():
                err(f"{rel}: referencia rota {ref[0]}/references/{ref[1]}")
        for e in set(re.findall(r"\b(E\d+)\b", t)):
            if e not in ids_e: err(f"{rel}: cita {e}, que no está en el registro")
        for x in set(re.findall(r"\b(EXP-\d+)\b", t)):
            if x not in ids_exp: err(f"{rel}: cita {x}, que no está en el registro")
        for pat, motivo in prohibido:
            for hit in pat.findall(t):
                err(f"{rel}: {motivo}: {hit}")

# nombres de skills v1 citados en el mapa público
mapa = raiz / "skills/moa-orquestador/references/mapa-v1-v2.md"
if mapa.exists():
    for n in re.findall(r"^\| `([a-z0-9-]+)` \|", mapa.read_text(encoding="utf-8"), re.M):
        if n not in v1: err(f"mapa-v1-v2.md: skill v1 inexistente {n}")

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
for man in sorted((raiz / "evidencia" / "experimentos").glob("*/manifiesto.json")):
    for e in validar_paquete.validar(man.parent):
        err(f"{man.parent.relative_to(raiz)}: {e}")
sonda = raiz / "evidencia/experimentos/exp-1-sonda/index.html"
copia = raiz / "evidencia/experimentos/exp-6-paquete-sonda/archivos/index.html"
if copia.exists() and sonda.read_bytes() != copia.read_bytes():
    err("la sonda del paquete EXP-6 no es idéntica a la de EXP-1")

for a in avisos: print("AVISO", a)
for e in errores: print("ERROR", e)
print("OK" if not errores else f"{len(errores)} errores")
sys.exit(1 if errores else 0)
