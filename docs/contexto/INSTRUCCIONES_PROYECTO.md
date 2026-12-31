> **Nota (2026-12-30, kiro-cli):** documento histórico del kit original. El diseño de 3 muestras (13h00, 16h00, simulador) fue reemplazado por 2 muestras (física y simulador) en la decisión D-004 de `docs/DECISIONES.md`. Se repararon los símbolos LaTeX dañados (`\approx`, `\nu`, `\alpha`).

# Contexto del Proyecto para Redacción del Artículo IEEE (ESPOCH)

## 1. Información General
- **Título:** Evaluación Estadística de la Aleatoriedad en Máquinas Tragamonedas Perimetrales y Simuladores Digitales Mediante la Prueba de Bondad de Ajuste Chi-Cuadrado
- **Institución:** Escuela Superior Politécnica de Chimborazo (ESPOCH) - Facultad de Informática y Electrónica - Carrera de Ingeniería de Software
- **Asignatura:** Estadística
- **Autores:**
  1. Melanie Miranda (Código: 7702)
  2. Fredy Cárdenas (Código: 7650)
  3. Jaqueline Veloz (Código: 7421)

## 2. Parámetros Matemáticos Oficiales (NO ALTERAR)
- **Espacio muestral del tablero ($N$):** 24 casillas luminosas en recorrido perimetral.
- **Categorías evaluadas ($k$):** 11 categorías mutuamente excluyentes (se separan explícitamente `BAR 50` y `BAR 100` como 2 categorías distintas porque tienen diferente oportunidad de salir y diferente impacto financiero).
- **Distribución de casillas ($c_k$):**
  1. Cereza: 7 casillas ($P = 7/24 \approx 29.17\%$, $E_k = 70$)
  2. Manzana: 4 casillas ($P = 4/24 \approx 16.67\%$, $E_k = 40$)
  3. Naranja: 2 casillas ($P = 2/24 \approx 8.33\%$, $E_k = 20$)
  4. Coco: 2 casillas ($P = 2/24 \approx 8.33\%$, $E_k = 20$)
  5. Campana: 2 casillas ($P = 2/24 \approx 8.33\%$, $E_k = 20$)
  6. Sandía: 1 casilla ($P = 1/24 \approx 4.17\%$, $E_k = 10$)
  7. Estrella: 1 casilla ($P = 1/24 \approx 4.17\%$, $E_k = 10$)
  8. Doble Siete (77): 1 casilla ($P = 1/24 \approx 4.17\%$, $E_k = 10$)
  9. BAR 50: 1 casilla ($P = 1/24 \approx 4.17\%$, $E_k = 10$)
  10. BAR 100: 1 casilla ($P = 1/24 \approx 4.17\%$, $E_k = 10$)
  11. Diamante / Giro Extra (Once More): 2 casillas ($P = 2/24 \approx 8.33\%$, $E_k = 20$)
- **Grados de libertad ($\nu$):** $\nu = k - 1 = 11 - 1 = 10$.
- **Nivel de significancia ($\alpha$):** $0.05$ ($95\%$ de confianza).
- **Valor crítico Chi-cuadrado ($\chi^2_{0.05, 10}$):** $18.307$.
- **Tamaño de muestra por escenario ($n$):** $240$ giros (justificado por el criterio de Cochran $E_k \ge 5$, logrando $E_{\min} = 10$).
- **Diseño de muestreo (3 muestras de 240 giros = 720 giros totales):**
  - Muestra 1: Máquina física a las 13h00 (1:00 PM).
  - Muestra 2: Máquina física a las 16h00 (4:00 PM).
  - Muestra 3: Aplicación simuladora digital.

## 3. Archivos Incluidos en este Paquete
- `Main.tex`: Código fuente principal del avance del artículo en formato `IEEEtran`.
- `IEEEtran.cls`: Clase oficial de LaTeX para artículos de conferencia IEEE.
- `Cite_IEEE.bib`: Base de datos bibliográfica en formato BibTeX.
- `PICTURE/`: Carpeta con fotografías reales de las máquinas físicas (`maquina_fisica_cr7.jpg`, `maquina_futurama.jpg`, `maquina_chicken_little.jpg`) y captura de la aplicación simuladora (`simulador_app.jpg`).
- `plantilla_recoleccion_datos.csv`: Plantilla estructurada para volcar los conteos de las 3 muestras de 240 giros.
- `calcular_chi_cuadrado.py`: Script en Python para calcular automáticamente los estadísticos $\chi^2$ y los $p$-valores una vez llenado el CSV.
