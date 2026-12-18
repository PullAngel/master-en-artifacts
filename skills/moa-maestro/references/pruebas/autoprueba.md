# Autoprueba dentro de la página

Revisado: 2026-12-16. Un patrón propio de este repo, sin probar en una cuenta real hasta EXP-7. Ids: `evidencia/registro.md` del repo.

Una sección de la página que comprueba sola lo que puede y arma un registro. Ahorra pasos a la persona: en lugar de seguir una lista, aprieta un botón y copia el resultado.

## Qué prueba sola y qué queda detrás de un botón

| Comprobación | Cuándo corre | Por qué |
|---|---|---|
| Validadores propios con casos fijos | Botón "Correr autoprueba" | Gratis y sin red |
| `claude.use()` de cada capacidad: namespace o `null` | El mismo botón | No pregunta ni gasta (E20) |
| `sample.limits()` | El mismo botón | Según el contrato no gasta (E46); no prueba que una llamada responda (E49) |
| `db`: escribir, leer y borrar un documento de prueba | El mismo botón | Prueba la escritura sin tocar datos de nadie |
| `db`: leer la colección y ver la semilla | El mismo botón | Prueba que la semilla escrita desde el servidor llegó |
| Una llamada corta a Claude | Botón aparte | Gasta uso y puede abrir el permiso |
| Detener una llamada | Botón aparte, habilitado solo cuando otra llamada ya respondió en esa carga | Gasta algo de uso (E45) y sin una respuesta previa no prueba nada (E58) |

Nada de esto corre al cargar.

## Ejemplo mínimo

```js
const pruebas = new Map();
function anotar(nombre, resultado, detalle) {
  pruebas.set(nombre, { resultado, detalle: String(detalle) });
  // Pinta la tabla con textContent y actualiza el registro.
}

async function probarDb(db) {
  const ref = db.doc("app/_autoprueba"); // nombre de prueba, en una ruta con regla propia
  const marca = String(Date.now());
  try {
    await ref.set({ marca });
    const leido = await ref.get();
    await ref.delete();
    const despues = await ref.get();
    const ok = leido.exists && leido.data().marca === marca && !despues.exists;
    anotar("db: escribir, leer y borrar", ok ? "aprobado" : "fallido", "existe después de borrar: " + despues.exists);
  } catch (e) {
    anotar("db: escribir, leer y borrar", "fallido", e && e.code ? e.code : "error inesperado");
  }
}
```

- Decide por `code`, nunca por el mensaje.
- Un `rate_limited` en la llamada a Claude es "parcial": la función existe y la página manejó el error.
- Detener cuenta como aprobado solo si la llamada rechazó con `cancelled` y otra llamada respondió en la misma corrida. Si ninguna respondió, por ejemplo con la cuenta sin uso, `cancelled` solo prueba el corte en la página: anótalo como parcial (EXP-7, E58).
- Para Detener, pide algo largo y córtalo después de lo que tardó la llamada anterior, no a los pocos milisegundos. Anota aparte si seguía en curso, si la página dejó de esperar y que el corte en el servidor no se puede ver desde la página. Así salió válido en una cuenta (E65).
- Si la prueba pide recargar, guarda el registro en un documento propio (por ejemplo `app/_registro`) y recupéralo al cargar sin escribir: así la persona copia un solo registro. La lista de la app tiene que esconder esos documentos. Funcionó en dos recargas seguidas en una cuenta (E64).

## Formato del registro

Markdown, para que la persona lo copie entero y Claude lo lea:

```text
# <Experimento> · <Nombre de la app>

- Versión: 0.1.0
- window.claude presente: sí

## Comprobaciones

| Comprobación | Resultado | Detalle |
|---|---|---|
| validador | aprobado | 7 casos |
```

- Resultado: `aprobado`, `parcial`, `fallido`, `no disponible`.
- El registro no lleva nombres, correos, ids de cuenta ni el contenido que la persona escribió.
- La página no sabe si corre en claude.ai o en una simulación: quien informa pone el tipo de prueba.
