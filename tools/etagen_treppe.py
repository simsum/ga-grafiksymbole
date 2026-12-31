#!/usr/bin/env python3
"""Erzeugt Etagen_Treppe.svg und Etagen_Sollwertfeld.svg unter symbole/anzeigen/etagen/.

Etagen_Treppe: Seitengrafik (1024 × 600) für eine Etagen-Seite auf kleinen Displays im Stil der 60er Jahre, passend zu den
Radiotasten: vier Elfenbeinrahmen mit goldenem Schriftzug (Keller, Erd-, Ober-, Dachgeschoss), versetzt an
einer durchgehenden Treppe mit Handlauf. Hintergrund transparent. Raumnamen und Werte
kommen als Label der Visualisierung darüber.
Etagen_Sollwertfeld: helles Feld (84 × 26) als Hintergrund für einen Sollwert, je Raum einmal einsetzen.
Die Hügel dahinter (Etagen_Huegel) erzeugt tools/hintergrund.py.

Schrift als Pfad: Yellowtail, siehe Kopf von tools/radiotasten.py. Benötigt fonttools.
Aufruf: python tools/etagen_treppe.py [Zielordner]
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

from radiotasten import YELLOWTAIL, emblem, verlauf
from schatten import schlagschatten

ROOT = Path(__file__).resolve().parent.parent
BREITE, HOEHE = 1024, 600
RAHMEN_B, RAHMEN_H = 392, 122
# (Schriftzug, x, y des Rahmens)
ETAGEN = [("Keller", 11, 467), ("Erdgeschoss", 218, 331), ("Obergeschoss", 419, 202), ("Dachgeschoss", 618, 72)]
FELD_B, FELD_H = 84, 26                     # Sollwertfeld
SCHRIFTZUG_MASSSTAB = .8
STUFEN = 27
TREPPE_X = 16                               # linkes Ende der Treppe auf dem untersten Rahmen
HANDLAUF = 32                               # Höhe über den Stufen
BRAUN, GOLD, RAND = "#3A200C", "#D9A233", "#8E897C"


def treppe() -> list[str]:
    """Geschlossene Treppe vom Rahmen Keller bis zum Rahmen Dachgeschoss, dahinter Pfosten und Handlauf."""
    unten, (x_oben, oben) = ETAGEN[0][2], ETAGEN[-1][1:3]
    dx, dy = (x_oben + 2 - TREPPE_X) / STUFEN, (unten - oben) / STUFEN
    wange = "".join(f"V{unten - (j + 1) * dy:.1f} H{TREPPE_X + (j + 1) * dx:.1f} " for j in range(STUFEN))
    s = [f'<path d="M{TREPPE_X},{unten} {wange}V{oben + 27} L{TREPPE_X + 37},{unten + 3} Z" fill="#EFEBDF" stroke="{RAND}"/>']
    for j in range(STUFEN):
        x, y = TREPPE_X + j * dx, unten - (j + 1) * dy
        s.append(f'<rect x="{x - 2.4:.1f}" y="{y - 1.2:.1f}" width="{dx + 2.4:.1f}" height="4" rx=".8" fill="url(#holz)" stroke="{BRAUN}" stroke-width=".7"/>')
    pfosten = " ".join(f"M{TREPPE_X + (j + .5) * dx:.1f},{unten - (j + 1) * dy - 1.5:.1f} v{1.5 - HANDLAUF}" for j in range(0, STUFEN, 2))
    s.append(f'<path d="{pfosten}" stroke="{BRAUN}" stroke-width="1.6"/>')
    lauf = (f"M{TREPPE_X + .2 * dx:.1f},{unten - .7 * dy - HANDLAUF:.1f} "
            f"L{TREPPE_X + (STUFEN - .5) * dx:.1f},{oben - HANDLAUF}")
    for farbe, dicke in ((BRAUN, 6), (GOLD, 3.6)):
        s.append(f'<path d="{lauf}" stroke="{farbe}" stroke-width="{dicke}" stroke-linecap="round"/>')
    return s


def rahmen(font: TTFont, schriftzug: str, x: int, y: int) -> list[str]:
    m = SCHRIFTZUG_MASSSTAB
    return [schlagschatten(x, y, RAHMEN_B, RAHMEN_H, 6),
            f'<rect x="{x + .5}" y="{y + .5}" width="{RAHMEN_B - 1}" height="{RAHMEN_H - 1}" rx="6" fill="url(#k)" stroke="{RAND}"/>',
            f'<g transform="translate({x} {y}) scale({m})">' + "".join(emblem(font, schriftzug, 12 / m, 22 / m, (RAHMEN_B - 13) / m)[1]) + "</g>"]


def sollwertfeld() -> str:
    d = verlauf("feld", (0, "#E4DFD0"), (.25, "#FFFDF6"), (1, "#FFFFFF"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{FELD_B}" height="{FELD_H}" viewBox="0 0 {FELD_B} {FELD_H}" role="img">\n'
            f'  <title>Hintergrund für einen Sollwert</title>\n  <defs>{d}</defs>\n'
            f'  <rect x=".5" y=".5" width="{FELD_B - 1}" height="{FELD_H - 1}" rx="3" fill="url(#feld)" stroke="#9A927F"/>\n</svg>\n')


def seite(font: TTFont) -> str:
    d = (verlauf("k", (0, "#F6F3EA"), (1, "#D6D1C3")) + verlauf("holz", (0, "#8A5A34"), (1, "#4F2E17"))
         + emblem(font, "K", 0, 0, 0)[0])
    s = treppe()
    for etage in ETAGEN:
        s += rahmen(font, *etage)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{BREITE}" height="{HOEHE}" viewBox="0 0 {BREITE} {HOEHE}" role="img">\n'
            f'  <title>Etagen-Seite: Keller, Erdgeschoss, Obergeschoss, Dachgeschoss an einer Treppe</title>\n'
            f'  <defs>{d}</defs>\n  ' + "\n  ".join(s) + "\n</svg>\n")


def main() -> None:
    if not YELLOWTAIL.exists():
        sys.exit(f"Schrift nicht gefunden: {YELLOWTAIL} (siehe Kopf von tools/radiotasten.py)")
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "anzeigen" / "etagen"
    ziel.mkdir(parents=True, exist_ok=True)
    for name, inhalt in (("Etagen_Treppe", seite(TTFont(YELLOWTAIL))), ("Etagen_Sollwertfeld", sollwertfeld())):
        p = ziel / f"{name}.svg"
        p.write_text(inhalt, encoding="utf-8", newline="\n")
        print(p)


if __name__ == "__main__":
    main()
