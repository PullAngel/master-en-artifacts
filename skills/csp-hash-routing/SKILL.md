---
name: csp-hash-routing
description: Enruta varias vistas dentro de un Artifact usando solo #nombre en el hash de la URL, con nombres ASCII válidos y sin datos privados. Úsala cuando un Artifact tenga más de una vista navegable.
---

# csp-hash-routing

Solo un `#name` plano pasa entre la URL del Artifact y `location.hash`.

## Instrucciones

Permitido: `#costs-emea`, `#dashboard`, `#perfil`.

Prohibido:
- `#/path`, `#key=value`, `pushState` con path, query string.
- Palabras reservadas por claude.ai: `settings`, `sidebar`, `customize`, `upgrade`, `downloads`, `comment-*`.

Patrón:
- Al cargar, lee `location.hash`. Si es un nombre válido, muestra esa vista; si no, la vista inicial.
- En `hashchange`, muestra la vista correspondiente.
- Nombra cada vista en ASCII: letras, dígitos, guiones.
- Nunca guardes keys, tokens ni valores privados en el hash: queda en el historial y en los enlaces copiados.
- El resto del estado va en el estado de React o en `window.storage`.

## Ver también

- `artifacts-csp-design`, `artifacts-storage-shared`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
