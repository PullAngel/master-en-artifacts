# Master of Artifacts

Biblioteca de skills para que Claude diseñe, publique y comparta Claude Artifacts con el contrato actual de la plataforma (`claude.use()`), incluidas las apps que usan Claude como motor.

**Estado (2026-12-17):** la versión 2 está en desarrollo en la rama `v2/paso-1-base`; `main` todavía muestra la versión 1. Hay ocho skills `moa-` escritas, que pasan los validadores estáticos del repo. **Ninguna se instaló todavía como skill en claude.ai ni en Claude Code** (EXP-4). Lo que sí se probó en cuentas reales es el contenido de algunas, aplicado por una sesión de Claude que leía el repo: dos apps reconstruidas desde un paquete en una cuenta Free (EXP-6a y EXP-6b) y una app de prueba en la cuenta del autor (EXP-7). Cada afirmación técnica tiene su fuente y su fecha en [`evidencia/registro.md`](evidencia/registro.md).

Proyecto independiente. No es de Anthropic ni está respaldado por Anthropic. Ver [Licencia](#licencia).

## Skills actuales (v2)

| Skill | Para qué | Estado |
|---|---|---|
| [`moa-orquestador`](skills/moa-orquestador/SKILL.md) | Punto de entrada: entiende el pedido y deriva a la skill que corresponde | Escrita |
| [`moa-arquitectura`](skills/moa-arquitectura/SKILL.md) | Elegir capacidades, dónde vive cada dato, tipo nativo o página | Escrita; su tabla de runtime cita casos reales |
| [`moa-plataforma-paginas`](skills/moa-plataforma-paginas/SKILL.md) | Publicar y versionar páginas, sandbox, CSP, metadatos, datasets | Escrita |
| [`moa-motor-claude`](skills/moa-motor-claude/SKILL.md) | Usar Claude dentro de la página con `sample`: 11 patrones | Escrita |
| [`moa-legacy`](skills/moa-legacy/SKILL.md) | Reconocer y migrar artifacts con `window.claude.complete` y `window.storage` | Escrita |
| [`moa-empaquetado`](skills/moa-empaquetado/SKILL.md) | Exportar un artifact a un paquete que otra persona reconstruye en su cuenta | Escrita; dos paquetes reconstruidos en una cuenta Free (EXP-6a, EXP-6b) |
| [`moa-pruebas`](skills/moa-pruebas/SKILL.md) | Probar un artifact antes de entregarlo: estática, simulación, autoprueba en la página y lecturas del servidor | Escrita; su procedimiento se aplicó en EXP-7 y EXP-6b |
| [`moa-laboratorio`](skills/moa-laboratorio/SKILL.md) | Medir con una página sonda qué da el runtime en una cuenta y superficie antes de construir la app | Escrita; sale de EXP-8, corrido en el teléfono, Brave y la app de escritorio |

"Escrita" quiere decir revisada con los validadores del repo, no probada en cada superficie. El detalle de cada una, con sus referencias, dependencias y casos reales, está en [`docs/catalogo.md`](docs/catalogo.md). Las skills planificadas (`moa-datos`, `moa-seguridad`, `moa-integraciones`, `moa-diseno`) todavía no existen; la orquestadora avisa cuando un pedido cae en una de ellas.

## Qué está probado y de qué tipo

| Tipo | Qué cubre | Resultado |
|---|---|---|
| Real en claude.ai, cuenta Free (B) | EXP-6a: reconstruir el MOA Portable Probe y usar `db` y `sample` en la copia. EXP-6b: reconstruir la app de EXP-7, generar un mazo con Claude, guardarlo, recargar, actualizarlo y cortar una llamada en curso | Funcionó (E51, E60, E61 y E63 a E67). La declaración guardada y las reglas no se pudieron leer desde ese chat (E50, E60, E66) |
| Real en claude.ai, cuenta del autor (A) | EXP-6a y EXP-7: publicar en privado, `db`, relecturas del servidor, autoprueba en la página | `db` y las relecturas funcionaron (E49, E53, E55 a E59). `sample` rechazó por límite de uso (E49, E57) |
| Simulación | Las dos apps de prueba con un `window.claude` falso que imita el contrato | Pasan. No dice nada de claude.ai |
| Estática y de entorno | Validadores de skills, evidencia, paquetes y documentos; zips de instalación | Pasan |
| Sin probar | Instalar las skills (EXP-4), compartir con otra persona (EXP-1), si el servidor deja de trabajar al cortar una llamada (E45), y EXP-2, EXP-3, EXP-5 y EXP-6c | Pendiente |

## Compartir una app que usa Claude

Según la ayuda oficial, la parte con Claude de un artifact no funciona para gente de afuera por enlace público ni por invitación por email (E27, E29), y la ayuda no dice qué pasa dentro de una organización. Ninguno de esos casos está probado acá todavía (EXP-1).

Hay más de una vía, según quién recibe:

- **Gente de otra cuenta que necesita Claude:** cada persona publica su propia copia desde un paquete (`moa-empaquetado`). Es la opción con más respaldo: funcionó con dos paquetes en una cuenta Free (EXP-6a y EXP-6b). No es una garantía para otras cuentas o planes.
- **Miembros de la misma organización:** compartir por rol puede alcanzar. Sin dato oficial ni prueba.
- **Solo para mostrar:** una invitación privada o una versión sin Claude.

El análisis está en [`docs/consejo-compartir-artifacts.md`](docs/consejo-compartir-artifacts.md).

## Instalación

Todavía no hay un procedimiento probado. [`docs/instalacion.md`](docs/instalacion.md) junta lo que dice la ayuda oficial, cómo armar los zips con `herramientas/empaquetar_skills.py` y lo que falta saber: si claude.ai acepta `SKILL.md` en mayúsculas, si funcionan las referencias entre skills y cómo se comporta en Claude Code. La prueba que lo responde está en [`evidencia/experimentos/exp-4-instalacion.md`](evidencia/experimentos/exp-4-instalacion.md).

## Material histórico de la v1

Las 28 skills sin prefijo `moa-` de [`skills/`](skills/) son la versión 1. Se conservan sin cambios como referencia, pero no son la base actual:

- describen APIs legacy (`window.claude.complete`, `window.storage`) que ya no se usan en artifacts nuevos;
- 23 de sus descripciones pasan los 200 caracteres que admite claude.ai, así que no se suben tal como están (E12);
- son borradores que su autor marcó como sin verificar.

Qué parte de cada una pasó a la v2: [`mapa-v1-v2.md`](skills/moa-orquestador/references/mapa-v1-v2.md) y [`docs/catalogo.md`](docs/catalogo.md). El README original de la v1: [`docs/historico/README-v1.md`](docs/historico/README-v1.md).

## Evidencia y método

- [`evidencia/registro.md`](evidencia/registro.md): fuentes, afirmaciones con id (E1 a E67), etiqueta (oficial, observado en runtime, ingeniería inversa, experimento propio, pendiente) y confianza, y los experimentos EXP-1 a EXP-7 con su procedimiento y estado.
- [`evidencia/experimentos/`](evidencia/experimentos/): protocolos, paquetes y resultados de EXP-6a, EXP-6b, EXP-7 y el protocolo de EXP-4.
- [`docs/entorno-y-pruebas.md`](docs/entorno-y-pruebas.md): qué cubre cada tipo de prueba.
- [`docs/investigacion/documento-observado.md`](docs/investigacion/documento-observado.md): qué es el documento de instrucciones observado y cómo se usó, sin reproducirlo.
- Lo observado en una sesión vale para esa superficie y esa fecha; la plataforma cambia.

## Validar

```bash
python3 -I herramientas/probar_todo.py .
```

Corre todas las comprobaciones automáticas y las pruebas negativas, y marca cada resultado como estático, de entorno o simulación. La última auditoría de las skills contra la evidencia: [`docs/auditoria-skills-moa.md`](docs/auditoria-skills-moa.md).

```bash
python3 -I herramientas/validar_skills.py .
python3 -I herramientas/validar_evidencia.py .
python3 -I herramientas/validar_documentos.py .
python3 -I herramientas/auditar_skills.py .
python3 -I herramientas/validar_paquete.py evidencia/experimentos/exp-6-paquete-probe
python3 -I herramientas/empaquetar_skills.py . /ruta/de/salida
node herramientas/simular_probe.mjs
node herramientas/simular_tarjetas.mjs
python3 -I herramientas/registro_probe.py REGISTRO.md --origen=claude.ai --json
```

- `validar_skills.py` revisa el frontmatter, las referencias, los ids de evidencia, la sintaxis de los ejemplos de JavaScript (si hay Node) y lo que se puede ver sin abrir el MOA Portable Probe.
- `validar_evidencia.py` revisa que el registro sea coherente (ids, fuentes, hashes citados) y que nada público traiga enlaces o ids privados de claude.ai.
- `validar_documentos.py` revisa que el README, el catálogo y la orquestadora nombren las mismas skills, que los ids de evidencia que citan existan y que sus enlaces internos lleven a un archivo.
- `auditar_skills.py` cruza cada id citado en las skills `moa-` con su etiqueta y su confianza, y avisa si una cita débil aparece sin decir que es dudosa.
- `validar_paquete.py` revisa un paquete de `moa-empaquetado`: manifiesto, hashes, reglas de `db` y reglas de página.
- `empaquetar_skills.py` arma un zip reproducible por skill para subirla a claude.ai.
- `simular_probe.mjs` y `simular_tarjetas.mjs` corren las páginas de prueba con un DOM mínimo y un `window.claude` falso: son simulaciones.
- `registro_probe.py` convierte el registro del Probe en datos y avisa si un veredicto no tiene respaldo.

Que todo pase no prueba que algo funcione en claude.ai; eso lo dicen las corridas reales.

## Estructura

```text
skills/moa-*/          skills de la v2
skills/<otras>/        skills de la v1 (histórico)
evidencia/             registro de evidencia y experimentos
docs/                  catálogo, instalación, planes, análisis, investigación e histórico
herramientas/          validadores, simulación, empaquetado y lector de registros
```

## Licencia

El material original de este proyecto está bajo licencia MIT ([`LICENSE`](LICENSE)). No da derechos sobre marcas, documentación ni contenido de terceros: ver [`AVISO-TERCEROS.md`](AVISO-TERCEROS.md).
