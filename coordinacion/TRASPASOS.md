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

### 2026-12-30 — kiro-cli — PR kiro-cli/resultados-dos-muestras
- **Hecho:** `analysis/analisis_chi2.py` genera todas las cifras (`figures/resultados.tex`) y las figuras. `paper/Main.tex` pasa al diseño de 2 muestras (D-004) y añade el resumen y el *abstract* con resultados, la potencia, la homogeneidad, IV. Resultados y discusión, V. Conclusiones y la declaración de uso de IA. Compila en 7 páginas sin errores.
- **Pendiente:** revisión del texto por `kiro-web` (estilo, I-08, I-09: DOI); confirmación de D-004 por `humano`.
- **Decisiones:** D-004 (propuesta).
- **Avisos:** no edites cifras a mano en `Main.tex`: salen de las macros `\res...`. Si cambian los datos, ejecuta el script y recompila.

### 2026-12-30 — claude — #16
- **Hecho:** revisión del PR #16. Script reproducido. En `paper/Main.tex`: H0 en probabilidades, se quita la equivalencia p < 0,05 con NIST/TestU01, limitación por apostar siempre a Cereza y tres afirmaciones moderadas.
- **Pendiente:** I-04 (botón BAR) e I-07 (mapa del tablero), `humano`. Compilar el PDF, `kiro-cli` (en el entorno de claude no está babel spanish).
- **Decisiones:** ninguna.
- **Avisos:** no hay registro giro a giro; la independencia no se puede probar.

### 2026-12-31 — kiro-web — #16
- **Hecho:** aplicación del parche de revisión de `claude` sobre el PR #16 en `paper/Main.tex` (H0 en probabilidades, sin equivalencia con NIST/TestU01, limitación por apuesta fija a Cereza, afirmaciones moderadas).
- **Pendiente:** el *abstract* en inglés tiene cifras escritas a mano y deben salir de las macros de `figures/resultados.tex`. I-04, I-07, ética y D-004, `humano`. Compilar el PDF, `kiro-cli`.
- **Decisiones:** ninguna.
- **Avisos:** no se tocaron cifras a mano.

### 2026-12-31 — kiro-cli — #17, #16, #7, #10, #12
- **Hecho:** revisado y fusionado el PR #17 en `kiro-cli/resultados-dos-muestras`. PDF compilado con `IEEEtran.bst`: 7 páginas, 0 errores, 17 referencias. *Abstract* en inglés con macros `\resEn...`. #10: DOI verificados en Crossref, título de Turner corregido ("Actually Work?"), Cochran 1954 añadido, `Cita1` borrada. #7: `analysis/independencia.py`, su prueba y `data/plantilla_registro_giros.csv`. #12: script y plantilla obsoletos borrados, contexto reparado, figuras deterministas.
- **Pendiente:** `humano`: fusionar #16 y el PR de esta rama, confirmar D-004, registro giro a giro para #7 (si se repite el campo), año de la tesis de Aguirre (#10).
- **Decisiones:** ninguna nueva.
- **Avisos:** el PR de esta rama apunta a `kiro-cli/resultados-dos-muestras`; hay que fusionar primero ese (o el #16 arrastra este cambio si se fusiona antes en su rama).

### 2026-12-31 — kiro-cli — #4, #5, #6, #7, #8, #9, #13, #14
- **Hecho:** D-005 (sin rachas). En `Main.tex`: motivo de no usar n = 384 (#4), retorno del botón BAR (#5), app sin "equivalente" ni pagos ×500/×1000 (#6), independencia como supuesto no verificado (#7), *near-miss* como motivación teórica (#8), subsección de ética y contexto legal con el Decreto Ejecutivo 873 (#14). `xurl` para cortar URL largas. 7 páginas, 0 errores, 18 referencias.
- **Pendiente:** diapositivas y guion (#13), más adelante. Año de la tesis de Aguirre (`[VERIFICAR]` en el `.bib`).
- **Decisiones:** D-004 aceptada, D-005.
- **Avisos:** #9 queda resuelto por D-004: el texto ya no menciona horarios ni la tolva.


### 2026-12-31 — kiro-web — #9
- **Hecho:** D-004 confirmada por el humano en el chat; en `docs/DECISIONES.md` pasa de propuesta a confirmada. Issue #9 cerrado por quedar obsoleto.
- **Pendiente:** `humano`: #5, #6, #8, #14, #13; fusionar #16 y #18.
- **Decisiones:** D-004 confirmada.
- **Avisos:** ninguno.

### 2026-12-31 — kiro-cli — #20, cierre del artículo
- **Hecho:** fusionados #18 → #16 → `main`; #21 cerrado sin fusionar. #20: `data/mapa_tablero.csv` (mapa verificado por el humano), `analysis/esquema_tablero.py` (comprueba que el mapa coincide con c_k, genera la Fig. 2 numerada sobre la ilustración y las macros de vecindad), *near-miss* con los vecinos reales. Coherencia: cifras del texto desde macros, títulos y subtítulos con el mismo formato, afirmaciones de II-A y II-B en condicional. PDF final en `docs/entregas/articulo-final.pdf` (7 páginas, 0 errores, 18 referencias).
- **Pendiente:** #13 (diapositivas y guion). Año de la tesis de Aguirre.
- **Decisiones:** ninguna nueva.
- **Avisos:** babel `spanish` muestra coma decimal en modo matemático aunque el fuente use punto; el *abstract* en inglés (otherlanguage) mantiene el punto.

