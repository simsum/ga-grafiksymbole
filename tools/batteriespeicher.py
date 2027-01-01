#!/usr/bin/env python3
"""Erzeugt symbole/elektro/batteriespeicher/Batteriespeicher_Rundzelle_{000,025,050,075,100}.svg.

Batterie als stehende Rundzelle mit Glasmantel, der Füllstand zeigt die Ladung in fünf Stufen. Leicht in 3D und
statisch, Gegenstück zum Schichtspeicher (schichtspeicher_3d.py), gedacht für kleine Displays (z. B. Loytec).
Die Größe passt zu pv_anlage.py: im selben Maßstab nebeneinander ist die Batterie etwas niedriger als das Haus.

Aufruf: python tools/batteriespeicher.py [Zielordner]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUFEN = (0, 25, 50, 75, 100)
B, H = 102, 172
CX = B / 2
R, E = 48, 12                       # Halbachsen von Deckel und Boden
R_INNEN, E_INNEN = R - 4, E - 1     # Glasmantel
R_POL, E_POL = 16.5, 4.5
POL, DECKEL, GLAS, BODEN, UNTEN = 7.5, 21, 40, 143, 157     # Höhen: Oberkanten der Teile, Unterkante
METALL_RAND, GRUEN_RAND, DUNKEL = "#5B6671", "#1F6B2B", "#39424C"


def verlauf(kennung: str, *farben: str) -> str:
    stufen = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in zip((0, .3, .62, 1), farben))
    return f'<linearGradient id="{kennung}" x1="0" y1="0" x2="1" y2="0">{stufen}</linearGradient>'


DEFS = (verlauf("m", "#8A929A", "#F4F6F7", "#C9CED3", "#7E868E") + verlauf("g", "#2C8A39", "#8BE07A", "#4DB653", "#22702D")
        + verlauf("l", "#56616D", "#7B8793", "#56616D", DUNKEL))


def zylinder(oben: float, unten: float, r: float, e: float, mantel: str, rand: str, deckel: str) -> list[str]:
    return [f'<path d="M{CX - r:g},{oben:g} V{unten:g} A{r:g},{e:g} 0 0 0 {CX + r:g},{unten:g} V{oben:g} Z" fill="url(#{mantel})" '
            f'stroke="{rand}" stroke-width="2" stroke-linejoin="round"/>',
            f'<ellipse cx="{CX:g}" cy="{oben:g}" rx="{r:g}" ry="{e:g}" fill="{deckel}" stroke="{rand}" stroke-width="2"/>']


def batterie(ladung: int) -> str:
    s = zylinder(BODEN, UNTEN, R, E, "m", METALL_RAND, "#E9ECEE")
    s += zylinder(GLAS, BODEN, R_INNEN, E_INNEN, "l", METALL_RAND, "#8D98A3")
    if ladung:
        s += zylinder(BODEN - (BODEN - GLAS) * ladung / 100, BODEN, R_INNEN, E_INNEN, "g", GRUEN_RAND, "#B4EFA6")
    s.append(f'<path d="M{CX - R + 14:g},{GLAS + 17} V{BODEN}" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".4"/>')
    s += zylinder(DECKEL, GLAS, R, E, "m", METALL_RAND, "#F4F6F7") + zylinder(POL, DECKEL, R_POL, E_POL, "m", METALL_RAND, "#FFFFFF")
    hell = ladung >= 50                         # Blitz steht im Grünen
    y = (GLAS + BODEN) / 2 + 14
    s.append(f'<path d="M{CX + 5:g},{y - 24:g} L{CX - 13:g},{y + 3.5:g} H{CX - 1:g} L{CX - 5:g},{y + 24:g} L{CX + 13:g},{y - 5:g} H{CX + 1:g} Z" '
             f'fill="{"#FFFFFF" if hell else "#DDE3E8"}" stroke="{GRUEN_RAND if hell else DUNKEL}" stroke-width="1.9" stroke-linejoin="round"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{B}" height="{H}" viewBox="0 0 {B} {H}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">Batteriespeicher, {ladung} % geladen</title>\n  <defs>{DEFS}</defs>\n  ' + "\n  ".join(s) + "\n</svg>\n")


def main() -> None:
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "elektro" / "batteriespeicher"
    ziel.mkdir(parents=True, exist_ok=True)
    for ladung in STUFEN:
        p = ziel / f"Batteriespeicher_Rundzelle_{ladung:03d}.svg"
        p.write_text(batterie(ladung), encoding="utf-8", newline="\n")
        print(p)


if __name__ == "__main__":
    main()
