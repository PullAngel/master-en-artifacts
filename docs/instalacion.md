# Instalación

Estado al 2026-12-18: **dos skills se instalaron en claude.ai en la cuenta A (EXP-4, E147 a E159); ninguna en Claude Code.** Esta guía separa lo que dice la ayuda oficial, lo que este repo comprobó y lo que falta probar. No agrega pasos que nadie haya hecho.

## Lo que dice la ayuda oficial

Fuentes: [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) (F-OF2) y [Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) (F-OF3), leídas el 2026-12-16.

- Una skill es una carpeta con el mismo nombre que su campo `name` y un archivo con frontmatter: `name` de hasta 64 caracteres y `description` de hasta 200. Se sube como un zip cuya raíz es esa carpeta (E11).
- En claude.ai las skills necesitan la ejecución de código activada. Cada persona las enciende o apaga, y una apagada no está disponible para Claude. Claude elige una skill por su descripción; si no la usa, conviene nombrarla en el pedido. La ayuda dice que existen en los planes Free, Pro, Max, Ultra, Team y Enterprise (E33).
- Las skills de claude.ai se sincronizan con Claude Code desde la versión 2.1.273, en un solo sentido, si la sesión no usa una clave de API (E13).
- La ayuda no dice si una skill puede leer archivos de otra (E34).

## Lo que este repo comprobó

| Comprobación | Tipo | Resultado |
|---|---|---|
| Frontmatter, nombres de carpeta y largo de las descripciones de las 8 skills `moa-` | Estática (`validar_skills.py`) | Pasan, bajo el tope de 200 caracteres |
| Zips con la carpeta como raíz y `SKILL.md` adentro, reproducibles | Entorno (`empaquetar_skills.py`) | Se arman y se comprueban solos |
| Subir un zip con `SKILL.md` a claude.ai | Real en claude.ai, cuenta A | **Funciona** por la opción de subir un plugin de la configuración; queda instalado como plugin (E147) |
| Subir la variante con `skill.md` | Real en claude.ai | **Sin cerrar**: ofreció reemplazar el plugin ya instalado y no se aceptó (E148) |
| Que Claude elija la skill sin nombrarla | Real en claude.ai, cuenta A | Al pedir consejo, **no se vio** con ninguna descripción (E149, E153). Al pedir que arme el artifact, se cargó sola en una de dos conversaciones con la descripción nueva (E156, E158). Nombrarla es lo que funciona siempre |
| Que la use al nombrarla y lea un archivo de otra skill instalada | Real en claude.ai, cuenta A | **Sí**, con `moa-orquestador` y `moa-arquitectura` instaladas (E149) |
| Que aparezca en Claude Duet de la misma cuenta | Real | **Sí**, minutos después (E150) |
| Dónde se ve en la configuración | Real en claude.ai, cuenta A | En la sección de plugins, filtrando por skills; no hay sección aparte (E152) |
| Claude Code, por sincronización o con archivos locales | Real | **Sin probar** (EXP-4) |

## Armar los zips

Con Python 3, desde la raíz del repo:

```bash
python3 -I herramientas/empaquetar_skills.py . /ruta/de/salida
```

Arma `moa-orquestador.zip`, `moa-arquitectura.zip` y uno por cada skill `moa-`, y muestra el tamaño, el sha256 y las referencias a otras skills de cada uno. Para una sola skill: `--skills moa-orquestador`.

## Qué falta saber antes de recomendar un procedimiento

1. **`SKILL.md` o `skill.md`.** La ayuda escribe `skill.md`; este repo y Claude Code usan `SKILL.md`. En claude.ai, `SKILL.md` entra (E147); la variante en minúsculas no se terminó de probar (E148).
2. **Referencias entre skills.** Varias nombran archivos de otra con rutas `../moa-…`. Instaladas por separado, esas rutas pueden no resolverse. Las skills dicen qué hacer en ese caso: nombrar la skill que falta y seguir sin inventar su contenido.
3. **Qué instalar primero.** `moa-orquestador` y `moa-arquitectura` juntas funcionan cuando se nombra la orquestadora en el pedido (E149). Con una sola de las demás instalada, la orquestadora avisa que falta y no inventa. Sin nombrarla, en el pedido de prueba no se activó: conviene decir "usá moa-orquestador".

El procedimiento para responder estas preguntas está en [`../evidencia/experimentos/exp-4-instalacion.md`](../evidencia/experimentos/exp-4-instalacion.md). Resultados en [`../evidencia/experimentos/exp-4-resultados.md`](../evidencia/experimentos/exp-4-resultados.md); falta Claude Code y otra cuenta.

## Sin instalar

Las skills son archivos Markdown: se pueden leer en GitHub o pegar en un chat como contexto. Eso no es lo mismo que instalarlas, porque Claude no las elige solo; sirve para leerlas y para probarlas a mano.
