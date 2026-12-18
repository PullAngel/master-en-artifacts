# Dónde vive el estado

Cada dato de la app tiene un lugar. Elegirlo bien decide quién lo ve, quién lo cambia y qué pasa si alguien más abre la página.

Capacidades citadas: ver `capacidades-0.2.110.md`. Ids: `evidencia/registro.md` del repo.

## Cinco preguntas por dato

1. ¿Quién lo escribe: la persona que mira, cualquiera, solo quien edita, o Claude?
2. ¿Quién lo lee: solo esa persona, todos, o nadie más que el dueño?
3. ¿Tiene que sobrevivir a recargar la página?
4. ¿Es personal o sensible?
5. ¿Es un archivo o un valor?

## Lugares

| Lugar | Sirve para | Quién lo ve | Sobrevive | Capacidad | Cuidado |
|---|---|---|---|---|---|
| Variables de la página | Estado de pantalla del momento | Solo esa vista | No | Ninguna | Se pierde al recargar |
| Hash de la URL (`#nombre`) | Vista o pestaña actual, compartible por link | Quien tenga el link | Mientras exista el link | Ninguna | Nunca datos privados; respeta los nombres reservados de la guía |
| `localStorage` | Comodidades de una persona en un navegador: tema, último filtro | Solo ese navegador | Sí, en ese navegador | Ninguna | No sirve para datos importantes ni compartidos |
| `artifact.publish` | Contenido que es parte de la página y todos deben ver igual: configuración del dueño, contenido curado | Todos | Sí | `artifact` | Solo quien edita; republica la página entera y recarga todas las vistas; un conflicto es normal, no reintentar en bucle |
| `db` compartida | Datos de varias personas: listas, votos, registros | Según reglas | Sí | `db` | Reglas por ruta y rol; `set` reemplaza el documento entero |
| `db` privada por persona | Datos de una sola persona | Solo esa persona, ni el dueño (E22) | Sí | `db` y `user` | Es una regla, no cifrado: un dueño o editor puede aflojarla después |
| `assets` | Archivos subidos | Según permisos | Sí | `assets` | Tope en conflicto: usar 20 MB (E7, E8) |
| `files` | Leer archivos de un proyecto de Claude Code | Quien tenga acceso al proyecto | Sí | `files` | Solo lectura; el id del proyecto es configuración de tu cuenta, no viaja |
| Contenido de un tipo nativo | Documentos, hojas, pizarras, diseños | Según el artifact | Sí | Del tipo | Ver `tipos-nativos.md` |
| `window.storage` | Solo para leer código legacy | — | — | Legacy | No usar en código nuevo |

## Reglas

- Un dato personal va en la ruta privada por persona o no se guarda.
- Guarda ids de personas, no nombres ni correos.
- Los datos iniciales los escribe Claude con las herramientas de `db` después de publicar. La página no siembra datos al cargar.
- Todo lo que viene de `db`, conectores, Claude u otras personas se muestra como texto, nunca como HTML.
- En organizaciones Team y Enterprise, algunos miembros ven actividad y fechas de escritura en `db` (E25). Avísalo si la app guarda algo delicado.

## Salida esperada

Antes del código, entrega una tabla así:

| Dato | Lugar | Lee | Escribe | Motivo |
|---|---|---|---|---|
| Preferencia de tema | `localStorage` | Esa persona | Esa persona | Comodidad local |
| Respuestas de la encuesta | `db` en `respuestas/{self}` | Admin | Cada persona la suya | Compartido con reglas |
