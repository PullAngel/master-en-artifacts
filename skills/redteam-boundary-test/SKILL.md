---
name: redteam-boundary-test
description: Documenta en laboratorio los límites reales de un Artifact propio frente al sandbox, la CSP, el storage, el tamaño y la revisión externa, anotando qué se intentó, qué se observó y qué mecanismo lo bloqueó. Úsala para establecer límites medidos antes de diseñar una página.
---

# redteam-boundary-test

Documenta los límites reales de un Artifact propio.

## Instrucciones

1. Límites de tamaño: publica una página cerca de 16 MiB y verifica el comportamiento.
2. Límites de storage: escribe un valor cerca de 5 MB por clave y verifica el error al excederlo.
3. Límites de revisión externa: publica un archivo con cientos de data: URIs, un AVIF/HEIC/M4A o un iframe srcdoc, y verifica si la versión queda bloqueada para espectadores fuera de la organización.
4. Límites de CSP: intenta cargar una librería desde un host no permitido y verifica que falla en silencio.
5. Límites de sandbox: intenta `alert`, descargas y fetch externo, y verifica que se rechazan o ignoran.

Para cada prueba documenta: qué se intentó, qué se observó, qué mecanismo lo permitió o bloqueó, e implicación de diseño.

## Ver también

- `redteam-surface-map`, `csp-blocked-apis`, `csp-allowed-hosts`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
