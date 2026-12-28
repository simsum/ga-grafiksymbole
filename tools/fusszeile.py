#!/usr/bin/env python3
"""Erzeugt symbole/anzeigen/fusszeile/Fusszeile_Elfenbein.svg.

Schmale Leiste (448 × 24, mit Schlagschatten 452 × 28) für die Fußzeile kleiner Displays, Gegenstück zur Außenwertleiste
(aussenwerte_leiste.py). Felder von grob nach fein: Quartal, Kalenderwoche, Tag im Jahr,
Datum, Uhrzeit. Die Werte kommen als Label der Visualisierung darüber.

Aufruf: python tools/fusszeile.py [Zielordner]
"""
import sys
from pathlib import Path

from aussenwerte_leiste import kreis, leiste

ROOT = Path(__file__).resolve().parent.parent

# (Feldbreite, (Linien, Flächen)), Piktogramme im Feld 18 × 18
FELDER = [
    # Quartal: Buchstabe Q
    (68, ("M4,9 A5,4.7 0 1 0 14,9 A5,4.7 0 1 0 4,9 Z M10.4,10.8 L14.4,14.6", "")),
    # Kalenderwoche: Buchstaben KW
    (68, ("M1.2,4.5 V13.5 M6,4.5 L1.6,9.4 M3,8 L6.2,13.5 M8.4,4.5 L10.6,13.5 L12.8,6.5 L15,13.5 L17.2,4.5", "")),
    # Tag im Jahr: Erde auf ihrer Bahn um die Sonne
    (72, ("M13.2,3.2 A7.2,7.2 0 1 0 16,7.2", kreis(9, 9, 2.8) + " " + kreis(15, 4.9, 1.9))),
    # Datum: Kalenderblatt
    (156, ("M2.5,4 H15.5 V15.8 H2.5 Z M5.8,1.8 V4 M12.2,1.8 V4", "M2.5,4 H15.5 V7.6 H2.5 Z M9.6,10 H13 V13.4 H9.6 Z")),
    # Uhrzeit: Uhr
    (84, (kreis(9, 9, 7.2) + " M9,4.8 V9 L12,10.8", "")),
]


def main() -> None:
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "anzeigen" / "fusszeile"
    ziel.mkdir(parents=True, exist_ok=True)
    p = ziel / "Fusszeile_Elfenbein.svg"
    p.write_text(leiste("Fußzeile: Quartal, Kalenderwoche, Tag im Jahr, Datum, Uhrzeit", FELDER), encoding="utf-8", newline="\n")
    print(p)


if __name__ == "__main__":
    main()
