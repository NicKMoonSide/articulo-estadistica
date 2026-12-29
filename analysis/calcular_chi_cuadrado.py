from pathlib import Path

import pandas as pd
import numpy as np
from scipy.stats import chisquare, chi2
import matplotlib.pyplot as plt

# Cargar el archivo CSV con los datos recolectados
# (ruta relativa al script para que funcione desde cualquier carpeta; único cambio frente al kit original)
CSV = Path(__file__).resolve().parent.parent / 'data' / 'plantilla_recoleccion_datos.csv'
df = pd.read_csv(CSV)

alpha = 0.05
gl = len(df) - 1  # 11 - 1 = 10 grados de libertad
valor_critico = chi2.ppf(1 - alpha, gl)

print(f"=== AUDITORIA ESTADISTICA CHI-CUADRADO (k={len(df)}, gl={gl}, alpha={alpha}) ===")
print(f"Valor critico en tabla: {valor_critico:.3f}\n")

escenarios = [
    ('Maquina Fisica 13h00 (1:00 PM)', 'observada_13h00'),
    ('Maquina Fisica 16h00 (4:00 PM)', 'observada_16h00'),
    ('Aplicacion Simuladora Digital', 'observada_simulador')
]

for nombre, col in escenarios:
    obs = df[col].values
    esp = df['frecuencia_esperada_Ek'].values
    if obs.sum() == 240:
        stat, p_val = chisquare(f_obs=obs, f_exp=esp)
        decision = "RECHAZA H0 (Existe sesgo)" if stat > valor_critico else "NO RECHAZA H0 (Uniforme)"
        print(f"[{nombre}]")
        print(f"  Chi2 calculado = {stat:.4f} | p-valor = {p_val:.6f} -> {decision}\n")
    else:
        print(f"[{nombre}] Pendiente completar 240 giros (Suma actual: {obs.sum()})\n")
