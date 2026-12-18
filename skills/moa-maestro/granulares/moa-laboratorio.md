---
name: moa-laboratorio
description: Antes de construir un Claude Artifact, publica una página sonda que mide qué capacidades da de verdad el runtime en esa cuenta y superficie, y decide con ese registro qué construir.
---

# moa-laboratorio

Probar antes de construir. En lugar de escribir la app y descubrir en la página que una capacidad daba `null`, se publica primero una página chica que declara exactamente lo que la app va a usar, mide al abrir qué entrega el runtime y guarda un registro que Claude lee para decidir.

**Estado:** escrita el 2026-12-18 a partir de EXP-8, un laboratorio que corrió en la cuenta A en tres superficies: la app del teléfono, Brave en Windows y la app de escritorio en Windows (E112 a E134). La sonda midió lo que decía medir en las cuatro cargas: el mismo artifact dio respuestas distintas según la superficie (E118, E124, E126, E132), que es justo lo que esta skill busca detectar antes de construir. La skill en sí nunca se instaló en claude.ai (EXP-4), y la sonda genérica de `references/laboratorio/sonda.md` no corrió tal cual: es la de EXP-8 reducida a lo que sirve para cualquier app.

## Cuándo usarla

- Antes de construir una app que depende de una capacidad que no se probó en la superficie donde se va a usar: voz, dictado, `room`, descargas, escritorio, `sample` en una cuenta con límites, `embed`.
- Cuando la persona va a abrir la app en un lugar distinto del que se probó: el teléfono, otro navegador, la app de escritorio u otra cuenta.
- Cuando una app ya publicada da `null` en una superficie y no se sabe si es la declaración, la cuenta o la superficie.
- No hace falta para una página que solo usa HTML, CSS y JavaScript sin capacidades.

## Procedimiento

1. **Lista lo que la app va a pedir.** Cada capacidad de `claude.use()`, con su forma de declararla (`moa-arquitectura`), y cada llamada que la app hará al empezar. Anota también las superficies donde se va a abrir.
2. **Arma la sonda** con `references/laboratorio/sonda.md`: declara exactamente esas capacidades, ni una más; mide al abrir sin pedir permisos ni gastar uso; deja detrás de un botón lo que pide permiso, gasta o escribe; y guarda el registro en `db`, en un documento por corrida.
3. **Pruébala en simulación** si tienes Node: un `window.claude` falso con un namespace, un `null` rápido y un `null` lento. Di que es una simulación.
4. **Publica la sonda en privado** y declara las capacidades. Comprueba la declaración guardada con `read_declaration`.
5. **Pide a la persona que la abra en cada superficie destino**, no en la que tenga más a mano: si la app es para el teléfono, en el teléfono. Que apriete los botones que la app va a necesitar y "Guardar registro".
6. **Lee los registros** desde el servidor con `db_list` y `db_get`, y aplica `references/laboratorio/leer-registro.md`: cada capacidad queda como disponible, con otro camino o sin salida en esa superficie.
7. **Decide antes de escribir la app:** construirla tal cual, construirla con un camino para cada `null` medido, cambiar de capacidad o decir que no se puede en esa superficie. Pasa la decisión a `moa-arquitectura`.
8. **Registra** en el repo, si lo hay, lo que la sonda midió como experimento propio, con cuenta, superficie y fecha. Nunca slugs, ids ni datos de la persona.

## Reglas

- La sonda mide; no construye. Ninguna función de la app va en la sonda.
- Declara en la sonda lo mismo que va a declarar la app. Una capacidad de más cambia lo que mide y puede pedir un permiso que la app no pide.
- Al abrir, nada que gaste uso, escriba, descargue, hable o pida permiso. Todo eso, detrás de un botón con su nombre.
- Del registro, solo tipos, nombres de miembros, códigos de error, cantidades y tiempos. Nunca textos, ids, nombres, emails ni valores de la persona: de `me()` se anota por campo si viene `null`, vacío o con valor, no el valor (E120).
- Un documento de registro por corrida. En EXP-8 la página guardaba siempre en el mismo documento y cada corrida tapó la anterior (E123, E129, E134).
- No esperes `use()` para el primer dibujo de la página. En la app de escritorio los namespaces tardaron casi 5 s en resolver (E131), en Brave unos 2,7 s (E125) y en el teléfono unos 0,1 s (E113). Dibuja primero y prende cada parte cuando su namespace llega.
- Un resultado vale para esa cuenta, esa superficie y esa fecha. Lo que se midió en el teléfono no dice nada del escritorio: `dictation` y `tts` dieron `null` en el teléfono y objeto en Brave y en la app de escritorio (E118, E124, E130).
- Que un namespace llegue no prueba que la llamada funcione: `dictation` llegó en la app de escritorio y su `start()` rechazó antes de escuchar (E130). Lo que la app necesita de verdad se prueba con su botón.
- Un registro que va a un repo o a otra persona no lleva slugs, direcciones de artifacts, ids de versión ni datos de nadie.

## Referencias

| Archivo | Contenido | Cuándo leerlo |
|---|---|---|
| `references/laboratorio/sonda.md` | Qué mide la sonda al abrir, qué va detrás de botones, cómo guarda el registro y una plantilla mínima | Pasos 2 a 4 |
| `references/laboratorio/leer-registro.md` | Cómo leer el registro, el oráculo de tiempo del `null`, qué dio cada superficie en EXP-8 y cómo decidir | Pasos 6 y 7 |

## Dependencias

- **Skills:** `moa-arquitectura` para declarar y para recibir la decisión; `moa-pruebas` para probar la app ya construida; `moa-plataforma-paginas` para publicar. Sin ellas, esta skill sigue sirviendo para medir, pero no decide la arquitectura.
- **Herramientas (servidor MCP):** `publish_version` o `publish_files`, `declare_capabilities`, `read_declaration`, `db_list`, `db_get`.
- **Paquetes:** ninguno. Node ayuda para la simulación.

## Procedencia

Master of Artifacts v2, 2026-12-18. Generaliza EXP-8 (`evidencia/experimentos/exp-8-laboratorio/` y `exp-8-resultados.md` del repo). Los ids E remiten a `evidencia/registro.md` del repositorio, que no se instala con la skill.
