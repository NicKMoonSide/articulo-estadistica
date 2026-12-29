# Estadística en Tragamonedas (chat de Gemini, versión detallada)

- Original: https://share.gemini.google/obZZo5HeA0y0
- Creado: 9 nov 2026 | Publicado: 28 dic 2026
- Reorganizado y redactado de nuevo; no es transcripción literal. Las imágenes y archivos adjuntos no vienen en el texto.

## Índice
1. Contexto
2. Propuestas de tema
3. Comparación y procesos de trabajo
4. Estructura del artículo
5. Plantilla e indicaciones del docente
6. Tablero y categorías
7. Modelo matemático y metodología
8. Contenido del avance (50%)
9. Diapositivas
10. Guion de exposición
11. Preguntas del ingeniero
12. Cambios finales
13. Kit LaTeX y referencias
14. Uso en Antigravity y prompt
15. Puntos a revisar

---

## 1. Contexto
- Artículo de Estadística, carrera de Software (ESPOCH).
- Objeto: máquinas tragamonedas de circuito perimetral ("máquinas de frutas" o "pikachus"), modelos vistos en fotos: Futurama, Chicken Little, CR7.
- Se compartió el sílabo (SÍLABO_EP_SOFT.pdf).
- Integrantes: Melanie Miranda (7702), Fredy Cárdenas (7650), Jaqueline Veloz (7421).

### Relación con el sílabo
| Unidad | Aplicación |
|---|---|
| 1 | Frecuencias, histogramas, media, mediana, moda, varianza, desviación, cajas |
| 2 | Espacio muestral, probabilidad, distribución uniforme y binomial, independencia, probabilidad condicional |
| 3 | Hipótesis, valor p, Chi-cuadrado, intervalos de confianza |
| 4 | Correlación de Pearson, regresión lineal simple/múltiple |
| 5 | Tamaño de muestra, diseño de experimentos, no paramétricas |

## 2. Propuestas de tema

### Opción 1 (ELEGIDA): auditoría Chi-cuadrado
- Título: Evaluación de la aleatoriedad en máquinas tragamonedas electrónicas perimetrales mediante la prueba de bondad de ajuste Chi-cuadrado.
- Idea: comparar frecuencia observada de cada figura con la esperada según las casillas que ocupa.
- H0: distribución uniforme en las 24 casillas. H1: el software sesga hacia casillas de menor pago.

### Opción 2: simulación vs. máquina real
- Título: Modelado probabilístico y análisis del RTP: PRNG uniformes vs. algoritmos ponderados.
- Script en Python o R que replica el tablero; miles de jugadas con algoritmo justo y con pesos; saldo, intervalos de confianza y rachas (binomial).

### Opción 3: ¿la máquina "tiene memoria"?
- Título: Independencia de eventos y regresión sobre la tasa de aciertos según créditos apostados.
- Prueba creencias como "paga más cuando está llena" o "se cierra tras un premio alto".

## 3. Comparación y procesos

| Criterio | Opción 1 | Opción 3 |
|---|---|---|
| Pros | Aplica hipótesis directamente; cálculo automatizable; veredicto claro | Probabilidad condicional y bivariada; problema atractivo; dispersión, residuos, regresión |
| Contras | Registrar 300-500 giros; solo frecuencias estáticas | Datos densos (orden, saldo, apuesta, retorno); riesgo de correlación casi cero |
| Tiempo | Menor | Cerca del doble |

### Proceso opción 1
1. Mapear el tablero y la probabilidad teórica de cada figura.
2. Registrar solo la figura ganadora de cada giro en una hoja de cálculo.
3. Tabular frecuencias observadas y esperadas.
4. Calcular Chi-cuadrado y valor p.
5. Concluir si hay sesgo significativo.

### Proceso opción 3
1. Variables: saldo inicial, apuesta, figura, premio, saldo final.
2. Bloques de 100 giros, máquina llena vs. con pocos créditos.
3. Probabilidad condicional respecto al giro anterior.
4. Regresión y Pearson entre apuesta y retorno.
5. Análisis de residuos.

### División para 3 integrantes
| Rol | Tareas | Herramientas |
|---|---|---|
| Datos | Diseñar CSV, recolectar, limpiar | Hojas de cálculo, Git |
| Análisis | Scripts, Chi-cuadrado, gráficos | Python o R (ggplot2) |
| Redacción | Marco teórico, integración, interpretación, referencias | Overleaf, Zotero |

## 4. Estructura del artículo

### IMRDC
- **Introducción:** funcionamiento (microcontrolador, PRNG), problema (apariencia vs. programación), fundamento breve, objetivo e hipótesis.
- **Metodología:** tablero, tamaño de muestra, recolección, variables, ecuaciones, alfa = 0.05, software.
- **Resultados:** tabla observado vs. esperado, gráficos, estadístico, gl, valor p. Sin juicios.
- **Discusión:** interpretación, posible weighted random choice, limitaciones (desgaste, muestra, sin acceso al código).
- **Conclusiones:** 3-4 hallazgos con cifras.

### IMRDC vs. IEEE
| Criterio | IMRDC | IEEE |
|---|---|---|
| Secciones | Intro, Metodología, Resultados, Discusión, Conclusiones | Intro, Marco Teórico, Metodología, Resultados y Discusión, Conclusiones |
| Fórmulas | En Metodología | En Marco Teórico |
| Cuándo | Artículo corto y práctico | Si evalúan la teoría a fondo |

## 5. Plantilla e indicaciones del docente
- ZIP IEEE_LatexTemplateKit: `Main.tex`, `IEEEtran.cls` (dos columnas), `Cite_IEEE.bib`, `PICTURE/DARTH_VADER.png`.
- Subirlo a Overleaf: New Project > Upload Project.
- Los enlaces del docente son convocatorias de congresos (Call for Papers), no buscadores de fuentes. Fuentes: Google Scholar, IEEE Xplore, Scopus.
- Única otra indicación: entregar un avance de la mitad del artículo.

## 6. Tablero y categorías
| Categoría | Pago | Casillas | Ubicación | P | E (n=240) |
|---|---|---|---|---|---|
| Cereza | x2 | 7 | 1 arriba, 2 derecha, 2 abajo, 2 izquierda | 29.17% | 70 |
| Manzana | x5 | 4 | 1 por lado | 16.67% | 40 |
| Naranja | x10 | 2 | Esquinas sup. izq. e inf. der. | 8.33% | 20 |
| Coco | x15 | 2 | Esquinas sup. der. e inf. izq. | 8.33% | 20 |
| Campana | x20 | 2 | Junto a las esquinas de Naranja | 8.33% | 20 |
| Sandía | x20 | 1 | Lateral sup. derecho | 4.17% | 10 |
| Estrella | x30 | 1 | Lateral inf. izquierdo | 4.17% | 10 |
| 77 | x40 | 1 | Centro fila inferior | 4.17% | 10 |
| BAR 50 | x50 | 1 | Centro fila superior | 4.17% | 10 |
| BAR 100 | x100 | 1 | Centro fila superior | 4.17% | 10 |
| Diamante / Once More | Re-spin | 2 | Centro de columnas laterales | 8.33% | 20 |
| **Total** | | **24** | | **100%** | **240** |

**Diamante:** al caer, vuelve a girar y puede dar 1 a 3 frutas. Se registra solo la parada primaria; las frutas del bono no se suman (independencia y n fijo). Pueden describirse aparte.

## 7. Modelo matemático y metodología

$$P(F_k)=\frac{c_k}{24},\qquad E_k=n\cdot P(F_k),\qquad \chi^2=\sum_{k=1}^{11}\frac{(O_k-E_k)^2}{E_k}$$

- H0: O_k = E_k. H1: O_k distinto de E_k.
- k = 11, gl = 10, alfa = 0.05, valor crítico = 18.307.
- Regla: si Chi-cuadrado > 18.307 se rechaza H0.

### Tamaño de muestra
- Proporciones (Z=1.96, p=0.5, e=0.05): n aprox. 384.
- Cochran (E >= 5): mínimo 120 giros.
- Elegido: 240 por muestra, E mínima = 10.

### Muestras
| Muestra | Escenario | Giros |
|---|---|---|
| 1 | Máquina física, 13h00 | 240 |
| 2 | Máquina física, 16h00 | 240 |
| 3 | App simuladora | 240 |

### Retorno esperado por crédito (P x pago)
| Figura | E[R] |
|---|---|
| Cereza | 0.58 |
| Manzana, Naranja, Sandía | 0.83 |
| Coco, Estrella | 1.25 |
| Campana, 77 | 1.67 |
| BAR 50 | 2.08 |
| BAR 100 | 4.17 |

Valores mayores que 1 implican que una máquina uniforme perdería dinero en esa apuesta.

## 8. Avance (50%)
- **Título:** Auditoría estadística de aleatoriedad en máquinas tragamonedas electrónicas perimetrales mediante Chi-cuadrado.
- **Resumen** (bilingüe): problema, método, propósito, muestreo.
- **Introducción:** contexto (microcontrolador, LEDs, contadores); problema (24 casillas sugieren azar puro, posible PRNG ponderado); objetivo (evaluar si la distribución es uniforme).
- **Modelado:** espacio muestral, probabilidades, hipótesis, estadístico, Diamante.
- **Metodología:** tablero, muestra, tres escenarios, tablas de parámetros.
- **Pendiente:** Resultados y Conclusiones.

## 9. Diapositivas (12, colores azul acero, gris y crema)
| # | Contenido |
|---|---|
| 1 | Portada |
| 2 | Contexto técnico (imagen del simulador) |
| 3 | Problema: apariencia, sospecha técnica, conflicto |
| 4 | Pregunta e hipótesis |
| 5 | Objetivo y 5 pasos: mapear, muestra, registro, prueba, conclusión |
| 6 | Modelo probabilístico |
| 7 | Mapeo del circuito |
| 8 | Fórmulas |
| 9 | Muestreo (actualizada a 3 muestras) |
| 10 | Tabla base (actualizada) |
| 11 | Criterio (actualizado: 18.307, gl=10) |
| 12 | Agradecimiento |

## 10. Guion (7 minutos)
El último Word (v4, aprox. 820 palabras, 6:30) NO incluye los cambios finales. Abajo, ya actualizado y resumido.

### Melanie (1-5, 2:45)
1. Saludo, integrantes y título.
2. Circuito de 24 casillas, botonera de 9 figuras, 2 casillas de giro extra, PRNG.
3. Apariencia de 1/24 por casilla (Cereza 7 vs. 77 con 1); posible probabilidad ponderada; premios altos harían perder al operador.
4. ¿El algoritmo es uniforme o está sesgado? H0 y H1; umbral 18.307.
5. Objetivo y cinco pasos.

### Fredy (6-9, 2:15)
6. 24 casillas, 11 categorías, probabilidad base 4.17%.
7. Cereza 7, Manzana 4; Naranja, Coco, Campana y Diamante 2; Sandía, Estrella, 77, BAR 50 y BAR 100 1.
8. Las tres fórmulas.
9. Tres muestras de 240 giros; ninguna esperada menor a 5.

### Jaqueline (10-12, 1:30)
10. Esperadas: 70, 40, 20 y 10.
11. Alfa 0.05, gl 10, crítico 18.307 y regla de decisión.
12. Agradecimiento.

## 11. Preguntas del ingeniero
| Pregunta | Respuesta |
|---|---|
| ¿Por qué 240 giros? | Cochran exige E >= 5; con 240 la figura más rara espera 10 |
| ¿Por qué aislar el Diamante? | Mantener independencia y n fijo |
| ¿Relación con software? | Auditoría de caja negra de un PRNG, posible ponderación y RTP |
| ¿gl y frontera? | gl = 10, crítico 18.307 (actualizado) |

## 12. Cambios finales
- BAR 50 y BAR 100 separados: k 10 a 11, gl 9 a 10, crítico 16.919 a 18.307.
- Recomendación del ingeniero: varios horarios y app simuladora.
- Actualizados: artículo y diapositivas.

## 13. Kit LaTeX y referencias
`Kit_Avance_Articulo_IEEE_Tragamonedas-v2.zip` (se descarga desde Gemini):
- `Main.tex`, `IEEEtran.cls`, `Cite_IEEE.bib`
- `PICTURE/`: maquina_fisica_cr7.jpg, maquina_futurama.jpg, maquina_chicken_little.jpg, simulador_app.jpg (sin DARTH_VADER.png)
- `plantilla_recoleccion_datos.csv`, `calcular_chi_cuadrado.py`, `INSTRUCCIONES_PROYECTO.md`

Referencias mencionadas: Cita1 (plantilla), Cochran, Walpole, Knuth, Park & Miller, Turner & Horbay, Law, y:

```bibtex
@BOOK{Obando2019,
  author={Obando L{\'o}pez, Jorge and Arango Londo{\~n}o, Nicol{\'a}s},
  title={Probabilidad y estad{\'\i}stica},
  publisher={Fondo Editorial EIA},
  year={2019},
  isbn={978-958-52367-3-8},
  url={https://elibro.net/es/lc/espoch/titulos/125705}
}

@MASTERSTHESIS{Aguirre2026,
  author={Aguirre Graniel, M.},
  title={Creaci{\'o}n y an{\'a}lisis de un simulador computacional de una m{\'a}quina tragamonedas a trav{\'e}s del uso de lenguaje de programaci{\'o}n {Visual Basic for Applications}},
  school={Benem{\'e}rita Universidad Aut{\'o}noma de Puebla},
  year={2026},
  type={Tesis de licenciatura},
  url={https://hdl.handle.net/20.500.12371/34605},
  note={Accedido: 10 de noviembre de 2026}
}
```

## 14. Antigravity
1. Extraer el ZIP.
2. File > Open Folder (o arrastrar la carpeta).
3. Pegar el prompt en el chat del agente. No hace falta el ZIP original.

```text
Actúa como investigador experto en Estadística Inferencial e Ingeniería de Software, redactando artículos IEEE en LaTeX (IEEEtran.cls).
Artículo de investigación formativa para la ESPOCH. Archivos: Main.tex (avance 50%), Cite_IEEE.bib, IEEEtran.cls, PICTURE/, INSTRUCCIONES_PROYECTO.md, plantilla_recoleccion_datos.csv, calcular_chi_cuadrado.py.

Objetivo: revisar, expandir, fundamentar y perfeccionar Main.tex y Cite_IEEE.bib.

1. PRIORITARIO: busca 5 a 8 fuentes reales adicionales (Google Scholar, IEEE Xplore, Scopus, ACM, repositorios) sobre:
 a) auditoría estadística de PRNG (NIST SP 800-22, TestU01, chi-cuadrado);
 b) tragamonedas electrónicas, weighted random choice, virtual reel mapping, RTP;
 c) ilusión de equiprobabilidad y near-miss.
 Cero alucinaciones: verifica autor, título, año, medio y DOI/URL. Agrégalas a Cite_IEEE.bib y cítalas con \cite{} explicando su aporte.

2. No modifiques:
 - N=24, k=11: Cereza 7, Manzana 4, Naranja 2, Coco 2, Campana 2, Sandía 1, Estrella 1, 77 1, BAR50 1, BAR100 1, Diamante 2 (solo parada primaria).
 - 3 muestras de n=240 (13h00, 16h00, app), 720 giros.
 - gl=10, alpha=0.05, valor crítico 18.307.

3. Pasos: lee los archivos; busca fuentes y lístalas con su utilidad; amplía Introducción (con trabajos relacionados) y Marco Teórico; verifica compilación sin errores ni desbordes; no cambies autores ni encabezados.
```

## 15. Puntos a revisar antes de entregar
- El guion Word v4 sigue con 10 categorías y 16.919.
- La diapositiva 3 menciona premios x500 y x1000; la tabla del tablero llega a x100. Verificar en la máquina.
- Para afirmar que el horario influye hace falta comparar las muestras (Chi-cuadrado de homogeneidad), no solo tres pruebas de ajuste.
- Rechazar H0 indica que no es uniforme; por sí solo no prueba manipulación intencional.
- Verificar cada referencia, incluido el año de la tesis, antes de citarla.
