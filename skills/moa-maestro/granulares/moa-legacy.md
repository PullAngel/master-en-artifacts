---
name: moa-legacy
description: Reconoce, explica y migra Claude Artifacts legacy con window.claude.complete y window.storage al contrato actual con claude.use(). No usa esas APIs en apps nuevas.
---

# moa-legacy

Para artifacts hechos con la API anterior: `window.claude.complete` y `window.storage`. Sirve para entender código viejo y para migrarlo. Nunca para escribir una app nueva.

## Cuándo usarla

- Un artifact o un código usa `window.claude.complete` o `window.storage`.
- La persona quiere cambiar, ampliar o compartir un artifact anterior al 2026-09-16.
- Alguien propone esas APIs para algo nuevo: explica que no se crean más (E2) y deriva a `moa-arquitectura`.

## Procedimiento

1. **Reconoce** el código con `references/legacy/reconocer.md`. Di qué partes son legacy y qué hacía cada una.
2. **Decide con la persona**:
   - dejarlo como está (sigue funcionando, E2);
   - o migrarlo a una página nueva.
   Cambios chicos sobre el legacy no se recomiendan: suman deuda sobre una API que no se crea más.
3. **Antes de migrar, protege los datos:** no despubliques el legacy, porque borra su almacenamiento (E31). Anota qué datos personales y compartidos tiene.
4. **Diseña la página nueva** con `moa-arquitectura` (capacidades y dónde vive cada dato).
5. **Traduce** con `references/legacy/migrar.md`: tabla de equivalencias y ejemplos antes y después.
6. **Conserva las técnicas útiles:** delimitar entradas, validar salidas, pipelines por etapas, recortar historial.
7. **Implementa** los patrones de `sample` con `moa-motor-claude` y publica con `moa-plataforma-paginas`.
8. **Verifica** con la lista final de `references/legacy/migrar.md`.

## Reglas

- No escribas código nuevo con `window.claude.complete` ni `window.storage`.
- No mezcles esas APIs con `claude.use()` en la misma página.
- Lo que se sabe de las APIs legacy viene de borradores sin verificar (E39): úsalo para leer, no como especificación.
- No despubliques un legacy con datos sin un plan para ellos.
- Datos generados por Claude no se presentan como datos reales.

## Referencias

| Archivo | Contenido | Cuándo leerlo |
|---|---|---|
| `references/legacy/reconocer.md` | Señales, cómo funcionaban, riesgos | Paso 1 |
| `references/legacy/migrar.md` | Equivalencias, técnicas que se conservan, ejemplos, datos existentes, verificación | Pasos 3 a 8 |

## Dependencias

- **Skills:** `moa-arquitectura` para la página nueva; `moa-motor-claude` para `sample`; `moa-plataforma-paginas` para publicar. Sin ellas, esta skill explica el código viejo pero no completa la migración.
- **Herramientas:** las de la superficie donde se publica la página nueva.
- **Paquetes:** ninguno.

## Procedencia

Master of Artifacts v2, 2026-12-16. Hechos oficiales de F-OF1 y F-OF4 (E2, E31). Comportamiento de las APIs legacy tomado de las skills de la v1 `complete-basics`, `complete-structured-output`, `complete-multi-turn`, `complete-pipeline`, `complete-como-api`, `artifacts-storage-shared` y `storage-hierarchy`, sin borrarlas. Los ids E remiten a `evidencia/registro.md` del repositorio, que no se instala con la skill.
