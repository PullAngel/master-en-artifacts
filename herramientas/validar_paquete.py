#!/usr/bin/env python3
"""Valida un paquete moa-paquete/0.1 de forma estática.

Uso: python3 -I herramientas/validar_paquete.py <carpeta-del-paquete>

Revisa el manifiesto, los hashes, los archivos de más y algunas señales de datos
que no deberían viajar. Que pase no dice que la app funcione en otra cuenta:
eso solo lo dice una reconstrucción real (EXP-6).
"""
import hashlib, json, re, sys
from pathlib import Path

OBLIGATORIOS = ["formato", "nombre", "version", "titulo", "descripcion",
                "licencia", "origen", "archivos", "capacidades", "verificacion"]
SOSPECHOSOS = [
    (re.compile(r"/_blob/"), "dirección de asset del artifact original"),
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "dirección de correo"),
    (re.compile(r"sk-[A-Za-z0-9_-]{16,}"), "posible clave"),
    (re.compile(r"\b(?:user|org|cse|chan)_[A-Za-z0-9]{10,}"), "posible id de cuenta o sesión"),
]


def validar(carpeta: Path):
    errores = []
    err = errores.append
    man_p = carpeta / "manifiesto.json"
    if not man_p.is_file():
        return [f"falta {man_p.name}"]
    try:
        m = json.loads(man_p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"manifiesto.json no es JSON válido: {e}"]
    if not isinstance(m, dict):
        return ["manifiesto.json no es un objeto"]

    for k in OBLIGATORIOS:
        if k not in m:
            err(f"falta el campo {k}")
    if m.get("formato") != "moa-paquete/0.1":
        err(f"formato no soportado: {m.get('formato')!r}")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", str(m.get("nombre", ""))):
        err("nombre: solo minúsculas, números y guiones")
    origen = m.get("origen", {})
    for k in ("contrato", "superficie", "exportado"):
        if not isinstance(origen, dict) or k not in origen:
            err(f"origen: falta {k}")

    caps = m.get("capacidades")
    if not isinstance(caps, dict):
        err("capacidades tiene que ser un objeto")
    elif "files" in caps:
        err("capacidades: 'files' apunta a un proyecto de otra cuenta; quítala")

    verif = m.get("verificacion", {})
    if not isinstance(verif, dict) or "probado" not in verif or not isinstance(verif.get("probado"), list):
        err("verificacion.probado tiene que ser una lista (vacía si no se probó)")

    base = carpeta / "archivos"
    listados = set()
    for a in m.get("archivos", []) or []:
        ruta = a.get("ruta", "")
        if not ruta or ruta.startswith("/") or ".." in Path(ruta).parts:
            err(f"ruta inválida: {ruta!r}")
            continue
        listados.add(ruta)
        f = base / ruta
        if not f.is_file():
            err(f"falta archivos/{ruta}")
            continue
        datos = f.read_bytes()
        if hashlib.sha256(datos).hexdigest() != a.get("sha256"):
            err(f"sha256 no coincide: {ruta}")
        if a.get("bytes") is not None and a.get("bytes") != len(datos):
            err(f"bytes no coincide: {ruta}")
    if "index.html" not in listados:
        err("falta index.html en archivos")
    if base.is_dir():
        for f in base.rglob("*"):
            if f.is_file() and f.relative_to(base).as_posix() not in listados:
                err(f"archivo sin listar en el manifiesto: archivos/{f.relative_to(base).as_posix()}")

    for s in m.get("semillas", []) or []:
        destino = s.get("ruta_db", "")
        if len([p for p in destino.split("/") if p]) % 2:
            err(f"semilla: {destino!r} no nombra un documento (colección/id)")
        if destino.startswith("data/users/"):
            err(f"semilla: {destino!r} es privado de cada persona")
        sp = carpeta / "semillas" / s.get("archivo", "")
        try:
            if not isinstance(json.loads(sp.read_text(encoding="utf-8")), dict):
                err(f"semilla {sp.name}: no es un objeto JSON")
        except (OSError, json.JSONDecodeError) as e:
            err(f"semilla {s.get('archivo')!r}: {e}")

    for a in m.get("assets", []) or []:
        ap = carpeta / "assets" / a.get("archivo", "")
        if not ap.is_file():
            err(f"falta assets/{a.get('archivo')}")
        elif hashlib.sha256(ap.read_bytes()).hexdigest() != a.get("sha256"):
            err(f"sha256 no coincide: assets/{a.get('archivo')}")
        if not a.get("marcador"):
            err(f"asset {a.get('archivo')!r} sin marcador")

    for f in carpeta.rglob("*"):
        if f.is_file() and f.suffix in {".html", ".js", ".css", ".json", ".md", ".txt", ".csv"}:
            texto = f.read_text(encoding="utf-8", errors="replace")
            for pat, motivo in SOSPECHOSOS:
                for hit in pat.findall(texto):
                    err(f"{f.relative_to(carpeta).as_posix()}: {motivo}: {hit}")
    return errores


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__.strip().splitlines()[2])
        sys.exit(2)
    errs = validar(Path(sys.argv[1]))
    for e in errs:
        print("ERROR", e)
    print("OK (estático; no prueba que funcione)" if not errs else f"{len(errs)} errores")
    sys.exit(1 if errs else 0)
