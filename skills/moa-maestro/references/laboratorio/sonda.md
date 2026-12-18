# La página sonda

Revisado: 2026-12-18. Sale de EXP-8, que corrió en la cuenta A en el teléfono, Brave en Windows y la app de escritorio (E112 a E134). Esta plantilla es esa sonda reducida a lo que sirve para cualquier app; tal como está acá no corrió en una cuenta real. Ids: `evidencia/registro.md` del repo.

## Qué declara

Exactamente lo que va a declarar la app. Si la app usa `db` para otra cosa, la sonda suma una regla propia para el registro, por ejemplo `lab` con lectura y escritura del dueño. Con una regla `owner`, ni un editor ve el registro (E117).

No declares `user` en la sonda si la app no lo declara: así mides lo que la app recibirá sin declararlo (E115, E120).

## Qué mide al abrir

Nada de esto pide permiso ni gasta uso.

| Medición | Para qué |
|---|---|
| Miembros propios de `window.claude` | Saber si llegó el runtime y qué trae además de `use` (en EXP-8, `hot`: E112) |
| `use()` de cada capacidad declarada, con milisegundos desde que empezó el script | Namespace u `null`, y cuánto tarda en esa superficie |
| `use()` de dos nombres inventados | Testigos del oráculo de tiempo: un nombre que la plataforma no conoce da `null` en pocos ms (E113, E121, E125, E131) |
| `use()` de una capacidad conocida que no declaraste, si quieres un testigo lento | Su `null` llega al mismo tiempo que los namespaces, no al instante |
| Miembros de cada namespace | Para comparar con el contrato; una lista distinta es un hallazgo |
| Superficie que informa el navegador | Teléfono, navegador o app de escritorio, sin guardar la cadena completa |

## Qué va detrás de un botón

Todo lo que pide permiso, gasta uso, escribe, descarga, habla o graba. Un botón por cosa, con un nombre que diga qué hace. Los que pueden gastar uso, marcados.

| Si la app usa | Botón de la sonda | Qué anota |
|---|---|---|
| `sample` | `limits()` y una llamada `quick` de una palabra | Si respondió, el nivel aplicado, los ms; nunca el texto (E116, E127) |
| `db` | Escribir, leer y borrar un documento de prueba | Los ms y si el borrado se vio |
| `room` | `canSendToClaudeSession()` | El valor; cambia por superficie (E116, E126, E132) |
| `dictation` | `start()` unos segundos | Estados y cantidad de caracteres, nunca el texto (E124, E130) |
| `tts` | `speak()` de una frase corta | `playedMs` o el error |
| `downloads` | `save()` de un archivo chico | `saved`, `declined` u otro código (E116, E126, E132) |
| `desktop` | `install.state()` | El valor (en EXP-8, `unavailable` en las tres superficies: E132) |

## Cómo guarda el registro

- Botón "Guardar registro": escribe un documento nuevo por corrida, por ejemplo `lab/registro-` más la fecha y la hora. Con un documento fijo, cada corrida tapa la anterior (E123).
- El registro lleva la versión de la sonda, la superficie, la fecha y una fila por medición: nombre, resultado, tipo de prueba y ms.
- Nada de textos, ids, nombres ni emails. De un objeto de la persona, por campo: `null`, vacío o con valor (E120).
- Un botón Copiar para pegar en el chat, por si `db` no llegó.

## Plantilla mínima

Lo esencial de la medición al abrir. La página dibuja su tabla antes de que resuelva ningún `use()` y la completa a medida que llegan.

```js
const DECLARADAS = ["db", "room", "tts"]; // las mismas que la app
const TESTIGOS = ["sonda-inventada-uno", "sonda-inventada-dos"];
const t0 = performance.now();
const filas = [];

function anotar(prueba, resultado, ms) {
  const i = filas.findIndex((f) => f.prueba === prueba);
  const fila = { prueba, resultado: String(resultado), ms: ms == null ? null : Math.round(ms) };
  if (i >= 0) filas[i] = fila; else filas.push(fila);
  // Pinta la fila con textContent; nunca con innerHTML.
}

function miembros(x) {
  if (x === null) return "null";
  if (typeof x !== "object" && typeof x !== "function") return typeof x;
  return Object.keys(x).sort().join(", ");
}

function medir(nombre) {
  const wc = window.claude;
  if (!wc || typeof wc.use !== "function") { anotar("use(" + nombre + ")", "sin window.claude.use"); return; }
  anotar("use(" + nombre + ")", "esperando");
  Promise.resolve(wc.use(nombre)).then(
    (ns) => anotar("use(" + nombre + ")", miembros(ns), performance.now() - t0),
    (e) => anotar("use(" + nombre + ")", "rechazó: " + (e && e.code ? e.code : "error"), performance.now() - t0)
  );
}

[...DECLARADAS, ...TESTIGOS].forEach(medir);

async function guardarRegistro(db) {
  const id = new Date().toISOString().replace(/[^0-9]/g, "").slice(0, 14);
  await db.doc("lab/registro-" + id).set({ version: "0.1.0", guardado: new Date().toISOString(), filas });
}
```

`guardarRegistro` va en el click del botón, con el `db` que devolvió `use("db")`. Nunca al abrir.

## Simulación antes de publicar

Un `window.claude` falso en Node con tres casos: una capacidad que da un objeto a los 100 ms, una declarada que da `null` a los 100 ms y un nombre inventado que da `null` enseguida. La sonda tiene que dibujar antes de que lleguen, separar los dos `null` por tiempo y no escribir nada hasta el botón. El repo trae un ejemplo en `herramientas/simular_laboratorio.mjs`. Una simulación solo prueba la página contra lo que el falso imita; dila como simulación.
