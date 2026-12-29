"""Genera docs/estatus-mitad.md a partir de las notas de la bóveda Obsidian.

Uso local de kiro-cli: la bóveda está en la carpeta padre del repositorio
(Articulo_Estadistica/Estatus Mitad) y no se sube a GitHub.
"""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
VAULT = REPO.parent / "Estatus Mitad"
OUT = REPO / "docs" / "estatus-mitad.md"


def limpiar(texto: str) -> str:
    texto = re.sub(r"\A---\n.*?\n---\n", "", texto, flags=re.S)          # frontmatter
    texto = re.sub(r"```dataview\n.*?```\n?", "_(Ver la lista de incongruencias al final de este documento.)_\n", texto, flags=re.S)
    texto = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", texto)         # [[nota|alias]]
    texto = re.sub(r"\[\[([^\]]+)\]\]", r"«\1»", texto)                  # [[nota]]
    texto = re.sub(r"^(#+) ", r"#\1 ", texto, flags=re.M)                # bajar un nivel todos los títulos
    return texto.strip() + "\n"


def main() -> None:
    partes = [
        "# Estatus a mitad del artículo (avance 50 %)\n",
        "> Documento generado con `tools/exportar_estatus.py` a partir de las notas atómicas de la bóveda Obsidian "
        "`Articulo_Estadistica/Estatus Mitad`. Los nombres entre «» son notas de la bóveda y corresponden a "
        "las secciones de este documento. Fecha: 2026-12-28. Autor: kiro-cli.\n",
    ]
    notas = sorted(p for p in VAULT.glob("*.md") if not p.name.startswith("00 "))
    incong = sorted((VAULT / "Incongruencias").glob("*.md"))
    indice = (VAULT / "00 Estatus Mitad.md").read_text(encoding="utf-8")
    resumen = re.search(r"> \[!summary\] TL;DR\n(> .*\n)+", indice).group(0)
    partes.append(re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", resumen))
    for p in notas + incong:
        partes.append(limpiar(p.read_text(encoding="utf-8")))
    OUT.write_text("\n---\n\n".join(partes), encoding="utf-8")
    print(f"{OUT}: {len(notas)} notas + {len(incong)} incongruencias")


if __name__ == "__main__":
    main()
