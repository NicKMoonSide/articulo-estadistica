"""Prueba de independencia entre giros consecutivos (issue #7, incongruencia I-06).

Entrada : data/giros.csv, una fila por giro y en orden. Columnas mínimas:
          muestra (fisica | simulador), giro (1..n), categoria (como en data/conteos.csv).
          La plantilla está en data/plantilla_registro_giros.csv.
Pruebas :
  1. Rachas de Wald-Wolfowitz sobre "premio alto" (multiplicador >= 20) sí/no.
     H0: los premios altos aparecen en orden aleatorio, sin agruparse ni alternarse.
  2. Chi-cuadrado de transiciones: grupo del giro t frente al grupo del giro t+1,
     con 3 grupos de pago (bajo, medio, alto) para que las frecuencias esperadas no sean pequeñas.
     H0: el resultado de un giro no depende del anterior.
Uso     : python analysis/independencia.py [ruta.csv]
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency, norm

RAIZ = Path(__file__).resolve().parent.parent
GRUPO = {  # por multiplicador físico
    "Cereza": "bajo", "Manzana": "bajo",
    "Naranja": "medio", "Coco": "medio", "Diamante_Giro_Extra": "medio",
    "Campana": "alto", "Sandia": "alto", "Estrella": "alto", "Doble_Siete_77": "alto", "BAR_50": "alto", "BAR_100": "alto",
}


def rachas(binaria: np.ndarray):
    """Prueba de rachas de Wald-Wolfowitz (aproximación normal, bilateral)."""
    n1, n2 = int(binaria.sum()), int((1 - binaria).sum())
    if n1 == 0 or n2 == 0:
        return None
    r = 1 + int((binaria[1:] != binaria[:-1]).sum())
    media = 2 * n1 * n2 / (n1 + n2) + 1
    var = 2 * n1 * n2 * (2 * n1 * n2 - n1 - n2) / ((n1 + n2) ** 2 * (n1 + n2 - 1))
    z = (r - media) / np.sqrt(var)
    return r, media, z, 2 * (1 - norm.cdf(abs(z)))


def transiciones(grupos: pd.Series):
    tabla = pd.crosstab(grupos.iloc[:-1].to_numpy(), grupos.iloc[1:].to_numpy())
    st, p, gl, esp = chi2_contingency(tabla, correction=False)
    return tabla, st, p, gl, esp.min()


def analizar(df: pd.DataFrame) -> None:
    faltan = set(df["categoria"]) - set(GRUPO)
    if faltan:
        raise SystemExit(f"Categorías desconocidas: {faltan}")
    for muestra, d in df.sort_values(["muestra", "giro"]).groupby("muestra"):
        g = d["categoria"].map(GRUPO)
        print(f"\n== {muestra} (n = {len(d)})")
        rr = rachas((g == "alto").to_numpy().astype(int))
        if rr:
            r, media, z, p = rr
            print(f"  Rachas (premio alto): R = {r}, esperado = {media:.1f}, z = {z:.2f}, p = {p:.3f}")
        tabla, st, p, gl, emin = transiciones(g)
        print(f"  Transiciones 3x3: chi2 = {st:.2f}, gl = {gl}, p = {p:.3f}, E mínima = {emin:.1f}")
        print(tabla.to_string().replace("\n", "\n  "))


if __name__ == "__main__":
    ruta = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "data" / "giros.csv"
    if not ruta.exists():
        raise SystemExit(f"No existe {ruta}. Hace falta el registro giro a giro (plantilla: data/plantilla_registro_giros.csv).")
    analizar(pd.read_csv(ruta))
