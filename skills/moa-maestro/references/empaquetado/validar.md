# Validar un paquete y su reconstrucción

Revisado: 2026-12-16. Ids: `evidencia/registro.md` del repo.

Hay tres niveles. Solo el tercero dice que la app funciona, y solo para la cuenta y la fecha donde se corrió.

## 1. Paquete (estático)

- `manifiesto.json` es JSON válido y tiene los campos obligatorios.
- Cada archivo listado existe y su sha256 coincide; no hay archivos de más en `archivos/`.
- `capacidades` no incluye `files` ni ids de cuenta.
- Las semillas son JSON de un objeto y apuntan a un documento (colección/id).
- Ningún archivo trae direcciones `/_blob/`, claves ni direcciones de correo.

El repo trae `herramientas/validar_paquete.py`, que revisa estos puntos: `python3 -I herramientas/validar_paquete.py <carpeta>`. Que pase no dice nada sobre si la app funciona.

## 2. Publicación (en la cuenta de quien reconstruye)

- `read_declaration` coincide con `capacidades`. Si la lectura no está disponible o falla, anota "declaración enviada, no leída" con el mensaje exacto y pasa al nivel 3: la lectura que falta no invalida la prueba funcional (E50, E51), pero deja sin verificar que la declaración guardada sea igual al manifiesto.
- `list_files` muestra los mismos archivos con los mismos hashes.
- Si hay `db`, `db_rules_get` muestra las reglas esperadas y las semillas están.

## 3. Prueba funcional (en la página)

Diseña la página con un diagnóstico que muestre, por cada capacidad declarada:

- si `claude.use(nombre)` dio el espacio de nombres, `null` o falló, y cuánto tardó;
- para `sample`, el resultado de una llamada mínima o su código de error;
- para `db`, si una lectura respondió.

La sonda de EXP-1 es un ejemplo de diagnóstico para `sample`. Que `use()` dé `null` no dice por qué (E20): anota el caso, no adivines la causa.

## Cómo informar

- Di qué nivel se corrió, en qué cuenta, con qué plan y en qué fecha.
- Si no se corrió el nivel 3, di "publicado, sin prueba funcional".
- Separa siempre tres cosas: declaración enviada, declaración leída y capacidad que respondió en la página. Ejemplo real en `evidencia/experimentos/exp-6a-resultados.md` del repo.
- No digas "funciona en cualquier cuenta". Un caso corrido vale para ese caso.
