#!/usr/bin/env python3
"""Erzeugt symbole/anzeigen/aussenwerte/Aussenwerte_Leiste_Elfenbein.svg.

Schmale Leiste (540 × 24, mit Schlagschatten 544 × 28) für fünf Außenwerte im Stil der Radios der 60er Jahre: Elfenbein mit
goldenen Trennstrichen, je Feld (108 breit) links ein braunes Piktogramm. Reihenfolge: Temperatur,
relative Feuchte, absolute Feuchte, CO₂, Druck. Die Werte kommen als Label der Visualisierung darüber.

Aufruf: python tools/aussenwerte_leiste.py [Zielordner]
"""
import sys
from pathlib import Path

from schatten import SCHATTEN, schlagschatten

ROOT = Path(__file__).resolve().parent.parent
FELD, HOEHE = 108, 24
BRAUN, GOLD = "#5A3A1C", "#C08A2B"


def zahl(x: float) -> str:
    return f"{x:.2f}".rstrip("0").rstrip(".")


def tropfen(x: float, oben: float, r: float, h: float) -> str:
    """Tropfen mit Spitze bei (x, oben), Radius r und Gesamthöhe h."""
    unten = oben + h - r
    mitte = unten - r * .75
    x, l, e, o, m, u = (zahl(v) for v in (x, x - r, x + r, oben, mitte, unten))
    return f"M{x},{o} C{x},{o} {l},{m} {l},{u} A{r},{r} 0 0 0 {e},{u} C{e},{m} {x},{o} {x},{o} Z"


def kreis(x: float, y: float, r: float) -> str:
    return f"M{zahl(x - r)},{y} A{r},{r} 0 1 0 {zahl(x + r)},{y} A{r},{r} 0 1 0 {zahl(x - r)},{y} Z"


# Piktogramme im Feld 18 × 18: (Linien, Flächen)
PIKTOGRAMME = [
    # Thermometer
    ("M6.5,10.4 V4 A2.3,2.3 0 0 1 11.1,4 V10.4 A3.9,3.9 0 1 1 6.5,10.4 Z M8.8,7 V13.6", kreis(8.8, 13.6, 1.7)),
    # relative Feuchte: teilgefüllter Tropfen
    (tropfen(9, 1.8, 5, 14.6), "M4,11.4 H14 A5,5 0 0 1 4,11.4 Z"),
    # absolute Feuchte: zwei Tropfen
    (tropfen(5.8, 1.8, 3.6, 10.6) + " " + tropfen(12.8, 7.4, 3, 9), ""),
    # CO₂-Molekül
    (kreis(3.1, 9, 1.9) + " " + kreis(14.9, 9, 1.9), kreis(9, 9, 2.8)),
    # Druck: Manometer
    ("M2.2,13.5 A7.2,7.2 0 1 1 15.8,13.5 M9,11 L12.6,6.6", kreis(9, 11, 1.3)),
]


def leiste(titel: str, felder: list[tuple[int, tuple[str, str]]]) -> str:
    """Elfenbeinleiste mit goldenen Trennstrichen; felder = (Breite, Piktogramm) von links nach rechts."""
    breite = sum(b for b, _ in felder)
    x = 0
    s = [schlagschatten(0, 0, breite, HOEHE, 5),
         f'<rect x=".5" y=".5" width="{breite - 1}" height="{HOEHE - 1}" rx="5" fill="url(#k)" stroke="#8E897C"/>']
    for feld, (linien, flaechen) in felder:
        if x:
            s.append(f'<path d="M{x},5 V19" stroke="{GOLD}" stroke-width="1.2"/>')
        s.append(f'<g transform="translate({x + 8} 3)"><path d="{linien}" fill="none" stroke="{BRAUN}" '
                 f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 + (f'<path d="{flaechen}" fill="{BRAUN}"/>' if flaechen else "") + "</g>")
        x += feld
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{breite + SCHATTEN}" height="{HOEHE + SCHATTEN}" viewBox="0 0 {breite + SCHATTEN} {HOEHE + SCHATTEN}" role="img">\n'
            f'  <title>{titel}</title>\n'
            f'  <defs><linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6F3EA"/>'
            f'<stop offset="1" stop-color="#DDD8CB"/></linearGradient></defs>\n  ' + "\n  ".join(s) + "\n</svg>\n")


def main() -> None:
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "anzeigen" / "aussenwerte"
    ziel.mkdir(parents=True, exist_ok=True)
    p = ziel / "Aussenwerte_Leiste_Elfenbein.svg"
    titel = "Leiste für Außenwerte: Temperatur, relative und absolute Feuchte, CO₂, Druck"
    p.write_text(leiste(titel, [(FELD, p) for p in PIKTOGRAMME]), encoding="utf-8", newline="\n")
    print(p)


if __name__ == "__main__":
    main()
