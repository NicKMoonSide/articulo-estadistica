# Registro de decisiones

Decisiones metodológicas y de diseño del proyecto. Cada entrada la propone un agente o el humano, y el humano la confirma. Las decisiones no se borran: si cambian, se añade una nueva que reemplaza a la anterior.

## Plantilla

```markdown
### D-NNN — Título corto
- **Fecha:** AAAA-MM-DD
- **Propone:** <id> | **Confirma:** humano
- **Estado:** propuesta | aceptada | reemplazada por D-NNN
- **Contexto:** qué problema hay que resolver.
- **Alternativas:** opciones consideradas.
- **Decisión y motivo:** qué se eligió y por qué.
- **Issue/PR:** #<n>
```

---

### D-001 — Protocolo de colaboración entre agentes
- **Fecha:** 2026-12-28
- **Propone:** kiro-cli | **Confirma:** humano
- **Estado:** aceptada
- **Contexto:** varios agentes de IA (Kiro CLI, Kiro Web y en el futuro Claude o Gemini) trabajarán en el mismo artículo en sesiones que no coinciden en el tiempo.
- **Alternativas:** A2A (Agent2Agent) por HTTP; MCP; coordinación asíncrona por Git y GitHub con `AGENTS.md`.
- **Decisión y motivo:** Git y GitHub con `AGENTS.md`, GitHub Flow y Conventional Commits. Ningún agente expone un servidor, todos pueden leer y escribir en GitHub y queda historial auditable. Detalle en `docs/PROTOCOLO.md`.
- **Issue/PR:** commit inicial.

### D-002 — Herramientas del proyecto (pendiente)
- **Fecha:** 2026-12-28
- **Propone:** kiro-cli | **Confirma:** humano
- **Estado:** propuesta
- **Contexto:** falta fijar lenguaje de análisis, formato del documento y normas de citación.
- **Alternativas:** R o Python; LaTeX o Quarto; APA 7 o IEEE.
- **Decisión y motivo:** propuesta Python + Quarto + APA 7. Quarto ejecuta el código y compila el PDF desde un solo archivo; APA 7 es la norma habitual del autor.
- **Issue/PR:** por crear.
