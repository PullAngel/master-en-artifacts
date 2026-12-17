# EXP-7 · Tarjetas de repaso

Estado: probado en parte en claude.ai, cuenta A (E55 a E59). Resultados y lo que falta en `../exp-7-resultados.md`. Versión 0.2.0 en el repo, preparada para EXP-6b (`../exp-6b-tarjetas-cuenta-b.md`); la cuenta A tiene la 0.1.0. Las versiones anteriores están en `historial/`. La 0.2.0 corrió de punta a punta en la cuenta B el 2026-12-17 (E63 a E66).

## Qué es

Una app real, no un diagnóstico: la persona pega un texto de estudio, Claude propone hasta seis tarjetas de pregunta y respuesta, la página descarta las que no citan una frase del texto, y los mazos se guardan en `db` para repasar después. Trae una sección de autoprueba que arma un registro en Markdown.

Se construyó siguiendo las skills `moa-`: arquitectura (capacidades y estado), plataforma de páginas (documento, CSP, `claude:search`), motor Claude (patrón P2, JSON con validador propio, y P7, errores y límites) y empaquetado (este paquete).

| Decisión | Valor | Por qué |
|---|---|---|
| Capacidades | `db` con la regla `mazos`, `read` y `write` de `owner`; `sample` sin imágenes ni búsqueda | Solo lo que la app usa. Los mazos son del dueño |
| Datos iniciales | Un mazo de ejemplo en `semillas/`, escrito con la herramienta de `db` después de publicar | La página nunca siembra al cargar (E44) |
| Validación | Cada tarjeta tiene que citar una frase que esté en el texto pegado, sin contar mayúsculas ni espacios | `sample.json` no valida (E5) |
| Claude al cargar | Nunca | Cada llamada sale de un botón |
| Datos personales | Ninguno. El texto pegado no se guarda: solo las tarjetas | El paquete se puede compartir |

## Qué prueba EXP-7

Si una app construida con las skills funciona de punta a punta en una cuenta real, y cuántos pasos humanos hacen falta. Cierra, para este caso, lo que EXP-6a dejó sin probar: escribir, leer y borrar en `db`, actualizar un documento, cortar una llamada con Detener (E45) y una semilla escrita después de publicar. El paquete sirve después para EXP-6b en otra cuenta.

## Cómo se corre

Cada paso dice quién lo hace y qué tipo de prueba es.

| # | Paso | Quién | Tipo |
|---|---|---|---|
| 1 | `python3 -I herramientas/probar_todo.py .` pasa entero | Claude, en el repo | Estática, entorno y simulación |
| 2 | Publicar `archivos/index.html` en privado, una vez, sin cambios | Claude, con el permiso del autor | Real en claude.ai |
| 3 | Declarar `capacidades` del manifiesto (página nueva: publicar y después declarar) | Claude | Real en claude.ai |
| 4 | `read_declaration`, `list_files` (sha256 contra el manifiesto) y `db_rules_get` | Claude | Real en claude.ai, solo lectura |
| 5 | Escribir la semilla `mazos/ejemplo` con la herramienta de `db` y releerla | Claude | Real en claude.ai |
| 6 | Abrir la página, apretar Correr autoprueba, Probar Claude y Probar Detener | El autor | Real en claude.ai, en la página |
| 7 | Pegar un texto propio sin datos personales, generar, guardar, recargar, repasar una tarjeta y marcar La sabía | El autor | Real en claude.ai, en la página |
| 8 | Copiar el registro de la autoprueba y pasárselo a Claude | El autor | — |
| 9 | Releer `db` desde el servidor: el mazo nuevo, `sabidas` actualizado y sin `_autoprueba` | Claude | Real en claude.ai, solo lectura |

El paso 9 corrobora desde el servidor lo que el autor vio en la página, como E53 hizo con EXP-6a.

## Qué se anota

- El registro de la autoprueba, tal cual.
- Para cada paso: hecho, parcial o fallido, y el mensaje exacto si falló.
- Cuántas acciones humanas hicieron falta y cuáles se podrían evitar.
- Ningún slug, dirección ni id de versión en el repo.

## Qué no prueba

- Cómo se ve la app para otra cuenta o por un enlace compartido (EXP-1, EXP-6b).
- La calidad de las tarjetas más allá de que citen el texto.
- Una cuenta de otro plan.
