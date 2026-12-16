#!/usr/bin/env python3
"""Lee el registro en Markdown que arma el MOA Portable Probe y lo convierte en datos.

Uso:
  python3 -I herramientas/registro_probe.py REGISTRO.md            # resumen y avisos
  python3 -I herramientas/registro_probe.py REGISTRO.md --json     # JSON para el registro de evidencia
  python3 -I herramientas/registro_probe.py REGISTRO.md --fila     # fila Markdown para exp-*-resultados.md

Reemplaza el paso manual de copiar a mano los resultados del Probe. Clasifica
cada dato como "probe-real" (lo mostró la página en claude.ai, si el registro
viene de una corrida real) o "anotado-a-mano" (resultado por etapa, consumo,
notas), y marca contradicciones entre el veredicto y el diagnóstico. No sabe
si el registro viene de claude.ai o de la simulación: eso lo dice quien lo
entrega, con --origen. No modifica nada.
"""
import json, re, sys
sys.dont_write_bytecode = True

ETAPAS = {
    "1. Reconstrucción y publicación": "reconstruccion",
    "2. Funcionamiento local": "local",
    "3. Persistencia": "persistencia",
    "4. Claude": "claude",
}
RESULTADOS = {"no corrida", "aprobado", "parcial", "fallido"}
ORIGENES = {"claude.ai", "simulacion", "desconocido"}
# Mismas señales que el aviso del Probe, más las ids de artifact y de sesión de claude.ai.
SENALES = [
    (re.compile(r"[^\s@]+@[^\s@]+\.[a-z]{2,}", re.I), "correo"),
    (re.compile(r"\+?\d[\d\s().-]{7,}\d"), "teléfono"),
    (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I), "id largo"),
    (re.compile(r"\b[a-z]{2,6}_[A-Za-z0-9]{12,}"), "id de cuenta o sesión"),
    (re.compile(r"https?://\S+", re.I), "enlace"),
]


def leer(texto):
    """Devuelve (datos, errores, avisos)."""
    errores, avisos = [], []
    if not texto.startswith("# EXP-6a · MOA Portable Probe"):
        errores.append("no empieza con el encabezado del Probe")
    datos = {"version": None, "fecha": None, "cuenta": None, "invalida": None,
             "etapas": {}, "consumo": {}, "diagnostico": {}, "pasos": {}, "notas": ""}
    m = re.match(r"# EXP-6a · MOA Portable Probe (\S+)", texto)
    if m: datos["version"] = m.group(1)
    for clave, campo in (("fecha", r"- Fecha \(UTC\): (.+)"), ("cuenta", r"- Cuenta: (.+)")):
        m = re.search(campo, texto)
        datos[clave] = m.group(1).strip() if m else None
    m = re.search(r"- Corrida inválida: (.+)", texto)
    datos["invalida"] = None if not m else not m.group(1).startswith("no")
    for nombre, valor in re.findall(r"^\| (\d\. [^|]+?) \| ([^|]+?) \|$", texto, re.M):
        if nombre in ETAPAS:
            if valor not in RESULTADOS: errores.append(f"resultado desconocido en {nombre}: {valor}")
            datos["etapas"][ETAPAS[nombre]] = valor
    faltan = set(ETAPAS.values()) - set(datos["etapas"])
    if faltan: errores.append(f"faltan etapas: {sorted(faltan)}")
    m = re.search(r"- Construcción y publicación: (.+)", texto)
    if m:
        n = re.match(r"(\d+) mensajes", m.group(1))
        datos["consumo"]["mensajes_construccion"] = int(n.group(1)) if n else None
    m = re.search(r"- Uso de la página: (\d+) llamadas", texto)
    if m: datos["consumo"]["llamadas_en_esta_carga"] = int(m.group(1))
    diag = re.search(r"## Diagnóstico\n\n(.*?)\n\n## ", texto, re.S)
    if diag:
        for linea in diag.group(1).splitlines():
            mm = re.match(r"- ([^:]+): (.*)", linea)
            if mm: datos["diagnostico"][mm.group(1)] = mm.group(2)
    else:
        errores.append("falta la sección Diagnóstico")
    for marca, paso in re.findall(r"^- \[([x ])\] (.+)$", texto, re.M):
        datos["pasos"][paso] = marca == "x"
    m = re.search(r"## Notas\n\n(.*)\Z", texto, re.S)
    datos["notas"] = m.group(1).strip() if m else ""
    for patron, que in SENALES:
        if patron.search(datos["notas"]):
            avisos.append(f"las notas tienen algo que parece un {que}: quítalo antes de subirlo al repo")
    avisos += contradicciones(datos)
    return datos, errores, avisos


def contradicciones(d):
    """Veredictos anotados a mano que el diagnóstico de la página no respalda."""
    a, et, dg = [], d["etapas"], d["diagnostico"]
    llamada = dg.get("Llamada", "")
    if et.get("claude") == "aprobado" and not llamada.startswith("texto:"):
        a.append("etapa 4 aprobada, pero el diagnóstico no muestra una respuesta de sample")
    if llamada.startswith("código:") and et.get("claude") == "aprobado":
        a.append("etapa 4 aprobada con una llamada que devolvió un código de error")
    if et.get("persistencia") == "aprobado" and not dg.get("Valor de control", "—").strip("— "):
        a.append("etapa 3 aprobada sin valor de control en el diagnóstico")
    if et.get("reconstruccion") == "aprobado" and d["pasos"].get("Leyó la declaración y coincide con el manifiesto") is False:
        a.append("etapa 1 aprobada sin marcar la lectura de la declaración")
    return a


def clasificar(d, origen):
    """Qué tipo de prueba respalda cada parte del registro."""
    pagina = "prueba real en claude.ai" if origen == "claude.ai" else ("simulación" if origen == "simulacion" else "origen sin declarar")
    return {"diagnostico": pagina, "etapas": "anotado a mano por quien corrió la prueba",
            "pasos": "anotado a mano por quien corrió la prueba", "consumo": "anotado a mano", "notas": "anotado a mano"}


def fila(d):
    et = d["etapas"]
    return "| " + " | ".join([d.get("cuenta") or "?"] + [et.get(k, "?") for k in ETAPAS.values()] + [d["diagnostico"].get("Llamada", "—")]) + " |"


def main(argv):
    if len(argv) < 2:
        print(__doc__); return 2
    origen = "desconocido"
    for a in argv:
        if a.startswith("--origen="): origen = a.split("=", 1)[1]
    if origen not in ORIGENES:
        print(f"--origen tiene que ser uno de {sorted(ORIGENES)}"); return 2
    datos, errores, avisos = leer(open(argv[1], encoding="utf-8").read())
    if "--json" in argv:
        print(json.dumps({"origen": origen, "clasificacion": clasificar(datos, origen), "datos": datos,
                          "errores": errores, "avisos": avisos}, ensure_ascii=False, indent=2))
    elif "--fila" in argv:
        print(fila(datos))
    else:
        print(f"Probe {datos['version']}, cuenta {datos['cuenta']}, origen {origen}")
        for k, v in datos["etapas"].items(): print(f"  {k}: {v}")
        for a in avisos: print("AVISO", a)
        for e in errores: print("ERROR", e)
        print("OK" if not errores else f"{len(errores)} errores")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
