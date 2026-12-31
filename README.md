# Evaluación estadística de la aleatoriedad en máquinas tragamonedas perimetrales

Artículo de investigación formativa de la materia de Estadística, carrera de Ingeniería de Software, Escuela Superior Politécnica de Chimborazo (ESPOCH). Se redacta en formato de conferencia IEEE con citas IEEE.

**Pregunta:** ¿las frecuencias de parada de una máquina de frutas de 24 casillas (a las 13h00 y a las 16h00) y de una app que la simula se ajustan a la distribución uniforme que sugiere el tablero?

**Método:** prueba de bondad de ajuste Chi-cuadrado con $k = 11$ categorías, $\nu = 10$, $\alpha = 0{,}05$ y valor crítico 18,307, y prueba de homogeneidad entre sistemas. Dos muestras de 240 giros: máquina física y simulador (decisión D-004).

**Autores:** Melanie Miranda, Fredy Cárdenas, Jaqueline Veloz.

**Estado:** artículo completo (8 páginas, 22 referencias), en `docs/entregas/articulo-final.pdf`. Avance del 50 % en `docs/entregas/avance-50.pdf`. Evaluación con la rúbrica: 86/100 (ver `docs/estatus-mitad.md`).

> Si eres un agente de IA, lee primero [`AGENTS.md`](AGENTS.md) y [`docs/PROTOCOLO.md`](docs/PROTOCOLO.md).

## Estructura

```text
.
├── AGENTS.md, CLAUDE.md, GEMINI.md   Instrucciones para agentes de IA
├── analysis/                         Scripts reproducibles (R principal; Python equivalente)
├── coordinacion/                     Tablero de tareas y bitácora de traspasos
├── data/
│   ├── raw/                          Datos originales de campo (NO se suben a GitHub)
│   ├── processed/                    Datos limpios generados por scripts
│   ├── conteos.csv                   Conteos de campo (240 físicos y 240 simulados)
│   └── mapa_tablero.csv              Mapa verificado de las 24 casillas
├── docs/
│   ├── PROTOCOLO.md                  Protocolo de colaboración entre agentes
│   ├── DECISIONES.md                 Registro de decisiones metodológicas
│   ├── estatus-mitad.md              Diagnóstico del avance al 50 %
│   ├── contexto/                     Memoria del proyecto, chat con Gemini, parámetros fijos
│   └── entregas/                     PDF entregados
├── figures/                          Gráficos generados por los scripts
└── paper/
    ├── Main.tex                      Documento principal (IEEEtran)
    ├── Cite_IEEE.bib                 Referencias
    ├── IEEEtran.cls                  Clase oficial entregada por el docente (no modificar)
    └── PICTURE/                      Fotografías de las máquinas y de la app
```

## Instalar dependencias

**Análisis (R 4.6.2):** `winget install RProject.R`. Solo usa R base.

**Verificación y figura del tablero (Python 3.15):**

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

**Documento (LaTeX):** una distribución con `pdflatex` y `bibtex`, por ejemplo [MiKTeX](https://miktex.org/) con la instalación automática de paquetes activada (así instala `IEEEtran.bst`, `subfigure` y `cite`). También se puede subir la carpeta `paper/` a Overleaf.

## Reproducir el análisis

1. Los conteos están en `data/conteos.csv`. Cada columna de observadas debe sumar 240 (el script lo comprueba).
2. Ejecutar el análisis en **R** (no necesita paquetes extra):

```powershell
Rscript analysis\analisis_chi2.R
```

La versión en Python produce exactamente las mismas cifras y sirve de verificación cruzada:

```powershell
.\.venv\Scripts\python analysis\analisis_chi2.py
```

Para la figura del tablero y la comprobación del mapa: `.\.venv\Scripts\python analysis\esquema_tablero.py`.

El script principal calcula la bondad de ajuste de cada sistema, la homogeneidad, los residuos, la potencia y el bono del Diamante. Escribe `figures/resultados.tex` (las cifras que usa `Main.tex` como macros `\res...`) y las figuras en PDF. Después se recompila el PDF.


## Compilar el PDF

```powershell
cd paper
pdflatex -interaction=nonstopmode Main.tex
bibtex Main
pdflatex -interaction=nonstopmode Main.tex
pdflatex -interaction=nonstopmode Main.tex
```

Comprueba en `Main.blg` que diga `The style file: IEEEtran.bst`. Si dice `ieeetr.bst`, falta el paquete `ieeetran`.

## Reglas básicas

- No subir datos de campo crudos, videos ni datos personales (`data/raw/` está excluido).
- Cada número del artículo debe salir de un script de `analysis/`.
- No inventar referencias. Toda entrada nueva del `.bib` lleva DOI o URL verificada.
