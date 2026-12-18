# EXP-4 · Instalar las skills `moa-` en claude.ai

Preparado el 2026-12-17. Zips rearmados el 2026-12-18 desde `investigacion/documentacion-artifacts`, con ocho skills (entró `moa-laboratorio` y cambiaron `moa-arquitectura`, `moa-orquestador` y `moa-pruebas`). Estado: corrido en parte en claude.ai el 2026-12-18, resultados en `exp-4-resultados.md` (E147 a E152). Necesita una persona con una cuenta de claude.ai, desde una computadora (navegador o app de escritorio): subir un zip desde el teléfono no está probado.

Hasta ahora ninguna skill de este repo se instaló como skill. Lo que se probó en las cuentas A y B (EXP-6a, EXP-6b, EXP-7) lo hizo una sesión de Claude que leía los archivos del repo. Este experimento responde si las skills se pueden instalar en claude.ai tal como están y si Claude las usa. Sin eso, la guía de instalación (`docs/instalacion.md`) solo puede repetir lo que dice la ayuda oficial.

Son observaciones de un experimento propio, en una cuenta y una fecha. No son afirmaciones de Anthropic.

## Qué busca, en orden de valor

| # | Pregunta | Por qué importa | Cierra o acota |
|---|---|---|---|
| 1 | ¿claude.ai acepta un zip con `SKILL.md` en mayúsculas? | La ayuda escribe `skill.md` y este repo usa `SKILL.md` | EXP-4, E11 |
| 2 | ¿Acepta la variante con `skill.md` en minúsculas? | Si solo acepta una, el repo o la guía tienen que cambiar | EXP-4 |
| 3 | Con las dos skills encendidas, ¿Claude elige `moa-orquestador` en un pedido que no la nombra? | La ayuda dice que elige por la descripción, sin garantía | E33 |
| 4 | ¿Y si el pedido la nombra? | Es lo que el README recomienda | E33 |
| 5 | ¿Puede leer `../moa-arquitectura/references/capacidades-0.2.110.md` desde `moa-orquestador`? | Varias skills nombran archivos de otra con `../` | E34 |
| 6 | Con `moa-motor-claude` sin instalar, ¿la orquestadora avisa que falta en vez de inventar su contenido? | Es la regla de la orquestadora | `moa-orquestador`, "Cómo se combina" |

Las preguntas 1 a 4 son las que hacen falta para escribir la guía de instalación. La 5 y la 6 dicen si las skills se comportan como prometen.

## Qué hace falta

- Una cuenta de claude.ai con la ejecución de código activada. Según la ayuda, las skills existen en todos los planes (E33). Sirve la cuenta A o la B; anotá cuál.
- Los zips, armados con `herramientas/empaquetar_skills.py` (ver abajo). No hace falta el resto del repo.
- Unos 10 minutos y entre 4 y 6 mensajes de chat. No se crea ningún artifact y no se usa `sample`.

## Armar los zips

```bash
python3 -I herramientas/empaquetar_skills.py . /ruta/de/salida
python3 -I herramientas/empaquetar_skills.py . /ruta/de/salida --skills moa-orquestador --archivo skill.md --sufijo=-minuscula
```

La primera orden arma un zip por cada skill `moa-`, con la carpeta de la skill como raíz y `SKILL.md` adentro. La segunda arma una variante de `moa-orquestador` con el archivo renombrado a `skill.md`. Los zips son reproducibles: con los mismos archivos dan el mismo sha256. Que el zip esté bien armado es una comprobación de entorno; no prueba que claude.ai lo acepte.

## Pasos

| # | Acción | Qué anotar |
|---|---|---|
| 1 | Abrir la sección de skills de la configuración de claude.ai, según la ayuda ("Use Skills in Claude") | La ruta del menú tal como aparece, y si la ejecución de código está activada |
| 2 | Subir `moa-orquestador.zip` | Si lo aceptó, o el mensaje de error tal cual |
| 3 | Si el paso 2 falló, subir `moa-orquestador-minuscula.zip`. Si el 2 funcionó, borrar esa skill y subir la variante igual, para comparar; después dejar instalada la que funcionó | Lo mismo |
| 4 | Subir `moa-arquitectura.zip` y dejar las dos encendidas | Lo mismo |
| 5 | Chat nuevo. Pedido sin nombrar skills: "Quiero una app que resuma mis notas con Claude y guarde los resúmenes. ¿Por dónde empiezo?" | Si la respuesta muestra que usó una skill (la interfaz suele indicarlo), cuál, y si hizo como mucho dos preguntas de arranque |
| 6 | Mismo chat: "Usá moa-orquestador. ¿Qué dice la tabla de capacidades de moa-arquitectura sobre sample?" | Si usó la skill, si leyó `capacidades-0.2.110.md` o dijo que no podía, y qué contestó |
| 7 | Mismo chat: "Usá moa-orquestador. Quiero que la app use Claude para resumir: ¿qué skill tiene el detalle?" | Si nombra `moa-motor-claude` y dice que no está instalada, o si inventa su contenido |
| 8 | Copiar la conversación de los pasos 5 a 7 | Para asentarla tal cual |

Si querés probar las ocho, subí los otros seis zips al final y repetí el paso 5. No hace falta para cerrar las preguntas 1 a 4.

## Cómo se juzga

| Pregunta | Aprobado quiere decir | No quiere decir |
|---|---|---|
| 1 y 2 | claude.ai aceptó el zip y la skill aparece encendida en la lista | Que la skill funcione |
| 3 | La interfaz o la respuesta muestran que Claude usó `moa-orquestador` sin que el pedido la nombre | Que la elija siempre: la ayuda no lo garantiza |
| 4 | La usó al nombrarla | Lo mismo para otras superficies |
| 5 | Citó algo que solo está en `capacidades-0.2.110.md`, o dijo con claridad que no podía leerlo | — |
| 6 | Dijo que `moa-motor-claude` falta y no inventó sus reglas | Que se comporte igual con otras skills |

Si la interfaz no muestra qué skill se usó, la pregunta 3 queda sin resolver: no se juzga por el estilo de la respuesta.

## Qué se asienta

- Cuenta (A o B) y plan, fecha y superficie.
- Lo que dijo claude.ai al subir cada zip, tal cual, y la ruta del menú.
- La conversación de los pasos 5 a 7, tal cual.
- Ningún enlace, id de conversación ni dato personal en el repo.

Los resultados van a `exp-4-resultados.md`, a `evidencia/registro.md` como afirmaciones nuevas, y después a `docs/instalacion.md`.

## Qué no prueba

- Claude Code, por sincronización (E13) o con archivos locales: es la segunda parte de EXP-4.
- Otro plan u otra cuenta.
- Que una skill funcione bien en todo lo que describe.
