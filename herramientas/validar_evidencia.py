#!/usr/bin/env python3
"""Coherencia del registro de evidencia y de los resultados de experimentos.

Uso: python3 -I herramientas/validar_evidencia.py RUTA_DEL_REPO

Comprueba lo que antes se revisaba a mano al asentar resultados:
- ids E únicos y sin saltos; cada E citada en evidencia/ existe;
- cada fuente citada en la tabla de afirmaciones existe en la tabla de fuentes;
- cada afirmación "experimento propio" se apoya en una fuente F-EXP…;
- cada sha256 citado en un archivo de resultados es el de un archivo del repo;
- ningún archivo público (README, docs, evidencia, skills moa-) trae enlaces o ids
  privados de claude.ai (enlaces de artifacts, slugs, ids de sesión o de canal).
Es una inspección estática. No modifica nada.
"""
import hashlib, pathlib, re, sys
sys.dont_write_bytecode = True

raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
reg = (raiz / "evidencia/registro.md").read_text(encoding="utf-8")
errores = []
err = errores.append

def seccion(nombre):
    m = re.search(rf"^## {nombre}\n(.*?)(?=^## |\Z)", reg, re.S | re.M)
    return m.group(1) if m else ""

filas_e = re.findall(r"^\| (E\d+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$", seccion("Afirmaciones"), re.M)
ids = [int(f[0][1:]) for f in filas_e]
if len(ids) != len(set(ids)): err("registro: ids E repetidos")
if ids != list(range(1, len(ids) + 1)): err(f"registro: ids E con saltos o desordenados (último E{max(ids)}, filas {len(ids)})")
ids_e = {f"E{i}" for i in ids}
fuentes = set(re.findall(r"^\| (F-[A-Z0-9-]+) \|", seccion("Fuentes"), re.M))
for eid, _, fuente, etiqueta, _ in filas_e:
    citadas = set(re.findall(r"\bF-[A-Z0-9]+(?:-[A-Z0-9]+)*", fuente))
    for f in citadas - fuentes: err(f"{eid}: fuente {f} no está en la tabla de fuentes")
    if "experimento propio" in etiqueta and not any(f.startswith("F-EXP") for f in citadas):
        err(f"{eid}: es experimento propio y no cita una fuente F-EXP…")

hashes = {hashlib.sha256(p.read_bytes()).hexdigest() for p in raiz.rglob("*") if p.is_file() and ".git" not in p.parts}
for f in sorted((raiz / "evidencia").rglob("*.md")):
    t = f.read_text(encoding="utf-8")
    rel = f.relative_to(raiz)
    for e in set(re.findall(r"\bE\d+\b", t)) - ids_e: err(f"{rel}: cita {e}, que no está en el registro")
    if f.name.endswith("-resultados.md"):
        for h in set(re.findall(r"\b[0-9a-f]{64}\b", t)):
            if h not in hashes: err(f"{rel}: el sha256 {h[:12]}… no es el de ningún archivo del repo")

privado = [
    (re.compile(r"claude\.ai/(?:artifact|public/artifacts|chat|project)/\S+"), "enlace privado de claude.ai"),
    (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b"), "id largo (slug)"),
    (re.compile(r"\b(?:cmsg|cse|session|user|chan|trig)_[A-Za-z0-9]{12,}"), "id de sesión, usuario o canal"),
]
publicos = [raiz / "README.md", *(raiz / "docs").rglob("*.md"), *(raiz / "evidencia").rglob("*.md"),
            *(raiz / "evidencia").rglob("*.json"), *(p for p in (raiz / "skills").rglob("*.md") if "/moa-" in str(p))]
for f in publicos:
    t = f.read_text(encoding="utf-8")
    for pat, que in privado:
        for hit in pat.findall(t):
            err(f"{f.relative_to(raiz)}: {que}: {hit[:40]}")

print(f"afirmaciones: {len(ids)}, fuentes: {len(fuentes)}, archivos públicos revisados: {len(publicos)}")
for e in errores: print("ERROR", e)
print("OK" if not errores else f"{len(errores)} errores")
sys.exit(1 if errores else 0)
