#!/usr/bin/env python3
"""Erzeugt symbole/elektro/strompreis/Strompreis_Anzeige_{guenstig,normal,teuer}.svg.

Kleine Anzeige (84 × 24) von „günstig“ bis „teuer“: dünnes Farbband in gedämpften Farben mit Zeiger, Hintergrund
transparent. Passt in den Kopf von Radiotaste_Rahmen_4_Saftladen_ohne_Linie (radiotasten.py) bei x 121 / y 5,
rechts daneben bleibt Platz für den Preis als Label.

Schrift als Pfad: Jost, Strichstärke 600, Datei wie in radiotasten.py beschrieben. Benötigt fonttools.
Aufruf: python tools/strompreis.py [Zielordner]
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

from anwesenheit import text
from radiotasten import JOST

ROOT = Path(__file__).resolve().parent.parent
B, H = 84, 24
# (Zustand, Farbe, Zeigerstellung als Anteil der Breite, Text im Titel)
ZUSTAENDE = [("guenstig", "#5E9A4C", 1 / 6, "günstig"), ("normal", "#C9962F", 1 / 2, "normal"), ("teuer", "#B5503C", 5 / 6, "teuer")]
WOERTER = [("guenstig", "günstig", 0, "links"), ("teuer", "teuer", B, "rechts")]
BLASS, ZEIGER = "#9A8D78", "#5A3A1C"


def anzeige(font: TTFont, zustand: str) -> str:
    farben = {z: f for z, f, *_ in ZUSTAENDE}
    s = [f'<path d="{text(font, wort, 11, x, 9, seite)}" fill="{farben[z] if z == zustand else BLASS}"/>' for z, wort, x, seite in WOERTER]
    for i, (z, farbe, stelle, name) in enumerate(ZUSTAENDE):
        s.append(f'<rect x="{B * i / 3 + .8:.1f}" y="18" width="{B / 3 - 1.6:.1f}" height="4" rx="2" fill="{farbe}"' + ("/>" if z == zustand else ' opacity=".35"/>'))
        if z == zustand:
            zeiger, titel = f'<path d="M{B * stelle - 4:g},11.5 h8 l-4,6 Z" fill="{ZEIGER}"/>', name
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{B}" height="{H}" viewBox="0 0 {B} {H}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">Strompreis {titel}</title>\n  ' + "\n  ".join(s + [zeiger]) + "\n</svg>\n")


def main() -> None:
    if not JOST.exists():
        sys.exit(f"Schrift nicht gefunden: {JOST} (siehe Kopf von radiotasten.py)")
    font = instantiateVariableFont(TTFont(JOST), {"wght": 600})
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "elektro" / "strompreis"
    ziel.mkdir(parents=True, exist_ok=True)
    for zustand, *_ in ZUSTAENDE:
        p = ziel / f"Strompreis_Anzeige_{zustand}.svg"
        p.write_text(anzeige(font, zustand), encoding="utf-8", newline="\n")
        print(p)


if __name__ == "__main__":
    main()
