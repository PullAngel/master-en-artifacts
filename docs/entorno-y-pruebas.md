# Entorno y tipos de prueba

Revisado: 2026-12-16. Inventario de la sesión de trabajo en la nube que desarrolla este repo; otra sesión puede tener otras herramientas.

## Cinco tipos de prueba

Todo resultado del repo dice de cuál de estos tipos es. Uno no reemplaza a otro.

| Tipo | Qué es | Ejemplo | Qué no prueba |
|---|---|---|---|
| Estática | Inspección de archivos sin ejecutar la página | `validar_skills.py`, `validar_evidencia.py`, `validar_documentos.py`, `auditar_skills.py`, `validar_paquete.py` | Que algo funcione |
| Entorno | Código que corre de verdad en la máquina de desarrollo (Python, Node) | Lector de registros, zips de `empaquetar_skills.py` y pruebas negativas de `probar_todo.py` | Nada de claude.ai |
| Simulación | La página corre con un `window.claude` falso que imita el contrato documentado | `simular_probe.mjs`, `simular_tarjetas.mjs` | Cómo responde la plataforma |
| Real en claude.ai | Herramientas del servidor de artifacts o la página abierta en claude.ai, en la cuenta de la sesión | Relectura de la copia de la cuenta A (E53); EXP-7 en la cuenta A (E55 a E59) | Otras cuentas, planes o fechas |
| Otra cuenta o una persona | Necesita una cuenta independiente, un navegador con sesión o alguien que mire y apriete botones | Cuenta B de EXP-6a y EXP-6b | Más allá de esos casos |

## Qué hay en esta sesión

| Recurso | Estado | Uso |
|---|---|---|
| Python 3, Node 22, git | Disponibles | Validadores, simulación, lector de registros |
| `gh` (API REST) | Disponible, limitado a este repo | Ramas y lectura del repo |
| Servidor de artifacts de claude.ai | Disponible, en la cuenta A | Lecturas reales: `describe_capabilities`, `read_declaration`, `list_files` (con sha256), `db_list`, `db_rules_get`. También publica y declara, siempre privado |
| Navegador sin cabeza (Playwright) | Paquete instalado, sin navegador: la descarga lo bloquea la red de la sesión | La simulación usa un DOM mínimo en Node |
| Navegador en la nube de la sesión | Sin sesión de claude.ai | No puede abrir la página de un artifact de la cuenta |
| Otra cuenta (B u otras) | No disponible | Las corridas en B las hace una persona |

## Qué se automatizó y qué sigue siendo manual

- `probar_todo.py` corre todas las comprobaciones estáticas, de entorno y de simulación con una sola orden, más pruebas negativas sobre una copia temporal.
- `registro_probe.py` reemplaza copiar a mano el registro del Probe: lo pasa a JSON o a una fila de resultados y avisa si un veredicto no tiene respaldo en el diagnóstico (por ejemplo, etapa 4 aprobada con una llamada rechazada).
- `validar_evidencia.py` reemplaza la revisión a mano del registro: ids, fuentes, hashes citados y enlaces o ids privados.
- `auditar_skills.py` reemplaza la revisión a mano del respaldo de cada cita en las skills `moa-`.
- Sigue siendo manual, y por qué: abrir la página en claude.ai y apretar sus botones (esta sesión no tiene navegador con sesión), cualquier paso en otra cuenta, y aceptar un diálogo de permiso de `sample`, que es de la persona.
