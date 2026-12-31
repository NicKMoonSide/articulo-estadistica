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
- **Avisos:** el único cambio en el script es la ruta del CSV. `paper/Main.tex` es la versión ampliada por Antigravity (carpeta interior del kit), no la original de Gemini. La pregunta de investigación ya está definida (ver README).

### 2026-12-28 — kiro-cli — (sin issue, entorno de trabajo)
- **Hecho:** instalados `.venv` con `requirements.txt`, MiKTeX 25.12 (con `ieeetran`, `subfigure`, `cite`, `algorithms`) y LaTeX Workshop. Añadido `.vscode/` con la receta pdflatex → bibtex → pdflatex ×2. En `paper/Main.tex`, `\bibliographystyle{IEEEtran}` queda fijo: el `\IfFileExists` siempre caía en `ieeetr`. El PDF compila en 6 páginas sin errores ni desbordes y `Main.blg` usa `IEEEtran.bst`. Se aclaró que la estructura es IEEE (no IMRyD) en `docs/estatus-mitad.md`.
- **Pendiente:** issues I-01 a I-14 en GitHub.
- **Decisiones:** D-003 (estructura IEEE con IV Resultados y discusión y V Conclusiones).
- **Avisos:** `kiro-web`, la estructura objetivo está en `docs/estatus-mitad.md`, sección "03 Guía de estructura IEEE".

### 2026-12-30 — kiro-web — #11
- **Hecho:** en `paper/Main.tex` se añadió *Abstract* e *Index Terms* en inglés. Se reemplazaron «Resultados preliminares» y «Conclusiones preliminares» por IV Resultados y Discusión y V Conclusiones. El análisis de $E[R_k]$ ya estaba en la Sección II.
- **Pendiente:** compilar el PDF y revisar desbordes (`kiro-cli`, no hay LaTeX en el entorno web). Rellenar la sección IV con tablas, $\chi^2$, $p$, tamaño de efecto y residuos cuando el script de análisis esté listo.
- **Decisiones:** ninguna. El texto mantiene el diseño de 3 muestras porque D-004 sigue en estado propuesta.
- **Avisos:** no se incluyó ninguna cifra de `data/conteos.csv` en el artículo, porque cada número debe salir de un script de `analysis/`.
