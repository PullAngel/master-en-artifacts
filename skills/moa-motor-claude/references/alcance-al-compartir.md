# Quién puede usar Claude en un artifact compartido

Dos preguntas distintas que no se mezclan:

1. **Capacidad:** la página puede pedirle respuestas a Claude sin clave de API, y el uso cuenta en el plan de quien la usa, no del creador (E1, oficial).
2. **Alcance:** si una persona concreta, que abrió la página por un mecanismo concreto, puede usar esa parte. Depende del mecanismo.

## Lo que dice la ayuda oficial, por mecanismo

| Mecanismo | Partes con Claude | Evidencia |
|---|---|---|
| El creador en su cuenta | Funcionan | E1 |
| Enlace público, persona sin sesión o fuera de la organización | No funcionan | E27 |
| Invitación por email a gente de afuera (beta) | No funcionan; en Docs pueden pedirle cambios a su propio Claude | E29 |
| Compartido dentro de la organización | La ayuda no lo dice | E30 |
| Legacy publicado desde un chat | Se pide registrarse; cuenta en el límite de quien lo usa | E31 |

Nada de esta tabla está probado en runtime todavía (E19). Las pistas del contrato (E36, E37) no alcanzan para afirmar otra cosa.

## Qué hacer al diseñar

- Pregunta quién va a usar la app. Si incluye gente de afuera, di en la propuesta que, según la ayuda oficial, la parte con Claude no les va a funcionar por enlace público ni por invitación externa.
- Diseña la página para que sea útil sin Claude: `claude.use("sample")` puede dar `null`, y una llamada puede rechazar con `not_granted`, `sampling_disabled` o `capability_disabled`. Las tres esconden la función sin romper el resto (P7).
- No prometas que "cualquiera puede usarla gratis": cada llamada usa el plan de quien la hace, y algunas personas no van a poder hacerla.
- Si la app tiene que funcionar con Claude para gente de afuera, no hay hoy un camino documentado. Dilo como límite, no como algo resuelto.
- Si alguien reporta lo contrario en la práctica, pide fecha, plan y mecanismo, y anótalo como dato para EXP-1, no como regla.
