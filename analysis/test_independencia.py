"""Validación de analysis/independencia.py con datos simulados (semilla 2026).

Con giros independientes las pruebas no deben rechazar H0; con una secuencia en la que
tras un premio alto siempre sale Cereza, sí deben rechazarla.
Uso: python analysis/test_independencia.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import independencia as ind  # noqa: E402

CATS = ["Cereza", "Manzana", "Naranja", "Coco", "Campana", "Sandia", "Estrella",
        "Doble_Siete_77", "BAR_50", "BAR_100", "Diamante_Giro_Extra"]
P = np.array([7, 4, 2, 2, 2, 1, 1, 1, 1, 1, 2]) / 24


def pvalores(seq):
    g = pd.Series(seq).map(ind.GRUPO)
    _, _, p_trans, _, _ = ind.transiciones(g)
    p_rachas = ind.rachas((g == "alto").to_numpy().astype(int))[3]
    return p_trans, p_rachas


def main() -> None:
    rng = np.random.default_rng(2026)
    indep = rng.choice(CATS, size=2400, p=P)
    dep = [rng.choice(CATS, p=P)]
    while len(dep) < 2400:
        dep.append("Cereza" if ind.GRUPO[dep[-1]] == "alto" else rng.choice(CATS, p=P))

    pi = pvalores(indep)
    pd_ = pvalores(dep)
    print(f"independiente: transiciones p = {pi[0]:.4f}, rachas p = {pi[1]:.4f}")
    print(f"dependiente  : transiciones p = {pd_[0]:.4f}, rachas p = {pd_[1]:.4f}")
    assert min(pi) > 0.05, "Falso positivo con giros independientes"
    assert max(pd_) < 0.05, "No detecta la dependencia"
    print("OK")


if __name__ == "__main__":
    main()
