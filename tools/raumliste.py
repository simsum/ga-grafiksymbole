#!/usr/bin/env python3
"""Erzeugt symbole/anzeigen/raumliste/Raumliste_<Spalte>[_20].svg.

Kleine Symbole als Spaltenköpfe über den Wert- und Sollwertfeldern einer Raumliste
(Raumtemperatur, Ventilstellung, Lüfter, Sollwert). Nur Icon, ohne Text. Statisch,
graue Kontur #4F5A66 (etwas dunkler als #808080, damit es auf farbigem Hintergrund
noch trägt), weiße Füllung, je eine Akzentfarbe. Zwei Größen: 16 × 16 und 20 × 20
(Zusatz _20), gleiche Zeichnung.

Aufruf: python tools/raumliste.py [Zielordner]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINIE = "#4F5A66"
ROT, BLAU, ORANGE = "#F04F46", "#4A86D4", "#F0A030"

RAUMTEMPERATUR = (
    f'<path d="M3.5,7.2 V14 H12.5 V7.2" fill="#FFFFFF" stroke="{LINIE}" stroke-width="1.2" stroke-linejoin="round"/>'
    f'<path d="M1.8,8.4 L8,2.6 L14.2,8.4" fill="none" stroke="{LINIE}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
    f'<path d="M8,6.3 a1,1 0 0 1 1,1 v2.9 a1.9,1.9 0 1 1 -2,0 v-2.9 a1,1 0 0 1 1,-1 Z" fill="#FFFFFF" stroke="{LINIE}" stroke-width=".9"/>'
    f'<circle cx="8" cy="11.7" r="1.15" fill="{ROT}"/><rect x="7.55" y="8.6" width=".9" height="3" fill="{ROT}"/>')

VENTIL = (
    f'<line x1="8" y1="4.2" x2="8" y2="10" stroke="{LINIE}" stroke-width="1.2"/>'
    f'<rect x="4.6" y="1.8" width="6.8" height="2.8" rx=".6" fill="{LINIE}"/>'
    f'<path d="M1.8,6.6 L8,10 L1.8,13.4 Z M14.2,6.6 L8,10 L14.2,13.4 Z" fill="#FFFFFF" stroke="{LINIE}" stroke-width="1.2" stroke-linejoin="round"/>')

_BLATT = "M8,8 C6.6,6.4 6.4,3.6 8.6,2.6 C10.4,3.2 10.2,6.2 8,8 Z"
LUEFTER = (
    f'<circle cx="8" cy="8" r="6.6" fill="#FFFFFF" stroke="{LINIE}" stroke-width="1.2"/>'
    + "".join(f'<path d="{_BLATT}" transform="rotate({w} 8 8)" fill="{BLAU}"/>' for w in (0, 120, 240))
    + f'<circle cx="8" cy="8" r="1.3" fill="{LINIE}"/>')

# Thermometer links, Soll-Pfeil rechts zeigt auf die Säule
SOLLWERT = (
    f'<path d="M6,1.8 a1.6,1.6 0 0 1 1.6,1.6 v6.1 a3,3 0 1 1 -3.2,0 v-6.1 a1.6,1.6 0 0 1 1.6,-1.6 Z" fill="#FFFFFF" stroke="{LINIE}" stroke-width="1.1"/>'
    f'<circle cx="6" cy="12" r="1.8" fill="{ORANGE}"/><rect x="5.35" y="6" width="1.3" height="5" fill="{ORANGE}"/>'
    f'<path d="M14.4,3.2 L10,6 L14.4,8.8 Z" fill="{LINIE}"/>')

SYMBOLE = {
    "Raumliste_Raumtemperatur": ("Spaltenkopf Raumtemperatur", RAUMTEMPERATUR),
    "Raumliste_Ventil": ("Spaltenkopf Ventil", VENTIL),
    "Raumliste_Luefter": ("Spaltenkopf Lüfter", LUEFTER),
    "Raumliste_Sollwert": ("Spaltenkopf Sollwert", SOLLWERT),
}


def datei(groesse: int, titel: str, inhalt: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{groesse}" height="{groesse}" viewBox="0 0 16 16" role="img">\n'
            f'  <title>{titel}</title>\n  {inhalt}\n</svg>\n')


def main() -> None:
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "anzeigen" / "raumliste"
    ziel.mkdir(parents=True, exist_ok=True)
    for name, (titel, inhalt) in SYMBOLE.items():
        for groesse, zusatz in ((16, ""), (20, "_20")):
            p = ziel / f"{name}{zusatz}.svg"
            with open(p, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(datei(groesse, titel, inhalt))
            print(p.name)


if __name__ == "__main__":
    main()
