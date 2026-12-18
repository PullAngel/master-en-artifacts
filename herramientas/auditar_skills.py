#!/usr/bin/env python3
"""Audita el respaldo de las afirmaciones de las skills moa-.

Cruza cada id E citado en skills/moa-maestro/ con su etiqueta y su confianza en
evidencia/registro.md y avisa de:

- citas débiles sin matiz: un id con etiqueta pendiente, ingeniería inversa o
  sin fuente, o con confianza baja, citado en una línea que no dice que es
  dudoso (sin probar, pendiente, verificar, filtración, borrador...);
- rangos viejos en "Procedencia" ("Los ids E1 a E38") que no cubren los ids
  que la skill cita;
- trucos de references/trucos.md cuya evidencia no tiene confianza alta o media
  (solo entran trucos probados).

También imprime, por skill, cuántas citas hay de cada tipo de respaldo.

Uso: python3 -I herramientas/auditar_skills.py [raíz del repo] [--estricto] [--json]
Con --estricto, sale con código 1 si hay citas débiles sin matiz o rangos viejos.
Es una comprobación estática: no prueba nada en claude.ai.
"""
import json
import re
import sys
from pathlib import Path

MATICES = (
    "sin probar", "pendiente", "sin verificar", "verificar", "filtración",
    "ingeniería inversa", "borrador", "sin fuente", "no como especificación",
    "no asumas", "no las des por ciertas", "pista", "baja", "en conflicto",
    "choca", "contra", "nada probado", "según la descripción", "según el contrato", "no garantiza", "no es una garantía", "compara",
    "antes de confiar", "no lo dice", "calla",
)


def leer_registro(raiz):
    texto = (raiz / "evidencia" / "registro.md").read_text(encoding="utf-8")
    afirmaciones = {}
    en_tabla = False
    for linea in texto.splitlines():
        if linea.startswith("## Afirmaciones"):
            en_tabla = True
            continue
        if en_tabla and linea.startswith("## "):
            break
        m = re.match(r"^\|\s*(E\d+)\s*\|", linea)
        if en_tabla and m:
            celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
            if len(celdas) >= 5:
                afirmaciones[m.group(1)] = {
                    "etiqueta": celdas[3].lower(),
                    "confianza": celdas[4],
                }
    return afirmaciones


def clase(dato):
    et, conf = dato["etiqueta"], dato["confianza"].lower()
    if "experimento propio" in et:
        return "experimento propio"
    if "pendiente" in et or "sin fuente" in et:
        return "pendiente o sin fuente"
    if "ingeniería inversa" in et and "runtime" not in et:
        return "ingeniería inversa"
    if "oficial" in et:
        return "oficial"
    if "verificado" in et:
        return "verificado"
    if "runtime" in et:
        return "runtime-observado"
    return et or "desconocida"


def es_debil(dato):
    c = clase(dato)
    return c in ("pendiente o sin fuente", "ingeniería inversa") or dato["confianza"].lower().startswith("baja")


def ids_en(texto):
    """Ids citados, expandiendo rangos como 'E27 a E31' o 'E48 a E51'."""
    ids = set()
    for a, b in re.findall(r"\bE(\d+)\s+a\s+E(\d+)\b", texto):
        ids.update(f"E{n}" for n in range(int(a), int(b) + 1))
    ids.update(re.findall(r"\b(E\d+)\b", texto))
    return ids


def auditar(raiz):
    registro = leer_registro(raiz)
    informe = {"skills": {}, "debiles_sin_matiz": [], "rangos_viejos": [], "planificadas": [], "inexistentes": [], "trucos_debiles": []}
    carpetas = sorted(p for p in (raiz / "skills").glob("moa-*") if p.is_dir())
    for carpeta in carpetas:
        conteo = {}
        citados = set()
        for archivo in sorted(carpeta.rglob("*.md")):
            rel = archivo.relative_to(raiz).as_posix()
            for n, linea in enumerate(archivo.read_text(encoding="utf-8").splitlines(), 1):
                ids = ids_en(linea)
                if not ids:
                    continue
                bajo = linea.lower()
                rango = re.search(r"ids?\s+E(\d+)\s+a\s+E(\d+)\s+remiten", linea)
                for i in sorted(ids, key=lambda x: int(x[1:])):
                    if rango:
                        continue
                    citados.add(i)
                    dato = registro.get(i)
                    if dato is None:
                        informe["inexistentes"].append(f"{rel}:{n}: {i} no está en el registro")
                        continue
                    c = clase(dato)
                    conteo[c] = conteo.get(c, 0) + 1
                    if es_debil(dato) and not any(m in bajo for m in MATICES):
                        informe["debiles_sin_matiz"].append(
                            f"{rel}:{n}: {i} ({dato['etiqueta']}, {dato['confianza']}) citado sin decir que es dudoso")
        informe["skills"][carpeta.name] = conteo
        skill_md = carpeta / "SKILL.md"
        if skill_md.exists():
            m = re.search(r"ids?\s+E(\d+)\s+a\s+E(\d+)\s+remiten", skill_md.read_text(encoding="utf-8"))
            if m:
                tope = int(m.group(2))
                fuera = sorted((i for i in citados if int(i[1:]) > tope), key=lambda x: int(x[1:]))
                if fuera:
                    informe["rangos_viejos"].append(
                        f"{skill_md.relative_to(raiz).as_posix()}: Procedencia dice E{m.group(1)} a E{tope} pero la skill cita {', '.join(fuera)}")
    trucos = raiz / "skills" / "moa-maestro" / "references" / "trucos.md"
    if trucos.exists():
        for n, linea in enumerate(trucos.read_text(encoding="utf-8").splitlines(), 1):
            if not linea.startswith("| ") or linea.startswith("| Truco") or linea.startswith("|---"):
                continue
            ids = ids_en(linea.rsplit("|", 2)[-2])
            if not ids:
                informe["trucos_debiles"].append(f"trucos.md:{n}: truco sin evidencia")
            for i in sorted(ids):
                dato = registro.get(i)
                if dato is None or es_debil(dato):
                    informe["trucos_debiles"].append(f"trucos.md:{n}: {i} no respalda un truco probado")
    orq = raiz / "skills" / "moa-orquestador" / "SKILL.md"
    if orq.exists():
        for nombre in re.findall(r"`(moa-[a-z-]+)`\s*\|\s*Planificada", orq.read_text(encoding="utf-8")):
            existe = (raiz / "skills" / nombre).is_dir()
            informe["planificadas"].append({"skill": nombre, "existe": existe})
    return informe


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    raiz = Path(args[0] if args else ".").resolve()
    informe = auditar(raiz)
    if "--json" in argv:
        print(json.dumps(informe, ensure_ascii=False, indent=2))
    else:
        print("Respaldo de las citas por skill (estático):")
        for nombre, conteo in informe["skills"].items():
            partes = ", ".join(f"{k}: {v}" for k, v in sorted(conteo.items()))
            print(f"  {nombre}: {partes or 'sin citas'}")
        print("Skills planificadas en el ruteo: " + (", ".join(
            f"{p['skill']} ({'existe' if p['existe'] else 'no existe'})" for p in informe["planificadas"]) or "ninguna"))
        for clave, titulo in (("inexistentes", "Ids inexistentes"),
                              ("debiles_sin_matiz", "Citas débiles sin matiz"),
                              ("rangos_viejos", "Rangos de Procedencia viejos"),
                              ("trucos_debiles", "Trucos con respaldo débil")):
            filas = informe[clave]
            print(f"{titulo}: {len(filas)}")
            for f in filas:
                print("  - " + f)
    problemas = len(informe["debiles_sin_matiz"]) + len(informe["rangos_viejos"]) + len(informe["inexistentes"]) + len(informe["trucos_debiles"])
    if "--estricto" in argv and problemas:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
