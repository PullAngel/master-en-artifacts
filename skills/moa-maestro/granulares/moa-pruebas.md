---
name: moa-pruebas
description: Prueba un Claude Artifact antes de entregarlo: revisión estática, simulación, autoprueba en la página y lecturas del servidor, con un registro que separa lo probado de lo supuesto.
---

# moa-pruebas

Cómo comprobar que un artifact funciona antes de entregar el link, con la menor intervención humana posible, y cómo decir qué se probó de verdad.

**Estado:** escrita después de EXP-6a (E48 a E53). Su procedimiento se aplicó en la app de EXP-7, en la cuenta A (E55 a E59) y en la cuenta B (EXP-6b, E60, E61 y E63 a E67): la autoprueba, el registro guardado en `db`, Detener con una llamada en curso y las lecturas del servidor funcionaron en esos casos. La skill en sí nunca se instaló en claude.ai (EXP-4).

## Cuándo usarla

- Antes de entregar una página nueva o un cambio que toca capacidades, datos o la parte con Claude.
- Para reconstruir un paquete en otra cuenta (`moa-empaquetado` usa los mismos niveles).
- Cuando alguien pregunta "¿esto funciona?" y hay que responder con evidencia.

## Procedimiento

1. **Arma la lista de lo que hay que probar** desde la decisión de `moa-arquitectura`: cada capacidad declarada, el camino de `null` de cada una, cada error que la página maneja, cada escritura en `db` y cada llamada a Claude.
2. **Revisión estática** antes de publicar, con `references/pruebas/niveles.md`. Si el repo trae validadores, córrelos.
3. **Simulación**, si tienes un entorno que corre JavaScript: la página con un `window.claude` falso que imita el contrato. Prueba `null`, errores, Detener y los validadores propios. Di siempre que es una simulación.
4. **Autoprueba en la página:** una sección que prueba sola lo que se puede probar sin gastar uso, y botones aparte para lo que sí gasta. Arma un registro para copiar (`references/pruebas/autoprueba.md`).
5. **Publica en privado y comprueba desde el servidor**, con las lecturas de `references/pruebas/comprobar-publicado.md`. Escribe ahí las semillas, nunca desde la página.
6. **Pide a la persona solo lo que solo ella puede hacer:** abrir la página en la superficie donde se va a usar (el teléfono, el navegador o la app de escritorio), aceptar el permiso, apretar los botones de la autoprueba y usar la función principal una vez. Pide el registro. Si la app se va a abrir en más de una superficie, una corrida por cada una.
7. **Corrobora desde el servidor** lo que la persona vio: los documentos que escribió la página y los que tenían que borrarse.
8. **Informa** con la tabla de `references/pruebas/niveles.md`: cada resultado con su tipo de prueba, su cuenta y su fecha.

## Reglas

- Una simulación o una revisión estática nunca se presenta como prueba real.
- Separa siempre tres cosas: declaración enviada, declaración leída y capacidad que respondió en la página (E50, E51).
- Que `limits()` responda no prueba que una llamada responda (E49). Prueba una llamada.
- Detener solo se puede juzgar si otra llamada respondió en la misma corrida y la cortada seguía en curso. Aun así, `cancelled` prueba el corte en la página y nada más: si el servidor dejó de trabajar no se ve desde la página (E45, E58, E65).
- Lo que gasta uso o escribe va detrás de un botón, nunca al cargar.
- Prueba en la superficie destino. La misma página dio `null` en `dictation` y `tts` en la app del teléfono y objetos en Brave y en la app de escritorio, y `room.canSendToClaudeSession()` dio un valor distinto en cada una (E118, E124, E126, E132). Un resultado del teléfono no aprueba el escritorio, ni al revés.
- La página no espera `use()` para su primer dibujo. Los namespaces tardaron unos 0,1 s en el teléfono, unos 2,7 s en Brave y casi 5 s en la app de escritorio (E113, E125, E131). En la revisión estática, busca un `await claude.use(...)` antes de pintar y márcalo como fallo.
- La prueba de `db` usa un documento propio con un nombre de prueba y lo borra. Nunca toca datos de personas.
- Un resultado vale para esa cuenta, ese plan y esa fecha. No digas "funciona" sin decir dónde.
- Un registro que va a un repo o a otra persona no lleva slugs, direcciones de artifacts, ids de versión ni datos de nadie.
- Si un paso no se pudo correr, anótalo como "sin probar" con el motivo. No lo completes con lo que debería haber pasado.

## Referencias

| Archivo | Contenido | Cuándo leerlo |
|---|---|---|
| `references/pruebas/niveles.md` | Tipos de prueba, revisión estática, cómo informar | Pasos 2 y 8 |
| `references/pruebas/autoprueba.md` | Sección de autoprueba y formato del registro | Paso 4 |
| `references/pruebas/comprobar-publicado.md` | Lecturas del servidor después de publicar y qué hacer si fallan | Pasos 5 y 7 |

## Dependencias

- **Skills:** `moa-laboratorio` para medir antes de construir qué da cada superficie; `moa-arquitectura` para saber qué se declaró; `moa-motor-claude` para los errores de `sample`; `moa-plataforma-paginas` para publicar. Sin ellas, esta skill sigue sirviendo para revisar y probar, pero no decide qué construir.
- **Herramientas (servidor MCP):** `read_declaration`, `list_files`, `db_rules_get`, `db_list`, `db_get`, `db_write`.
- **Paquetes:** ninguno. Un entorno con Node ayuda para la simulación.

## Procedencia

Master of Artifacts v2, 2026-12-16. Escrita después de EXP-6a, con sus resultados y la auditoría de las skills (`docs/auditoria-skills-moa.md` del repo). Los ids E remiten a `evidencia/registro.md` del repositorio, que no se instala con la skill.
