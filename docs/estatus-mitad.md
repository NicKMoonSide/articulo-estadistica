# Estatus a mitad del artículo (avance 50 %)

---

> Documento generado con `tools/exportar_estatus.py` a partir de las notas atómicas de la bóveda Obsidian `Articulo_Estadistica/Estatus Mitad`. Los nombres entre «» son notas de la bóveda y corresponden a las secciones de este documento. Fecha: 2026-12-28. Autor: kiro-cli.

---

> [!summary] TL;DR
> El avance entregado tiene una base teórica sólida (modelo de 11 categorías, 16 referencias verificadas, criterio de decisión correcto). Según la rúbrica obtiene **62/100** (cambios mayores), lo esperable a mitad de camino. Lo más urgente: no afirmar "manipulación" al rechazar H0, añadir la prueba de homogeneidad entre escenarios, justificar el tamaño de muestra con potencia y verificar el mapa real del tablero antes de recoger datos.

---

## 01 Contexto del artículo

> [!summary] TL;DR
> Investigación formativa de Estadística (Ingeniería de Software, ESPOCH). Se entregó un avance del 50 % en formato de conferencia IEEE. El tema es la auditoría de caja negra de la aleatoriedad de las "máquinas de frutas" (pikachus) y de una app que las simula.

### Ficha
| Campo | Valor |
|---|---|
| Título actual | *Evaluación Estadística de la Aleatoriedad en Máquinas Tragamonedas Perimetrales y Simuladores Digitales Mediante la Prueba de Bondad de Ajuste Chi-Cuadrado* |
| Institución | Escuela Superior Politécnica de Chimborazo (ESPOCH), Facultad de Informática y Electrónica |
| Carrera / materia | Ingeniería de Software / Estadística |
| Etapa | Avance al 50 % entregado (PDF de 6 páginas, Grupo 11) |
| Formato | Conferencia IEEE a dos columnas (`IEEEtran.cls` v1.8b, entregado por el docente) |
| Citación | IEEE numérica (no APA) |
| Idioma | Español |

### Autores
| Orden | Autor | Código |
|---|---|---|
| 1 | Melanie Miranda | 7702 |
| 2 | Fredy Cárdenas | 7650 |
| 3 | Jaqueline Veloz | 7421 |

### Objeto de estudio
- Máquinas recreativas de **circuito perimetral de 24 casillas LED** (modelos fotografiados: CR7, Futurama, Chicken Little) con botonera de 9 figuras.
- Una **app simuladora** del mismo tablero.
- Idea central: el tablero sugiere que cada casilla tiene probabilidad 1/24, pero la parada la decide un microcontrolador con un PRNG que puede usar pesos ocultos.

### Cómo se llegó aquí
```mermaid
timeline
    title Historia del proyecto
    09 nov 2026 : Chat con Gemini, 3 temas propuestos, se elige Chi-cuadrado
    10 nov 2026 : Antigravity amplía Main.tex, 8 fuentes nuevas con DOI, compila el PDF
    11 nov 2026 : Kit v2 con BAR 50 y BAR 100 separados (k = 11, gl = 10)
    28 dic 2026 : Se crea el repo en GitHub y esta bóveda para continuar
```

Relacionado: «02 Pregunta objetivo e hipótesis», «08 Inventario de recursos».

---

## 02 Pregunta, objetivo e hipótesis

### Pregunta de investigación
¿Las frecuencias de parada de una máquina tragamonedas perimetral de 24 casillas (a dos horas del día) y de una app simuladora se ajustan a la distribución uniforme que sugiere la geometría del tablero?

### Objetivo (según `Main.tex`)
Formular y ejecutar una auditoría estadística de caja negra con la prueba de bondad de ajuste Chi-cuadrado, para contrastar la uniformidad del tablero ($N = 24$, $k = 11$) en tres escenarios: máquina física a las 13h00, máquina física a las 16h00 y app simuladora.

### Hipótesis (para cada escenario)
- **H0:** la máquina sigue la distribución uniforme del tablero: $P(F_k) = c_k/24$.
- **H1:** al menos una categoría tiene una probabilidad distinta de $c_k/24$.

> [!warning] Matiz importante
> Rechazar H0 indica que la distribución **no es uniforme**. No prueba por sí solo "manipulación intencional". Ver «I-01 Afirmación causal excesiva».

### Preguntas que el diseño promete responder, pero hoy no responde
| Pregunta | Qué haría falta | Nota |
|---|---|---|
| ¿Cambia la máquina según la hora? | Prueba de homogeneidad 13h00 vs. 16h00 | «I-02 Falta prueba de homogeneidad» |
| ¿La app se comporta como la máquina física? | Prueba de homogeneidad física vs. app | «I-02 Falta prueba de homogeneidad» |
| ¿Hay *near-miss* inducido? | Registrar la casilla exacta (1-24), no solo la figura | «I-07 Near-miss sin mapa verificado» |

---

## 03 Guía de estructura IEEE

> [!summary] TL;DR
> El artículo sigue la **estructura IEEE de conferencia** (`IEEEtran.cls` del docente) con citas numéricas IEEE. **No se usa IMRyD.** En IEEE el marco teórico tiene sección propia y lleva las fórmulas, y Resultados y Discusión pueden ir juntos o separados.

### Diferencias con IMRyD (por qué no lo usamos)
| Criterio | IMRyD | IEEE (el que seguimos) |
|---|---|---|
| Secciones | Introducción, Métodos, Resultados, Discusión, Conclusiones | Secciones numeradas con romanos; incluye marco teórico propio |
| Fórmulas | En Métodos | En el marco teórico (Sección II) |
| Citas | Según la revista (APA, Vancouver) | Numéricas `[1]` en orden de aparición |
| Inicio | Resumen | Resumen + *Abstract* + palabras clave / *Index Terms* |

### Estructura objetivo del artículo final
```mermaid
flowchart TD
    A[Título + autores IEEE] --> B[Resumen + Abstract + Palabras clave / Index Terms]
    B --> I[I. Introducción<br/>problema, estado del arte, objetivo]
    I --> II[II. Modelado probabilístico y fundamentación estadística<br/>tablero, E R, Diamante, hipótesis, chi-cuadrado]
    II --> III[III. Metodología y diseño experimental<br/>muestra, potencia, protocolo, software]
    III --> IV[IV. Resultados y discusión<br/>tablas, chi2, gl, p, efecto, residuos, interpretación, limitaciones]
    IV --> V[V. Conclusiones]
    V --> AG[Agradecimientos + declaración de uso de IA]
    AG --> R[Referencias IEEE]
```

Las secciones I, II y III ya existen en `Main.tex` con estos nombres. La IV y la V reemplazan a "Resultados preliminares" y "Conclusiones preliminares". Si el docente prefiere Resultados y Discusión separados, se divide la IV en dos.

### Estado actual frente a esa estructura
| Sección | Estado en el avance |
|---|---|
| Resumen | ✅ en español. ❌ falta *Abstract* en inglés |
| I. Introducción + Estado del arte | ✅ completa |
| II. Modelado probabilístico | ✅ completa |
| III. Metodología | 🟡 falta protocolo de registro, potencia, identificación de máquina y app |
| IV. Resultados y discusión | 🟡 solo análisis teórico de $E[R_k]$ y regla de decisión. No hay discusión |
| V. Conclusiones | 🟡 repiten el diseño, no son hallazgos |
| Referencias | ✅ 16 citadas. 🟡 estilo compilado con `ieeetr.bst` en lugar de `IEEEtran.bst` |

Ver también «09 Qué está hecho» y «10 Qué falta».

---

## 04 Modelo del tablero (24 casillas, 11 categorías)

> [!summary] TL;DR
> 24 casillas agrupadas en 11 categorías. BAR 50 y BAR 100 se separan porque pagan distinto. Bajo uniformidad, 6 de las 10 apuestas devuelven más de lo apostado, lo que sugiere que el firmware usa pesos. Los parámetros están fijados en `INSTRUCCIONES_PROYECTO.md` como "no alterar".

| # | Categoría | $c_k$ | $P(F_k)$ | $E_k$ (n = 240) | Pago $M_k$ | $E[R_k]$ |
|---|---|---|---|---|---|---|
| 1 | Cereza | 7 | 29,17 % | 70 | ×2 | 0,58 |
| 2 | Manzana | 4 | 16,67 % | 40 | ×5 | 0,83 |
| 3 | Naranja | 2 | 8,33 % | 20 | ×10 | 0,83 |
| 4 | Coco | 2 | 8,33 % | 20 | ×15 | **1,25** |
| 5 | Campana | 2 | 8,33 % | 20 | ×20 | **1,67** |
| 6 | Sandía | 1 | 4,17 % | 10 | ×20 | 0,83 |
| 7 | Estrella | 1 | 4,17 % | 10 | ×30 | **1,25** |
| 8 | 77 | 1 | 4,17 % | 10 | ×40 | **1,67** |
| 9 | BAR 50 | 1 | 4,17 % | 10 | ×50 | **2,08** |
| 10 | BAR 100 | 1 | 4,17 % | 10 | ×100 | **4,17** |
| 11 | Diamante / Once More | 2 | 8,33 % | 20 | giro extra | — |
| | **Total** | **24** | **100 %** | **240** | | |

Comprobado: $\sum c_k = 24$ y $\sum E_k = 240$.

```mermaid
xychart-beta
    title "Retorno esperado bajo uniformidad (%)"
    x-axis ["Cereza","Manzana","Naranja","Sandía","Coco","Estrella","Campana","77","BAR50","BAR100"]
    y-axis "E[R] %" 0 --> 450
    bar [58.3, 83.3, 83.3, 83.3, 125, 125, 166.7, 166.7, 208.3, 416.7]
    line [100, 100, 100, 100, 100, 100, 100, 100, 100, 100]
```

### Diamante (evento compuesto)
Solo se cuenta la **parada primaria**. Las luces del giro extra no entran en el conteo, para mantener $n$ fijo y los giros independientes. Las frutas del bono pueden reportarse aparte como dato descriptivo.

### Pendiente de verificar en la máquina real
- La posición de cada casilla en el perímetro (hace falta un diagrama 1-24). Ver «I-07 Near-miss sin mapa verificado».
- Si BAR 50 y BAR 100 comparten botón, el retorno de la apuesta "BAR" es distinto. Ver «I-04 BAR 50 y BAR 100 comparten botón».
- La tabla de pagos de la app (el texto menciona ×500 y ×1000). Ver «I-05 La app no es equivalente».

---

## 05 Diseño experimental y muestreo

> [!summary] TL;DR
> Tres muestras de 240 giros (720 en total): máquina física a las 13h00, la misma máquina a las 16h00 y la app. Por giro se anota solo la figura de la parada primaria. El tamaño se justificó con la regla de Cochran ($E_k \ge 5 \Rightarrow n \ge 120$), duplicada a 240.

```mermaid
flowchart TD
    D[Diseño: 720 giros] --> M1[M1 · Máquina física 13h00 · 240]
    D --> M2[M2 · Máquina física 16h00 · 240]
    D --> M3[M3 · App simuladora · 240]
    M1 & M2 & M3 --> CSV[plantilla_recoleccion_datos.csv]
    CSV --> PY[calcular_chi_cuadrado.py]
    PY --> GOF[3 pruebas de bondad de ajuste<br/>gl = 10, crítico 18,307]
    PY -.falta.-> HOM[Prueba de homogeneidad<br/>3 x 11, gl = 20]
```

### Lo que sí está definido
- Unidad de observación: un giro (una moneda) y la figura donde para el cursor.
- $n = 240$ por escenario, $E_{\min} = 10$.
- Instrumento: CSV con conteos por categoría y por escenario.

### Lo que falta definir (protocolo de registro)
| Falta | Por qué importa |
|---|---|
| Identificar máquina (modelo, local anonimizado) y app (nombre, versión, sistema operativo) | Reproducibilidad |
| Registrar cada giro en orden (no solo conteos) con nº de casilla 1-24 | Permite probar independencia, *near-miss* y uniformidad por casilla |
| Grabar en video los giros | Permite auditar errores de registro |
| Quién juega, quién anota y cómo se resuelven dudas | Reduce error del observador |
| Apuesta usada en cada giro y créditos de la máquina | Controla la hipótesis de "tolva llena" |
| Presupuesto (480 giros reales cuestan dinero) | Viabilidad y ética, ver «15 Ética y marco legal» |

Problemas relacionados: «I-03 Tamaño de muestra mal justificado», «I-06 Independencia no verificada», «I-08 Horario y tolva no medidos».

---

## 06 Formulación estadística

| Ec. | Fórmula | Revisión |
|---|---|---|
| 1 | $P(s_i) = 1/24$ | ✅ |
| 2 | $P(F_k) = c_k/24$, $\sum P(F_k) = 1$ | ✅ |
| 3 | $E[R_k] = M_k \cdot c_k/24$ | ✅ (ver «I-04 BAR 50 y BAR 100 comparten botón») |
| 4 | $E_k = n \cdot c_k/24$ | ✅ |
| 5 | $\chi^2 = \sum (O_k - E_k)^2/E_k$ | ✅ |
| 6 | $\nu = k - 1 - m = 10$ | ✅ (no se estiman parámetros) |
| 7 | $\chi^2_{0.05,10} = 18{,}307$ | ✅ verificado numéricamente: $P(\chi^2_{10} > 18{,}307) = 0{,}0500$ |
| 8 | $n_{\min}/24 \ge 5 \Rightarrow n \ge 120$ | 🟡 correcto, pero insuficiente como justificación. Ver «I-03 Tamaño de muestra mal justificado» |

### Regla de decisión
```mermaid
flowchart LR
    O[Conteos O_k] --> X[chi2 calculado]
    X --> Q{chi2 > 18,307<br/>p < 0,05?}
    Q -->|Sí| R[Se rechaza H0:<br/>la distribución no es uniforme]
    Q -->|No| N[No se rechaza H0:<br/>compatible con uniformidad]
    R --> RES[Residuos estandarizados:<br/>qué categorías se desvían]
```

### Lo que falta añadir al análisis
- Tamaño de efecto: $w = \sqrt{\chi^2/n}$ (Cohen) o $V$ de Cramér en la homogeneidad.
- Residuos estandarizados $(O_k - E_k)/\sqrt{E_k}$ para saber **qué** categorías se desvían.
- Prueba de homogeneidad entre escenarios ($3 \times 11$, $\nu = 20$, crítico $31{,}410$).
- Corrección por comparaciones múltiples (3 pruebas): Bonferroni $\alpha = 0{,}0167$, o declararlo.
- Detalle en «13 Mejoras propuestas».

---

## 07 Estado del arte y referencias

> [!summary] TL;DR
> 16 referencias citadas en tres ejes más la base inferencial. Antigravity verificó 8 de ellas con DOI. Faltan DOI en tres clásicas, conviene citar Cochran (1954) para la regla de $E_k \ge 5$ y hay que confirmar el año de la tesis de Aguirre.

```mermaid
mindmap
  root((16 referencias))
    PRNG y auditoría
      Knuth 1997
      Park y Miller 1988
      Matsumoto y Nishimura 1998
      L'Ecuyer y Simard 2007
      NIST SP 800-22 2010
    EGMs, PAR y RTP
      Turner y Horbay 2004
      Harrigan y Dixon 2009
      Law 2015
      Aguirre Graniel 2026
    Near-miss y percepción
      Reid 1986
      Griffiths 1993
      Harrigan 2008
      Dixon et al. 2013
    Chi-cuadrado
      Cochran 1952
      Walpole et al. 2012
      Obando y Arango 2019
```

### Revisión de referencias
| Clave | Problema | Acción |
|---|---|---|
| `Cochran1952` | Sin DOI. La regla "ninguna $E_k < 1$ y no más del 20 % < 5" se suele atribuir a Cochran (1954), *Biometrics* 10(4), 417-451, DOI 10.2307/3001616 | Añadir DOI 10.1214/aoms/1177729380 `[VERIFICAR]` y citar también Cochran 1954 |
| `ParkMiller1988` | Sin DOI | Añadir 10.1145/63039.63042 `[VERIFICAR]` |
| `Turner2004` | Sin DOI | Añadir 10.4309/jgi.2004.11.21 `[VERIFICAR]` |
| `Aguirre2026` | Año a confirmar (el chat lo marcó) | Abrir el handle 20.500.12371/34605 |
| `Cita1` | Entrada de la plantilla, no se cita | Borrar del `.bib` |
| Todas | El PDF se compiló con `ieeetr.bst` (respaldo) | Instalar `IEEEtran.bst` o usar Overleaf |

### Huecos en la literatura
- Ningún antecedente local (Ecuador o Latinoamérica) sobre máquinas de frutas, ni sobre su situación legal. Ver «15 Ética y marco legal».
- Falta una fuente sobre tamaño de efecto y potencia en Chi-cuadrado (Cohen, 1988).

---

## 08 Inventario de recursos

> [!summary] TL;DR
> En `Recursos/` hay dos copias del kit. La **carpeta interior** tiene la versión más trabajada (`Main.tex` de 288 líneas y `.bib` con 17 entradas). El PDF suelto en `Recursos/` es idéntico al `Main.pdf` interior (mismo hash MD5). La copia exterior conserva el `Main.tex` y el `.bib` originales de Gemini.

| Archivo | Versión canónica | Estado | Se sube al repo como |
|---|---|---|---|
| `Main.tex` | Interior (33 KB, 288 líneas) | Compila, 6 páginas | `paper/Main.tex` |
| `Main.tex` exterior (23 KB) | Original de Gemini | Superado | No se sube |
| `Cite_IEEE.bib` | Interior (17 entradas) | 16 citadas | `paper/Cite_IEEE.bib` |
| `IEEEtran.cls` | Igual en ambas | Intacto | `paper/IEEEtran.cls` |
| `PICTURE/*.jpg` (4) | Igual en ambas | Se usan 2 de 4 | `paper/PICTURE/` |
| `calcular_chi_cuadrado.py` | Igual en ambas | Funciona solo con la suma exacta de 240 | `analysis/` |
| `plantilla_recoleccion_datos.csv` | Igual en ambas | Conteos en cero | `data/plantilla_recoleccion_datos.csv` |
| `INSTRUCCIONES_PROYECTO.md` | Igual en ambas | Fórmulas con caracteres dañados | `docs/contexto/` |
| `MEMORIA_DETALLADA_PROYECTO_IEEE.md` | Igual en ambas | Enlaces a otro PC (`Fredy Flow`) | `docs/contexto/` |
| `chat_estadistica_tragamonedas.md` | Único | Resumen del chat con Gemini | `docs/contexto/` |
| `Avance de la Investigación Grupo 11 ... .pdf` | = `Main.pdf` interior | Entregado | `docs/entregas/avance-50.pdf` |
| `Main.aux/.bbl/.blg/.log`, `missfont.log`, `.Rhistory` | — | Archivos de compilación | No se suben |

```mermaid
flowchart LR
    subgraph Recursos
      EXT[Kit exterior<br/>Main.tex original]
      INT[Kit interior<br/>Main.tex ampliado]
      PDF[PDF entregado]
    end
    INT -->|canónico| REPO[(Repo Git)]
    PDF -->|= Main.pdf interior| REPO
    EXT -.solo referencia.-> X[No se sube]
```

`Recursos/` no se modifica. Todo el trabajo nuevo se hace en el repo. Ver «I-11 Archivos duplicados y scripts frágiles».

---

## 09 Qué está hecho

| Parte | Estado | Detalle |
|---|---|---|
| Elección de tema | ✅ | Opción 1 del chat (bondad de ajuste) frente a simulación y "memoria" de la máquina |
| Título, autores, portada | ✅ | 2 autores arriba y 1 centrado, pie ESPOCH |
| Resumen y palabras clave (español) | ✅ | "Index Terms" traducido a "Palabras clave" |
| Introducción + estado del arte en 3 ejes | ✅ | 16 citas |
| Modelado probabilístico | ✅ | Ecuaciones 1-7, tablero de 11 categorías, análisis de $E[R_k]$, tratamiento del Diamante |
| Metodología | 🟡 | Tamaño de muestra (Cochran) y los 3 escenarios |
| Tablas | ✅ | Tabla I (parametrización) y Tabla II (matriz de registro vacía) |
| Figura | ✅ | Fig. 1: máquina física + app |
| Instrumentos | ✅ | CSV de registro y script de Python |
| Compilación | ✅ | PDF de 6 páginas sin errores (con respaldos para TinyTeX) |
| Diapositivas y guion | 🟡 | 12 diapositivas. El guion Word v4 está desactualizado («I-12 Guion y diapositivas desactualizados») |
| Repo y protocolo multiagente | ✅ | GitHub privado, `AGENTS.md`, protocolo v1.0 |

```mermaid
pie title Avance estimado del artículo final
    "Hecho" : 50
    "Parcial" : 15
    "Falta" : 35
```

Siguiente: «10 Qué falta».

---

## 10 Qué falta

### Antes de recoger datos (bloqueante)
- [ ] Dibujar el mapa real del tablero con las 24 posiciones numeradas. («I-07 Near-miss sin mapa verificado»)
- [ ] Confirmar los pagos reales, la botonera del BAR y la tabla de pagos de la app. («I-04 BAR 50 y BAR 100 comparten botón», «I-05 La app no es equivalente»)
- [ ] Escribir el protocolo de registro: orden de giros, casilla, apuesta, créditos y video. («05 Diseño experimental»)
- [ ] Rehacer la plantilla CSV en formato largo: una fila por giro.
- [ ] Decidir el presupuesto y los aspectos éticos. («15 Ética y marco legal»)

### Trabajo de campo
- [ ] M1: 240 giros a las 13h00.
- [ ] M2: 240 giros a las 16h00 (misma máquina; ¿mismo día?).
- [ ] M3: 240 giros en la app.

### Análisis
- [ ] Script reproducible: bondad de ajuste ×3, homogeneidad, residuos, tamaño de efecto, potencia, rachas.
- [ ] Figuras: barras O vs. E por escenario, residuos, mapa del tablero.

### Redacción
- [ ] *Abstract* en inglés.
- [ ] Sección de Resultados con tablas reales.
- [ ] Sección de Discusión (interpretación, literatura, limitaciones).
- [ ] Conclusiones con cifras.
- [ ] Corregir las afirmaciones de «I-01 Afirmación causal excesiva».
- [ ] Ajustes de referencias de «07 Estado del arte».
- [ ] Declaración de uso de IA.

### Entrega
- [ ] Compilar con `IEEEtran.bst`.
- [ ] Revisar con la «11 Rúbrica de evaluación».
- [ ] Actualizar diapositivas y guion.

Orden sugerido: «17 Hoja de ruta al 100».

---

## 11 Rúbrica de evaluación del artículo

> [!summary] TL;DR
> Rúbrica de 10 criterios de 10 puntos (100 en total). Combina la escala y los apartados de la [rúbrica de artículos de investigación del CCH-UNAM](https://www.cch.unam.mx/sites/default/files/Rubrica_Articulos_Investigacion.pdf) con los criterios que usan los revisores de conferencias IEEE según el [IEEE Author Center](https://conferences.ieeeauthorcenter.ieee.org/understand-peer-review/): alcance, novedad, validez, datos, claridad, cumplimiento ético y aporte. Añade criterios propios de estadística. *Contenido de las fuentes adaptado y resumido.*

> [!note] Si el docente entrega su propia rúbrica, esta se reemplaza por la oficial.

### Escala (de la rúbrica UNAM)
| Nivel | Puntos | Significado |
|---|---|---|
| Excelente | 10-9 | Completo, congruente y sustentado |
| Aceptable | 8-7 | Completo, con fallas de congruencia o sustento en un punto |
| Regular | 6-5 | Faltan ajustes mayores |
| Insuficiente | 4-3 | Incompleto, requiere rehacerse |
| No se observa | 0 | Ausente |

### Criterios
| # | Criterio | Excelente (10-9) cuando... | Base |
|---|---|---|---|
| C1 | Estructura y formato IEEE | Tiene todos los apartados (título, autores, resumen, *abstract*, palabras clave, secciones I-V de IEEE, referencias), usa `IEEEtran` sin desbordes y respeta la extensión | UNAM apartados, IEEE *Compliance* |
| C2 | Título, resumen y palabras clave | El resumen da objetivo, método, resultados con cifras y conclusión; tiene *abstract*; 4-6 palabras clave | UNAM, IEEE *Clarity* |
| C3 | Introducción y planteamiento | Problema, justificación, objetivo e hipótesis claros y coherentes entre sí | UNAM cuerpo, IEEE *Scope* |
| C4 | Estado del arte | Fuentes verificables, actuales y pertinentes; se dice qué aporta este trabajo frente a ellas | IEEE *Novelty*, UNAM tecnicismos |
| C5 | Metodología y diseño | Muestra justificada (Cochran **y** potencia), protocolo de registro reproducible, instrumentos y software descritos | IEEE *Validity* |
| C6 | Rigor estadístico | Prueba adecuada a cada pregunta (ajuste y homogeneidad), supuestos verificados (independencia, $E_k$), gl y valor crítico correctos, comparaciones múltiples | IEEE *Data* |
| C7 | Resultados | Tablas O vs. E, $\chi^2$, gl, p, tamaño de efecto y residuos, figuras claras, sin interpretación | IEEE *Data*, UNAM ilustraciones |
| C8 | Discusión y conclusiones | Interpreta sin exagerar, compara con la literatura, declara limitaciones; las conclusiones responden al objetivo con cifras | IEEE *Advancement* |
| C9 | Referencias | Formato IEEE correcto, todas citadas en el texto, DOI cuando existe, cero referencias inventadas | UNAM referencias |
| C10 | Redacción, reproducibilidad y ética | Sin faltas, frases claras; código y datos disponibles; aspectos éticos y legales y uso de IA declarados | UNAM ortografía, IEEE *Compliance* |

### Interpretación del total (escala UNAM llevada a 100)
| Total | Dictamen |
|---|---|
| 86-100 | Aceptado |
| 71-85 | Cambios menores |
| 57-70 | Cambios mayores |
| ≤ 56 | Reestructurar |

Aplicación al avance actual: «12 Evaluación del avance».

---

## 12 Evaluación del avance (50 %) con la rúbrica

> [!summary] TL;DR
> **62/100: cambios mayores.** Si se excluyen Resultados y Discusión, que no tocan en un avance, el resultado es 55/80 (69 %). Lo más fuerte es el modelo y el estado del arte. Lo más débil es el rigor inferencial: no hay prueba de homogeneidad, se afirma "manipulación" y no se analiza la potencia.

| # | Criterio | Pts | Por qué |
|---|---|---|---|
| C1 | Estructura y formato IEEE | 7 | Plantilla bien usada. Falta *abstract*, Discusión y referencias con `IEEEtran.bst` |
| C2 | Título, resumen, palabras clave | 7 | Resumen de ≈240 palabras (al límite de las 150-250 habituales en IEEE), sin resultados (normal en avance), dice "óptimo" sin respaldo, y "13h00 vespertino temprano" |
| C3 | Introducción y planteamiento | 8 | Problema y objetivo claros. La hipótesis H1 se redacta como "sesgo de ponderación" en vez de "no uniformidad" |
| C4 | Estado del arte | 8 | 16 fuentes en 3 ejes con DOI. Sin contexto local ni fuente de potencia |
| C5 | Metodología y diseño | 6 | Cochran sí, potencia no. No hay protocolo de registro, ni identificación de la máquina o de la app |
| C6 | Rigor estadístico | 5 | gl y crítico correctos. Faltan homogeneidad, independencia, comparaciones múltiples y tamaño de efecto |
| C7 | Resultados | 3 | Solo análisis teórico de $E[R_k]$ (pertenece al modelo, no a resultados) |
| C8 | Discusión y conclusiones | 4 | No hay discusión. Las conclusiones describen el diseño, no hallazgos |
| C9 | Referencias | 8 | Verificadas. Faltan 3 DOI, se compiló con `ieeetr.bst` y sobra `Cita1` |
| C10 | Redacción, reproducibilidad, ética | 6 | Buena ortografía, frases muy largas y enfáticas ("rigurosamente", "matemáticamente"). Script con ruta fija. No hay ética, legalidad ni uso de IA |
| | **Total** | **62** | |

```mermaid
xychart-beta
    title "Puntaje por criterio (avance 50 %)"
    x-axis [C1, C2, C3, C4, C5, C6, C7, C8, C9, C10]
    y-axis "Puntos" 0 --> 10
    bar [7, 7, 8, 8, 6, 5, 3, 4, 8, 6]
```

### Para pasar a ≥ 86 (aceptado)
1. C6 y C5: aplicar «13 Mejoras propuestas» (homogeneidad, potencia, protocolo).
2. C7 y C8: datos reales, residuos, discusión con limitaciones.
3. C1, C2, C9: *abstract*, `IEEEtran.bst`, DOI faltantes.
4. C10: sección ética, declaración de IA, código reproducible en el repo.

Detalle de cada problema: carpeta `Incongruencias/`.

---

## 13 Mejoras propuestas

> [!summary] TL;DR
> Sin cambiar los parámetros fijados ($N = 24$, $k = 11$, $n = 240$, $\alpha = 0{,}05$), el artículo gana mucho con cuatro añadidos: análisis de potencia, prueba de homogeneidad, registro giro a giro con la casilla y prueba de independencia.

### M1. Justificar n = 240 con potencia (además de Cochran)
Calculé la potencia de la prueba ($\nu = 10$, $\alpha = 0{,}05$) con la chi-cuadrado no central, $\lambda = n w^2$:

| Efecto $w$ (Cohen) | n = 240 | n = 480 | n = 720 |
|---|---|---|---|
| 0,1 (pequeño) | 0,14 | 0,26 | 0,39 |
| 0,2 | 0,52 | 0,88 | 0,98 |
| 0,3 (mediano) | **0,92** | 1,00 | 1,00 |
| 0,5 (grande) | 1,00 | 1,00 | 1,00 |

**Escenario realista:** si el firmware baja cada premio con $E[R_k] > 1$ hasta un retorno de 0,90 y pasa el sobrante a Cereza y Manzana, el efecto es $w = 0{,}35$. Con 240 giros se detecta con una potencia de **0,98** (0,75 con 120).
Frase para el artículo: *"Con n = 240 la prueba detecta un efecto mediano (w = 0,3) con potencia 0,92."* Cita: Cohen (1988), `[VERIFICAR]` al añadirla.

### M2. Prueba de homogeneidad entre escenarios
Tabla de contingencia 3 × 11 (M1, M2, M3 × categorías). $\nu = (3-1)(11-1) = 20$, crítico $31{,}410$. Además, comparaciones por pares (13h vs. 16h; física vs. app) con corrección de Bonferroni. Es lo único que permite hablar de "efecto del horario". Ver «I-02 Falta prueba de homogeneidad».

### M3. Registrar giro a giro con número de casilla
Plantilla en formato largo:

| escenario | giro | hora | casilla_1a24 | categoria | apuesta | creditos_maquina | premio | video_min |
|---|---|---|---|---|---|---|---|---|

Esto permite:
- Bondad de ajuste por casilla (24 categorías, $\nu = 23$, $E = 10$).
- Medir el *near-miss*: proporción de paradas a una casilla de BAR/77 frente a la esperada.
- Probar la independencia (M4).
- Los conteos de 11 categorías se obtienen agregando.

### M4. Independencia de giros consecutivos
- Prueba de rachas de Wald-Wolfowitz sobre "premio alto sí/no".
- Chi-cuadrado de la matriz de transiciones (categoría en t vs. t+1).
Si la máquina compensa pérdidas, la independencia falla. Eso sería un hallazgo y responde a la "Opción 3" del chat.

### M5. Reportar más que el p-valor
Residuos estandarizados por categoría, tamaño de efecto $w$ y $V$ de Cramér, y gráfico de barras O vs. E con barras de error.

### M6. Redacción
- Cambiar "se demuestra manipulación" por "se rechaza la uniformidad" («I-01 Afirmación causal excesiva»).
- Mover el análisis de $E[R_k]$ de "Resultados preliminares" al marco teórico.
- Acortar frases y quitar intensificadores.

```mermaid
flowchart LR
    REG[Registro giro a giro] --> AGG[Conteos 11 categorías]
    REG --> C24[Conteos 24 casillas]
    REG --> SEQ[Secuencia]
    AGG --> GOF[Ajuste x3]
    AGG --> HOM[Homogeneidad 3x11]
    C24 --> NM[Near-miss]
    SEQ --> RUN[Rachas y transiciones]
    GOF & HOM & NM & RUN --> RES[Resultados + efecto + residuos]
```

---

## 14 Stack de herramientas

> [!summary] TL;DR
> El stack mínimo es: **LaTeX con `IEEEtran`** (MiKTeX + VS Code; Overleaf para el equipo), **Python con pandas, SciPy y matplotlib**, **Zotero con Better BibTeX** o JabRef para la bibliografía, y **Git + GitHub + VS Code**. Todo quedó instalado el 2026-12-28, salvo Zotero, que es opcional.

### Estado en esta PC (2026-12-28, tras instalar)
| Herramienta | ¿Instalada? |
|---|---|
| Python 3.15 | ✅ |
| pandas 3.1.2 / NumPy 2.6.0 / SciPy 1.18.1 / matplotlib 3.11.2 | ✅ en `articulo-estadistica\.venv` |
| MiKTeX 25.12 (usuario) con `ieeetran`, `subfigure`, `cite`, `algorithms` e instalación automática de paquetes | ✅ |
| VS Code + LaTeX Workshop 10.21 | ✅ |
| Git 2.56 + GitHub CLI 2.104 | ✅ |
| Obsidian | ✅ |

Editor y Overleaf: «18 Editor LaTeX y Overleaf».

### Comparativa: compilar LaTeX
| Herramienta | Idoneidad | Licencia / coste | Popularidad | Historia | Seguridad |
|---|---|---|---|---|---|
| **MiKTeX** | Alta en Windows: instala paquetes que faltan (`IEEEtran.bst`) en el momento | Libre, gratis | Distribución más usada en Windows | Desde 1996, mantenida por Christian Schenk | Paquetes firmados desde CTAN, actualizaciones frecuentes |
| TinyTeX | Alta y ligera, pero al compilar el avance le faltaron `subfigure`, `cite`, `IEEEtran.bst` y la fuente Courier | Libre (GPL), gratis | Muy usada en R/Quarto | Creada por Yihui Xie sobre TeX Live | Basada en TeX Live, mantenida |
| Overleaf (gratis) | Media: cómodo para los 3 autores, pero el plan gratis da 10 s de compilación, 1 colaborador por proyecto y no sincroniza con Git/GitHub | Freemium | Estándar académico | Nació en 2012 (WriteLaTeX), se fusionó con ShareLaTeX en 2017 | Servicio en la nube, datos en servidores de terceros |

**Recomendación:** MiKTeX local para `kiro-cli` (compila el PDF oficial) y Overleaf solo como visor o editor para los compañeros que no usen Git. Fuentes: [MiKTeX](https://miktex.org/), [límites de Overleaf](https://docs.overleaf.com/getting-started/free-and-premium-plans/plan-limits), [comparativa de precios](https://kinescope.com/edtech-map/overleaf).

### Comparativa: bibliografía
| Herramienta | Idoneidad | Licencia | Popularidad | Historia | Seguridad |
|---|---|---|---|---|---|
| **Zotero + Better BibTeX** | Alta: captura desde el navegador, exporta `.bib` con clave estable | AGPL, gratis (300 MB de sincronización) | La opción gratuita más recomendada | Desde 2006, Roy Rosenzweig Center (GMU) | Open source, sin anuncios |
| JabRef | Alta para LaTeX: edita el `.bib` directamente | MIT, gratis | Especializado en BibTeX | Desde 2003 | Open source, comunidad activa |

Fuentes: [CASRAI](https://casrai.org/compare/zotero-vs-jabref-for-latex-based-writing), [The PhD Place](https://thephdplace.com/tools/compare/zotero-vs-jabref/).

### Análisis (Python, ya elegido en el kit)
| Paquete | Uso | Versión fijada |
|---|---|---|
| pandas | Leer el CSV y agregar conteos | 3.1.2 |
| NumPy | Cálculo | 2.6.0 |
| SciPy | `chisquare`, `chi2_contingency`, `ncx2` (potencia) | 1.18.1 |
| matplotlib | Figuras para el PDF | 3.11.2 |

R sería igual de válido, pero el kit, el script y los conocimientos del equipo ya están en Python.

### Recolección
- Hoja de cálculo o Google Sheets con la plantilla larga («13 Mejoras propuestas») y exportación a CSV.
- Video con el celular durante los giros, como respaldo de auditoría (no se sube a GitHub).

### Trabajo y coordinación
- Git + GitHub privado + `gh`. VS Code con la extensión LaTeX Workshop. Obsidian para esta bóveda.
- Protocolo de agentes: «16 Flujo de trabajo con agentes».

---

## 15 Ética y marco legal

> [!summary] TL;DR
> En Ecuador los negocios de juegos de azar están prohibidos desde la consulta popular del 7 de mayo de 2011 (Decreto Ejecutivo 873) y el COIP los sanciona. El artículo estudia máquinas que juegan con dinero. Hay que tratar este punto con cuidado y, si se puede, consultarlo con el docente.

### Hechos (fuentes)
- La consulta popular del 7 de mayo de 2011 derivó en la prohibición de casinos y salas de juego ([Gaming Law Latam](https://www.gaminglawlatam.com/en/post/ecuador-decisi%C3%B3n-judicial-reabre-el-debate-sobre-la-regulaci%C3%B3n-de-las-m%C3%A1quinas-tragamonedas)).
- El Ministerio de Gobierno informa decomisos de tragamonedas en aplicación del Decreto 873 ([Ministerio de Gobierno](https://www.ministeriodegobierno.gob.ec/22-maquinas-tragamonedas-decomisados-en-la-capital-fueron-destruidas/)).
- `[VERIFICAR]` el artículo exacto del COIP aplicable y si las máquinas de frutas de premio en fichas o golosinas se consideran "juego de azar".

*Contenido de las fuentes resumido.*

### Qué hacer en el artículo
- [ ] No identificar el local ni a personas. Escribir "un establecimiento de Riobamba".
- [ ] Declarar el gasto de los giros reales y quién lo asume.
- [ ] Añadir un párrafo de contexto legal y de salud pública (los *near-miss* se asocian al juego problemático, Dixon 2013), que también refuerza la justificación.
- [ ] Declarar el uso de herramientas de IA (Gemini, Antigravity, Kiro) en la redacción y el análisis.
- [ ] Preguntar al docente si hace falta un aval ético o una carta.

### Alternativa si hay riesgo
Hacer M1 y M2 solo observando (anotar giros de otros jugadores sin intervenir). **Contra:** cambia la apuesta y la independencia del diseño, así que habría que decidirlo en `docs/DECISIONES.md` del repo.

Relacionado: «I-13 Falta ética y contexto legal».

---

## 16 Flujo de trabajo con agentes

> [!summary] TL;DR
> GitHub es el canal entre agentes. Cada tarea es un issue; cada entrega, un pull request; solo el humano fusiona en `main`. El protocolo completo está en el repo: `docs/PROTOCOLO.md` (v1.0).

- Repo: https://github.com/NicKMoonSide/articulo-estadistica (privado)
- Copia local: `C:\Users\Reset\Documents\Articulo_Estadistica\articulo-estadistica`

```mermaid
sequenceDiagram
    participant H as Humano
    participant GH as GitHub
    participant KC as Kiro CLI (local)
    participant KW as Kiro Web
    H->>GH: Issue con para:kiro-web
    KW->>GH: [RECLAMO], rama kiro-web/n-tema, PR
    KC->>GH: [REVISION] y compila el PDF
    H->>GH: Squash merge a main
    KC->>KC: Actualiza esta bóveda con lo relevante
```

### Reparto sugerido
| Agente | Tareas |
|---|---|
| `kiro-cli` | Ejecutar análisis, compilar el PDF, validar reproducibilidad, mantener la bóveda |
| `kiro-web` | Redacción de secciones, revisión de PR, referencias |
| `humano` | Decisiones, trabajo de campo con el equipo, aprobación |

### Qué va a cada lado
| GitHub | Obsidian |
|---|---|
| Todo el artículo, código, datos no sensibles, contexto completo (`docs/contexto/`, `docs/estatus-mitad.md`) | Estado, decisiones, problemas y próximos pasos |

---

## 17 Hoja de ruta al 100 %

```mermaid
flowchart TD
    F0[Fase 0 · Repo y bóveda listos] --> F1
    F1[Fase 1 · Preparar campo<br/>mapa del tablero, pagos, app, protocolo, CSV largo, ética] --> F2
    F2[Fase 2 · Recolección<br/>M1, M2, M3 con video] --> F3
    F3[Fase 3 · Análisis<br/>script reproducible, figuras] --> F4
    F4[Fase 4 · Redacción<br/>resultados, discusión, conclusiones, abstract] --> F5
    F5[Fase 5 · Revisión<br/>rúbrica ≥ 86, compilar con IEEEtran.bst] --> F6[Entrega + diapositivas]
    F1 -.en paralelo.-> R[Correcciones de redacción<br/>I-01, I-09, I-10]
    R --> F4
```

| Fase | Tareas | Quién | Bloquea a |
|---|---|---|---|
| 0 | Repo, protocolo, bóveda, diagnóstico | kiro-cli | — |
| 1 | «I-07 Near-miss sin mapa verificado», «I-04 BAR 50 y BAR 100 comparten botón», «I-05 La app no es equivalente», protocolo de registro, «15 Ética y marco legal» | humano + equipo | Fase 2 |
| 1' | Script nuevo con homogeneidad, potencia, rachas y figuras (con datos simulados) | kiro-cli | Fase 3 |
| 1'' | Correcciones de texto: «I-01 Afirmación causal excesiva», «I-09 Estilo bibliográfico y DOI», «I-10 Faltan secciones» | kiro-web | Fase 4 |
| 2 | 720 giros | equipo | Fase 3 |
| 3 | Ejecutar el análisis con datos reales | kiro-cli | Fase 4 |
| 4 | Resultados, discusión, conclusiones | kiro-web + humano | Fase 5 |
| 5 | Evaluar con la «11 Rúbrica de evaluación» y compilar | kiro-cli | Entrega |

Fecha de entrega final: `[PREGUNTAR AL HUMANO]`.

---

## 18 Editor LaTeX: ¿se puede instalar Overleaf?

> [!summary] TL;DR
> Overleaf no tiene app de escritorio. Se puede instalar **Overleaf Community Edition** en tu PC con Docker, pero para un artículo de 6 páginas no compensa. Lo práctico es **VS Code + LaTeX Workshop + MiKTeX**, que ya quedó instalado. Overleaf.com (gratis) sirve para que tus compañeros vean y comenten.

| Opción | Cómo es | Ventajas | Contras | ¿Para nosotros? |
|---|---|---|---|---|
| **VS Code + LaTeX Workshop + MiKTeX** | Editor local; compila al guardar y muestra el PDF al lado | Gratis, sin límite de compilación, funciona con Git y con Kiro | Cada compañero tiene que instalarlo | ✅ **Principal** (ya instalado) |
| Overleaf.com (gratis) | Editor web | No se instala nada; vista previa | 10 s de compilación, 1 colaborador por proyecto, sin Git ni GitHub en el plan gratis | 🟡 Para compañeros, subiendo `paper/` |
| Overleaf Community Edition | El mismo Overleaf en tu PC, con [Overleaf Toolkit](https://docs.overleaf.com/on-premises/getting-started/what-is-the-overleaf-toolkit) en Docker | Interfaz de Overleaf sin límites, colaboración en tiempo real | Necesita Docker Desktop (varios GB, servicio en segundo plano), MongoDB y Redis; para que entren otros hay que exponer la PC (por ejemplo, con Tailscale) | ❌ Demasiado pesado para este caso |
| TeXstudio | Editor LaTeX de escritorio | Ligero, autocompletado de LaTeX | Otro programa más; sin integración con agentes | Opcional |

```mermaid
flowchart LR
    VS[VS Code + LaTeX Workshop] -->|Ctrl+S| MK[MiKTeX pdflatex + bibtex]
    MK --> PDF[paper/Main.pdf]
    VS -->|git push| GH[(GitHub)]
    GH -->|Kiro Web edita| GH
    GH -.copia manual de paper/.-> OL[Overleaf.com para compañeros]
```

### Cómo compilar en VS Code
1. Abre la carpeta `articulo-estadistica` en VS Code.
2. Abre `paper/Main.tex`.
3. Pulsa **Ctrl+Alt+B** para compilar y **Ctrl+Alt+V** para ver el PDF. La receta `pdflatex → bibtex → pdflatex ×2` está en `.vscode/settings.json`.

Fuentes: [límites de Overleaf](https://docs.overleaf.com/getting-started/free-and-premium-plans/plan-limits), [Overleaf Toolkit](https://docs.overleaf.com/on-premises/getting-started/what-is-the-overleaf-toolkit), [guía de autohospedaje con Docker](https://blog.lrvt.de/selfhosting-overleaf-latex-with-docker/).

---

## 19 ¿Consultar fuera o solo documentar los giros?

> [!summary] TL;DR
> **Casi todo lo que queda es documentar el campo.** La bibliografía ya alcanza. Fuera solo hay que consultar unas pocas cosas puntuales: al docente, la máquina y la app, y verificar 4 o 5 referencias. Las referencias las pueden revisar los agentes.

### 1. Lo que tú (o el equipo) observas en el campo
Es lo que ningún agente puede hacer por ti:
- [ ] **Foto del tablero** y número de cada casilla del 1 al 24, en sentido horario desde una esquina.
- [ ] **Tabla de pagos real** de la máquina y cómo paga el botón BAR (¿BAR 50 y BAR 100 juntos?).
- [ ] **Datos de la app:** nombre, desarrollador, versión, sistema operativo y su tabla de pagos.
- [ ] **Datos de la máquina:** modelo o marca, si se ven; el local se anota sin nombre ("un local de Riobamba").
- [ ] **Por cada giro:** número de giro, hora, casilla (1-24), figura, apuesta, créditos de la máquina y premio. Si cae Diamante, anotar aparte lo que dio el giro extra.
- [ ] **Video** de cada sesión (respaldo; no se sube a GitHub).
- [ ] **Gasto total** y quién lo asumió.
- [ ] **Incidencias:** errores al anotar, giros repetidos, cambios de máquina.

### 2. Consultas fuera (pocas y concretas)
| Qué | A quién o dónde | Por qué | Quién |
|---|---|---|---|
| Rúbrica oficial, fecha de entrega, extensión máxima, ¿Resultados y Discusión juntos o separados? | Docente | Ajustar la «11 Rúbrica de evaluación» y la estructura | Tú |
| ¿Hace falta aval ético por jugar con dinero? | Docente | «15 Ética y marco legal» | Tú |
| DOI de Cochran 1952, Park y Miller 1988, Turner 2004; añadir Cochran 1954 y Cohen 1988 | Crossref / Google Scholar | «I-09 Estilo bibliográfico y DOI» | Kiro Web |
| Año de la tesis de Aguirre | Repositorio BUAP | Puede estar mal | Kiro Web |
| Artículo del COIP sobre juegos de azar | Texto oficial del COIP | Un párrafo de contexto legal | Kiro Web |

### 3. Lo que hacen los agentes con tus datos
```mermaid
flowchart LR
    C[Tu registro de campo<br/>CSV + fotos] --> KC[Kiro CLI: análisis y figuras]
    KC --> KW[Kiro Web: redacta resultados y discusión]
    KW --> H[Tú revisas y apruebas]
```

---

## 20 Datos de campo y resultados preliminares

> [!summary] TL;DR
> 240 giros físicos y 240 simulados (se quitó la variable horario, D-004). La **máquina física no es uniforme** (χ² = 50,00; p < 0,001; w = 0,46): casi nunca salen BAR 50, BAR 100 ni Diamante. El **simulador sí es compatible con la uniformidad** (χ² = 9,03; p = 0,53). Los dos difieren entre sí (χ² = 40,69; p < 0,001; V = 0,29).

Fuente: `Recursos/Informacion sobre los tiros` → repo `data/conteos.csv`. Texto de inscripción: `docs/entregas/inscripcion-titulo-resumen.md`.

| Categoría | E | Física | Residuo | Simulador | Residuo |
|---|---|---|---|---|---|
| Cereza | 70 | 73 | +0,36 | 63 | −0,84 |
| Manzana | 40 | **57** | **+2,69** | 39 | −0,16 |
| Naranja | 20 | **31** | **+2,46** | 18 | −0,45 |
| Coco | 20 | 13 | −1,57 | 21 | +0,22 |
| Campana | 20 | 25 | +1,12 | 19 | −0,22 |
| Sandía | 10 | 4 | −1,90 | 7 | −0,95 |
| Estrella | 10 | 12 | +0,63 | 12 | +0,63 |
| 77 | 10 | 16 | +1,90 | 12 | +0,63 |
| BAR 50 | 10 | **0** | **−3,16** | 7 | −0,95 |
| BAR 100 | 10 | **1** | **−2,85** | 12 | +0,63 |
| Diamante | 20 | **8** | **−2,68** | **30** | **+2,24** |

```mermaid
xychart-beta
    title "Máquina física: observado vs. esperado"
    x-axis [Cereza, Manzana, Naranja, Coco, Campana, Sandía, Estrella, "77", BAR50, BAR100, Diamante]
    y-axis "Giros" 0 --> 80
    bar [73, 57, 31, 13, 25, 4, 12, 16, 0, 1, 8]
    line [70, 40, 20, 20, 20, 10, 10, 10, 10, 10, 20]
```

### Lectura
- En la máquina física, los dos premios mayores casi desaparecen (1 aparición frente a 20 esperadas entre ambos), y el sobrante se reparte entre Manzana y Naranja, que pagan poco. Es compatible con una ponderación en el firmware, pero **no la demuestra** («I-01 Afirmación causal excesiva»).
- No todo cuadra con "bajar los premios altos": 77 y Campana salen algo **más** de lo esperado. Esto va a la discusión.
- El simulador solo se desvía en Diamante (30 frente a 20), lo que da más giros extra.

### Avisos sobre los datos
- [x] **Bono físico:** cuadra: 8 Diamantes = 8 bonos (4 de 1 fruta, 3 de 2 y 1 de 3), 13 frutas en total. Se había sumado mal una columna. En el simulador, 9 de las 70 paradas del bono cayeron de nuevo en Diamante y no dieron nada.
- [ ] En el archivo físico, las columnas del bono se llaman `diam_sim_*` aunque son de la máquina física. En `data/conteos.csv` ya se llaman `bono_fisica_*`.
- [ ] La homogeneidad tiene 2 de 22 frecuencias esperadas menores que 5 (mínima 3,5). Cumple la regla de Cochran (≤ 20 % y ninguna < 1).
- [ ] Hay que actualizar `Main.tex` al diseño de 2 muestras.

---

## 21 Evaluación final del artículo

> [!summary] TL;DR
> **81/100: cambios menores** (el avance tenía 62). El artículo está completo: tiene resultados reales, análisis reproducible y discusión prudente. Lo que le impide llegar a "aceptado" (≥ 86) es que falta literatura reciente, que la metodología no identifica la app ni las condiciones del registro y que quedan frases infladas en las Secciones I y II.

Rúbrica: «11 Rúbrica de evaluación». Artículo: `articulo-estadistica/docs/entregas/articulo-final.pdf`.

| # | Criterio | Avance | Final | Por qué |
|---|---|---|---|---|
| C1 | Estructura y formato IEEE | 7 | **9** | Todos los apartados (resumen, *abstract*, I-V, agradecimientos, referencias), `IEEEtran.bst`, 7 páginas sin errores ni desbordes. |
| C2 | Título, resumen, palabras clave | 7 | **9** | El resumen da objetivo, método, cifras y conclusión; 6 palabras clave; versión en inglés. |
| C3 | Introducción y planteamiento | 8 | **8** | Problema, objetivo e hipótesis coherentes. Le falta una justificación breve del interés local. |
| C4 | Estado del arte | 8 | **7** | 18 fuentes verificables con DOI, pero ninguna posterior a 2015 salvo la tesis de Aguirre (año sin verificar). |
| C5 | Metodología y diseño | 6 | **7** | Cochran, potencia y protocolo de dos muestras. No identifica la app, la fecha ni quién registró; la apuesta fija a Cereza limita el alcance. |
| C6 | Rigor estadístico | 5 | **8** | Bondad de ajuste ×2, homogeneidad, residuos, *w* y V de Cramér, regla de Cochran 1954. La independencia es un supuesto declarado, no verificado. |
| C7 | Resultados | 3 | **9** | Tabla con residuos, 2 figuras y cifras generadas por script; sin interpretación mezclada. |
| C8 | Discusión y conclusiones | 4 | **8** | No exagera, reconoce casos contrarios (77 y Campana) y limitaciones. Podría compararse más con estudios empíricos previos. |
| C9 | Referencias | 8 | **8** | Formato IEEE correcto y DOI completos. Falta el año de Aguirre y hay poca literatura reciente. |
| C10 | Redacción, reproducibilidad, ética | 6 | **8** | Repositorio reproducible, sección de ética, declaración de IA. Quedan frases largas y enfáticas en I y II ("demostró matemáticamente", "riguroso"). |
| | **Total** | **62** | **81** | |

```mermaid
xychart-beta
    title "Avance (62) vs. final (81)"
    x-axis [C1, C2, C3, C4, C5, C6, C7, C8, C9, C10]
    y-axis "Puntos" 0 --> 10
    bar [9, 9, 8, 7, 7, 8, 9, 8, 8, 8]
    line [7, 7, 8, 8, 6, 5, 3, 4, 8, 6]
```

### Para llegar a ≥ 86
1. **C4 y C9:** añadir 2 o 3 referencias verificadas de 2018 en adelante (auditoría de RNG en juegos, *near-miss* o regulación) y confirmar el año de Aguirre. (+2)
2. **C5:** identificar la app (nombre y versión) y declarar el lugar genérico, las fechas y quién registró. (+1)
3. **C10:** acortar las frases infladas de las Secciones I y II. (+1)
4. **C3:** una frase sobre por qué importa en Ecuador (enlazando con la sección de ética). (+1)

---

### Revisión 2 (2026-12-31, tras las mejoras finales): **86/100, aceptado**

| # | Criterio | Antes | Ahora | Qué cambió |
|---|---|---|---|---|
| C3 | Introducción | 8 | **9** | Párrafo sobre la relevancia en Ecuador (máquinas sin certificación técnica). |
| C4 | Estado del arte | 7 | **9** | Pisklak 2020, Barton 2017 y Bhattacharjee y Das 2022, con DOI verificado en Crossref. |
| C5 | Metodología | 7 | **8** | Fecha, hora, lugar genérico, registrador, costo por giro y app identificada (Tragamonedas Clásico, Real Magic Gaming). Sigue siendo una sola máquina. |
| C10 | Redacción y ética | 8 | **9** | Frases enfáticas moderadas; gasto declarado; la diferencia de 0,30 USD con el bono queda explicada, no escondida. |
| | **Total** | **81** | **86** | C1 9, C2 9, C6 8, C7 9, C8 8 y C9 8 sin cambios. |

Lo que queda para subir más: confirmar el año de la tesis de Aguirre (C9), conciliar los 0,30 USD del bono y comparar la Discusión con las revisiones recientes (C8).

---

## I-01 Afirmación causal excesiva

> [!warning] Prioridad 1 · Sección: II-D, IV, resumen · Responsable sugerido: `kiro-web`

### Qué pasa
El texto dice que si $\chi^2 > 18{,}307$ se comprueba "formalmente la existencia de manipulación algorítmica" y que "se demuestra con un 95 % de confianza que el software aplica probabilidades ponderadas".

### Por qué importa
Rechazar H0 solo indica que los datos no son compatibles con la uniformidad. No prueba intención ni mecanismo. Además, 95 % no es la probabilidad de que H1 sea cierta. Un revisor lo marcaría como error conceptual.

### Propuesta
Redactar: "se rechaza la hipótesis de uniformidad (p < 0,05); las desviaciones se concentran en las categorías X e Y (residuos)". La ponderación se discute como explicación compatible, no como hecho demostrado. Reescribir H1 como "la distribución difiere de la uniforme".

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #16 y #17: H1 y regla de decisión sin afirmar manipulación; H0 en probabilidades.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-02 Falta prueba de homogeneidad

> [!warning] Prioridad 1 · Sección: III-B, IV · Responsable sugerido: `kiro-cli`

### Qué pasa
El diseño promete evaluar si el algoritmo "cambia según la hora" y si la app difiere de la máquina, pero solo plantea tres pruebas de bondad de ajuste separadas.

### Por qué importa
Que una muestra rechace H0 y otra no, no demuestra que sean distintas entre sí. Para comparar escenarios hace falta una prueba de homogeneidad.

### Propuesta
Añadir Chi-cuadrado de homogeneidad 3 × 11 ($\nu = 20$, crítico 31,410) y comparaciones por pares 2 × 11 ($\nu = 10$) con Bonferroni. Reportar la $V$ de Cramér.

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #16: homogeneidad 2 × 11, χ² = 40,69, p < 0,001, V = 0,29.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-03 Tamaño de muestra mal justificado

> [!warning] Prioridad 2 · Sección: Resumen, III-A · Responsable sugerido: `kiro-web`

### Qué pasa
El resumen dice que se "demuestra que el tamaño muestral óptimo es n = 240". La única justificación es la regla de Cochran ($E_k \ge 5$), que da un mínimo. El chat también calculó n ≈ 384 con la fórmula de proporciones, que no se usa ni se descarta en el texto. La regla del 20 % suele atribuirse a Cochran (1954), no a Cochran (1952).

### Por qué importa
Cochran garantiza que la aproximación $\chi^2$ sea válida, pero no que la prueba detecte un sesgo. "Óptimo" no se sostiene.

### Propuesta
Cambiar "óptimo" por "suficiente". Añadir el análisis de potencia de «13 Mejoras propuestas» (w = 0,3 → potencia 0,92). Explicar por qué no se usa n = 384. Citar Cochran (1954).

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #18: potencia, motivo de no usar n = 384 y Cochran 1954.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-04 BAR 50 y BAR 100 comparten botón

> [!warning] Prioridad 2 · Sección: II-A, II-B, Tabla I · Responsable sugerido: `humano`

### Qué pasa
El texto dice que la botonera tiene 9 botones y que el botón BAR agrupa BAR 50 y BAR 100. Aun así, calcula $E[R_9] = 2{,}08$ y $E[R_{10}] = 4{,}17$ como si fueran apuestas separadas.

### Por qué importa
Si se apuesta una sola vez al BAR, el retorno bajo uniformidad es $(50 + 100)/24 = 6{,}25$. El argumento de "6 de 10 apuestas deficitarias" cuenta apuestas que el jugador no puede hacer por separado.

### Propuesta
Confirmar en la máquina cómo paga el botón BAR. Presentar el $E[R]$ por botón (9 apuestas reales) y mantener las 11 categorías solo para la prueba estadística, que no cambia.

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #18: retorno del botón BAR en condicional. Falta confirmar cómo paga BAR 50 (issue #20).

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-05 La app no es equivalente

> [!warning] Prioridad 2 · Sección: II-A, III-B, Fig. 1 · Responsable sugerido: `humano`

### Qué pasa
El texto dice que en el simulador BAR paga ×500 y ×1000, y lo llama "simulador digital equivalente". La diapositiva 3 también menciona ×500 y ×1000. No se identifica la app (nombre, versión, plataforma).

### Por qué importa
Con otra tabla de pagos la app no es equivalente en lo económico, aunque la prueba de uniformidad sigue siendo válida. Sin identificarla, el estudio no es reproducible.

### Propuesta
Anotar nombre, desarrollador, versión, sistema operativo y fecha. Describir su tabla de pagos. Llamarla "simulador con el mismo tablero de 24 casillas".

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #18: simulador del mismo tablero, sin pagos no verificados.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-06 Independencia no verificada

> [!warning] Prioridad 2 · Sección: II-C, III-B · Responsable sugerido: `kiro-cli`

### Qué pasa
Se asume que 240 giros consecutivos son independientes. Pero la propia hipótesis del artículo es que el firmware controla el RTP, y ese control suele depender de lo pagado antes.

### Por qué importa
La prueba $\chi^2$ exige independencia. Si la máquina compensa, el supuesto falla y el p-valor no es fiable. A la vez, sería un hallazgo interesante.

### Propuesta
Registrar los giros en orden y aplicar la prueba de rachas y la de transiciones («13 Mejoras propuestas» M4). Declarar el supuesto como limitación si no se prueba.

> [!success] 2026-12-31 · kiro-cli · bloqueada
> PR #18: script y plantilla listos y validados con datos simulados. Falta el registro giro a giro (issue #7).

> [!success] 2026-12-31 · kiro-cli · resuelta
> D-005: sin rachas; independencia declarada como supuesto no verificado.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-07 Near-miss sin mapa verificado

> [!warning] Prioridad 2 · Sección: I-A3, II-B · Responsable sugerido: `humano`

### Qué pasa
Se afirma que BAR 50, BAR 100 y 77 están "flanqueadas de forma contigua por Cereza y Manzana". En el artículo no hay un mapa de las 24 posiciones, y el chat describe las ubicaciones solo de forma aproximada.

### Por qué importa
Es una afirmación verificable que hoy no tiene respaldo. Además, el diseño no puede medir el near-miss porque solo registra la figura, no la casilla.

### Propuesta
Fotografiar el tablero y dibujar un esquema numerado del 1 al 24 (nueva figura). Registrar la casilla en cada giro. Si no se mide, presentar el near-miss como motivación teórica, no como resultado.

> [!success] 2026-12-31 · kiro-cli · parcial
> PR #18: motivación teórica. El humano verificó el mapa; kiro-web corrige los vecinos reales en el issue #20.

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #22: mapa verificado (data/mapa_tablero.csv), Fig. 2 numerada y vecinos reales en el texto.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-08 Horario y tolva no medidos

> [!warning] Prioridad 3 · Sección: Resumen, III-B · Responsable sugerido: `kiro-web`

### Qué pasa
El resumen llama a las 13h00 "horario vespertino temprano" y la metodología, "mediodía". La hipótesis de que el algoritmo cambia por la "recaudación acumulada en la tolva" no tiene ninguna variable que la mida.

### Por qué importa
Es una inconsistencia de redacción. Además, la conclusión sobre el horario estaría confundida: dos franjas en un solo día no separan el efecto de la hora del de los créditos.

### Propuesta
Unificar a "13h00 (mediodía)". Registrar los créditos de la máquina antes de cada bloque. Presentar el horario como exploratorio y, si se puede, repetir en dos días.

> [!success] 2026-12-31 · kiro-cli · resuelta
> D-004: sin horarios ni tolva.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-09 Estilo bibliográfico y DOI

> [!warning] Prioridad 3 · Sección: Referencias · Responsable sugerido: `kiro-cli`

### Qué pasa
El `.blg` muestra que se compiló con `ieeetr.bst`, el respaldo que se usa cuando falta `IEEEtran.bst`. Faltan DOI en Cochran 1952, Park y Miller 1988 y Turner 2004. `Cita1` (de la plantilla) sigue en el `.bib`. Hay que confirmar el año de Aguirre 2026.

### Por qué importa
`ieeetr` no imprime DOI ni URL y difiere del estilo oficial `IEEEtran`. Es formato, pero en IEEE se revisa.

### Propuesta
Compilar con `IEEEtran.bst` (MiKTeX u Overleaf). Completar los DOI marcados `[VERIFICAR]` en «07 Estado del arte». Borrar `Cita1`.

> [!success] 2026-12-28 · kiro-cli
> Resuelto el estilo: MiKTeX con el paquete ieeetran y bibliographystyle{IEEEtran} fijo en Main.tex. Main.blg ya dice IEEEtran.bst. Siguen pendientes los DOI y borrar Cita1.

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #18: DOI verificados en Crossref, título de Turner corregido, Cochran 1954 añadido, Cita1 borrada. Solo falta el año de Aguirre.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-10 Faltan secciones

> [!warning] Prioridad 2 · Sección: Estructura · Responsable sugerido: `kiro-web`

### Qué pasa
No hay *Abstract* en inglés (el chat dice que el resumen era bilingüe), ni sección de Discusión. "Resultados preliminares" contiene el análisis teórico de $E[R_k]$, y las "Conclusiones preliminares" repiten el diseño.

### Por qué importa
Son apartados obligatorios del artículo final (C1, C7 y C8 de la rúbrica).

### Propuesta
Añadir *Abstract* e *Index Terms*. Mover $E[R_k]$ a la Sección II. Reemplazar las secciones preliminares por IV Resultados y discusión y V Conclusiones (estructura IEEE) según «03 Guía de estructura IEEE».

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #16: abstract, IV. Resultados y discusión, V. Conclusiones.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-11 Archivos duplicados y scripts frágiles

> [!warning] Prioridad 3 · Sección: Recursos, análisis · Responsable sugerido: `kiro-cli`

### Qué pasa
Hay dos copias del kit con versiones distintas de `Main.tex` y `.bib`. En `INSTRUCCIONES_PROYECTO.md`, `\approx`, `\nu` y `\alpha` salen dañados (se perdió la barra invertida). El script lee el CSV con ruta relativa fija, importa matplotlib sin usarlo, no muestra p si la suma no es 240 exactos, y solo hace bondad de ajuste. En el CSV, el multiplicador del Diamante figura como 0.

### Por qué importa
Confunde a quien retome el trabajo y rompe la reproducibilidad.

### Propuesta
Usar como canónica la versión interior («08 Inventario de recursos»). En el repo, ruta del CSV relativa al script. Reescribir el análisis según «13 Mejoras propuestas». Anotar el Diamante como "giro extra" y no como 0.

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #18: script y plantilla viejos borrados, contexto reparado, figuras deterministas.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-12 Guion y diapositivas desactualizados

> [!warning] Prioridad 4 · Sección: Exposición · Responsable sugerido: `humano`

### Qué pasa
Según el chat, el guion Word v4 sigue con 10 categorías y el crítico 16,919. La diapositiva 3 menciona premios ×500 y ×1000.

### Por qué importa
No afecta al artículo, pero sí a la defensa oral.

### Propuesta
Actualizar al final, cuando haya resultados: k = 11, gl = 10, 18,307, más los resultados reales.

> [!success] 2026-12-31 · kiro-cli · pospuesta
> Se hará después, a pedido del humano (issue #13).

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-13 Falta ética y contexto legal

> [!warning] Prioridad 2 · Sección: Metodología, Discusión · Responsable sugerido: `humano`

### Qué pasa
El estudio juega con dinero en máquinas cuyo negocio está prohibido en Ecuador desde 2011, y no lo menciona.

### Por qué importa
Es un riesgo para el equipo y un hueco de cumplimiento (C10 e IEEE *Compliance*).

### Propuesta
Ver «15 Ética y marco legal»: anonimizar, declarar el gasto, añadir contexto legal y de salud pública, y consultar al docente.

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #18: III-C con el Decreto Ejecutivo 873. Opcional: gasto y consulta al docente.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»

---

## I-14 Falta declarar el uso de IA

> [!warning] Prioridad 4 · Sección: Agradecimientos o Metodología · Responsable sugerido: `kiro-web`

### Qué pasa
En la redacción, la búsqueda de fuentes y el código intervinieron Gemini, Antigravity y ahora Kiro, y el artículo no lo declara.

### Por qué importa
IEEE pide declarar el uso de IA generativa en el texto.

### Propuesta
Añadir una frase en Agradecimientos o en Metodología indicando las herramientas y el uso que se les dio. Los autores verifican todo.

> [!success] 2026-12-31 · kiro-cli · resuelta
> PR #16: Agradecimientos con declaración de uso de IA.

Volver a «12 Evaluación del avance» · «00 Estatus Mitad»
