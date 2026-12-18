# Trucos probados

Solo entran trucos con evidencia de confianza alta o media en el registro. Lo que se vio una vez sin separar la causa, o no se corrió, queda en `evidencia/registro.md` del repositorio y no acá. Cada fila dice cuándo se probó y qué versión de la documentación del contrato estaba vigente ese día: si la sesión sirve otra, comprobalo antes de confiar.

| Truco | Cuándo sirve | Probado | Documentación vigente | Evidencia |
|---|---|---|---|---|
| Publicar la página nueva sin capacidades y declarar después | Siempre que la página use `db`, `sample`, `user` u otra capacidad | 2026-12-16 y 2026-12-18 | 0.2.110 y 0.2.111 | E21, E151, E157 |
| Tomar como base la versión que devolvió la declaración | Republicar justo después de declarar | 2026-12-16 | 0.2.110 | E48 |
| Dibujar antes de esperar a `claude.use()` | Toda página con capacidades: el tiempo de `use()` cambia por superficie y por carga | 2026-12-18 | 0.2.111 | E131, E138 |
| Preguntar con `room.canSendToClaudeSession()` antes de ofrecer el envío | Páginas que mandan algo a la conversación de Claude de quien mira | 2026-12-18 | 0.2.111 | E135, E141, E144 |
| Un documento de `db` por corrida (nombre con la fecha) | Registros o resultados que no se tienen que pisar entre visitas | 2026-12-18 | 0.2.111 | E140, E143 |
