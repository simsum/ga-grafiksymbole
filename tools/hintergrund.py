#!/usr/bin/env python3
"""Erzeugt Hintergrund_Sonne.svg, Hintergrund_Baender.svg, Hintergrund_Bungalow.svg und Etagen_Huegel.svg unter symbole/anzeigen/hintergrund/.

Dezente Hintergrundebenen (1024 × 600) im Stil der 60er Jahre für Seiten kleiner Displays. Außerhalb der
Formen transparent (außer beim Bungalow); die Farben sind auf den Seitenhintergrund Salbei (#B7C2A8) abgestimmt.
Hintergrund_Sonne: zarte Strahlen aus einer kleinen Sonne unten in der Mitte.
Hintergrund_Baender: vier Streifen, oben links herein, mit einem Bogen nach rechts hinaus.
Hintergrund_Bungalow: Schnitt durch ein Haus, links der Außenbereich, rechts ein leerer Raum; füllt die ganze Seite.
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

WAND_X, WAND_B = 302, 10            # Außenwand des Bungalows
DACH_Y, FUSSBODEN_Y, SOHLE_Y = 42, 278, 548
HIMMEL, WOLKE, FERNE, WIESE, LAUB = "#B9C8BA", "#C5D1C3", "#B1BFA2", "#AABA99", "#9EB08D"
WAND, RAUM, BODEN, LEISTE = "#9B977B", "#C8C8AC", "#C2BFA0", "#B6B294"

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


def bungalow() -> str:
    def rechteck(x: int, y: int, b: int, h: int, farbe: str) -> str:
        return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="{farbe}"/>'
    innen_x, wiese_y = WAND_X + WAND_B, SOHLE_Y + 8
    innen_b = BREITE - innen_x
    return svg("Hintergrund: Bungalow im Schnitt, links außen, rechts innen", [
        rechteck(0, 0, BREITE, HOEHE, HIMMEL),
        f'<path d="M0,214 C70,184 150,206 210,222 C250,232 280,228 {WAND_X},222 V{HOEHE} H0 Z" fill="{FERNE}"/>',
        rechteck(0, FUSSBODEN_Y, WAND_X, HOEHE - FUSSBODEN_Y, WIESE),
        rechteck(0, wiese_y, BREITE, HOEHE - wiese_y, WIESE),
        f'<path d="M206,52 a12,12 0 0 1 4,-23 a17,17 0 0 1 32,-4 a14,14 0 0 1 20,27 Z" fill="{WOLKE}"/>',
        rechteck(26, 220, 5, 62, WAND),
        f'<path d="M28.5,128 C52,150 54,238 28.5,250 C3,238 5,150 28.5,128 Z" fill="{LAUB}"/>',
        rechteck(innen_x, DACH_Y + 10, innen_b, FUSSBODEN_Y - DACH_Y - 10, RAUM),
        rechteck(innen_x, FUSSBODEN_Y, innen_b, SOHLE_Y - FUSSBODEN_Y, BODEN),
        rechteck(innen_x, FUSSBODEN_Y - 2, innen_b, 4, LEISTE),
        rechteck(WAND_X, DACH_Y + 6, WAND_B, SOHLE_Y - DACH_Y - 6, WAND),
        rechteck(WAND_X, SOHLE_Y, BREITE - WAND_X, 8, WAND),
        f'<path d="M276,{DACH_Y} H{BREITE} V{DACH_Y + 10} H282 Z" fill="{WAND}"/>'])


def huegel() -> str:
    return svg("Hügel als Hintergrund der Etagen-Seite", [f'<path d="{kante} V{HOEHE} H0 Z" fill="{farbe}"/>' for farbe, kante in HUEGEL])


def main() -> None:
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "anzeigen" / "hintergrund"
    ziel.mkdir(parents=True, exist_ok=True)
    for name, inhalt in (("Hintergrund_Sonne", sonne()), ("Hintergrund_Baender", baender()),
                         ("Hintergrund_Bungalow", bungalow()), ("Etagen_Huegel", huegel())):
        p = ziel / f"{name}.svg"
        p.write_text(inhalt, encoding="utf-8", newline="\n")
        print(p)


if __name__ == "__main__":
    main()
