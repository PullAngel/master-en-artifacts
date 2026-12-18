# Huellas del contrato de artifacts

`huellas.json` guarda, por versión del contrato y por pieza (una capacidad o un tema de `guide`), tres cosas: el sha256 del texto normalizado, su largo en caracteres y los identificadores de API que nombra entre comillas invertidas. **Nunca guarda el texto del servidor.**

Sirve para saber si algo cambió entre versiones sin tener que conservar el texto viejo (propuestas P1 y P2 de `investigacion/documentacion/PROPUESTAS.md`; afirmación E111 del registro).

## Cómo se agrega una huella

1. Pedir el texto al servidor (`describe_capabilities` con la capacidad; con `slug` de un artifact propio para obtener la versión de ese artifact, E104).
2. Guardarlo **fuera del repo**, en una carpeta temporal, como `CARPETA/VERSION/PIEZA.txt` (por ejemplo `/tmp/huellas/0.2.111/files.txt`).
3. `python3 -I herramientas/huellas_contrato.py tomar CARPETA evidencia/contrato/huellas.json`
4. `python3 -I herramientas/huellas_contrato.py comparar evidencia/contrato/huellas.json 0.2.110 0.2.111`
5. Borrar la carpeta temporal.

`comparar` dice, por pieza, si es igual, si cambió solo la redacción (otro hash, mismos identificadores) o si cambiaron los identificadores, y cuáles entran o salen. Un cambio de identificadores es la señal para una consulta en vivo nueva y para releer las afirmaciones que citan esa capacidad.

`probar_todo.py` corre la autoprueba del script (con textos inventados) y valida el formato de `huellas.json`.

## Estado

| Versión | Piezas |
|---|---|
| 0.2.110 | `files` |
| 0.2.111 | `files` |

La lista, `user` y `downloads` también se compararon entre las dos versiones (E104), pero antes de que existiera el script, así que no tienen huella.
