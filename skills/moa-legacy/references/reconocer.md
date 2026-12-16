# Reconocer y entender un artifact legacy

## Qué dice la fuente oficial

- Los artifacts legacy creados antes del 2026-09-16 siguen funcionando y no se pueden crear nuevos (E2).
- Si se publicaron desde un chat (Free, Pro, Max, Ultra), cualquiera con el link los ve y usa sin cuenta; se le pide registrarse solo para lo que usa Claude, que cuenta en su propio límite (E31).
- Despublicar es definitivo y borra el almacenamiento personal y compartido (E31). En Team y Enterprise, un link de "Share & copy link" no abre para gente de afuera.

## Señales en el código

| Señal | Qué es |
|---|---|
| `window.claude.complete(...)` | Llamada a Claude de la API legacy |
| `window.storage.get`, `.set`, `.delete`, `.list` | Almacenamiento legacy |
| Un segundo argumento booleano en esas llamadas | La marca de compartido (`true`) o personal (`false`) |
| Claves como `todos:todo_1` | Convención de la v1 para simular tablas |
| Componente React sin documento HTML, salido de un chat | Formato habitual de los artifacts de chat |
| Ausencia de `claude.use(` | No usa el contrato actual |

Si una página mezcla `window.claude.complete` o `window.storage` con `claude.use()`, es una migración a medio hacer: termínala, no sumes más código legacy.

## Cómo funcionaban, según la v1

Lo que sigue viene de las skills de la v1 (`complete-basics`, `complete-multi-turn`, `artifacts-storage-shared`, `storage-hierarchy`), que se marcaron como borradores sin verificar (E39). Sirve para leer código viejo, no como especificación.

- `window.claude.complete(prompt)`: un texto entra, un texto sale. Sin herramientas, sin red, sin archivos. Sin memoria: el historial viajaba serializado dentro del prompt.
- Sin streaming, sin cancelación, sin niveles de modelo, sin errores con código: un fallo llegaba como excepción genérica.
- `window.storage`: clave y valor de texto. Límites citados por la v1: 5 MB por valor y claves de menos de 200 caracteres (E18, sin fuente). Último que escribe gana; sin reglas de acceso más allá de compartido o personal.
- La forma exacta de lo que devuelve `get` no está verificada: la v1 lo trata como texto plano. Al migrar, mira cómo lo usa el código existente en lugar de suponer.

## Riesgos que tenía y que conviene no heredar

- Datos compartidos sin reglas: cualquiera que abría el artifact podía sobrescribir la lista entera.
- JSON parseado sin validar.
- Prompts que mezclaban instrucción y texto del usuario sin delimitar.
- Datos inventados presentados como reales (el patrón "complete como API").
