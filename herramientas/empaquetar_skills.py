#!/usr/bin/env python3
"""Arma un zip por skill para subirla a claude.ai, y comprueba cada zip.

Uso:
  python3 -I herramientas/empaquetar_skills.py RUTA_DEL_REPO CARPETA_DE_SALIDA [opciones]

Opciones:
  --skills a,b        solo esas skills (por defecto, todas las moa-)
  --archivo skill.md  nombre del archivo principal dentro del zip (por defecto SKILL.md,
                      como está en el repo). Sirve para EXP-4: la ayuda de claude.ai
                      escribe skill.md y este repo usa SKILL.md.
  --sufijo=TEXTO      se agrega al nombre del zip, para no pisar una variante con otra

Cada zip tiene como raíz una carpeta con el nombre de la skill, igual a su campo
name, que es lo que pide la ayuda de claude.ai (E11). Los zips son reproducibles:
mismo contenido, mismo sha256. No toca el repo; escribe solo en la carpeta de salida.
Imprime nombre, tamaño, sha256 y las referencias a otras skills (../moa-…), que
dentro de un zip suelto no se pueden resolver. Es una herramienta de entorno: que
el zip esté bien armado no prueba que claude.ai lo acepte.
"""
import argparse, hashlib, pathlib, re, sys, zipfile
sys.dont_write_bytecode = True

ap = argparse.ArgumentParser(description="Arma un zip por skill para subirla a claude.ai.")
ap.add_argument("repo")
ap.add_argument("salida")
ap.add_argument("--skills", default="")
ap.add_argument("--archivo", default="SKILL.md")
ap.add_argument("--sufijo", default="")
a = ap.parse_args()
args = [a.repo, a.salida]
opts = {"skills": a.skills, "archivo": a.archivo, "sufijo": a.sufijo}
raiz = pathlib.Path(args[0]).resolve()
salida = pathlib.Path(args[1]).resolve()
if salida == raiz or raiz in salida.parents:
    print("ERROR la carpeta de salida no puede estar dentro del repo")
    sys.exit(2)
archivo = opts.get("archivo") or "SKILL.md"
sufijo = opts.get("sufijo") or ""
nombres = [s for s in (opts.get("skills") or "").split(",") if s] or sorted(
    p.name for p in (raiz / "skills").iterdir() if p.is_dir() and p.name.startswith("moa-"))

FECHA = (2026, 1, 1, 0, 0, 0)  # fija, para que el zip sea reproducible
errores = []
salida.mkdir(parents=True, exist_ok=True)
for nombre in nombres:
    carpeta = raiz / "skills" / nombre
    principal = carpeta / "SKILL.md"
    if not principal.is_file():
        errores.append(f"{nombre}: no existe skills/{nombre}/SKILL.md")
        continue
    texto = principal.read_text(encoding="utf-8")
    m = re.search(r"^name:\s*(\S+)\s*$", texto, re.M)
    if not m or m.group(1) != nombre:
        errores.append(f"{nombre}: el campo name no coincide con la carpeta")
        continue
    destino = salida / f"{nombre}{sufijo}.zip"
    archivos = sorted(p for p in carpeta.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for p in archivos:
            rel = p.relative_to(carpeta)
            if rel.as_posix() == "SKILL.md":
                rel = pathlib.PurePosixPath(archivo)
            info = zipfile.ZipInfo(f"{nombre}/{rel.as_posix()}", FECHA)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes())
    # comprobación del zip recién escrito
    with zipfile.ZipFile(destino) as z:
        lista = z.namelist()
        raices = {n.split("/", 1)[0] for n in lista}
        if raices != {nombre}:
            errores.append(f"{destino.name}: la raíz no es una sola carpeta {nombre}/")
        if f"{nombre}/{archivo}" not in lista:
            errores.append(f"{destino.name}: falta {nombre}/{archivo}")
        if z.testzip() is not None:
            errores.append(f"{destino.name}: zip dañado")
    externas = sorted(set(re.findall(r"\.\./(moa-[a-z-]+)", "".join(
        p.read_text(encoding="utf-8") for p in archivos if p.suffix == ".md"))) - {nombre, "moa-x"})
    h = hashlib.sha256(destino.read_bytes()).hexdigest()
    print(f"{destino.name}\t{destino.stat().st_size} bytes\tsha256 {h}\t{len(lista)} archivos"
          + (f"\treferencias a otras skills: {', '.join(externas)}" if externas else ""))

for e in errores:
    print("ERROR", e)
print("OK" if not errores else f"{len(errores)} errores")
sys.exit(1 if errores else 0)
