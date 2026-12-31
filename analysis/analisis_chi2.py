"""Análisis principal del artículo: bondad de ajuste, homogeneidad, residuos, potencia y bono.

Entrada : data/conteos.csv
Salidas : figures/resultados.tex       (macros LaTeX con todas las cifras del texto)
          figures/tabla_resultados.tex  (filas de la Tabla de frecuencias)
          figures/observado_vs_esperado.pdf
          figures/residuos.pdf
Uso     : python analysis/analisis_chi2.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import chi2, chi2_contingency, chisquare, ncx2

RAIZ = Path(__file__).resolve().parent.parent
FIG = RAIZ / "figures"
FIG.mkdir(exist_ok=True)
ALPHA = 0.05

df = pd.read_csv(RAIZ / "data" / "conteos.csv")
cat = ["Cereza", "Manzana", "Naranja", "Coco", "Campana", "Sandía", "Estrella", "77", "BAR 50", "BAR 100", "Diamante"]
c = df["casillas_ck"].to_numpy()
fis = df["observada_fisica"].to_numpy()
sim = df["observada_simulador"].to_numpy()
assert c.sum() == 24 and fis.sum() == 240 and sim.sum() == 240, "Cada muestra debe sumar 240 giros"

n = 240
E = n * c / 24
k = len(c)
gl = k - 1
crit = chi2.ppf(1 - ALPHA, gl)


def coma(x, d=2):
    """Número con punto decimal, como el resto del artículo (nombre conservado por compatibilidad)."""
    return f"{x:.{d}f}"


def pval(p):
    return r"p < 0.001" if p < 0.001 else f"p = {coma(p)}"


res = {}
for clave, O in [("Fis", fis), ("Sim", sim)]:
    st, p = chisquare(O, E)
    res[clave] = dict(chi=st, p=p, w=np.sqrt(st / n), r=(O - E) / np.sqrt(E))

tabla = np.vstack([fis, sim])
st_h, p_h, gl_h, Eh = chi2_contingency(tabla, correction=False)
V = np.sqrt(st_h / (tabla.sum() * (min(tabla.shape) - 1)))
crit_h = chi2.ppf(1 - ALPHA, gl_h)

pot = {w: 1 - ncx2.cdf(crit, gl, n * w**2) for w in (0.1, 0.3, 0.5)}


def bono(prefijo):
    b1, b2, b3 = (df[f"{prefijo}_{i}f"].sum() for i in (1, 2, 3))
    bonos = b1 + b2 / 2 + b3 / 3
    frutas = b1 + b2 + b3
    perdidas = df.loc[df["categoria"] == "Diamante_Giro_Extra", [f"{prefijo}_{i}f" for i in (1, 2, 3)]].to_numpy().sum()
    return bonos, frutas, perdidas


bF, fF, pF = bono("bono_fisica")
bS, fS, pS = bono("bono_simulador")

# ---------- macros LaTeX ----------
m = {
    "Crit": coma(crit, 3), "GL": str(gl),
    "ChiFis": coma(res["Fis"]["chi"]), "PFis": pval(res["Fis"]["p"]), "WFis": coma(res["Fis"]["w"]),
    "ChiSim": coma(res["Sim"]["chi"]), "PSim": pval(res["Sim"]["p"]), "WSim": coma(res["Sim"]["w"]),
    "ChiHom": coma(st_h), "PHom": pval(p_h), "GLHom": str(gl_h), "CritHom": coma(crit_h, 3), "VHom": coma(V),
    "EminHom": coma(Eh.min(), 1), "NmenorCincoHom": str(int((Eh < 5).sum())), "CeldasHom": str(Eh.size),
    "PotPeq": coma(pot[0.1]), "PotMed": coma(pot[0.3]), "PotGra": coma(pot[0.5]),
    "BonosFis": f"{bF:g}", "FrutasFis": str(fF), "MediaBonoFis": coma(fF / bF), "PerdidasFis": str(pF),
    "BonosSim": f"{bS:g}", "FrutasSim": str(fS), "MediaBonoSim": coma(fS / bS), "PerdidasSim": str(pS),
    "DiamFis": str(fis[-1]), "DiamSim": str(sim[-1]),
}
# Retorno de la apuesta fija a Cereza (data/economia.csv, dato del humano)
eco = pd.read_csv(RAIZ / "data" / "economia.csv").iloc[0]
gasto, perdida, costo = float(eco["gasto_total_usd"]), float(eco["perdida_neta_usd"]), float(eco["costo_por_giro_usd"])
assert abs(gasto - eco["giros"] * costo) < 1e-9, "El gasto no coincide con giros x costo"
devuelto = gasto - perdida
rtp_dinero = devuelto / gasto
cerezas_bono = int(df.loc[df["categoria"] == "Cereza", ["bono_fisica_1f", "bono_fisica_2f", "bono_fisica_3f"]].to_numpy().sum())
rtp_primaria = fis[0] * 2 / n          # Cereza paga x2 (solo paradas primarias)
rtp_conteo = (fis[0] + cerezas_bono) * 2 / n   # el bono también paga (dato del humano)
dif_usd = (fis[0] + cerezas_bono) * 2 * costo - devuelto
rtp_teorico = 2 * c[0] / 24
m.update({
    "Gasto": f"{gasto:.2f}", "Perdida": f"{perdida:.2f}", "Devuelto": f"{devuelto:.2f}", "CostoGiro": f"{costo:.2f}",
    "RTPDinero": coma(100 * rtp_dinero, 1), "RTPConteo": coma(100 * rtp_conteo, 1), "RTPTeorico": coma(100 * rtp_teorico, 1),
    "RTPPrimaria": coma(100 * rtp_primaria, 1), "CerezasBono": str(cerezas_bono), "DifUSD": f"{dif_usd:.2f}",
})
if abs(dif_usd) > 0.005:
    print(f"AVISO: los conteos predicen {dif_usd:+.2f} USD respecto al dinero devuelto")

CLAVE = ["Cereza", "Manzana", "Naranja", "Coco", "Campana", "Sandia", "Estrella", "Siete", "BARa", "BARb", "Diam"]
for i, k_ in enumerate(CLAVE):
    m[f"OFis{k_}"] = str(fis[i])
    m[f"OSim{k_}"] = str(sim[i])
    m[f"RFis{k_}"] = f"{res['Fis']['r'][i]:+.2f}"
    m[f"RSim{k_}"] = f"{res['Sim']['r'][i]:+.2f}"
lineas = ["% Generado por analysis/analisis_chi2.py. No editar a mano."]
lineas += [f"\\newcommand{{\\res{k_}}}{{{v}}}" for k_, v in m.items()]

# Versión en inglés (punto decimal) para el abstract
punto = lambda s: s.replace("{,}", ".")
m_en = {k_: punto(v) for k_, v in m.items()}
lineas += ["% Inglés (punto decimal)"]
lineas += [f"\\newcommand{{\\resEn{k_}}}{{{v}}}" for k_, v in m_en.items()]
(FIG / "resultados.tex").write_text("\n".join(lineas) + "\n", encoding="utf-8")

filas = []
for i, nombre in enumerate(cat):
    rf, rs = res["Fis"]["r"][i], res["Sim"]["r"][i]
    f = lambda r: (r"$\mathbf{" + f"{r:+.2f}" + "}$") if abs(r) > 2 else "$" + f"{r:+.2f}" + "$"
    filas.append(f"{i+1} & {nombre} & {c[i]} & {E[i]:.0f} & {fis[i]} & {f(rf)} & {sim[i]} & {f(rs)} \\\\")
(FIG / "tabla_resultados.tex").write_text("\n".join(filas) + "\n", encoding="utf-8")
# Las filas también como macro: \input dentro de tabular rompe \midrule
with open(FIG / "resultados.tex", "a", encoding="utf-8") as fh:
    fh.write("\\newcommand{\\resTablaFilas}{%\n" + "\n".join(filas) + "\n}\n")

# ---------- figuras ----------
plt.rcParams.update({"font.size": 8, "font.family": "serif"})
x = np.arange(k)
fig, ax = plt.subplots(figsize=(3.5, 2.3))
ax.bar(x - 0.2, fis, 0.4, label="Máquina física", color="#2b6cb0")
ax.bar(x + 0.2, sim, 0.4, label="Simulador", color="#ed8936")
ax.step(np.append(x, k) - 0.5, np.append(E, E[-1]), where="post", color="black", lw=1, label="Esperada $E_k$")
ax.set_xticks(x, cat, rotation=55, ha="right")
ax.set_ylabel("Frecuencia")
ax.legend(frameon=False, fontsize=7)
fig.tight_layout()
fig.savefig(FIG / "observado_vs_esperado.pdf", metadata={"CreationDate": None})

fig, ax = plt.subplots(figsize=(3.5, 2.3))
ax.bar(x - 0.2, res["Fis"]["r"], 0.4, label="Máquina física", color="#2b6cb0")
ax.bar(x + 0.2, res["Sim"]["r"], 0.4, label="Simulador", color="#ed8936")
for y in (-2, 2):
    ax.axhline(y, color="gray", ls="--", lw=0.8)
ax.axhline(0, color="black", lw=0.6)
ax.set_xticks(x, cat, rotation=55, ha="right")
ax.set_ylabel(r"Residuo $(O_k-E_k)/\sqrt{E_k}$")
ax.legend(frameon=False, fontsize=7)
fig.tight_layout()
fig.savefig(FIG / "residuos.pdf", metadata={"CreationDate": None})

for k_, v in m.items():
    print(f"{k_:15s} {v}")
