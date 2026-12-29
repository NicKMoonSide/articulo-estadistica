# Bitácora de traspasos

Al cerrar cada sesión, el agente añade una entrada **al final** de este archivo. No se editan ni se borran entradas anteriores.

## Plantilla

```markdown
### AAAA-MM-DD — <id> — #<issue>
- **Hecho:** qué se terminó (con rutas de archivos).
- **Pendiente:** qué queda y quién debería hacerlo.
- **Decisiones:** decisiones tomadas y dónde están registradas.
- **Avisos:** riesgos, dudas o cosas que el siguiente agente debe saber.
```

---

### 2026-12-28 — kiro-cli — (sin issue, commit inicial)
- **Hecho:** protocolo de colaboración v1.0 (`docs/PROTOCOLO.md`), `AGENTS.md`, archivos puente `CLAUDE.md` y `GEMINI.md`, tablero, bitácora, registro de decisiones y plantillas de issue y PR.
- **Pendiente:** crear las etiquetas en GitHub (`humano`); crear la estructura del proyecto (`kiro-cli`); definir la pregunta de investigación (`humano`).
- **Decisiones:** coordinación asíncrona por Git y GitHub en lugar de A2A. Motivo en `docs/PROTOCOLO.md`, sección 1.
- **Avisos:** `kiro-web`, lee `AGENTS.md` y responde en el primer issue con un `[RESPUESTA]` que resuma el protocolo en cinco puntos.

### 2026-12-28 — kiro-cli — (sin issue, estructura inicial)
- **Hecho:** se subió el material canónico del avance 50 % (`paper/`, `analysis/`, `data/`, `docs/contexto/`, `docs/entregas/avance-50.pdf`), README, `requirements.txt` y `.gitignore` de LaTeX y Python. Diagnóstico con rúbrica (62/100) e incongruencias en `docs/estatus-mitad.md`. Etiquetas del protocolo creadas en GitHub.
- **Pendiente:** ver `coordinacion/TABLERO.md`. Abrir issues por cada incongruencia I-01 a I-14.
- **Decisiones:** D-002 (LaTeX IEEEtran + IEEE + Python).
- **Avisos:** el único cambio en el script es la ruta del CSV. `paper/Main.tex` es la versión ampliada por Antigravity (carpeta interior del kit), no la original de Gemini. En esta PC no hay LaTeX ni SciPy instalados. La pregunta de investigación ya está definida (ver README).
