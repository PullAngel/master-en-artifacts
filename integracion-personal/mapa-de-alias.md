# Mapa de alias A–H (integración personal)

Capa personal, fuera de las skills públicas. Traduce los códigos de `indice-biblioteca.md` del segundo cerebro del autor a los nombres de skill de la v1. El destino en la v2 de cada nombre está en `skills/moa-orquestador/references/mapa-v1-v2.md`; esta tabla no lo repite.

Ninguna skill pública lee este archivo ni depende de los códigos.

| Código | Skill v1 |
|---|---|
| A1 | `complete-basics` |
| A2 | `complete-structured-output` |
| A3 | `complete-multi-turn` |
| A4 | `complete-pipeline` |
| A5 | `complete-como-api` |
| B1–B2 | `artifacts-storage-shared` |
| B3 | `storage-hierarchy` |
| C1–C2 | `artifacts-versioning` |
| D1 | `csp-allowed-hosts` |
| D2 | `csp-blocked-apis` |
| D3 | `csp-form-handling` |
| D4 | `csp-carousel-native` |
| D5 | `csp-hash-routing` |
| D6 | `csp-dialogs` |
| E1 | `search-meta` |
| E2 | `thumbnail` |
| E3 | `files-datasets` |
| E4 | `publish-files-vs-version` |
| F1 | `guide-before-new` |
| F2 | `capabilities-check` |
| G1 | `redteam-surface-map` |
| G2 | `redteam-injection-test` |
| G3 | `redteam-boundary-test` |
| G4 | `redteam-storage-channel` |
| H1 | `mise-artifact-chef` |
| H2 | `cvflow-haiku-pipeline` |

## Skills fusionadas

| Skill v1 | Códigos que integra |
|---|---|
| `artifacts-complete-hardening` | A1–A4 |
| `artifacts-csp-design` | D1–D6 |

## Nota sobre B1–B2

En `indice-biblioteca.md`, B1–B2 figuran integrados tanto en `artifacts-versioning` como en `artifacts-storage-shared`. Por el contenido (almacenamiento con `window.storage`), parecen corresponder solo a `artifacts-storage-shared`. Conviene aclararlo en el índice cuando lo actualices.
