#!/usr/bin/env python3
"""Erzeugt reine Schriftzüge im Stil der Fun-Buttons unter symbole/fun/schriftzuege/.

Nur die Beschriftung, ohne Knopf und Icon: Schrift Chewy (Google Fonts, Apache License 2.0) als
Pfad, 38 px, helle Füllung #fffbe6 mit brauner Kontur #2b1600 (5 px), wie bei Fun_Button_*.
Alle Schriftzüge haben dieselbe Höhe und Grundlinie, die Breite richtet sich nach dem Text
(enger Rand inklusive Kontur), damit sie in Px mit scale=fitRatio gleich groß erscheinen.

Benötigt fonttools (pip install fonttools).
Aufruf: python tools/schriftzuege.py [--schrift Pfad/zu/Chewy-Regular.ttf]
"""
import math
import sys
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from monatsleiste import schrift_laden, zahl

ROOT = Path(__file__).resolve().parent.parent
ZIEL = ROOT / "symbole" / "fun" / "schriftzuege"

BRAUN = "#2b1600"
SCHRIFT_HELL = "#fffbe6"
GROESSE = 38.0
KONTUR = 5.0
RAND = KONTUR / 2 + 1.0

SCHRIFTZUEGE = [
    ("Waermepumpe", "Wärmepumpe"),
    ("Pufferspeicher", "Pufferspeicher"),
    ("Gastherme", "Gastherme"),
    ("Heizkreis", "Heizkreis"),
]


def zeichnen(font: TTFont, text: str, pen) -> None:
    upm = font["head"].unitsPerEm
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    s = GROESSE / upm
    x = 0.0
    for c in text:
        g = cmap[ord(c)]
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, 0)))
        x += hmtx[g][0] * s


def grenzen(font: TTFont, text: str):
    bp = BoundsPen(font.getGlyphSet())
    zeichnen(font, text, bp)
    return bp.bounds  # xmin, ymin, xmax, ymax (y nach unten)


def main() -> int:
    args = sys.argv[1:]
    font = schrift_laden(Path(args[1]) if args[:1] == ["--schrift"] else None)
    alle = {name: grenzen(font, text) for name, text in SCHRIFTZUEGE}
    # gemeinsame Höhe: höchster Buchstabe (Umlaut, Oberlänge) bis tiefste Unterlänge aller Texte
    oben = math.floor(min(b[1] for b in alle.values()) - RAND)
    unten = math.ceil(max(b[3] for b in alle.values()) + RAND)
    hoehe = unten - oben
    ZIEL.mkdir(parents=True, exist_ok=True)
    for name, text in SCHRIFTZUEGE:
        xmin, _, xmax, _ = alle[name]
        links = math.floor(xmin - RAND)
        breite = math.ceil(xmax + RAND) - links
        pen = SVGPathPen(font.getGlyphSet(), zahl)
        zeichnen(font, text, pen)
        d = pen.getCommands()
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {breite} {hoehe}" width="{breite}" height="{hoehe}">
  <g transform="translate({-links},{-oben})">
    <path d="{d}" fill="none" stroke="{BRAUN}" stroke-width="{zahl(KONTUR)}" stroke-linejoin="round"/>
    <path d="{d}" fill="{SCHRIFT_HELL}"/></g>
</svg>
'''
        ziel = ZIEL / f"Fun_Schriftzug_{name}.svg"
        ziel.write_text(svg, encoding="utf-8", newline="\n")
        print(ziel.relative_to(ROOT), f"{breite} × {hoehe}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
