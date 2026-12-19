#!/usr/bin/env python3
"""Erzeugt symbole/anzeigen/tueren_fenster/<Symbol>_{zu,auf}_<Stil>[_20].svg.

Kleine Zustandssymbole für Türen und Fenster, gleiche Machart wie die Außenwerte
(tools/aussenwerte.py): 16 × 16 und 20 × 20 (Zusatz _20), gleiche Zeichnung, graue Kontur,
statisch, ohne clipPath und ohne Animation. auf/zu einer Art sind gleich groß und liegen an
derselben Stelle (Umschaltung per image-Binding).

Symbole  Haustuer      Türblatt mit Fenster und Griff; auf = Türblatt aufgeschwenkt
         Schiebetuer   zwei Glasflügel; auf = ein Flügel hinter den anderen geschoben
         Fenster       zweiflügelig mit Fensterbank; auf = rechter Flügel nach innen gedreht
         Dachfenster   Klappfenster, oben angeschlagen; auf = unten nach außen geklappt
Stil     grau          nur graue Konturen #808080
         flach         Türblatt blau, Glas hellblau, offener Durchgang hellgelb
         plastisch     wie flach, mit Verläufen

Aufruf: python tools/tueren_fenster.py [Zielordner]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
K = "#808080"          # Kontur wie Außenwerte
SW = 'stroke-width=".9"'

STILE = {
    #           Türblatt     Glas        Öffnung (Licht)  Griff
    "grau":    ("#FFFFFF",  "#FFFFFF",  "#FFFFFF",       K),
    "flach":   ("#4AA8F0",  "#CFE8FA",  "#FFE9A6",       "#3A3A3A"),
    "plastisch": ("url(#gB)", "url(#gG)", "url(#gL)",     "#3A3A3A"),
}
DEFS = ('<defs><linearGradient id="gB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ED0F7"/>'
        '<stop offset=".5" stop-color="#4AA8F0"/><stop offset="1" stop-color="#2878BE"/></linearGradient>'
        '<linearGradient id="gG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F2F9FE"/>'
        '<stop offset="1" stop-color="#A9D3F2"/></linearGradient>'
        '<linearGradient id="gL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF6D6"/>'
        '<stop offset="1" stop-color="#FFD873"/></linearGradient></defs>')


def haustuer_zu(blatt, glas, licht, griff):
    return (f'<path d="M1.5,15.2 H14.5" stroke="{K}" {SW} stroke-linecap="round"/>'
            f'<rect x="3.5" y="1" width="9" height="14.2" rx=".6" fill="{blatt}" stroke="{K}" {SW}/>'
            f'<rect x="5.6" y="3" width="4.8" height="3.4" rx=".4" fill="{glas if blatt != "#FFFFFF" else "#FFFFFF"}" stroke="{K}" stroke-width=".8"/>'
            f'<rect x="9.6" y="8.4" width="2" height="1" rx=".5" fill="{griff}"/>')


def haustuer_auf(blatt, glas, licht, griff):
    # Zarge mit hellem Durchgang, Türblatt nach links aufgeschwenkt (wie Anwesenheit „Heute weg“)
    return (f'<path d="M1.5,15.2 H14.5" stroke="{K}" {SW} stroke-linecap="round"/>'
            f'<rect x="3.5" y="1" width="9" height="14.2" rx=".6" fill="{licht}" stroke="{K}" {SW}/>'
            f'<path d="M3.5,1 L7.8,2.6 V15.9 L3.5,15.2 Z" fill="{blatt}" stroke="{K}" {SW} stroke-linejoin="round"/>'
            f'<path d="M5,3.8 L6.6,4.4 V6.8 L5,6.3 Z" fill="{glas if blatt != "#FFFFFF" else "#FFFFFF"}" stroke="{K}" stroke-width=".6" stroke-linejoin="round"/>'
            f'<rect x="6.3" y="8.7" width=".9" height="1.4" rx=".45" fill="{griff}"/>')


def schiebe_rahmen():
    return f'<rect x="1.5" y="1" width="13" height="13.8" rx=".6" fill="none" stroke="{K}" {SW}/>'


def fluegel(x, glas, griff, griff_rechts):
    gx = x + 4.7 if griff_rechts else x + .9
    return (f'<rect x="{x}" y="2" width="6.2" height="11.8" rx=".3" fill="{glas}" stroke="{K}" stroke-width=".75"/>'
            f'<rect x="{gx:g}" y="7.2" width=".9" height="2.6" rx=".45" fill="{griff}"/>')


def schiebetuer_zu(blatt, glas, licht, griff):
    return (f'<rect x="1.5" y="1" width="13" height="13.8" rx=".6" fill="#FFFFFF"/>'
            + fluegel(2.3, glas, griff, True) + fluegel(7.5, glas, griff, False) + schiebe_rahmen()
            + f'<path d="M1,15.6 H15" stroke="{K}" stroke-width=".8" stroke-linecap="round"/>')


def schiebetuer_auf(blatt, glas, licht, griff):
    return (f'<rect x="1.5" y="1" width="13" height="13.8" rx=".6" fill="{licht}"/>'
            + fluegel(2.3, glas, griff, True) + fluegel(3.5, glas, griff, False) + schiebe_rahmen()
            + f'<path d="M1,15.6 H15" stroke="{K}" stroke-width=".8" stroke-linecap="round"/>')


def dachfenster_zu(blatt, glas, licht, griff):
    # Klapp-/Dachfenster geschlossen: Rahmen, Glasscheibe, Griffleiste oben, Fensterbank
    return (f'<rect x="1.5" y="2" width="13" height="11.4" rx=".6" fill="#FFFFFF" stroke="{K}" {SW}/>'
            f'<rect x="3.2" y="3.7" width="9.6" height="8" rx=".3" fill="{glas}" stroke="{K}" stroke-width=".75"/>'
            f'<rect x="6.3" y="2.45" width="3.4" height=".8" rx=".4" fill="{griff}"/>'
            f'<path d="M1,14.6 H15" stroke="{K}" stroke-width=".8" stroke-linecap="round"/>')


def dachfenster_auf(blatt, glas, licht, griff):
    # oben angeschlagen, unten nach außen geklappt: Flügel als Trapez, darunter heller Spalt
    return (f'<rect x="1.5" y="2" width="13" height="11.4" rx=".6" fill="{licht}" stroke="{K}" {SW}/>'
            f'<path d="M1.5,2 H14.5 L15.4,9.6 H.6 Z" fill="#FFFFFF" stroke="{K}" {SW} stroke-linejoin="round"/>'
            f'<path d="M3.2,3.5 H12.8 L13.4,8.2 H2.6 Z" fill="{glas}" stroke="{K}" stroke-width=".75" stroke-linejoin="round"/>'
            f'<rect x="6.3" y="2.45" width="3.4" height=".8" rx=".4" fill="{griff}"/>'
            f'<path d="M1,14.6 H15" stroke="{K}" stroke-width=".8" stroke-linecap="round"/>')


def fenster_zu(blatt, glas, licht, griff):
    # normales Fenster, zwei Flügel, Griff am rechten Flügel, Fensterbank
    return (f'<rect x="1.5" y="2.5" width="13" height="10.6" rx=".6" fill="#FFFFFF" stroke="{K}" {SW}/>'
            f'<rect x="2.6" y="3.6" width="5.4" height="8.4" rx=".3" fill="{glas}" stroke="{K}" stroke-width=".75"/>'
            f'<rect x="8" y="3.6" width="5.4" height="8.4" rx=".3" fill="{glas}" stroke="{K}" stroke-width=".75"/>'
            f'<rect x="8.6" y="7" width=".8" height="2.4" rx=".4" fill="{griff}"/>'
            f'<path d="M1,14.6 H15" stroke="{K}" stroke-width=".8" stroke-linecap="round"/>')


def fenster_auf(blatt, glas, licht, griff):
    # rechter Flügel rechts angeschlagen und nach innen gedreht, dahinter heller Durchblick
    return (f'<rect x="1.5" y="2.5" width="13" height="10.6" rx=".6" fill="#FFFFFF" stroke="{K}" {SW}/>'
            f'<rect x="2.6" y="3.6" width="5.4" height="8.4" rx=".3" fill="{glas}" stroke="{K}" stroke-width=".75"/>'
            f'<rect x="8" y="3.6" width="5.4" height="8.4" fill="{licht}"/>'
            f'<path d="M14.5,3.4 L10.6,2.2 V13.6 L14.5,12.4 Z" fill="#FFFFFF" stroke="{K}" {SW} stroke-linejoin="round"/>'
            f'<path d="M13.6,4.5 L11.5,3.9 V12 L13.6,11.4 Z" fill="{glas}" stroke="{K}" stroke-width=".6" stroke-linejoin="round"/>'
            f'<rect x="10.85" y="7.2" width=".7" height="1.8" rx=".35" fill="{griff}"/>'
            f'<path d="M1,14.6 H15" stroke="{K}" stroke-width=".8" stroke-linecap="round"/>')


SYMBOLE = {
    "Haustuer_zu": ("Haustür zu", haustuer_zu),
    "Haustuer_auf": ("Haustür auf", haustuer_auf),
    "Schiebetuer_zu": ("Schiebetür zu", schiebetuer_zu),
    "Schiebetuer_auf": ("Schiebetür auf", schiebetuer_auf),
    "Fenster_zu": ("Fenster zu", fenster_zu),
    "Fenster_auf": ("Fenster auf", fenster_auf),
    "Dachfenster_zu": ("Dachfenster/Klappfenster zu", dachfenster_zu),
    "Dachfenster_auf": ("Dachfenster/Klappfenster auf", dachfenster_auf),
}


def datei(groesse: int, titel: str, inhalt: str, defs: str = "") -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{groesse}" height="{groesse}" viewBox="0 0 16 16" role="img">\n'
            f'  <title>{titel}</title>\n  {defs}{inhalt}\n</svg>\n')


def main() -> None:
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "anzeigen" / "tueren_fenster"
    ziel.mkdir(parents=True, exist_ok=True)
    for name, (titel, fn) in SYMBOLE.items():
        for stil, farben in STILE.items():
            defs = DEFS if stil == "plastisch" else ""
            for groesse, zusatz in ((16, ""), (20, "_20")):
                p = ziel / f"{name}_{stil}{zusatz}.svg"
                with open(p, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(datei(groesse, f"{titel}, {stil}", fn(*farben), defs))
                print(p.name)


if __name__ == "__main__":
    main()
