# Metadatos, miniatura y datasets

Resumen propio de la guía del servidor MCP de artifacts del 2026-12-16 (F-RT1, runtime-observado).

## `claude:search`

- Toda página nueva lleva `<meta name="claude:search" content="…">` justo después del `<title>`.
- Dos a cuatro frases simples, menos de 600 caracteres: qué es la página, qué hace la persona ahí, cómo se ve y otros nombres para lo mismo.
- Cualquiera que abre la página puede leerla. No nombra personas, lugares, condiciones ni propósitos que la página no muestre, ni datos guardados de nadie.
- Cada edición del HTML, por chica que sea, agrega la etiqueta si falta o corrige lo que la edición volvió falso, como última edición.
- Los archivos de un artifact creado desde un tipo no la llevan.

Ejemplo:

```html
<title>Planificador de comidas</title>
<meta name="claude:search" content="Planificador semanal de comidas con una grilla de siete días y una lista de compras que se arma sola. La persona arrastra recetas a cada día y marca lo que ya tiene. Fondo claro, tarjetas de recetas con foto. También llamado menú semanal o meal planner.">
```

## Miniatura

- Solo si la persona la pide, y solo en una página publicada desde archivos que no viene de un tipo. Si ya tiene una, se conserva.
- PNG o JPEG de unos 1200×630, hasta 2048 px por lado y 1 MB, como archivo propio.
- En los primeros 8 KB de `index.html`, junto al título: `<link rel="artifact-thumbnail" href="miniatura.png">`. Una segunda etiqueta con `media="(prefers-color-scheme: dark)"` da la versión oscura.
- Sin miniatura, se usa una captura, salvo en páginas que usan `db` o tienen archivos muy grandes o muchos: esas quedan sin imagen.

## Datasets

- Si puedes publicar desde archivos, un dataset de más de unos 100 KB va al lado de la página: `.csv`, o `.json` con un arreglo de un registro por línea. La página lo carga con `fetch` relativo.
- Motivo: quien cambie la página después lee todo su HTML; un dataset adentro lo encarece y lo vuelve frágil.
- `fetch` solo llega a los archivos propios del artifact (ver `html-y-sandbox.md`).
- CSV y JSON llegan sin `Content-Length`: si la espera es larga, muestra el progreso en bytes recibidos.
- Si los datos los cambia la gente que usa la página, no son un dataset: van en `db` (decisión en `references/arquitectura/`).

```js
async function cargarDatos(ruta, alProgresar) {
  const r = await fetch(ruta);
  if (!r.ok) throw new Error("No se pudo cargar " + ruta);
  const lector = r.body.getReader();
  const partes = []; let total = 0;
  for (;;) {
    const { done, value } = await lector.read();
    if (done) break;
    partes.push(value); total += value.length; alProgresar(total);
  }
  return new TextDecoder().decode(await new Blob(partes).arrayBuffer());
}
```
