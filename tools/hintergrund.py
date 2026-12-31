#!/usr/bin/env python3
"""Erzeugt Hintergrund_Sonne.svg, Hintergrund_Baender.svg und Etagen_Huegel.svg unter symbole/anzeigen/hintergrund/.

Dezente Hintergrundebenen (1024 × 600) im Stil der 60er Jahre für Seiten kleiner Displays. Außerhalb der
Formen transparent; die Farben sind auf den Seitenhintergrund Salbei (#B7C2A8) abgestimmt.
Hintergrund_Sonne: zarte Strahlen aus einer kleinen Sonne unten in der Mitte.
Hintergrund_Baender: vier Streifen, oben links herein, mit einem Bogen nach rechts hinaus.
Etagen_Huegel: drei grüne Hügelflächen, liegen zwischen Seitenhintergrund und Etagen_Treppe (etagen_treppe.py).

Aufruf: python tools/hintergrund.py [Zielordner]
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BREITE, HOEHE = 1024, 600

STRAHLEN = 30                      # Felder im Halbkreis, jedes zweite ist gefüllt
SONNE_X = 470
STRAHL_FARBE = "#BEC8AD"
RINGE = [(86, "#D1D0AE"), (70, "#CAB378"), (52, "#C09B6C"), (32, "#B0896C")]    # (Radius, Farbe) von außen nach innen

BAND = 14                          # Breite eines Streifens
BAND_X, BAND_Y, BOGEN = 334, 358, 60    # Mittellinie und Radius des innersten Streifens
BAND_FARBEN = ["#B19478", "#C1AC7A", "#CCCDAD", "#8DA796"]    # von innen nach außen

# Hügel von hinten nach vorn (Farbe, Oberkante von links nach rechts); die Oberkante des hintersten
# Hügels verläuft hinter den Rahmen und tritt erst rechts vom Dachgeschoss hervor
HUEGEL = [("#93A075", "M0,594 C110,590 180,520 240,480 C320,428 380,386 448,336 C520,284 570,250 640,208 C720,160 850,100 1024,120"),
          ("#84926A", "M0,600 C200,570 380,480 480,400 C580,320 760,172 1024,176"),
          ("#76855F", "M240,600 C400,560 520,480 640,410 C760,340 900,312 1024,312")]


def svg(titel: str, teile: list[str]) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{BREITE}" height="{HOEHE}" viewBox="0 0 {BREITE} {HOEHE}" role="img">\n'
            f'  <title>{titel}</title>\n  ' + "\n  ".join(teile) + "\n</svg>\n")


def sonne() -> str:
    def punkt(i: int) -> str:
        w = math.pi * (1 + i / STRAHLEN)
        return f"{SONNE_X + 1200 * math.cos(w):.1f},{HOEHE + 1200 * math.sin(w):.1f}"
    s = [f'<path d="M{SONNE_X},{HOEHE} L{punkt(i)} L{punkt(i + 1)} Z" fill="{STRAHL_FARBE}"/>' for i in range(0, STRAHLEN, 2)]
    s += [f'<path d="M{SONNE_X - r},{HOEHE} A{r},{r} 0 0 1 {SONNE_X + r},{HOEHE} Z" fill="{f}"/>' for r, f in RINGE]
    return svg("Hintergrund: Sonne mit Strahlen", s)


def baender() -> str:
    s = []
    for i, farbe in enumerate(BAND_FARBEN):
        x, y, r = BAND_X - i * BAND, BAND_Y + i * BAND, BOGEN + i * BAND
        # etwas breiter als der Abstand, damit zwischen den Streifen keine Haarlinie bleibt
        s.append(f'<path d="M{x},0 V{y - r} A{r},{r} 0 0 0 {x + r},{y} H{BREITE}" fill="none" stroke="{farbe}" stroke-width="{BAND + .4}"/>')
    return svg("Hintergrund: Bänder im Bogen", s)


def huegel() -> str:
    return svg("Hügel als Hintergrund der Etagen-Seite", [f'<path d="{kante} V{HOEHE} H0 Z" fill="{farbe}"/>' for farbe, kante in HUEGEL])


def main() -> None:
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "anzeigen" / "hintergrund"
    ziel.mkdir(parents=True, exist_ok=True)
    for name, inhalt in (("Hintergrund_Sonne", sonne()), ("Hintergrund_Baender", baender()), ("Etagen_Huegel", huegel())):
        p = ziel / f"{name}.svg"
        p.write_text(inhalt, encoding="utf-8", newline="\n")
        print(p)


if __name__ == "__main__":
    main()
