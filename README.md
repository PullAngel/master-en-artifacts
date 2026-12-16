# Master of Artifacts

Biblioteca de skills para que Claude diseñe, publique y comparta Claude Artifacts con el contrato actual de la plataforma (`claude.use()`), incluidas las apps que usan Claude como motor.

**Estado (2026-12-16):** versión 2 en desarrollo en la rama `v2/paso-1-base`. Seis skills `moa-` escritas y revisadas solo de forma estática. Una sola prueba entre cuentas: EXP-6a, donde una cuenta Free reconstruyó el MOA Portable Probe y usó `db` y `sample` en su copia (resultados en [`evidencia/experimentos/exp-6a-resultados.md`](evidencia/experimentos/exp-6a-resultados.md)). Cada afirmación técnica tiene su fuente y su fecha en [`evidencia/registro.md`](evidencia/registro.md).

Proyecto independiente. No es de Anthropic ni está respaldado por Anthropic. Ver [Licencia](#licencia).

## Skills actuales (v2)

| Skill | Para qué | Estado |
|---|---|---|
| [`moa-orquestador`](skills/moa-orquestador/SKILL.md) | Punto de entrada: entiende el pedido y deriva a la skill que corresponde | Escrita |
| [`moa-arquitectura`](skills/moa-arquitectura/SKILL.md) | Elegir capacidades, dónde vive cada dato, tipo nativo o página | Escrita |
| [`moa-plataforma-paginas`](skills/moa-plataforma-paginas/SKILL.md) | Publicar y versionar páginas, sandbox, CSP, metadatos, datasets | Escrita |
| [`moa-motor-claude`](skills/moa-motor-claude/SKILL.md) | Usar Claude dentro de la página con `sample`: 11 patrones | Escrita |
| [`moa-legacy`](skills/moa-legacy/SKILL.md) | Reconocer y migrar artifacts con `window.claude.complete` y `window.storage` | Escrita |
| [`moa-empaquetado`](skills/moa-empaquetado/SKILL.md) | Exportar un artifact a un paquete que otra persona reconstruye en su cuenta | Escrita, probada en un caso entre cuentas (EXP-6a) |
| [`moa-pruebas`](skills/moa-pruebas/SKILL.md) | Probar un artifact antes de entregarlo: estática, simulación, autoprueba en la página y lecturas del servidor | Escrita, sin probar; primera prueba real en EXP-7 |

"Escrita" quiere decir revisada con el validador del repo, no probada en cada superficie. Las skills planificadas (`moa-datos`, `moa-seguridad`, `moa-integraciones`, `moa-diseno`) todavía no existen; la orquestadora avisa cuando un pedido cae en una de ellas.

## Compartir una app que usa Claude

Según la ayuda oficial, la parte con Claude de un artifact no funciona para gente de afuera por enlace público ni por invitación por email, y la ayuda no dice qué pasa dentro de una organización. Ninguno de esos casos está probado acá todavía (EXP-1).

Hay más de una vía, según quién recibe:

- **Gente de otra cuenta que necesita Claude:** cada persona publica su propia copia desde un paquete (`moa-empaquetado`). Es la opción con más respaldo y está probada en un solo caso (EXP-6a, una cuenta Free, E51); no es una garantía para todas las cuentas.
- **Miembros de la misma organización:** compartir por rol puede alcanzar. Sin dato oficial ni prueba.
- **Solo para mostrar:** una invitación privada o una versión sin Claude.

El análisis está en [`docs/consejo-compartir-artifacts.md`](docs/consejo-compartir-artifacts.md).

## Instalación

Solo se escribe lo que la ayuda oficial dice. Lo demás está pendiente de verificar.

- **claude.ai:** las skills necesitan la ejecución de código activada. Cada skill se sube como un zip cuya raíz es la carpeta de la skill, con el mismo nombre que su campo `name`. Cada persona activa o desactiva sus skills. Ver la ayuda: [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) y [Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).
- **Pendiente de verificar:**
  - la ayuda escribe `skill.md` y este repo usa `SKILL.md` (EXP-4);
  - si las referencias entre skills (`../moa-arquitectura/…`) funcionan cuando se instalan por separado;
  - la instalación en Claude Code, por sincronización o como archivos locales.

Para usar una skill, nombrarla en el pedido ayuda a que Claude la elija; la ayuda dice que Claude elige por la descripción.

## Material histórico de la v1

Las 28 skills sin prefijo `moa-` de [`skills/`](skills/) son la versión 1. Se conservan sin cambios como referencia, pero no son la base actual:

- describen APIs legacy (`window.claude.complete`, `window.storage`) que ya no se usan en artifacts nuevos;
- 23 de sus descripciones pasan los 200 caracteres que admite claude.ai, así que no se suben tal como están;
- son borradores que su autor marcó como sin verificar.

Qué parte de cada una pasó a la v2: [`mapa-v1-v2.md`](skills/moa-orquestador/references/mapa-v1-v2.md). El README original de la v1: [`docs/historico/README-v1.md`](docs/historico/README-v1.md).

## Evidencia y método

- [`evidencia/registro.md`](evidencia/registro.md): fuentes, afirmaciones con id (E1…), etiqueta (oficial, observado en runtime, ingeniería inversa, pendiente) y confianza, y los experimentos EXP-1 a EXP-6 con su procedimiento.
- [`docs/investigacion/documento-observado.md`](docs/investigacion/documento-observado.md): qué es el documento de instrucciones observado y cómo se usó, sin reproducirlo.
- Lo observado en una sesión vale para esa superficie y esa fecha; la plataforma cambia.

## Validar

```bash
python3 -I herramientas/probar_todo.py .
```

Corre todo lo de abajo y las pruebas negativas, y marca cada resultado como estático, de entorno o simulación. Qué cubre cada tipo de prueba y qué queda para claude.ai o para otra cuenta: [`docs/entorno-y-pruebas.md`](docs/entorno-y-pruebas.md). La última auditoría de las skills contra la evidencia: [`docs/auditoria-skills-moa.md`](docs/auditoria-skills-moa.md).

```bash
python3 -I herramientas/validar_skills.py .
python3 -I herramientas/validar_evidencia.py .
python3 -I herramientas/auditar_skills.py .
python3 -I herramientas/validar_paquete.py evidencia/experimentos/exp-6-paquete-probe
node herramientas/simular_probe.mjs
node herramientas/simular_tarjetas.mjs
python3 -I herramientas/registro_probe.py REGISTRO.md --origen=claude.ai --json
```

`validar_evidencia.py` revisa que el registro sea coherente (ids, fuentes, hashes citados) y que nada público traiga enlaces o ids privados de claude.ai. `auditar_skills.py` cruza cada id citado en las skills `moa-` con su etiqueta y su confianza, cuenta el respaldo por skill y avisa si una cita débil (pendiente, ingeniería inversa o confianza baja) aparece sin decir que es dudosa. `registro_probe.py` convierte el registro en Markdown que arma el Probe en datos y avisa si un veredicto no tiene respaldo en el diagnóstico.

`validar_skills.py` revisa el frontmatter, las referencias, los ids de evidencia, la sintaxis de los ejemplos de JavaScript (si hay Node) y lo que se puede ver sin abrir el MOA Portable Probe. `validar_paquete.py` revisa un paquete de `moa-empaquetado`: manifiesto, hashes, reglas de `db` y reglas de página. `simular_probe.mjs` corre la página del Probe con un DOM mínimo y un `window.claude` falso que imita el contrato: es una simulación. `simular_tarjetas.mjs` hace lo mismo con la app de EXP-7. Que pasen no prueba que algo funcione en claude.ai ni en una cuenta Free; eso lo dicen las corridas reales, como EXP-6a.

## Estructura

```text
skills/moa-*/          skills de la v2
skills/<otras>/        skills de la v1 (histórico)
evidencia/             registro de evidencia y experimentos
docs/                  planes, análisis, investigación e histórico
herramientas/          validadores, simulación y lector de registros
```

## Licencia

El material original de este proyecto está bajo licencia MIT ([`LICENSE`](LICENSE)). No da derechos sobre marcas, documentación ni contenido de terceros: ver [`AVISO-TERCEROS.md`](AVISO-TERCEROS.md).
