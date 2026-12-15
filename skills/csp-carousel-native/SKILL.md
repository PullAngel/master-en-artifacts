---
name: csp-carousel-native
description: Construye carruseles, galerías y sliders horizontales con scroll-snap nativo, sin librerías externas, para que funcionen bajo la CSP de Claude Artifacts. Úsala cuando un Artifact necesite pasar entre elementos horizontalmente.
---

# csp-carousel-native

Carrusel nativo que funciona bajo la CSP sin librerías.

## Instrucciones

```jsx
<div className="flex gap-4 overflow-x-auto snap-x snap-mandatory"
     style={{ scrollSnapType: 'x mandatory' }}>
  {items.map((item, i) => (
    <div key={i} className="snap-start flex-shrink-0 w-80">
      {item}
    </div>
  ))}
</div>
```

Reglas:
- `overflow-x: auto` + `scroll-snap-type: x mandatory` en el contenedor.
- Un hijo con `snap-start` por item.
- `min-width: 0` en cada hijo flex o grid que contenga el scroller.
- Botones Anterior / Siguiente que llamen a `scrollIntoView` o `scrollTo`.
- Soporte de flechas de teclado (ArrowLeft / ArrowRight) en el contenedor.
- No uses librerías de carrusel que dependan de hosts no permitidos.

## Ver también

- `artifacts-csp-design`, `csp-allowed-hosts`.

Deuda pendiente: borrador en bruto sin verificar. Mejorar con un modelo más potente (Sonnet, esfuerzo alto o superior).
Fuente: borrador en bruto (sin verificar).
