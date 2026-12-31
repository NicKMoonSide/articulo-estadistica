"""Figura del tablero numerado y comprobación del mapa (issue #20).

Entradas: data/mapa_tablero.csv (mapa verificado por el humano en la máquina real, sentido horario
          desde la esquina superior izquierda), data/conteos.csv (c_k),
          paper/PICTURE/ilustracion_tablero.jpg (ilustración del tablero, no es fotografía).
Salidas : figures/tablero_numerado.jpg y macros de vecindad en figures/tablero.tex.
Uso     : python analysis/esquema_tablero.py
"""
from pathlib import Path

import pandas as pd
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
mapa = pd.read_csv(RAIZ / "data" / "mapa_tablero.csv")
conteos = pd.read_csv(RAIZ / "data" / "conteos.csv")

# 1. El mapa debe tener 24 casillas y coincidir con c_k
assert list(mapa["casilla"]) == list(range(1, 25)), "El mapa debe tener las casillas 1..24 en orden"
ck = mapa["categoria"].value_counts()
for _, fila in conteos.iterrows():
    assert ck.get(fila["categoria"], 0) == fila["casillas_ck"], f"c_k no coincide para {fila['categoria']}"

# 2. Vecinas de los premios mayores (el perímetro es circular)
nombre = {"Naranja": "Naranja", "Campana": "Campana", "BAR_50": "BAR 50", "BAR_100": "BAR 100", "Manzana": "Manzana",
          "Cereza": "Cereza", "Coco": "Coco", "Sandia": "Sandía", "Diamante_Giro_Extra": "Diamante",
          "Doble_Siete_77": "77", "Estrella": "Estrella"}
cat = dict(zip(mapa["casilla"], mapa["categoria"]))


def vecinas(c):
    return [((c - 2) % 24) + 1, (c % 24) + 1]


macros = ["% Generado por analysis/esquema_tablero.py. No editar a mano."]
for clave, macro in [("BAR_50", "BARa"), ("BAR_100", "BARb"), ("Doble_Siete_77", "Siete")]:
    c = int(mapa.loc[mapa["categoria"] == clave, "casilla"].iloc[0])
    a, b = vecinas(c)
    texto = f"{nombre[clave]} (casilla {c}) está entre {nombre[cat[a]]} ({a}) y {nombre[cat[b]]} ({b})"
    macros.append(f"\\newcommand{{\\tab{macro}}}{{{texto}}}")
    print(texto)
(RAIZ / "figures" / "tablero.tex").write_text("\n".join(macros) + "\n", encoding="utf-8")

# 3. Numerar las casillas sobre la ilustración (rejilla 7 x 7, centros medidos en la imagen de 1177 x 864 px)
im = Image.open(RAIZ / "paper" / "PICTURE" / "ilustracion_tablero.jpg").convert("RGB")
X0, Y0, DX, DY = 386, 280, 70.3, 71.0
pos = [(i, 0) for i in range(7)] + [(6, j) for j in range(1, 6)] + [(i, 6) for i in range(6, -1, -1)] + [(0, j) for j in range(5, 0, -1)]
assert len(pos) == 24
d = ImageDraw.Draw(im)
try:
    fuente = ImageFont.truetype("arialbd.ttf", 18)
except OSError:
    fuente = ImageFont.load_default()
for n, (i, j) in enumerate(pos, start=1):
    cx, cy = X0 + i * DX, Y0 + j * DY
    bx, by = cx - 34, cy - 35
    d.ellipse([bx, by, bx + 26, by + 26], fill="white", outline="black", width=2)
    d.text((bx + 13, by + 13), str(n), fill="black", font=fuente, anchor="mm")
im = im.crop((330, 222, 866, 862))  # solo el tablero y la botonera de pagos
im.save(RAIZ / "figures" / "tablero_numerado.jpg", quality=90)
print("figura guardada")
