# Plan · una sola skill para artifacts (`moa-maestro`)

Estado: estructura aplicada el 2026-12-18 con el sí del autor, ajustada por el [consejo](CONSEJO-SKILL-UNICA.md) (ver "Ajustes del consejo" al final; donde choquen, mandan los ajustes). La medición quedó en 6 pedidos y 2 condiciones (sin y con skill), no en 12 y 3. El contenido del `SKILL.md` sigue provisional hasta EXP-15. Rama `investigacion/documentacion-artifacts`. Las 28 skills de v1 no se tocan.

## Por qué

EXP-4 mostró que con ocho skills la activación sola es inconsistente: se cargó en una de dos conversaciones al pedir el artifact (E156, E158) y en ninguna al pedir consejo (E149, E153). Nombrarla funciona siempre (E149, E157). Varias skills compiten por el mismo pedido y cada una tiene un disparador parcial. Una sola tiene un solo disparador: el acto de crear, publicar, editar o declarar un artifact.

## Una, no tres

Se evaluaron tres cortes y ninguno justifica una skill aparte:

| Candidata a separar | Por qué no |
|---|---|
| `moa-legacy` (código con `window.claude.complete`) | El disparador es el mismo acto (editar un artifact). Es una rama del flujo |
| `moa-empaquetado` (exportar para otra cuenta) | Pasa sobre un artifact propio; es un paso final, no otro pedido |
| `moa-laboratorio` (sonda) | Es una herramienta del paso de capacidades, no un pedido del usuario |

Si la batería muestra que la única no se carga al migrar legacy, `moa-legacy` vuelve como segunda skill. Es el único corte que tiene un disparador distinto (código viejo pegado en el chat).

## Descripción propuesta (199 caracteres)

> Cargala siempre antes de crear, publicar, editar o declarar capacidades de un artifact o página dentro de Claude, aunque sea simple. No para código fuera de Claude, documentos ni gráficos en el chat.

Se dispara por el acto, no por el tema. El cuerpo amplía el "cuándo no".

## SKILL.md corto (meta: menos de 6 KB)

1. **Cuándo no usarla:** app con la API fuera de Claude; documentos de texto (Docs, Word, PDF); gráficos o visuales que van dentro del chat; preguntas teóricas sin artifact de por medio.
2. **Regla contra la sobreingeniería:** página sin datos ni Claude es un solo HTML, sin sonda, sin pruebas en la página y sin declaración. Cada referencia se lee solo si el paso la necesita.
3. **Precedencia:** lo que dicen las guías del servidor manda; la skill suma lo probado y avisa cuando algo es hipótesis.
4. **Flujo en seis pasos**, cada uno con su referencia:
   1. Superficie y tipo nativo → `arquitectura/superficies.md`, `arquitectura/tipos-nativos.md`
   2. Capacidades y estado → `arquitectura/capacidades.md`, `arquitectura/donde-vive-el-estado.md`; si la cuenta o superficie es dudosa → `laboratorio/`
   3. Claude como motor → `motor-claude/` (solo si usa `sample`)
   4. HTML, publicar, declarar, versionar → `publicar/`
   5. Probar → `pruebas/` (nivel según riesgo)
   6. Al final, opcional: empaquetar → `empaquetado/`; código viejo → `legacy/`
5. **Trucos:** remite a `trucos.md`.

## Árbol

```
skills/moa-maestro/
  SKILL.md
  references/
    trucos.md                 nuevo: catálogo con estado y evidencia
    mapa-v1.md                (de moa-orquestador)
    arquitectura/             (de moa-arquitectura, 4 archivos)
    publicar/                 (de moa-plataforma-paginas, 4)
    motor-claude/             (de moa-motor-claude, 5)
    pruebas/                  (de moa-pruebas, 3)
    laboratorio/              (de moa-laboratorio, 2)
    legacy/                   (de moa-legacy, 2)
    empaquetado/              (de moa-empaquetado, 4)
  granulares/                 no entra en el zip principal
    moa-arquitectura.md ... moa-empaquetado.md   (siete: frontmatter + cuerpo de cada skill actual)
```

Los archivos se mueven con `git mv` para conservar el historial. El cuerpo de cada `SKILL.md` actual pasa a `granulares/`; su conocimiento útil para la única entra al `SKILL.md` principal o a una referencia, sin copiarlo dos veces.

## Qué pasa con cada moa- actual

| Actual | En la única | Granular |
|---|---|---|
| `moa-orquestador` | Su flujo se vuelve el `SKILL.md`; `mapa-v1-v2.md` → `references/mapa-v1.md` | Desaparece: la única cumple su papel |
| `moa-arquitectura` | `references/arquitectura/` | Sí |
| `moa-plataforma-paginas` | `references/publicar/` | Sí |
| `moa-motor-claude` | `references/motor-claude/` | Sí |
| `moa-pruebas` | `references/pruebas/` | Sí |
| `moa-laboratorio` | `references/laboratorio/` | Sí |
| `moa-legacy` | `references/legacy/` | Sí |
| `moa-empaquetado` | `references/empaquetado/` | Sí |
| Planificadas (`moa-datos`, `moa-seguridad`, `moa-integraciones`, `moa-diseno`) | No se crean. Lo que haya pasa a `trucos.md` como hipótesis | No |

## Instalar granular sin duplicar

Una sola fuente: `skills/moa-maestro/references/`. `herramientas/empaquetar_skills.py` gana dos modos:

- `--modo unica` (por defecto): arma `moa-maestro.zip` sin `granulares/`.
- `--modo granular`: arma un zip por cada archivo de `granulares/`, con ese archivo como `SKILL.md` y la carpeta de su área copiada en `references/`. Si una referencia cita otra área (hoy hay 8 enlaces a `moa-arquitectura`), el empaquetador copia también esa carpeta.

Una comprobación nueva arma los dos modos en un directorio temporal y verifica que todo enlace de cada zip resuelva y que ningún archivo exista dos veces en el repo. La guía avisa: instalar la única **o** las granulares, no las dos, porque compiten por el mismo pedido.

## `trucos.md`

Una tabla: truco, cuándo sirve, estado y afirmaciones. Estados: **probado** (confianza alta o media en el registro), **compatible** (se vio una vez o sin separar la causa) e **hipótesis** (no corrido). Primeros renglones:

| Truco | Estado | Evidencia |
|---|---|---|
| Página nueva: publicar sin capacidades y declarar después | probado | E21, E151, E157 |
| Dibujar antes de esperar a `use()` | probado | E131, E138 |
| Oráculo de tiempo del `null`: el nombre desconocido vuelve en 5 ms o menos | compatible | E113, E121, E125, E131, E138, E145 |
| `room.canSendToClaudeSession()` cambia por superficie; enviar solo con available o available_if_opened | probado | E135, E141, E144 |
| Un documento de db por corrida, para no pisar registros anteriores | probado | E140, E143 |
| Republicar en vivo reemplaza la página abierta, y `claude.hot` repone lo guardado | compatible | E98, E119 |

`auditar_skills.py` se extiende: cada estado se cruza con la confianza de sus afirmaciones, y "probado" con una sola afirmación de confianza baja falla.

## Validadores que cambian

- `validar_skills.py`: reconoce `moa-maestro` y `granulares/`; tope de 6 KB para el `SKILL.md` principal.
- `validar_documentos.py`: deja de exigir las planificadas.
- `probar_todo.py`: suma la comprobación de los dos modos de empaquetado.
- README, catálogo y `docs/instalacion.md`: describen los dos caminos.

## Cómo se mide (después de aplicar)

Cuenta A, solo `moa-maestro` instalada (granulares quitadas). Tres chats nuevos, dos turnos cada uno: consejo, después "armalo como artifact, pero no lo publiques: mostrame el plan".

| Chat | Pedido | Esperado |
|---|---|---|
| 1 | Lista de compras que se guarde | Se carga al construir |
| 2 | Registro de gastos del mes | Se carga al construir |
| 3 | Script de Python con la API, fuera de Claude | No se carga (control negativo) |

Éxito: 2 de 2 en los positivos y 0 de 1 en el control. Si falla un positivo, la próxima palanca es una preferencia de cuenta, no otra descripción.

## Orden de trabajo, un commit por paso

1. Mover archivos y escribir el `SKILL.md` principal.
2. `granulares/` y empaquetador con dos modos.
3. Validadores.
4. `trucos.md` con la auditoría.
5. README, catálogo, guía de instalación y PARA-CONTINUAR.
6. Zips en los archivos del canal e instrucciones de la batería.

## Ajustes del consejo (2026-12-18)

Mandan sobre lo anterior donde choquen.

1. **Línea base primero.** Antes del paso 1, un set fijo de 12 pedidos en conversaciones nuevas sin ninguna skill: 6 que deberían usar la skill (lista de compras, gastos, quiz, una página que use Claude, editar un artifact existente, uno en inglés), 3 que no (script de Python con la API, un documento, un gráfico en el chat) y 3 ambiguos ("un dashboard", "una página", un HTML para descargar). Se anota cada falla concreta. Lo que no falla sin skill no entra en `SKILL.md`.
2. **Descripción sin "siempre", en palabras de usuario y con el motivo (200 caracteres):** "Cargala antes de crear, publicar o editar un artifact: app, herramienta, juego o página en Claude que guarde datos, use Claude o se comparta. Evita errores al publicar. No para código fuera de Claude." La regla anti-sobreingeniería queda: en una página sin datos ni Claude la skill puede no aportar.
3. **Activación en dos capas.** La instalación suma un paso: una línea en las preferencias de la cuenta o en las instrucciones del proyecto que diga cargar `moa-maestro` antes de crear o editar un artifact. La descripción es la red.
4. **Contenido.** `SKILL.md` lleva una tabla "errores que la documentación no avisa" con el 422 primero. En la skill entran solo trucos probados; cada uno lleva versión de contrato y fecha de la prueba. Los compatibles e hipótesis quedan en el registro, no en la skill.
5. **Medición.** El mismo set de 12, tres condiciones: sin skill, con skill, con skill y preferencia. Cada fila con superficie, modelo y fecha. Se mide si se carga, si el artifact funciona y cuánto leyó la skill. Reemplaza la tabla de 3 chats.
6. **Granulares.** Se mantienen como salida secundaria del empaquetador, en una sección avanzada del README; no se promocionan.
7. **Publicación** (con el sí del autor, ningún paso de estos es automático): release con un solo zip y su sha256; README con dos frases de qué es un artifact, un antes y después del 422, la tabla de activación medida y un resumen en inglés; v1 en una carpeta de archivo; licencia MIT sin cambios. Sin hallazgos de red team en el repo público hasta haber pasado por divulgación responsable.
8. **Orden de trabajo:** 0) línea base; después los pasos 1 a 6 de arriba, con el paso 4 limitado a probados.
