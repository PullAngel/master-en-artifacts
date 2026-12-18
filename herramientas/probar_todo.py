#!/usr/bin/env python3
"""Corre todas las comprobaciones automáticas del repo con una sola orden.

Uso: python3 -I herramientas/probar_todo.py [RUTA_DEL_REPO]

Cada comprobación lleva su tipo, para no confundir unas con otras:
  estática     inspección de archivos, sin ejecutar la página
  entorno      ejecución real de código en esta máquina (Node, Python)
  simulación   la página corre con un window.claude falso; no dice nada de claude.ai
Las pruebas reales en claude.ai y las que necesitan otra cuenta o una persona no
se pueden correr desde acá: el resumen final las lista como pendientes.
No modifica el repo; las pruebas negativas trabajan sobre una copia temporal.
"""
import os, pathlib, re, shutil, subprocess, sys, tempfile
sys.dont_write_bytecode = True

raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
H = raiz / "herramientas"
py = [sys.executable, "-I"]
node = shutil.which("node")
resultados = []


def correr(nombre, tipo, orden, espera=0, env=None, contiene=None):
    r = subprocess.run(orden, capture_output=True, text=True, env={**os.environ, **(env or {})})
    salida = r.stdout + r.stderr
    ok = r.returncode == espera and (contiene is None or contiene in salida)
    resultados.append((nombre, tipo, ok))
    print(f"{'ok   ' if ok else 'FALLA'} [{tipo}] {nombre}")
    if not ok:
        print("      " + "\n      ".join(salida.strip().splitlines()[-8:]))
    return salida


correr("skill moa-maestro, granulares, docs y paquetes", "estática", py + [str(H / "validar_skills.py"), str(raiz)])
correr("coherencia del registro de evidencia", "estática", py + [str(H / "validar_evidencia.py"), str(raiz)])
correr("README, catálogo y orquestador coherentes", "estática", py + [str(H / "validar_documentos.py"), str(raiz)])
correr("respaldo de las citas y los trucos de moa-maestro", "estática", py + [str(H / "auditar_skills.py"), str(raiz), "--estricto"])
correr("sensor de cambios del contrato, autoprueba", "entorno", py + [str(H / "huellas_contrato.py"), "autoprueba"], contiene="autoprueba OK")
correr("huellas del contrato sin texto del servidor", "estática", py + [str(H / "huellas_contrato.py"), "validar", str(raiz / "evidencia/contrato/huellas.json")], contiene="huellas OK")
for man in sorted((raiz / "evidencia/experimentos").glob("*/manifiesto.json")):
    correr(f"paquete {man.parent.name}", "estática", py + [str(H / "validar_paquete.py"), str(man.parent)])

with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    if node:
        reg = tmp / "registro.md"
        correr("MOA Portable Probe con window.claude falso", "simulación", [node, str(H / "simular_probe.mjs")],
               env={"PROBE_REGISTRO_OUT": str(reg)})
        if reg.exists():
            correr("lector del registro del Probe: registro simulado", "entorno",
                   py + [str(H / "registro_probe.py"), str(reg), "--origen=simulacion"], contiene="OK")
            # Caso A de EXP-6a: etapa 4 marcada aprobada con una llamada rechazada.
            malo = tmp / "contradiccion.md"
            t = reg.read_text(encoding="utf-8")
            t = t.replace("- Llamada: texto: listo", "- Llamada: código: rate_limited")
            malo.write_text(t, encoding="utf-8")
            correr("lector del registro del Probe: detecta un veredicto sin respaldo", "entorno",
                   py + [str(H / "registro_probe.py"), str(malo)], contiene="no muestra una respuesta de sample")
        correr("EXP-7 tarjetas de repaso con window.claude falso", "simulación", [node, str(H / "simular_tarjetas.mjs")])
        correr("EXP-8 laboratorio de contrato con window.claude falso", "simulación", [node, str(H / "simular_laboratorio.mjs")], contiene="OK")
        # Prueba negativa: si el validador deja pasar citas que no están en el texto, la simulación tiene que fallar.
        html = raiz / "evidencia/experimentos/exp-7-tarjetas/archivos/index.html"
        roto = tmp / "tarjetas-rotas.html"
        t = html.read_text(encoding="utf-8")
        if "f.includes(normal(c))" in t:
            roto.write_text(t.replace("f.includes(normal(c))", "true"), encoding="utf-8")
            correr("simulación de EXP-7: detecta un validador que acepta citas inventadas", "simulación",
                   [node, str(H / "simular_tarjetas.mjs")], espera=1, env={"TARJETAS_HTML": str(roto)})
        else:
            resultados.append(("negativa de EXP-7: no se encontró el punto a romper", "simulación", False))
    else:
        resultados.append(("simulación del Probe", "simulación", None))
        print("SIN NODE: no se corrió la simulación")

    zips1, zips2 = tmp / "zips1", tmp / "zips2"
    correr("zips de instalación: raíz, SKILL.md y name", "entorno",
           py + [str(H / "empaquetar_skills.py"), str(raiz), str(zips1)], contiene="OK")
    correr("zips de instalación: variante skill.md", "entorno",
           py + [str(H / "empaquetar_skills.py"), str(raiz), str(tmp / "zips-min"),
                 "--archivo", "skill.md", "--sufijo=-minuscula"], contiene="OK")
    correr("zips de instalación: modo granular, citas resueltas dentro de cada zip", "entorno",
           py + [str(H / "empaquetar_skills.py"), str(raiz), str(zips1 / "granular"), "--modo", "granular"], contiene="OK")
    subprocess.run(py + [str(H / "empaquetar_skills.py"), str(raiz), str(zips2)], capture_output=True)
    subprocess.run(py + [str(H / "empaquetar_skills.py"), str(raiz), str(zips2 / "granular"), "--modo", "granular"],
                   capture_output=True)
    iguales = sorted(p.name for p in zips1.rglob("*.zip")) == sorted(p.name for p in zips2.rglob("*.zip")) and all(
        p.read_bytes() == (zips2 / p.relative_to(zips1)).read_bytes() for p in zips1.rglob("*.zip")) and any(zips1.rglob("*.zip"))
    resultados.append(("zips de instalación: reproducibles", "entorno", iguales))
    print(f"{'ok   ' if iguales else 'FALLA'} [entorno] zips de instalación: reproducibles")

    copia = tmp / "repo"
    shutil.copytree(raiz, copia, ignore=shutil.ignore_patterns(".git"))
    f = copia / "evidencia/experimentos/exp-6a-resultados.md"
    f.write_text(f.read_text(encoding="utf-8") + "\nCita E999 y el slug 01234567-89ab-cdef-0123-456789abcdef.\n", encoding="utf-8")
    correr("coherencia del registro: detecta id inexistente y slug privado", "entorno",
           py + [str(H / "validar_evidencia.py"), str(copia)], espera=1, contiene="id largo (slug)")
    s = copia / "skills/moa-maestro/references/arquitectura/superficies.md"
    s.write_text(s.read_text(encoding="utf-8") + "\nLa página va sin esqueleto (E14).\n", encoding="utf-8")
    correr("auditoría de citas: detecta una cita débil sin matiz", "entorno",
           py + [str(H / "auditar_skills.py"), str(copia), "--estricto"], espera=1, contiene="citado sin decir que es dudoso")

    r = copia / "README.md"
    r.write_text(re.sub(r"^\| \[`moa-pruebas`\].*\n", "", r.read_text(encoding="utf-8"), flags=re.M)
                 + "\nVer E9999 y [esto](docs/no-existe.md).\n", encoding="utf-8")
    correr("coherencia de documentos: detecta skill faltante, id inexistente y enlace roto", "entorno",
           py + [str(H / "validar_documentos.py"), str(copia)], espera=1, contiene="enlace roto")

print()
fallas = [n for n, _, ok in resultados if ok is False]
print(f"{sum(1 for *_, ok in resultados if ok)} de {len(resultados)} comprobaciones automáticas pasaron.")
print("Fuera de alcance de este script: pruebas reales en claude.ai (necesitan la sesión de la cuenta)"
      " y pruebas con otra cuenta o una persona (ver evidencia/registro.md, experimentos pendientes).")
sys.exit(1 if fallas else 0)
