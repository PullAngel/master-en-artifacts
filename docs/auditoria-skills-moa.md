# Auditoría de las skills `moa-` (2026-12-16, después de EXP-6a)

> Auditoría histórica: describe las skills `moa-` separadas, antes de fusionarlas en `moa-maestro` el 2026-12-18. Los nombres de archivo y skill que usa son los de entonces.

Nota del 2026-12-17: esta auditoría es una foto del 2026-12-16. Después se escribió `moa-pruebas` (son 7 las skills escritas y 4 las planificadas) y corrieron EXP-7 y EXP-6b (E55 a E67). El estado vigente está en `catalogo.md`.

Revisión de las skills `moa-` contra el registro de evidencia, hecha después de cerrar EXP-6a. Cada hallazgo dice de qué tipo de prueba sale, con los tipos de `entorno-y-pruebas.md`.

## Alcance

- **Escritas (6):** `moa-orquestador`, `moa-arquitectura`, `moa-plataforma-paginas`, `moa-motor-claude`, `moa-legacy`, `moa-empaquetado`. Se leyeron los 26 archivos: cada `SKILL.md` y sus referencias.
- **Planificadas (5):** `moa-datos`, `moa-seguridad`, `moa-pruebas`, `moa-integraciones`, `moa-diseno`. No existen todavía. El ruteo del orquestador y `mapa-v1-v2.md` las nombran de forma coherente: cada una tiene una salida para cuando falta y skills de la v1 que le corresponden.

## Método

| Qué | Tipo de prueba |
|---|---|
| Lectura de cada skill contra `evidencia/registro.md` | Estática |
| `herramientas/auditar_skills.py`: cruza cada id citado con su etiqueta y su confianza, y avisa de citas débiles sin matiz | Estática, automatizada |
| `list_files` sobre dos artifacts propios de un solo archivo de la cuenta A, solo lectura (E54) | Real en claude.ai, de la cuenta del autor |

## Respaldo de las citas, después de los cambios

Salida de `auditar_skills.py`. Cuenta citas, no afirmaciones: una afirmación puede citar varios ids.

| Skill | Oficial | Runtime observado | Experimento propio | Ingeniería inversa | Pendiente o sin fuente |
|---|---|---|---|---|---|
| `moa-arquitectura` | 25 | 22 | 15 | 7 | 2 |
| `moa-empaquetado` | 7 | 18 | 15 | 0 | 0 |
| `moa-legacy` | 9 | 2 | 0 | 0 | 3 |
| `moa-motor-claude` | 10 | 11 | 8 | 0 | 2 |
| `moa-orquestador` | 7 | 0 | 5 | 0 | 0 |
| `moa-plataforma-paginas` | 10 | 5 | 6 | 3 | 0 |

Lectura: lo que dicen las skills sobre compartir y planes es sobre todo ayuda oficial. Lo técnico de la API sale de lo que describe el servidor (runtime observado), que es el contrato y no una prueba. Lo único visto funcionar en una página real es lo de EXP-6a. La superficie de Claude Code y las APIs legacy se apoyan en ingeniería inversa y en borradores sin verificar, y así lo dicen.

## Hallazgos y qué se hizo

| # | Hallazgo | Tipo | Qué se hizo |
|---|---|---|---|
| 1 | `exportar.md` decía que un artifact de un solo archivo lista `index.html` sin tamaño ni hash (E40). En dos casos reales de la cuenta A, `list_files` los dio | Real en claude.ai | Nueva E54; `exportar.md` dice las dos cosas y conserva el plan B de calcular el hash. E40 no se cambia |
| 2 | El orquestador, `moa-arquitectura` y `superficies.md` mandaban a confirmar con `read_declaration` sin decir qué hacer si falla, que es lo que pasó en la cuenta B | Experimento propio (E50, E51) | Los tres dicen: anotar "declaración enviada, no leída" y probar la capacidad en la página |
| 3 | Ninguna skill decía que declarar crea una versión nueva, y eso cambia la `base_version` de la próxima edición | Experimento propio (E48) | `superficies.md`, `publicar-y-versionar.md` y `errores.md` |
| 4 | Las listas antes de entregar no pedían una prueba funcional: se podía entregar un link con la declaración correcta sin que nada hubiera respondido | Lección de EXP-6a | Punto 5 de la lista mínima del orquestador y punto 6 de `moa-motor-claude` |
| 5 | `capacidades-0.2.110.md` decía "nada probado en runtime" para `sample`, y ya había casos | Experimento propio | Se acota a compartir y se suma la sección "Qué se probó en runtime" con lo visto y lo que sigue sin probar |
| 6 | `api-sample.md` daba como hecho que `limits()` es local y gratis, y los tiempos como "sin medir" | Runtime observado contra experimento propio | `limits()` queda como dicho del contrato (E46) que respondió en dos cuentas (E52); se suma la única medición, 749 ms con `quick` (E51) |
| 7 | `manifiesto.md` pedía anotar en `verificacion.probado` los casos corridos, pero editar el paquete probado lo cambia. Además decía que el formato no tenía una reconstrucción probada | Estática | Regla nueva: `probado` lista pruebas de una versión anterior con los mismos hashes; el resultado va al registro. El validador sigue exigiendo que el Probe quede sin tocar, con un mensaje que dice por qué |
| 8 | E14 (ingeniería inversa, confianza baja) se citaba como hecho en tres filas | Estática, detectado por la herramienta | Matizado |
| 9 | E42 (confianza baja) se citaba sin matiz en dos filas | Estática, detectado por la herramienta | Matizado |
| 10 | La procedencia de `moa-arquitectura` decía "ids E1 a E38" y la skill ya cita E40 y más | Estática, detectado por la herramienta | Rango quitado |
| 11 | `errores.md` no tenía los síntomas que aparecieron en EXP-6a | Experimento propio | Cuatro filas: archivo fuera de la carpeta de trabajo, conflicto después de declarar, lectura de la declaración que falla, `rate_limited` con `limits()` respondiendo |

Ningún cambio toca el código del Probe, las skills de la v1 ni las filas viejas del registro.

## Lo que no se pudo verificar desde acá

| Tema | Por qué no | Qué haría falta |
|---|---|---|
| Superficie de la herramienta Artifact de Claude Code (E14, E15) | Esta sesión no tiene esa herramienta | EXP-3: leer su descripción en una sesión que la tenga |
| Tope real de subidas (E7 contra E8) | Exige publicar un artifact con `assets` y subir 20 a 32 MB | EXP-2, con tu permiso para publicar |
| `sample` al compartir (E19) | Exige otras cuentas y mecanismos de compartir | EXP-1 |
| APIs legacy (E18, E39) | No se pueden crear artifacts legacy nuevos | EXP-5, sobre un legacy existente |
| Cancelar con `signal` (E45) | Nadie apretó Detener en EXP-6a | Cubierto en el diseño de EXP-7 |

## Próximo paso

La mejora de mayor impacto que falta es `moa-pruebas`: es la que hace que una app se pruebe sola antes de entregarla. Se escribe junto con EXP-7, que es su primera prueba real.

### Después de la auditoría

`moa-pruebas` quedó escrita en la misma rama, con tres referencias: niveles de prueba, autoprueba en la página y lecturas del servidor. Pasa los validadores estáticos y la auditoría de citas, pero no está probada en una cuenta real. EXP-7 (`evidencia/experimentos/exp-7-tarjetas/`) es su primera prueba: una app de tarjetas de repaso con `db`, `sample` y autoprueba, simulada con `herramientas/simular_tarjetas.mjs` y sin publicar.
