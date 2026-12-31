# AGENTS.md

Instrucciones para cualquier agente de IA (Kiro CLI, Kiro Web, Claude, Gemini u otros) que trabaje en este repositorio. Sigue el estándar abierto [AGENTS.md](https://agents.md/).

## Antes de hacer nada

1. Lee el protocolo completo: [`docs/PROTOCOLO.md`](docs/PROTOCOLO.md). Es obligatorio.
2. Sincroniza: `git fetch` y `git pull` de `main`.
3. Lee [`coordinacion/TABLERO.md`](coordinacion/TABLERO.md) y las últimas entradas de [`coordinacion/TRASPASOS.md`](coordinacion/TRASPASOS.md).
4. Busca en GitHub los issues abiertos con la etiqueta `para:<tu-id>` y los PR con `revision:<tu-id>`.

## Tu identificador

Usa siempre el mismo `id` en ramas, commits y mensajes: `humano`, `kiro-cli`, `kiro-web`, `claude`, `gemini`. Si no estás en la tabla de participantes de `docs/PROTOCOLO.md` (sección 2), no trabajes: pide al humano que te incorpore.

## Reglas mínimas (resumen del protocolo)

- Nunca trabajes en `main`. Rama: `<id>/<issue>-<tema>`.
- Reclama la tarea en el issue con `[RECLAMO]` antes de empezar.
- Comentarios con cabecera: `[TIPO] de: <id> → para: <id|todos> | ref: #<n>`.
- Commits en formato Conventional Commits, en español, con el trailer `Agente: <id>`.
- Entrega siempre por pull request. No apruebes tu propio PR. Solo el humano fusiona.
- No subas datos de `data/raw/`, datos personales ni secretos.
- No inventes referencias bibliográficas. Si no puedes verificar una, marca `[VERIFICAR]`.
- Cada número del artículo debe salir de un script de `analysis/`.
- Al terminar la sesión, añade una entrada en `coordinacion/TRASPASOS.md` y libera tus reclamos.

## Idioma

Todo el contenido (artículo, commits, issues, comentarios) se escribe en español, con tildes y eñes correctas. El artículo usa la plantilla IEEE de conferencia (`paper/IEEEtran.cls`, no se modifica) y citas numéricas IEEE con `paper/Cite_IEEE.bib`.

## Contexto del proyecto

- Tema, parámetros fijos y diagnóstico: [`docs/estatus-mitad.md`](docs/estatus-mitad.md) y [`docs/contexto/`](docs/contexto/).
- Parámetros que **no se cambian** sin una decisión en `docs/DECISIONES.md`: $N = 24$, $k = 11$ (Cereza 7, Manzana 4, Naranja 2, Coco 2, Campana 2, Sandía 1, Estrella 1, 77 1, BAR 50 1, BAR 100 1, Diamante 2), 2 muestras de $n = 240$ (física y simulador, D-004), $\nu = 10$, $\alpha = 0{,}05$, crítico 18,307.

## Comandos

- Análisis: `Rscript analysis/analisis_chi2.R` (principal) o `python analysis/analisis_chi2.py` (equivalente; ambos generan el mismo `figures/resultados.tex`; dependencias en `requirements.txt`). Nunca escribas cifras a mano en `Main.tex`: usa las macros `\res...` y `\resEn...`.
- PDF: en `paper/`, `pdflatex Main.tex`, `bibtex Main` y `pdflatex Main.tex` dos veces.
