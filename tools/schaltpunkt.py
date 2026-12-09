#!/usr/bin/env python3
"""Erzeugt symbole/anzeigen/schaltpunkte/Schaltpunkt_<Variante>[_<Richtung>]_{ein,aus,leer}.svg.

Kleine Marken für den Einschalt- und den Ausschaltpunkt an Speicher- oder Kreisfühlern, zum
Danebenlegen an den Fühler (bzw. bei `Punkt` direkt auf den Fühlerpunkt). Alle Dateien 20 × 20,
Marke mittig bei (10 | 10), damit Niagara per `image`-Binding ohne Springen umschalten kann.

  Plakette  runde Plakette mit weißem Ein-Symbol wie Freigabe_Ein; ein grün, aus grau
  IO        volle Fläche mit weißem Rand wie Endlage; Normzeichen I (ein) bzw. O (aus)
  Punkt     großer Fühlerpunkt in Zustandsfarbe mit Glanz, deckt den normalen Fühlerpunkt ab
  Pfeil     Pfeil auf den Fühler im Stil der Umschaltpfeile, weißer Halo; ein heizrot, aus neutral;
            vier Richtungen (Spitze zeigt in Richtung, also auf den Fühler)

`_leer` ist je Variante (und Richtung) eine leere Datei derselben Größe, für Fühler, die gerade
kein Schaltpunkt sind. Farben aus tools/zustandsfarben.py. Statisch, ohne clipPath.
Aufruf: python tools/schaltpunkt.py [Zielordner]
"""
import sys
from pathlib import Path

from zustandsfarben import AUS, BETRIEB

ROOT = Path(__file__).resolve().parent.parent
G = 20
TITEL = {"ein": "Einschaltpunkt", "aus": "Ausschaltpunkt", "leer": "kein Schaltpunkt"}
FARBE = {"ein": BETRIEB, "aus": AUS}
PFEIL_FARBE = {"ein": "#E0463C", "aus": "#4D4D4D"}   # wie Umschaltpfeile heizen / neutral
DREHUNG = {"rechts": 0, "unten": 90, "links": 180, "oben": 270}


def verlauf(zustand: str) -> str:
    oben, unten, _ = FARBE[zustand]
    return (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{oben}"/>'
            f'<stop offset="1" stop-color="{unten}"/></linearGradient></defs>')


def plakette(zustand: str) -> str:
    kontur = FARBE[zustand][2]
    return (verlauf(zustand)
            + f'<circle cx="10" cy="10" r="8.4" fill="url(#g)" stroke="{kontur}" stroke-width="1.2"/>'
            '<path d="M7.2,7.2 a4.1,4.1 0 1 0 5.6,0" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round"/>'
            '<path d="M10,5.2 V9.6" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round"/>')


def io(zustand: str) -> str:
    # volle Fläche: Betrieb mit „Verlauf unten“, aus mit der Kontur (Kontrast zum weißen Zeichen)
    fuellung = BETRIEB[1] if zustand == "ein" else AUS[2]
    zeichen = ('<rect x="9" y="5.4" width="2" height="9.2" rx="1" fill="#FFFFFF"/>' if zustand == "ein"
               else '<circle cx="10" cy="10" r="3.5" fill="none" stroke="#FFFFFF" stroke-width="1.9"/>')
    return f'<circle cx="10" cy="10" r="8.2" fill="{fuellung}" stroke="#FFFFFF" stroke-width="1.4"/>' + zeichen


def punkt(zustand: str) -> str:
    return (verlauf(zustand)
            + '<circle cx="10" cy="10" r="6.4" fill="url(#g)" stroke="#FFFFFF" stroke-width="1.4"/>'
            '<ellipse cx="8.4" cy="7.8" rx="2.4" ry="1.4" fill="#FFFFFF" opacity=".5"/>')


def pfeil(zustand: str, richtung: str) -> str:
    form = "M4,3.5 L17,10 L4,16.5 Z"
    inhalt = (f'<path d="{form}" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="3" stroke-linejoin="round" opacity=".9"/>'
              f'<path d="{form}" fill="{PFEIL_FARBE[zustand]}"/>')
    winkel = DREHUNG[richtung]
    return f'<g transform="rotate({winkel} 10 10)">{inhalt}</g>' if winkel else inhalt


VARIANTEN = {"Plakette": plakette, "IO": io, "Punkt": punkt}


def svg(titel: str, inhalt: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{G}" height="{G}" viewBox="0 0 {G} {G}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">{titel}</title>\n'
            f'  <rect width="{G}" height="{G}" fill="none"/>{inhalt}\n</svg>\n')


def dateien():
    for variante, zeichnen in VARIANTEN.items():
        for zustand in ("ein", "aus", "leer"):
            inhalt = "" if zustand == "leer" else zeichnen(zustand)
            yield f"Schaltpunkt_{variante}_{zustand}", f"{TITEL[zustand]} ({variante})", inhalt
    for richtung in DREHUNG:
        for zustand in ("ein", "aus", "leer"):
            inhalt = "" if zustand == "leer" else pfeil(zustand, richtung)
            yield f"Schaltpunkt_Pfeil_{richtung}_{zustand}", f"{TITEL[zustand]} (Pfeil {richtung})", inhalt


def main() -> int:
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "anzeigen" / "schaltpunkte"
    ziel.mkdir(parents=True, exist_ok=True)
    for name, titel, inhalt in dateien():
        p = ziel / f"{name}.svg"
        p.write_text(svg(titel, inhalt), encoding="utf-8", newline="\n")
        print(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
