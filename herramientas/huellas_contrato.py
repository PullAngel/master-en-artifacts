#!/usr/bin/env python3
"""Sensor de cambios del contrato de artifacts (P2): huellas sin texto del servidor.

Guarda, por versión del contrato y por pieza (una capacidad o un tema de guide),
el sha256 del texto normalizado, su largo y los identificadores de API que nombra
entre comillas invertidas (funciones, opciones, códigos de error). Nunca guarda el
texto: el texto se deja fuera del repo, en una carpeta temporal.

Uso:
  python3 -I herramientas/huellas_contrato.py tomar CARPETA HUELLAS.json
      CARPETA tiene una subcarpeta por versión (0.2.111/) con un .txt por pieza
      (files.txt, db.txt, lista.txt...). Agrega o reemplaza esas piezas en HUELLAS.json.
  python3 -I herramientas/huellas_contrato.py comparar HUELLAS.json VERSION_A VERSION_B
      Dice, pieza por pieza, si es igual, si cambió solo la redacción o si cambiaron
      los identificadores (y cuáles entraron o salieron).
  python3 -I herramientas/huellas_contrato.py validar HUELLAS.json
      Revisa el formato y que no haya texto largo adentro.
  python3 -I herramientas/huellas_contrato.py autoprueba
      Prueba el script con textos inventados en una carpeta temporal.

Normalización: se quita la línea que nombra la versión del contrato y se juntan
los espacios, para que dos versiones con el mismo texto den el mismo hash.
"""
import hashlib, json, pathlib, re, sys, tempfile

FORMATO = "moa-huellas/0.1"
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
PIEZA_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,40}$")
IDENT_RE = re.compile(r"[A-Za-z_$][\w$]*(?:\.[A-Za-z_$][\w$]*)*")
LINEA_VERSION = re.compile(r"^\s*runtime contract\s+\d+\.\d+\.\d+\s*$", re.I | re.M)
MAX_IDENT = 60
MAX_IDENTS = 400


def normalizar(texto):
    texto = LINEA_VERSION.sub("", texto)
    return " ".join(texto.split())


def identificadores(texto):
    vistos = set()
    for tramo in re.findall(r"`([^`\n]{1,300})`", texto):
        for m in IDENT_RE.findall(tramo):
            if 2 <= len(m) <= MAX_IDENT:
                vistos.add(m)
    return sorted(vistos)


def huella(texto):
    n = normalizar(texto)
    return {
        "sha256": hashlib.sha256(n.encode("utf-8")).hexdigest(),
        "caracteres": len(n),
        "identificadores": identificadores(texto),
    }


def leer(ruta):
    p = pathlib.Path(ruta)
    if not p.exists():
        return {"formato": FORMATO, "versiones": {}}
    return json.loads(p.read_text(encoding="utf-8"))


def escribir(ruta, datos):
    datos["versiones"] = {v: dict(sorted(datos["versiones"][v].items()))
                          for v in sorted(datos["versiones"], key=lambda s: tuple(map(int, s.split("."))))}
    pathlib.Path(ruta).write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def tomar(carpeta, ruta):
    datos = leer(ruta)
    n = 0
    for sub in sorted(pathlib.Path(carpeta).iterdir()):
        if not (sub.is_dir() and VERSION_RE.match(sub.name)):
            continue
        for txt in sorted(sub.glob("*.txt")):
            if not PIEZA_RE.match(txt.stem):
                sys.exit(f"nombre de pieza no válido: {txt.name}")
            datos["versiones"].setdefault(sub.name, {})[txt.stem] = huella(txt.read_text(encoding="utf-8"))
            n += 1
    errores = validar_datos(datos)
    if errores:
        sys.exit("\n".join(errores))
    escribir(ruta, datos)
    print(f"huellas tomadas: {n}")


def comparar(ruta, a, b):
    v = leer(ruta)["versiones"]
    for x in (a, b):
        if x not in v:
            sys.exit(f"no hay huellas de {x}")
    cambios = 0
    for pieza in sorted(set(v[a]) | set(v[b])):
        ha, hb = v[a].get(pieza), v[b].get(pieza)
        if ha is None or hb is None:
            print(f"{pieza}: solo en {a if hb is None else b}")
            continue
        if ha["sha256"] == hb["sha256"]:
            print(f"{pieza}: igual")
            continue
        cambios += 1
        ia, ib = set(ha["identificadores"]), set(hb["identificadores"])
        if ia == ib:
            print(f"{pieza}: cambió la redacción, mismos identificadores")
        else:
            print(f"{pieza}: cambiaron los identificadores")
            if ib - ia:
                print("   entran: " + ", ".join(sorted(ib - ia)))
            if ia - ib:
                print("   salen: " + ", ".join(sorted(ia - ib)))
    print(f"piezas con cambios: {cambios}")


def validar_datos(datos):
    e = []
    if datos.get("formato") != FORMATO:
        e.append(f"formato distinto de {FORMATO}")
    vers = datos.get("versiones")
    if not isinstance(vers, dict):
        return e + ["falta versiones"]
    for ver, piezas in vers.items():
        if not VERSION_RE.match(ver):
            e.append(f"versión no válida: {ver}")
        for pieza, h in piezas.items():
            if not PIEZA_RE.match(pieza):
                e.append(f"{ver}: pieza no válida {pieza}")
            if set(h) != {"sha256", "caracteres", "identificadores"}:
                e.append(f"{ver}/{pieza}: campos inesperados")
                continue
            if not re.fullmatch(r"[0-9a-f]{64}", str(h["sha256"])):
                e.append(f"{ver}/{pieza}: sha256 no válido")
            if not isinstance(h["caracteres"], int) or h["caracteres"] <= 0:
                e.append(f"{ver}/{pieza}: caracteres no válido")
            ids = h["identificadores"]
            if not isinstance(ids, list) or len(ids) > MAX_IDENTS:
                e.append(f"{ver}/{pieza}: lista de identificadores no válida")
                continue
            for i in ids:
                if not (isinstance(i, str) and IDENT_RE.fullmatch(i) and len(i) <= MAX_IDENT):
                    e.append(f"{ver}/{pieza}: identificador con texto no permitido: {str(i)[:30]}")
            if ids != sorted(set(ids)):
                e.append(f"{ver}/{pieza}: identificadores sin ordenar o repetidos")
    return e


def validar(ruta):
    e = validar_datos(leer(ruta))
    if e:
        sys.exit("\n".join(e))
    print("huellas OK")


def autoprueba():
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        base = "Runtime contract {v}\n\nLa función `ej.leer(ruta)` devuelve `{{datos}}` o el error `no_existe`."
        for v, extra in (("9.9.1", ""), ("9.9.2", "")):
            (t / v).mkdir()
            (t / v / "ej.txt").write_text(base.format(v=v) + extra, encoding="utf-8")
            (t / v / "otra.txt").write_text(f"Runtime contract {v}\nTexto `uno`.", encoding="utf-8")
        (t / "9.9.2" / "otra.txt").write_text("Runtime contract 9.9.2\nTexto   `uno`, dicho de otra forma.", encoding="utf-8")
        (t / "9.9.3").mkdir()
        (t / "9.9.3" / "ej.txt").write_text("Runtime contract 9.9.3\n`ej.leer(ruta, opciones)` o `limite`.", encoding="utf-8")
        h = t / "h.json"
        tomar(t, h)
        d = leer(h)["versiones"]
        assert d["9.9.1"]["ej"]["sha256"] == d["9.9.2"]["ej"]["sha256"], "la versión no debe cambiar el hash"
        assert d["9.9.1"]["otra"]["sha256"] != d["9.9.2"]["otra"]["sha256"]
        assert d["9.9.1"]["ej"]["identificadores"] == ["datos", "ej.leer", "no_existe", "ruta"]
        assert "opciones" in d["9.9.3"]["ej"]["identificadores"]
        assert not validar_datos(leer(h))
        malo = leer(h)
        malo["versiones"]["9.9.1"]["ej"]["identificadores"].append("texto con espacios")
        assert validar_datos(malo), "el validador debe rechazar texto"
        texto = h.read_text(encoding="utf-8")
        assert "devuelve" not in texto and "dicho" not in texto, "no debe guardar texto"
        comparar(h, "9.9.1", "9.9.3")
    print("autoprueba OK")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["tomar"] and len(a) == 3:
        tomar(a[1], a[2])
    elif a[:1] == ["comparar"] and len(a) == 4:
        comparar(a[1], a[2], a[3])
    elif a[:1] == ["validar"] and len(a) == 2:
        validar(a[1])
    elif a[:1] == ["autoprueba"]:
        autoprueba()
    else:
        sys.exit(__doc__)
