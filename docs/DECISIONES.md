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

### D-004 — Diseño con dos muestras (se quita el horario)
- **Fecha:** 2026-12-30
- **Propone:** humano | **Confirma:** humano (2026-12-31)
- **Estado:** confirmada (2026-12-31)
- **Contexto:** los datos de campo traen una sola columna física (240 giros) y una del simulador (240). Según `Recursos/Informacion sobre los tiros/Info.txt`, la variable de las 13h00 y las 16h00 sale de la investigación.
- **Alternativas:** mantener 3 muestras (13h00, 16h00, simulador; 720 giros).
- **Decisión y motivo:** 2 muestras, física y simulador (480 giros). Pruebas: bondad de ajuste en cada una (gl = 10) y homogeneidad 2 × 11 (gl = 10). Reemplaza el diseño de 3 muestras de `INSTRUCCIONES_PROYECTO.md`.
- **Issue/PR:** commit de datos de campo; confirmada y cierra #9 (PR de kiro-web)

### D-005 — Sin prueba de rachas: el análisis se centra en la distribución
- **Fecha:** 2026-12-31
- **Propone:** humano | **Confirma:** humano
- **Estado:** aceptada
- **Contexto:** los datos de campo (`Recursos/Informacion sobre los tiros`) solo tienen conteos acumulados por categoría; no hay secuencia de giros, así que no se pueden aplicar rachas ni transiciones.
- **Alternativas:** repetir el trabajo de campo registrando giro a giro (scripts preparados en el PR #18 y luego retirados).
- **Decisión y motivo:** el artículo se centra en la distribución de probabilidad de las paradas (bondad de ajuste y homogeneidad). La independencia se declara como supuesto no verificado en Metodología y Limitaciones. Se retiran `analysis/independencia.py`, su prueba y la plantilla giro a giro.
- **Issue/PR:** #7, #18.

### D-006 — El análisis principal pasa a R
- **Fecha:** 2026-12-31
- **Propone:** humano | **Confirma:** humano
- **Estado:** aceptada
- **Contexto:** la consigna permite trabajar en R; el análisis estaba en Python.
- **Alternativas:** mantener solo Python.
- **Decisión y motivo:** `analysis/analisis_chi2.R` (R 4.6.2, solo R base) es el análisis principal y genera las figuras del artículo. `analisis_chi2.py` se conserva como verificación: ambos producen las mismas 180 macros y la misma Tabla II. `esquema_tablero.py` sigue en Python porque solo dibuja la figura del tablero.
- **Issue/PR:** rama `kiro-cli/analisis-en-r`.

