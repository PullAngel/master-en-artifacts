#!/usr/bin/env python3
"""Arma los zips para subir las skills a claude.ai, y comprueba cada zip.

Uso:
  python3 -I herramientas/empaquetar_skills.py RUTA_DEL_REPO CARPETA_DE_SALIDA [opciones]

Opciones:
  --modo unica        (por defecto) un solo zip, moa-maestro.zip, sin la carpeta granulares/
  --modo granular     un zip por archivo de skills/moa-maestro/granulares/, con ese archivo
                      como SKILL.md y las áreas de references/ que cita (también las que
                      citan esas áreas)
  --skills a,b        en modo granular, solo esas skills
  --archivo skill.md  nombre del archivo principal dentro del zip (por defecto SKILL.md).
                      Sirve para EXP-4: la ayuda de claude.ai escribe skill.md
  --sufijo=TEXTO      se agrega al nombre del zip, para no pisar una variante con otra

Hay una sola fuente: skills/moa-maestro/. Las granulares no duplican archivos; el zip
copia las carpetas de references/ que hagan falta. Instalar la única o las granulares,
no las dos: compiten por el mismo pedido.

Cada zip tiene como raíz una carpeta con el nombre de la skill, igual a su campo
name (E11). Los zips son reproducibles: mismo contenido, mismo sha256. No toca el
repo; escribe solo en la carpeta de salida. Comprueba que cada referencia citada
dentro del zip exista en el zip. Que el zip esté bien armado no prueba que claude.ai
lo acepte.
"""
import argparse, hashlib, pathlib, re, sys, zipfile
sys.dont_write_bytecode = True

ap = argparse.ArgumentParser(description="Arma los zips de las skills para claude.ai.")
ap.add_argument("repo")
ap.add_argument("salida")
ap.add_argument("--modo", choices=["unica", "granular"], default="unica")
ap.add_argument("--skills", default="")
ap.add_argument("--archivo", default="SKILL.md")
ap.add_argument("--sufijo", default="")
a = ap.parse_args()
raiz = pathlib.Path(a.repo).resolve()
salida = pathlib.Path(a.salida).resolve()
if salida == raiz or raiz in salida.parents:
    print("ERROR la carpeta de salida no puede estar dentro del repo")
    sys.exit(2)
base = raiz / "skills" / "moa-maestro"
refs = base / "references"
FECHA = (2026, 1, 1, 0, 0, 0)  # fija, para que el zip sea reproducible
CITA = re.compile(r"`(references/[\w./-]+)`")
errores = []


def nombre_en(texto):
    m = re.search(r"^name:\s*(\S+)\s*$", texto, re.M)
    return m.group(1) if m else ""


def areas_citadas(textos):
    """Áreas (carpetas de references/) y archivos sueltos de references/ citados, con cierre transitivo."""
    areas, sueltos, pendientes = set(), set(), list(textos)
    while pendientes:
        t = pendientes.pop()
        for cita in CITA.findall(t):
            partes = cita.split("/")
            if len(partes) >= 3 or cita.endswith("/"):
                area = partes[1]
                if area not in areas and (refs / area).is_dir():
                    areas.add(area)
                    pendientes += [p.read_text(encoding="utf-8") for p in sorted((refs / area).rglob("*.md"))]
            elif (refs / partes[1]).is_file() and partes[1] not in sueltos:
                sueltos.add(partes[1])
                pendientes.append((refs / partes[1]).read_text(encoding="utf-8"))
    return areas, sueltos


def escribir(nombre, principal_txt, otros):
    """otros: lista de (ruta relativa dentro de la skill, bytes)."""
    destino = salida / f"{nombre}{a.sufijo}.zip"
    entradas = [(a.archivo, principal_txt.encode("utf-8"))] + sorted(otros)
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for rel, datos in entradas:
            info = zipfile.ZipInfo(f"{nombre}/{rel}", FECHA)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, datos)
    with zipfile.ZipFile(destino) as z:
        lista = z.namelist()
        if {n.split("/", 1)[0] for n in lista} != {nombre}:
            errores.append(f"{destino.name}: la raíz no es una sola carpeta {nombre}/")
        if f"{nombre}/{a.archivo}" not in lista:
            errores.append(f"{destino.name}: falta {nombre}/{a.archivo}")
        if z.testzip() is not None:
            errores.append(f"{destino.name}: zip dañado")
        dentro = {n[len(nombre) + 1:] for n in lista}
        for n in lista:
            if not n.endswith(".md"):
                continue
            for cita in CITA.findall(z.read(n).decode("utf-8")):
                ok = cita in dentro if not cita.endswith("/") else any(d.startswith(cita) for d in dentro)
                if not ok:
                    errores.append(f"{destino.name}: {n} cita {cita}, que no está en el zip")
    h = hashlib.sha256(destino.read_bytes()).hexdigest()
    print(f"{destino.name}\t{destino.stat().st_size} bytes\tsha256 {h}\t{len(lista)} archivos")


salida.mkdir(parents=True, exist_ok=True)
principal = base / "SKILL.md"
if not principal.is_file():
    errores.append("no existe skills/moa-maestro/SKILL.md")
elif a.modo == "unica":
    texto = principal.read_text(encoding="utf-8")
    if nombre_en(texto) != "moa-maestro":
        errores.append("moa-maestro: el campo name no coincide con la carpeta")
    else:
        otros = [(p.relative_to(base).as_posix(), p.read_bytes())
                 for p in sorted(refs.rglob("*")) if p.is_file() and "__pycache__" not in p.parts]
        escribir("moa-maestro", texto, otros)
else:
    pedidas = [s for s in a.skills.split(",") if s]
    archivos = sorted((base / "granulares").glob("moa-*.md"))
    for s in pedidas:
        if not (base / "granulares" / f"{s}.md").is_file():
            errores.append(f"{s}: no existe granulares/{s}.md")
    for g in archivos:
        if pedidas and g.stem not in pedidas:
            continue
        texto = g.read_text(encoding="utf-8")
        if nombre_en(texto) != g.stem:
            errores.append(f"{g.name}: el campo name no coincide con el nombre del archivo")
            continue
        areas, sueltos = areas_citadas([texto])
        otros = [(p.relative_to(base).as_posix(), p.read_bytes())
                 for area in sorted(areas) for p in sorted((refs / area).rglob("*")) if p.is_file()]
        otros += [(f"references/{s}", (refs / s).read_bytes()) for s in sorted(sueltos)]
        escribir(g.stem, texto, otros)

for e in errores:
    print("ERROR", e)
print("OK" if not errores else f"{len(errores)} errores")
sys.exit(1 if errores else 0)
