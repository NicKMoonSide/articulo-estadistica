# Memoria Técnica y Bitácora Integral de Desarrollo del Artículo IEEE (Avance 50%)

> [!NOTE]
> Este documento sistematiza de forma exhaustiva **todo el trabajo investigativo, matemático, bibliográfico, metodológico y de ingeniería tipográfica en LaTeX (`IEEEtran.cls`)** desarrollado durante las sesiones de trabajo para el artículo científico de la **Escuela Superior Politécnica de Chimborazo (ESPOCH)**. Incluye la trazabilidad completa de la conversación, las decisiones de diseño consensuadas, las 16 referencias bibliográficas integradas, la formulación estadística inamovible, las soluciones técnicas al código fuente y diagramas de arquitectura en `Mermaid`.

---

## 1. Ficha Institucional e Inventario del Proyecto

- **Título Oficial del Artículo:** *Evaluación Estadística de la Aleatoriedad en Máquinas Tragamonedas Perimetrales y Simuladores Digitales Mediante la Prueba de Bondad de Ajuste Chi-Cuadrado*
- **Institución:** Escuela Superior Politécnica de Chimborazo (ESPOCH)
- **Facultad y Carrera:** Facultad de Informática y Electrónica — Carrera de Ingeniería de Software
- **Asignatura / Etapa:** Estadística — Investigación Formativa (Entrega de Avance al 50%)
- **Estándar Editorial:** Formato de Conferencia IEEE a dos columnas (`\documentclass[conference]{IEEEtran}`, versión V1.8b)

### Equipo de Autores
| Orden en Portada | Autor | Filiación Institucional | Ciudad / País | Código ESPOCH | Ubicación Visual en Portada |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **1st** | **Melanie Miranda** | Carrera de Ingeniería de Software, ESPOCH | Riobamba, Ecuador | `7702` | Fila superior — Izquierda |
| **2nd** | **Fredy Cárdenas** | Carrera de Ingeniería de Software, ESPOCH | Riobamba, Ecuador | `7650` | Fila superior — Derecha |
| **3rd** | **Jaqueline Veloz** | Carrera de Ingeniería de Software, ESPOCH | Riobamba, Ecuador | `7421` | Fila inferior — **Centrada** (`\linebreakand`) |

### Inventario de Archivos del Espacio de Trabajo
| Archivo / Directorio | Rol Técnico en el Proyecto | Estado Actual |
| :--- | :--- | :--- |
| [Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex) | Código fuente principal del artículo IEEE (288 líneas), expandido, maquetado y validado. | Actualizado y compilable sin errores |
| [Cite_IEEE.bib](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Cite_IEEE.bib) | Base de datos bibliográfica BibTeX con 17 registros totales (16 citados activamente: 8 base + 8 nuevos con DOI verificado). | Expandido y verificado (cero alucinaciones) |
| [Main.pdf](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.pdf) | Documento PDF final compilado (6 páginas, 2 columnas, tablas y referencias continuas). | Generado limpiamente (`pdflatex` + `bibtex`) |
| [IEEEtran.cls](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/IEEEtran.cls) | Clase oficial de documento IEEE entregada por el docente (V1.8b, Michael Shell). | Intacto (sin alterar archivo original) |
| [INSTRUCCIONES_PROYECTO.md](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/INSTRUCCIONES_PROYECTO.md) | Especificación de parámetros matemáticos y metodológicos obligatorios. | Respetado al 100% |
| [plantilla_recoleccion_datos.csv](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/plantilla_recoleccion_datos.csv) | Instrumento estructurado para volcar los conteos observados $O_{k,1}$, $O_{k,2}$ y $O_{k,3}$ de las 11 categorías. | Listo para llenado de campo |
| [calcular_chi_cuadrado.py](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/calcular_chi_cuadrado.py) | Script en Python (`scipy.stats.chisquare`) para cómputo automático de $\chi^2_{\text{calc}}$ y $p$-valores. | Listo para ejecución post-muestreo |
| `PICTURE/` | Fotografías de máquinas físicas (`maquina_fisica_cr7.jpg`, `maquina_futurama.jpg`, `maquina_chicken_little.jpg`) y app (`simulador_app.jpg`). | Integradas y ampliadas en Figura 1 |

---

## 2. Bitácora Cronológica de la Conversación y Decisiones Tomadas

A lo largo de la sesión se ejecutó un flujo iterativo de investigación documental, redacción académica, depuración de compilación y refinamiento visual guiado por las revisiones del equipo investigador.

```mermaid
sequenceDiagram
    participant U as Equipo Investigador ESPOCH
    participant A as Asistente Investigador IA
    participant W as Bases Academicas y DOIs
    participant L as Compilador TinyTeX y BibTeX

    Note over U,L: FASE 1 - Fundamentacion Bibliografica, Expansion Teorica y Primera Compilacion
    U->>A: Solicita expandir Main.tex y Cite_IEEE.bib (5-8 fuentes reales en 3 ejes) sin alterar parametros matematicos
    A->>A: Inspecciona Main.tex (253 lineas), Cite_IEEE.bib e INSTRUCCIONES_PROYECTO.md
    A->>W: Busca y verifica metadatos exactos y DOIs en ACM, NIST y Springer
    W-->>A: Confirma 8 articulos/estandares reales (NIST2010, LEcuyer2007, Matsumoto1998, Harrigan2009, Harrigan2008, Griffiths1993, Reid1986, Dixon2013)
    A->>A: Registra las 8 fuentes en Cite_IEEE.bib y redacta Seccion I-A (Estado del Arte) y expansion de Seccion II
    A->>L: Ejecuta pdflatex + bibtex sobre Main.tex
    L-->>A: Reporta ausencia de subfigure.sty, IEEEtran.bst, fuente pcrr8t y Overfull hbox en Tablas I y II
    A->>L: Implementa fallbacks condicionales IfFileExists, fuente lmtt y resizebox en tablas
    L-->>U: Compilacion exitosa (Codigo 0) de Main.pdf con 16 referencias activas

    Note over U,L: FASE 2 - Revision Visual de Maquetacion y Consulta Previa de Decisiones
    U->>A: Envia 4 capturas de Main.pdf y pide consultar antes de editar: (1) Centrar a Jaqueline, (2) Agrandar Fig. 1, (3) Evitar que Tabla II corte las Referencias
    A->>U: Presenta cuestionario estructurado con alternativas de diseno para los 3 puntos
    U-->>A: Selecciona: (1) 2 autores arriba + 1 centrado abajo, (2) Mantener 1 columna ampliando al ~47%, (3) Adelantar Tablas I y II para juntar Referencias [1]-[16]
    A->>A: Crea macro linebreakand para IEEEtran, ajusta subfigwidth=0.465\columnwidth y adelanta table*[!t] en el codigo
    A->>L: Compila vista previa y verifica visualmente las 6 paginas del PDF
    L-->>U: Portada simetrica (2+1), Figura 1 ampliada, Tabla I en pag. 2, Tabla II en pag. 4 y Referencias [1]-[16] continuas en pag. 6

    Note over U,L: FASE 3 - Homologacion Linguistica en Espanol (Resumen / Palabras clave)
    U->>A: Envia captura del Resumen e indica cambiar "Index Terms" por "Palabras clave"
    A->>A: Verifica en IEEEtran.cls (linea 2614) la macro \IEEEkeywordsname y anade \renewcommand{\IEEEkeywordsname}{Palabras clave}
    A->>L: Recompila Main.tex
    L-->>U: Main.pdf actualizado con "Palabras clave—" en concordancia con "Resumen—"

    Note over U,L: FASE 4 - Documentacion Integral del Proyecto
    U->>A: Solicita archivo .md exhaustivo con todo lo tratado en el chat y diagramas Mermaid
    A-->>U: Genera MEMORIA_DETALLADA_PROYECTO_IEEE.md en el directorio del proyecto
```

### Detalle de Cada Fase de la Conversación

#### Fase 1: Investigación Bibliográfica, Expansión Académica y Adaptación al Compilador Local
1. **Lectura de diagnóstico:** Se analizaron línea por línea los archivos originales [Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex) (253 líneas iniciales), [Cite_IEEE.bib](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Cite_IEEE.bib) (9 entradas iniciales, de las cuales 8 se citaban en el texto) e [INSTRUCCIONES_PROYECTO.md](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/INSTRUCCIONES_PROYECTO.md).
2. **Búsqueda y verificación estricta de fuentes:** Para cumplir con la regla de **cero alucinaciones**, se consultaron y validaron los metadatos bibliográficos exactos (autores completos, título, revista/institución, volumen, número, páginas, mes, año y DOI) de **8 fuentes académicas fundamentales** distribuidas en los tres ejes exigidos:
   - *Eje 1 (Auditoría estadística de PRNG):* `NIST2010` (Rukhin *et al.*, 2010), `LEcuyer2007` (L'Ecuyer & Simard, 2007) y `Matsumoto1998` (Matsumoto & Nishimura, 1998).
   - *Eje 2 (Modelado matemático de EGMs, Hojas PAR y RTP):* `Harrigan2009` (Harrigan & Dixon, 2009) y `Harrigan2008` (Harrigan, 2008).
   - *Eje 3 (Percepción visual, características estructurales y efecto Near-Miss):* `Griffiths1993` (Griffiths, 1993), `Reid1986` (Reid, 1986) y `Dixon2013` (Dixon *et al.*, 2013).
3. **Expansión redaccional de `Main.tex`:**
   - Se enriquecieron los párrafos introductorios precisando la naturaleza de las *fruit machines* o *Electronic Gambling Machines* (EGMs), la ilusión cognitiva de equiprobabilidad interfaz-usuario y el rol del mapeo virtual (*virtual reel mapping*).
   - Se creó la subsección **`I-A. Estado del Arte y Trabajos Relacionados`**, estructurada en tres apartados formales (`I-A1`, `I-A2` y `I-A3`) que articulan orgánicamente tanto la literatura clásica previa (`Knuth1997`, `ParkMiller1988`, `Turner2004`, `Law2015`, `Aguirre2026`, `Cochran1952`, `Walpole2012`, `Obando2019`) como las 8 nuevas fuentes.
   - Se profundizó la **Sección II (*Modelado Probabilístico y Fundamentación Estadística*)**, incorporando la formalización del vector de pesos ocultos del firmware $W = \{w_1, w_2, \dots, w_{11}\}$ ($w_k \ll c_k/24$ para premios altos), la condición de sostenibilidad $E_{\text{real}}[R_k] = M_k \cdot w_k < 1.00$, la explicación geométrica de cómo la adyacencia física de `Cereza` y `Manzana` junto a `BAR 50`, `BAR 100` y `77` fabrica artificialmente el efecto *near-miss*, y la conexión del criterio de rechazo ($p < 0.05$) con los protocolos *NIST SP 800-22* y *TestU01*.
4. **Resolución de obstáculos de compilación en TinyTeX (`TeX Live 2026`):** Al compilar localmente en Windows se detectó que la instalación ligera de TinyTeX carecía de algunos paquetes opcionales (`subfigure.sty`, `cite.sty`, `algorithmic.sty`, `IEEEtran.bst` y las métricas TFM de la fuente Courier `pcrr8t`), además de producirse dos advertencias `Overfull \hbox` en las tablas anchas. Todos estos inconvenientes se solucionaron de forma retrocompatible (sin romper la compilación en entornos completos como Overleaf).

#### Fase 2: Revisión Visual del Usuario y Ajustes de Maquetación Bajo Consulta Previa
El usuario adjuntó 4 capturas del PDF generado señalando tres detalles estéticos y estructurales clave, solicitando expresamente **ser consultado antes de aplicar cualquier decisión**:
1. **Observación 1 (Portada):** El bloque de la tercera autora (`3rd Jaqueline Veloz`) aparecía alineado debajo de `1st Melanie Miranda` en el margen izquierdo en lugar de centrarse bajo la fila superior.
   - *Consulta realizada:* ¿Formato `2 autores arriba + Jaqueline centrada abajo` (Recomendado) o `3 autores en una sola fila horizontal`?
   - *Decisión del usuario:* **Dos autores arriba y Jaqueline centrada abajo (`2 + 1 centrado`)**.
2. **Observación 2 (Figura 1):** Las dos imágenes (`maquina_fisica_cr7.jpg` y `simulador_app.jpg`) tenían `width=0.22\textwidth` y se veían pequeñas dentro de la columna.
   - *Consulta realizada:* ¿Mantener en 1 columna ampliando cada imagen al máximo ancho de su mitad (`~47%` de la columna, Recomendado) o pasar a figura de doble columna (`figure*`)?
   - *Decisión del usuario:* **Mantener en 1 columna ampliando cada imagen al máximo ancho de su mitad**.
3. **Observación 3 (Tabla II intercalada en las Referencias):** Las referencias `[1]` a `[12]` aparecían en la página 5, pero en la página 6 aparecía flotando la `Tabla II` en la parte superior y debajo las referencias restantes `[13]` a `[16]`.
   - *Consulta realizada:* ¿Adelantar `Tabla I` y `Tabla II` en el código fuente para que LaTeX las descargue junto a sus secciones correspondientes y las Referencias `[1]–[16]` queden juntas al final (Recomendado), o dejar las tablas al final y forzar un salto antes de Referencias?
   - *Decisión del usuario:* **Adelantar Tabla I y Tabla II en el código para que salgan junto a su texto y las Referencias `[1]–[16]` queden juntas al final**.

> [!IMPORTANT]
> Durante la prueba inicial de este ajuste se calibró la posición exacta de ambas `table*[!t]` en `Main.tex` revisando las capturas renderizadas página por página: cuando `Tabla II` se colocó al final de la Sección II aún se desplazaba a la página 5; al reubicar su declaración justo después de `Figura 1` (inicio de la Sección II), LaTeX colocó `Tabla I` en el tope de la **Página 2**, `Figura 1` en el tope izquierdo de la **Página 3**, `Tabla II` en el tope de la **Página 4**, el cierre de Metodología, Resultados y Conclusiones en la **Página 5**, y las **16 Referencias completas y sin cortes en la Página 6**.

#### Fase 3: Homologación Terminológica de *Palabras clave*
El usuario envió una captura de la primera columna de la Página 1 observando que, mientras el resumen aparecía en español como ***Resumen*—**, la sección inmediatamente inferior seguía diciendo ***Index Terms*—**.
- **Causa técnica diagnosticada:** El paquete `\usepackage[spanish,es-tabla]{babel}` traduce automáticamente los nombres estándar de LaTeX (`\abstractname` $\to$ *Resumen*, `\tablename` $\to$ *Tabla*, `\figurename` $\to$ *Figura*, `\refname` $\to$ *Referencias*), pero no modifica `\IEEEkeywordsname`, que es una macro exclusiva definida en la línea `2614` de `IEEEtran.cls` (`\def\IEEEkeywordsname{Index Terms}`).
- **Solución aplicada:** Se añadió `\renewcommand{\IEEEkeywordsname}{Palabras clave}` justo antes de `\begin{IEEEkeywords}`, logrando uniformidad idiomática total (***Resumen*—** y ***Palabras clave*—**).

---

## 3. Arquitectura Bibliográfica y Estado del Arte (16 Fuentes Activas)

El marco referencial articula **16 obras citadas activamente** en el manuscrito compilado (`[1]` a `[16]` en orden de aparición IEEE), combinando obras fundacionales de computación y estadística con literatura especializada en auditoría de PRNGs y diseño algorítmico/psicológico de máquinas tragamonedas.

```mermaid
flowchart TD
    ROOT["Marco Teorico y Estado del Arte del Articulo IEEE (16 Referencias Activas)"]

    EJE1["Eje 1: Generacion Pseudoaleatoria y Auditoria Estadistica de PRNG"]
    EJE2["Eje 2: Modelado Matematico de EGMs, Hojas PAR y Control del RTP"]
    EJE3["Eje 3: Interfaz Visual, Caracteristicas Estructurales y Efecto Near-Miss"]
    EJE4["Base Inferencial: Bondad de Ajuste Chi-Cuadrado y Criterio de Cochran"]

    ROOT --> EJE1
    ROOT --> EJE2
    ROOT --> EJE3
    ROOT --> EJE4

    EJE1 --> R4["[4] Knuth (1997): Seminumerical Algorithms y pruebas clasicas"]
    EJE1 --> R5["[5] Park y Miller (1988): Generadores congruenciales minimos"]
    EJE1 --> R8["[8] Matsumoto y Nishimura (1998): Mersenne Twister MT19937 (NUEVA)"]
    EJE1 --> R9["[9] L'Ecuyer y Simard (2007): Biblioteca empirica TestU01 (NUEVA)"]
    EJE1 --> R10["[10] Rukhin et al. (2010): Estandar NIST SP 800-22 Rev. 1a (NUEVA)"]

    EJE2 --> R1["[1] Turner y Horbay (2004): Funcionamiento interno de EGMs"]
    EJE2 --> R6["[6] Harrigan y Dixon (2009): PAR Sheets y Virtual Reel Mapping (NUEVA)"]
    EJE2 --> R7["[7] Law (2015): Modelado y simulacion discreta"]
    EJE2 --> R2["[2] Aguirre Graniel (2026): Simulador computacional de tragamonedas"]

    EJE3 --> R3["[3] Griffiths (1993): Fruit machines e ilusion de control (NUEVA)"]
    EJE3 --> R11["[11] Reid (1986): Psicologia del efecto Near-Miss (NUEVA)"]
    EJE3 --> R12["[12] Harrigan (2008): High Award Symbol Ratios y casi aciertos (NUEVA)"]
    EJE3 --> R13["[13] Dixon et al. (2013): Respuesta psicofisiologica al Near-Miss (NUEVA)"]

    EJE4 --> R14["[14] Cochran (1952): Prueba Chi-cuadrado y regla Ek >= 5"]
    EJE4 --> R15["[15] Walpole et al. (2012): Estadistica para ingenieria"]
    EJE4 --> R16["[16] Obando y Arango (2019): Probabilidad e independencia muestral"]
```

### 3.1. Detalle Exhaustivo de las 8 Nuevas Fuentes Académicas Incorporadas

Cada una de las siguientes referencias fue verificada en bases indexadas y añadida al final de [Cite_IEEE.bib](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Cite_IEEE.bib#L86-L186):

1. **`NIST2010` — Referencia `[10]` en el PDF**
   - **Cita completa:** A. Rukhin, J. Soto, J. Nechvatal, M. Smid, E. Barker, S. Leigh, M. Levenson, M. Vangel, D. Banks, A. Heckert, J. Dray, and S. Vo, *"A Statistical Test Suite for Random and Pseudorandom Number Generators for Cryptographic Applications,"* NIST Special Publication 800-22 Rev. 1a, National Institute of Standards and Technology, Gaithersburg, MD, Apr. 2010.
   - **DOI verificado:** `10.6028/NIST.SP.800-22r1a`
   - **Secciones donde se cita:** `I-A1` (Estado del Arte — PRNG), `II-C` (Independencia en evento compuesto Diamante) y `II-D` (Prueba $\chi^2$ y regla de decisión por $p$-valor).
   - **Aporte específico a la investigación:** Constituye el estándar internacional de referencia para auditar secuencias producidas por hardware o software en modalidad de caja negra; respalda el uso de contrastes $\chi^2$ de frecuencia y la evaluación de $p$-valores frente a un umbral $\alpha$ para dictaminar desviaciones sistemáticas respecto a la uniformidad.

2. **`LEcuyer2007` — Referencia `[9]` en el PDF**
   - **Cita completa:** P. L'Ecuyer and R. Simard, *"TestU01: A C Library for Empirical Testing of Random Number Generators,"* *ACM Transactions on Mathematical Software*, vol. 33, no. 4, pp. 1–40, Aug. 2007.
   - **DOI verificado:** `10.1145/1268776.1268777`
   - **Secciones donde se cita:** `I-A1` (Estado del Arte — PRNG) y `II-D` (Fundamentación de la prueba $\chi^2$ e hipótesis).
   - **Aporte específico a la investigación:** Establece el marco formal de las pruebas empíricas sobre generadores cuyo código fuente en ROM/EPROM es inaccesible, demostrando que toda auditoría empírica parte de contrastar las frecuencias observadas de salida frente a una distribución uniforme teórica mediante estadísticos de bondad de ajuste.

3. **`Matsumoto1998` — Referencia `[8]` en el PDF**
   - **Cita completa:** M. Matsumoto and T. Nishimura, *"Mersenne Twister: A 623-Dimensionally Equidistributed Uniform Pseudo-Random Number Generator,"* *ACM Transactions on Modeling and Computer Simulation*, vol. 8, no. 1, pp. 3–30, Jan. 1998.
   - **DOI verificado:** `10.1145/272991.272995`
   - **Secciones donde se cita:** `I-A1` (Estado del Arte — PRNG) y `II-A` (Definición del Espacio Muestral bajo simulación equidistribuida).
   - **Aporte específico a la investigación:** Caracteriza el generador estándar (MT19937, periodo $2^{19937}-1$) utilizado por los motores y lenguajes de programación modernos en aplicaciones móviles recreativas, sirviendo como modelo de referencia para contrastar la Muestra 3 ($M_3$, App Simuladora) frente al firmware comercial de la máquina física ($M_1, M_2$).

4. **`Harrigan2009` — Referencia `[6]` en el PDF**
   - **Cita completa:** K. A. Harrigan and M. J. Dixon, *"PAR Sheets, Probabilities, and Slot Machine Play: Implications for Problem and Non-Problem Gambling,"* *Journal of Gambling Issues*, no. 23, pp. 81–110, Jun. 2009.
   - **DOI verificado:** `10.4309/jgi.2009.23.5`
   - **Secciones donde se cita:** `I` (Introducción), `I-A2` (Modelado de EGMs y Hojas PAR), `II-A` (Partición en $k=11$ categorías y separación de `BAR 50` y `BAR 100`) y `II-B` (Análisis de $E[R_k]$ y vector de pesos ocultos $W$).
   - **Aporte específico a la investigación:** Desentraña mediante hojas técnicas reales de fabricantes (*Probability Accounting Reports*, PAR sheets) cómo el algoritmo de *virtual reel mapping* asigna un número desigual de paradas virtuales en memoria a cada símbolo físico, permitiendo reducir drásticamente la probabilidad real $w_k$ de los premios mayores para asegurar que $\text{RTP} < 100\%$.

5. **`Harrigan2008` — Referencia `[12]` en el PDF**
   - **Cita completa:** K. A. Harrigan, *"Slot Machine Structural Characteristics: Creating Near Misses Using High Award Symbol Ratios,"* *International Journal of Mental Health and Addiction*, vol. 6, no. 3, pp. 353–368, Jul. 2008.
   - **DOI verificado:** `10.1007/s11469-007-9066-8`
   - **Secciones donde se cita:** `I-A3` (Efecto *Near-Miss*), `II-A` (Separación estructural de premios mayores `BAR 50` y `BAR 100`) y `II-B` (Inducción estructural del casi acierto en el tablero de 24 casillas).
   - **Aporte específico a la investigación:** Demuestra matemáticamente la técnica de *high award symbol ratios*: rodear casillas unitarias de jackpot con símbolos de baja paga y alta frecuencia ponderada (en nuestro tablero, `Cereza` $\times 2$ y `Manzana` $\times 5$ flanqueando a `BAR 50`, `BAR 100` y `77`) para fabricar una tasa artificialmente alta de paradas adyacentes al premio mayor.

6. **`Griffiths1993` — Referencia `[3]` en el PDF**
   - **Cita completa:** M. D. Griffiths, *"Fruit Machine Gambling: The Importance of Structural Characteristics,"* *Journal of Gambling Studies*, vol. 9, no. 2, pp. 101–120, Jun. 1993.
   - **DOI verificado:** `10.1007/BF01014863`
   - **Secciones donde se cita:** `I` (Introducción), `I-A3` (Características estructurales) y `II-A` (Hipótesis de transparencia geométrica percibida por el usuario).
   - **Aporte específico a la investigación:** Estudia específicamente las *fruit machines* (máquinas de frutas), documentando cómo el barrido secuencial de luces LED, la simetría visual de las casillas y los estímulos sonoros inducen en el jugador la ilusión de equiprobabilidad física ($1/24$ por casilla) y de habilidad/control.

7. **`Reid1986` — Referencia `[11]` en el PDF**
   - **Cita completa:** R. L. Reid, *"The Psychology of the Near Miss,"* *Journal of Gambling Behavior*, vol. 2, no. 1, pp. 32–39, 1986.
   - **DOI verificado:** `10.1007/BF01019932`
   - **Secciones donde se cita:** `I-A3` (Estado del Arte — *Near-Miss*) y `II-B` (Principio arquitectónico de inducción de casi aciertos).
   - **Aporte específico a la investigación:** Obra seminal que define psicológicamente el *near-miss* ("un tipo especial de fracaso que se aproxima visualmente al éxito") y explica cómo los sistemas comerciales de apuestas están diseñados para producir casi aciertos con mayor frecuencia que el azar puro para reforzar cognitivamente la persistencia en el juego.

8. **`Dixon2013` — Referencia `[13]` en el PDF**
   - **Cita completa:** M. J. Dixon, V. MacLaren, M. Jarick, J. A. Fugelsang, and K. A. Harrigan, *"The Frustrating Effects of Just Missing the Jackpot: Slot Machine Near-Misses Trigger Large Skin Conductance Responses, But No Post-reinforcement Pauses,"* *Journal of Gambling Studies*, vol. 29, no. 4, pp. 661–674, Dec. 2013.
   - **DOI verificado:** `10.1007/s10899-012-9333-x`
   - **Secciones donde se cita:** `I-A3` (Estado del Arte — *Near-Miss*) y `II-B` (Efecto conductual del flanqueo de premios mayores).
   - **Aporte específico a la investigación:** Aporta evidencia experimental psicofisiológica (respuestas elevadas de conductancia dérmica sin pausas post-refuerzo) que explica por qué detener el cursor en una fruta menor contigua a `BAR 100` o `77` dispara la urgencia de seguir apostando inmediatamente a los multiplicadores altos.

### 3.2. Tabla Completa de Correspondencia Bibliográfica en `Main.pdf`

| N.º IEEE | Clave BibTeX | Autor(es) y Año | Origen en el Proyecto | Rol en el Manuscrito |
| :---: | :--- | :--- | :---: | :--- |
| `[1]` | `Turner2004` | Turner & Horbay (2004) | Base inicial | Desacoplamiento visual vs. algorítmico en EGMs |
| `[2]` | `Aguirre2026` | Aguirre Graniel (2026) | Base inicial | Tesis BUAP sobre simulación computacional de tragamonedas |
| `[3]` | `Griffiths1993` | Griffiths (1993) | **Nueva verificada** | Características estructurales en *fruit machines* |
| `[4]` | `Knuth1997` | Knuth (1997) | Base inicial | Teoría clásica de PRNGs y pruebas empíricas (*TAOCP Vol. 2*) |
| `[5]` | `ParkMiller1988` | Park & Miller (1988) | Base inicial | Generadores congruenciales lineales y defectos seriales |
| `[6]` | `Harrigan2009` | Harrigan & Dixon (2009) | **Nueva verificada** | *PAR sheets*, *virtual reel mapping* y control de RTP |
| `[7]` | `Law2015` | Law (2015) | Base inicial | Modelado de simulación discreta y selección ponderada |
| `[8]` | `Matsumoto1998` | Matsumoto & Nishimura (1998) | **Nueva verificada** | Algoritmo *Mersenne Twister* (MT19937) equidistribuido |
| `[9]` | `LEcuyer2007` | L'Ecuyer & Simard (2007) | **Nueva verificada** | Batería empírica *TestU01* para auditoría de PRNGs |
| `[10]` | `NIST2010` | Rukhin *et al.* (2010) | **Nueva verificada** | Estándar *NIST SP 800-22 Rev. 1a* (auditoría $\chi^2$ y $p$-valor) |
| `[11]` | `Reid1986` | Reid (1986) | **Nueva verificada** | Formulación psicológica clásica del efecto *near-miss* |
| `[12]` | `Harrigan2008` | Harrigan (2008) | **Nueva verificada** | *High award symbol ratios* alrededor de casillas jackpot |
| `[13]` | `Dixon2013` | Dixon *et al.* (2013) | **Nueva verificada** | Activación autonómica y ausencia de pausa tras *near-miss* |
| `[14]` | `Cochran1952` | Cochran (1952) | Base inicial | Teoría asintótica de $\chi^2$ y condición $E_k \ge 5$ |
| `[15]` | `Walpole2012` | Walpole *et al.* (2012) | Base inicial | Inferencia estadística aplicada a ingeniería |
| `[16]` | `Obando2019` | Obando López & Arango (2019) | Base inicial | Probabilidad, independencia de ensayos y grados de libertad |

*(Nota: El registro `Cita1` de Balseca Dahua et al. permanece en `Cite_IEEE.bib` únicamente como plantilla institucional original del archivo BibTeX, por lo que BibTeX lo omite automáticamente del listado impreso al no ser invocado con `\cite{}`).*

---

## 4. Modelado Matemático y Parámetros Estadísticos Inamovibles

Todos los parámetros cuantitativos del estudio se conservaron de forma estricta e inalterada, fortaleciendo su demostración formal dentro de las Secciones II y III de [Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex).

### 4.1. Arquitectura Dual del Sistema: Geometría Visual vs. Firmware PRNG

```mermaid
flowchart LR
    subgraph UI["Interfaz Fisica / Visual (Ilusion Cognitiva)"]
        T24["Circuito Perimetral Cerrado de N = 24 Casillas LED Identicas"]
        EQ["Percepcion del Jugador: P(s_i) = 1/24 = 4.17% por casilla"]
        PTEO["Probabilidad Visual por Categoria: P(F_k) = c_k / 24"]
        T24 --> EQ --> PTEO
    end

    subgraph FW["Arquitectura Interna de Software / Firmware Comercial"]
        PRNG["Microcontrolador + Algoritmo PRNG"]
        MAP["Tabla Oculta de Pesos Ponderados W = {w_1, ..., w_11}"]
        COND["Restriccion Financiera: w_k << c_k/24 en premios altos para forzar E_real[R_k] = M_k * w_k < 1.00"]
        NM["Efecto Near-Miss: Alta parada en Cereza (x2) y Manzana (x5) contiguas a BAR 50, BAR 100 y 77"]
        PRNG --> MAP --> COND --> NM
    end

    AUDIT["Auditoria Estadistica de Caja Negra: Prueba Chi-Cuadrado (k = 11, gl = 10, alpha = 0.05, Critico = 18.307)"]
    PTEO -->|"Frecuencia Esperada E_k = 240 * (c_k / 24)"| AUDIT
    NM -->|"Frecuencia Observada Empirica O_k"| AUDIT
```

### 4.2. Formulación Matemática Completa (Ecuaciones 1 a 8 de `Main.tex`)

1. **Probabilidad uniforme discreta por casilla individual ($N = 24$):**
   $$P(s_i) = \frac{1}{N} = \frac{1}{24} \approx 0.04167 \quad (4.17\%), \quad \forall i \in \{1, \dots, 24\}$$

2. **Probabilidad teórica por categoría ($k = 11$ categorías mutuamente excluyentes):**
   $$P(F_k) = \frac{c_k}{24}, \quad \text{con } \sum_{k=1}^{11} c_k = 24 \implies \sum_{k=1}^{11} P(F_k) = 1$$
   *Justificación técnica de $k = 11$ (frente a los 9 botones físicos):* El botón superior agrupa la apuesta al símbolo `BAR`, pero en el circuito perimetral existen dos casillas contiguas con pagos radicalmente distintos: **`BAR 50`** ($\times 50$) y **`BAR 100`** ($\times 100$). Dado que el firmware pondera el riesgo financiero de cada multiplicador por separado en su hoja PAR, deben auditarse como categorías independientes ($c_9 = 1$ y $c_{10} = 1$), sumadas a las 8 figuras estándar y a la categoría de evento especial `Diamante / Giro Extra` ($c_{11} = 2$).

3. **Esperanza matemática del retorno ($E[R_k]$) por unidad apostada bajo uniformidad:**
   $$E[R_k] = M_k \cdot P(F_k) = M_k \cdot \left(\frac{c_k}{24}\right)$$

4. **Frecuencia teórica esperada para $n$ giros independientes:**
   $$E_k = n \cdot P(F_k) = n \cdot \left(\frac{c_k}{24}\right)$$

5. **Estadístico de bondad de ajuste Chi-cuadrado de Pearson:**
   $$\chi^2 = \sum_{k=1}^{11} \frac{(O_k - E_k)^2}{E_k}$$

6. **Grados de libertad ($\nu$) sin estimación de parámetros muestrales ($m = 0$):**
   $$\nu = k - 1 - m = 11 - 1 - 0 = 10 \text{ grados de libertad}$$

7. **Umbral crítico de rechazo para $\alpha = 0.05$ ($95\%$ de confianza):**
   $$\chi^2_{\text{crítico}} = \chi^2_{0.05, 10} = 18.307$$

8. **Determinación del tamaño muestral mediante el criterio estructural de Cochran ($E_k \ge 5$):**
   Dado que existen 5 categorías unitarias ($c_k = 1 \implies P_{\min} = 1/24$):
   $$n_{\min} \cdot \left(\frac{1}{24}\right) \ge 5 \implies n_{\min} \ge 120 \text{ giros}$$
   Se fija el doble del mínimo teórico, **$n = 240$ giros por escenario**, logrando frecuencias esperadas **exactas y enteras** con $E_{\min} = 240 \cdot (1/24) = 10 \ge 5$ (cero error de redondeo en punto flotante y alta potencia estadística).

### 4.3. Parametrización Completa y Demostración de Inviabilidad Financiera bajo Uniformidad

| # | Categoría ($F_k$) | Casillas ($c_k$) | Prob. Teórica $P(F_k)$ | Porcentaje | Frec. Esperada $E_k$ ($n=240$) | Mult. Físico ($M_k$) | Retorno Esperado $E[R_k]$ | Diagnóstico Financiero bajo Azar Puro |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| 1 | **Cereza** | 7 | $7/24$ | $29.17\%$ | **70** | $\times 2$ | $0.5833$ ($58.3\%$) | Favorable a la casa ($\text{RTP} < 100\%$) |
| 2 | **Manzana** | 4 | $4/24$ | $16.67\%$ | **40** | $\times 5$ | $0.8333$ ($83.3\%$) | Favorable a la casa ($\text{RTP} < 100\%$) |
| 3 | **Naranja** | 2 | $2/24$ | $8.33\%$ | **20** | $\times 10$ | $0.8333$ ($83.3\%$) | Favorable a la casa ($\text{RTP} < 100\%$) |
| 4 | **Coco (Fruta verde)** | 2 | $2/24$ | $8.33\%$ | **20** | $\times 15$ | **$1.2500$ ($125.0\%$)** | **Deficitario para la casa ($>100\%$)** |
| 5 | **Campana** | 2 | $2/24$ | $8.33\%$ | **20** | $\times 20$ | **$1.6667$ ($166.7\%$)** | **Deficitario para la casa ($>100\%$)** |
| 6 | **Sandía** | 1 | $1/24$ | $4.17\%$ | **10** | $\times 20$ | $0.8333$ ($83.3\%$) | Favorable a la casa ($\text{RTP} < 100\%$) |
| 7 | **Estrella** | 1 | $1/24$ | $4.17\%$ | **10** | $\times 30$ | **$1.2500$ ($125.0\%$)** | **Deficitario para la casa ($>100\%$)** |
| 8 | **Doble Siete (77)** | 1 | $1/24$ | $4.17\%$ | **10** | $\times 40$ | **$1.6667$ ($166.7\%$)** | **Deficitario para la casa ($>100\%$)** |
| 9 | **BAR 50** | 1 | $1/24$ | $4.17\%$ | **10** | $\times 50$ | **$2.0833$ ($208.3\%$)** | **Altamente deficitario ($>200\%$)** |
| 10 | **BAR 100** | 1 | $1/24$ | $4.17\%$ | **10** | $\times 100$ | **$4.1667$ ($416.7\%$)** | **Críticamente deficitario ($>400\%$)** |
| 11 | **Diamante / Giro Extra** | 2 | $2/24$ | $8.33\%$ | **20** | *Re-spin* | Evento compuesto | Se registra solo parada primaria |
| **Total** | **11 Categorías** | **24** | **$1.0000$** | **$100.00\%$** | **240** | --- | --- | **6 de 10 apuestas superan el 100%** |

```mermaid
xychart-beta
    title "Retorno Esperado Teorico E[Rk] (%) bajo Uniformidad vs. Umbral de la Casa (100%)"
    x-axis ["Cereza", "Manzana", "Naranja", "Sandia", "Coco", "Estrella", "Campana", "77", "BAR 50", "BAR 100"]
    y-axis "Retorno Esperado (%)" 0 --> 450
    bar [58.3, 83.3, 83.3, 83.3, 125.0, 125.0, 166.7, 166.7, 208.3, 416.7]
    line [100, 100, 100, 100, 100, 100, 100, 100, 100, 100]
```

### 4.4. Tratamiento Estadístico Riguroso del Evento Compuesto (`Diamante / Once More`)

```mermaid
stateDiagram-v2
    state "Inicio de Ensayo Independiente i (Moneda jugada)" as S0
    state "Barrido Perimetral del Cursor LED (24 posiciones)" as S1
    state "Parada Primaria en Figura Estandar o BAR (F1 a F10)" as S2
    state "Parada Primaria en Diamante / Once More (F11)" as S3
    state "Registro Estadistico Valido: Suma +1 al vector O_k (Total fijo n = 240)" as REG
    state "Subrutina Secundaria Re-Spin (Ilumina 1 a 3 luces extra condicionadas)" as BONUS
    state "Excluido del conteo principal O_k para no violar independencia ni alterar n = 240" as EXCL

    [*] --> S0
    S0 --> S1
    S1 --> S2 : Detencion directa
    S1 --> S3 : Detencion en casilla lateral Once More
    S2 --> REG
    S3 --> REG : Se contabiliza unicamente la parada primaria en F11
    S3 --> BONUS : Efecto de juego secundario
    BONUS --> EXCL
    REG --> [*]
```

---

## 5. Diseño Experimental Multi-Escenario ($N_{\text{total}} = 720$ Giros)

El protocolo experimental contrasta tres muestras independientes de $n = 240$ giros cada una para responder simultáneamente tres preguntas de investigación en ingeniería de software y estadística:

```mermaid
flowchart TD
    DESIGN["Protocolo Experimental Multi-Escenario (N_total = 720 Giros Auditados)"]

    M1["Muestra 1 (M1 - 13h00 / 1:00 PM): Maquina Fisica al Mediodia (n = 240 giros)"]
    M2["Muestra 2 (M2 - 16h00 / 4:00 PM): Maquina Fisica en la Tarde (n = 240 giros)"]
    M3["Muestra 3 (M3 - Simulador Digital): App Movil de 24 Casillas (n = 240 giros)"]

    DESIGN --> M1
    DESIGN --> M2
    DESIGN --> M3

    M1 --> Q1["Evalua sesgo estatico del firmware en flujo moderado"]
    M2 --> Q2["Evalua si el algoritmo cambia dinamicamente segun hora o recaudacion acumulada en tolva"]
    M3 --> Q3["Evalua PRNG recreativo sin dinero real (ej. Mersenne Twister) vs. placa comercial"]

    CSV["Consolidacion en plantilla_recoleccion_datos.csv (Verificacion suma exacta = 240 por columna)"]
    Q1 --> CSV
    Q2 --> CSV
    Q3 --> CSV

    PY["Procesamiento con calcular_chi_cuadrado.py (scipy.stats.chisquare, gl = 10, alpha = 0.05)"]
    CSV --> PY

    DEC{"Comparacion Estadistica: Chi2_calc > 18.307 (p-valor < 0.05)?"}
    PY --> DEC

    H1["SI: Se RECHAZA H0 (95% confianza) -> Evidencia formal de manipulacion algoritmica y pesos no uniformes"]
    H0["NO: No se rechaza H0 -> Muestra compatible con generador pseudoaleatorio uniforme discreto"]

    DEC -->|"Chi2_calc > 18.307"| H1
    DEC -->|"Chi2_calc <= 18.307"| H0
```

---

## 6. Ingeniería Tipográfica y Soluciones Técnicas en `IEEEtran.cls`

Esta sección documenta todas las intervenciones técnicas aplicadas sobre [Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex) para resolver tanto problemas de compilación como requerimientos estéticos del formato IEEE en español, **sin modificar ni una sola línea del archivo oficial [IEEEtran.cls](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/IEEEtran.cls) entregado por el docente**.

### 6.1. Solución 1: Centrado Simétrico del Tercer Autor (`2 + 1 centrado`)
- **Problema:** En modo `[conference]`, `IEEEtran.cls` (líneas `4689–4732` y `4813–4814`) envuelve `\author{...}` dentro de una tabla interna `\begin{@IEEEauthorhalign} ... \end{@IEEEauthorhalign}` flanqueada por `\hfill`, donde cada `\and` ejecuta `\end{@IEEEauthorhalign}\hfill\begin{@IEEEauthorhalign}`. Cuando hay 3 autores separados por `\and` estándar y la anchura supera una línea, LaTeX salta de renglón dejando el tercer bloque pegado al margen izquierdo debajo del primer autor.
- **Solución implementada ([Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex#L20-L26) y línea `53`):** Se definió el comando limpio `\linebreakand` que cierra la fila superior con `\hfill\mbox{}\par` y abre una nueva fila centrada con `\mbox{}\hfill`:
  ```latex
  \makeatletter
  \newcommand{\linebreakand}{%
    \end{@IEEEauthorhalign}
    \hfill\mbox{}\par
    \mbox{}\hfill\begin{@IEEEauthorhalign}%
  }
  \makeatother
  ```
  Al usar `\and` entre Melanie Miranda y Fredy Cárdenas, y `\linebreakand` antes de Jaqueline Veloz, el tercer bloque queda matemáticamente centrado en el eje vertical de la portada.

### 6.2. Solución 2: Ampliación Óptima de la `Figura 1` en Columna Simple
- **Problema:** Originalmente las imágenes usaban `width=0.22\textwidth` (aproximadamente el $45\%$ de una columna, pero sin control de contenedor ni altura), luciendo demasiado pequeñas en la página.
- **Solución implementada ([Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex#L7-L8) y líneas `168–180`):** Se amplió el contenedor de cada subfigura a `0.475\columnwidth` y se definió `\setlength{\subfigwidth}{0.465\columnwidth}` con `height=4.8cm,keepaspectratio`, maximizando la legibilidad visual del circuito de 24 casillas físicas y de la interfaz de la app móvil sin invadir el medianil entre columnas:
  ```latex
  \begin{figure}[!t]
  \centering
  \setlength{\subfigwidth}{0.465\columnwidth}
  \subfigure[Máquina física perimetral]{
      \includegraphics[width=\subfigwidth,height=4.8cm,keepaspectratio]{PICTURE/maquina_fisica_cr7.jpg}
  }
  \hfill
  \subfigure[Aplicación simuladora digital]{
      \includegraphics[width=\subfigwidth,height=4.8cm,keepaspectratio]{PICTURE/simulador_app.jpg}
  }
  \caption{Sistemas bajo estudio: (a) Máquina recreativa física de circuito perimetral de 24 casillas con diferenciación BAR 50 y BAR 100; (b) Interfaz del simulador digital equivalente.}
  \label{fig:maquinas}
  \end{figure}
  ```

### 6.3. Solución 3: Descarga Temprana de `table*` para Evitar el Corte de Referencias
- **Problema:** En el motor de dos columnas de LaTeX, todo entorno de ancho completo (`table*` o `figure*`) se coloca **como mínimo en el tope de la página siguiente** a donde aparece en el código fuente. Como originalmente la `Tabla II` estaba declarada al final de la Sección III (página 5), LaTeX la empujaba al tope de la página 6, partiendo la sección de `Referencias` en dos bloques desconectados (`[1]–[12]` en pág. 5 y `[13]–[16]` debajo de la `Tabla II` en pág. 6).
- **Solución implementada:** Se adelantaron estratégicamente las declaraciones con modificador `[!t]` sin alterar ninguna referencia cruzada (`\ref{tab:parametrizacion}` y `\ref{tab:matriz_muestreo}`):
  - `Tabla I` declarada en la Sección I ([Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex#L87-L113)) $\to$ se renderiza en el tope de la **Página 2**.
  - `Figura 1` declarada al inicio de la Sección II ([Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex#L168-L180)) $\to$ se renderiza en el tope izquierdo de la **Página 3**.
  - `Tabla II` declarada inmediatamente después en la Sección II ([Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex#L182-L208)) $\to$ se renderiza en el tope de la **Página 4** (justo acompañando el inicio de la Sección III de Metodología).
  - Las **Referencias `[1]` a `[16]`** quedan agrupadas de forma limpia e ininterrumpida en la **Página 6**.

```mermaid
flowchart LR
    P1["Pagina 1: Titulo, Autores (2 arriba + 1 centrado), Resumen, Palabras clave, Inicio Seccion I y Pie ESPOCH"]
    P2["Pagina 2: Tabla I (ancho completo arriba) + Seccion I-A (Estado del Arte: I-A1, I-A2, I-A3)"]
    P3["Pagina 3: Figura 1 ampliada (tope izq.) + Cierre Seccion I + Secciones II-A y II-B (Ec. 1 a 3)"]
    P4["Pagina 4: Tabla II (ancho completo arriba) + Fin Seccion II-B + Secciones II-C y II-D (Ec. 4 a 6)"]
    P5["Pagina 5: Cierre Seccion II-D (Ec. 7) + Seccion III (Ec. 8, M1/M2/M3) + Secciones IV y V"]
    P6["Pagina 6: Seccion de Referencias Bibliograficas [1] a [16] completa y sin tablas intercaladas"]

    P1 --> P2 --> P3 --> P4 --> P5 --> P6
```

### 6.4. Solución 4: Traducción de *Index Terms* a *Palabras clave*
- **Problema:** `babel` con opción `spanish` traduce `\abstractname` a *Resumen*, pero `IEEEtran.cls` (línea `2614`) fija `\def\IEEEkeywordsname{Index Terms}`.
- **Solución implementada ([Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex#L76)):**
  ```latex
  \renewcommand{\IEEEkeywordsname}{Palabras clave}
  \begin{IEEEkeywords}
  aleatoriedad, bondad de ajuste Chi-cuadrado, distribución uniforme, generador de números pseudoaleatorios (PRNG), máquinas tragamonedas perimetrales, retorno al jugador (RTP).
  \end{IEEEkeywords}
  ```

### 6.5. Solución 5: Compatibilidad Dual TinyTeX Local / Overleaf y Eliminación de Errores Tipográficos
Para que el proyecto compile sin errores tanto en distribuciones ligeras de Windows (`TinyTeX`) como en distribuciones completas (`Overleaf` / `TeX Live Full`):
1. **Fallbacks condicionales de paquetes y estilo BibTeX:**
   - `\IfFileExists{subfigure.sty}{\usepackage{subfigure}}{...}` (empleando doble hash `##1` y `##2` dentro de la rama falsa para evitar el error de expansión de macros `Illegal parameter number in definition of \reserved@a`).
   - `\IfFileExists{cite.sty}{\usepackage{cite}}{}` y `\IfFileExists{algorithmic.sty}{\usepackage{algorithmic}}{}`.
   - `\IfFileExists{IEEEtran.bst}{\bibliographystyle{IEEEtran}}{\bibliographystyle{ieeetr}}`.
2. **Corrección de fuente monoespaciada (`\texttt`):** Ante la falta de métricas Adobe Courier (`pcrr8t`) en TinyTeX al procesar `\texttt{scipy.stats.chisquare}`, se configuró `\renewcommand{\ttdefault}{lmtt}` (*Latin Modern Typewriter*, Type 1 vectorial).
3. **Eliminación de desbordamientos horizontales (`Overfull \hbox`):** Se envolvieron los entornos `tabular` de las Tablas I y II dentro de `\resizebox{\textwidth}{!}{% ... %}` eliminando los desbordamientos de `62.04pt` y `146.07pt`.

---

## 7. Guía Operativa para Completar el 100% del Estudio (Fase Final)

> [!TIP]
> Cuando el equipo finalice el trabajo de campo de los **720 giros** ($240$ a las 13h00, $240$ a las 16h00 y $240$ en el simulador móvil), solo deberán seguir estos 4 pasos para pasar del avance del 50% al artículo definitivo al 100%:

1. **Registrar los conteos empíricos en el CSV:**
   Abrir [plantilla_recoleccion_datos.csv](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/plantilla_recoleccion_datos.csv) y reemplazar los ceros de las columnas `observada_13h00`, `observada_16h00` y `observada_simulador` verificando que cada columna sume exactamente `240` (recordando anotar en `Diamante_Giro_Extra` únicamente la parada primaria del giro).
2. **Ejecutar el script de auditoría estadística:**
   Ejecutar en terminal desde la carpeta del proyecto:
   ```powershell
   python calcular_chi_cuadrado.py
   ```
   El script [calcular_chi_cuadrado.py](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/calcular_chi_cuadrado.py) devolverá automáticamente $\chi^2_{13\text{h}}$, $\chi^2_{16\text{h}}$ y $\chi^2_{\text{sim}}$, sus $p$-valores exactos con $\nu = 10$ grados de libertad y el dictamen frente a $\chi^2_{0.05, 10} = 18.307$.
3. **Volcar resultados en `Main.tex`:**
   - Reemplazar las celdas `\textit{[En registro]}` y `\textit{[Por calcular]}` de la **Tabla II** ([Main.tex](file:///c:/Users/Fredy%20Flow/Desktop/FREDYFLOW/Kit_Avance_Articulo_IEEE_Tragamonedas-v2/Main.tex#L190-L202)) con las frecuencias reales y aportes $\frac{(O_k - E_k)^2}{E_k}$.
   - Actualizar el título de las Secciones IV y V quitando la palabra *"Preliminares"* y reportando los tres estadísticos obtenidos, el análisis comparativo entre horarios (13h00 vs. 16h00) y la comparación entre hardware comercial y app simuladora.
4. **Recompilar el PDF final (cerrando antes el visor PDF para evitar bloqueo de archivo en Windows):**
   ```powershell
   pdflatex -interaction=nonstopmode Main.tex
   bibtex Main
   pdflatex -interaction=nonstopmode Main.tex
   pdflatex -interaction=nonstopmode Main.tex
   ```
