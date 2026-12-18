#!/usr/bin/env python3
"""Coherencia entre el README, el catálogo, la guía de instalación y las skills.

Uso: python3 -I herramientas/validar_documentos.py RUTA_DEL_REPO

Comprueba:
- el README y docs/catalogo.md nombran exactamente moa-maestro y sus granulares,
  y avisan que se instala una opción o la otra;
- el SKILL.md de moa-maestro cita cada área de references/ y no quedan carpetas
  moa- sueltas en skills/;
- cada id E citado en el README y en docs/ existe en evidencia/registro.md;
- cada enlace relativo de esos archivos lleva a un archivo o carpeta del repo;
- ni el README ni el catálogo ni la guía de instalación dicen que una skill se
  instaló mientras EXP-4 figure sin correr.
Es una inspección estática. No modifica nada.
"""
import pathlib, re, sys
sys.dont_write_bytecode = True

raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
errores = []
err = errores.append


def leer(rel):
    p = raiz / rel
    if not p.is_file():
        err(f"falta {rel}")
        return ""
    return p.read_text(encoding="utf-8")


maestro = raiz / "skills" / "moa-maestro"
granulares = {p.stem for p in (maestro / "granulares").glob("moa-*.md")}
existentes = {"moa-maestro"} | granulares
readme = leer("README.md")
catalogo = leer("docs/catalogo.md")
instalacion = leer("docs/instalacion.md")
principal = leer("skills/moa-maestro/SKILL.md")
reg = leer("evidencia/registro.md")

def tabla_skills(texto):
    return set(re.findall(r"^\| \[`(moa-[a-z-]+)`\]", texto, re.M))

for nombre, texto in (("README.md", readme), ("docs/catalogo.md", catalogo)):
    en_tabla = tabla_skills(texto)
    for s in existentes - en_tabla: err(f"{nombre}: falta la skill {s} en la tabla")
    for s in en_tabla - existentes: err(f"{nombre}: nombra {s}, que no existe")
    if not re.search(r"una, no las dos|una(?:\*\*)? de las dos opciones, no las dos", texto, re.I):
        err(f"{nombre}: no avisa que se instala la única o las granulares, no las dos")
areas = {p.name for p in (maestro / "references").iterdir() if p.is_dir()} if (maestro / "references").is_dir() else set()
for area in sorted(areas):
    if f"references/{area}/" not in principal:
        err(f"moa-maestro/SKILL.md: el flujo no cita el área references/{area}/")
otras = {p.name for p in (raiz / "skills").iterdir() if p.is_dir() and p.name.startswith("moa-")} - {"moa-maestro"}
for s in sorted(otras): err(f"skills/{s}: quedó una carpeta moa- fuera de moa-maestro")
n = len(existentes)
planificadas = set()

ids_e = set(re.findall(r"^\| (E\d+) \|", reg, re.M))
docs = [raiz / "README.md", *sorted((raiz / "docs").rglob("*.md"))]
for f in docs:
    t = f.read_text(encoding="utf-8")
    rel = f.relative_to(raiz)
    for e in sorted(set(re.findall(r"\bE\d+\b", t)) - ids_e):
        err(f"{rel}: cita {e}, que no está en el registro")
    for m in re.finditer(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", t):
        destino = m.group(1)
        if re.match(r"[a-z]+:", destino):
            continue
        if not (f.parent / destino).resolve().exists():
            err(f"{rel}: enlace roto a {destino}")

exp4 = re.search(r"^\| EXP-4 \|.*$", reg, re.M)
exp4_sin_correr = exp4 is not None and "Corrido" not in exp4.group(0)
if exp4_sin_correr:
    for nombre, texto in (("README.md", readme), ("docs/catalogo.md", catalogo), ("docs/instalacion.md", instalacion)):
        if re.search(r"\binstalada en claude\.ai\b|\bse instaló en claude\.ai\b|\bse instalaron\b", texto, re.I):
            err(f"{nombre}: dice que una skill se instaló, y EXP-4 sigue sin correr")

print(f"skills moa-: la única y {len(granulares)} granulares, documentos revisados: {len(docs)}")
for e in errores:
    print("ERROR", e)
print("OK" if not errores else f"{len(errores)} errores")
sys.exit(1 if errores else 0)
