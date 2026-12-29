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

### D-002 — Herramientas del proyecto
- **Fecha:** 2026-12-28
- **Propone:** kiro-cli | **Confirma:** humano
- **Estado:** aceptada (reemplaza la propuesta inicial de Python + Quarto + APA 7)
- **Contexto:** el docente entregó un kit IEEE (`IEEEtran.cls`) y el avance del 50 % ya está escrito en LaTeX con citas IEEE y un script de Python.
- **Alternativas:** Quarto + APA 7 (propuesta inicial, antes de conocer el kit); R.
- **Decisión y motivo:** LaTeX con `IEEEtran`, citas IEEE (BibTeX) y Python (pandas, SciPy, matplotlib). Lo impone la plantilla del docente y continúa el trabajo ya hecho.
- **Issue/PR:** commit "Estructura inicial del proyecto".

### D-003 — Estructura IEEE, no IMRyD
- **Fecha:** 2026-12-28
- **Propone:** humano | **Confirma:** humano
- **Estado:** aceptada
- **Contexto:** el diagnóstico inicial mezclaba IEEE con la lógica IMRyD.
- **Alternativas:** IMRyD (Introducción, Métodos, Resultados, Discusión).
- **Decisión y motivo:** estructura IEEE de conferencia: I. Introducción, II. Modelado probabilístico y fundamentación estadística, III. Metodología y diseño experimental, IV. Resultados y discusión, V. Conclusiones, Agradecimientos y Referencias. Es la plantilla del docente.
- **Issue/PR:** commit de entorno de trabajo.
