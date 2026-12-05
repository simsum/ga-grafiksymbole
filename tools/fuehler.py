#!/usr/bin/env python3
"""Erzeugt Temperatur-, Druck- und Feuchtefühler unter symbole/hydraulik/sensoren/, Kopf und Leitung getrennt.

Aufruf: python tools/fuehler.py
Danach die Kennbuchstaben in Pfade umwandeln:
  powershell -ExecutionPolicy Bypass -File tools/text_zu_pfad.ps1 symbole/hydraulik/sensoren/Temperaturfuehler_*.svg symbole/hydraulik/sensoren/Drucksensor_*.svg symbole/hydraulik/sensoren/Feuchtefuehler_*.svg

Köpfe wie beim Differenzdrucksensor (gleiche Größe, gleicher Stil, Funktion kopf() aus tools/differenzdrucksensor.py),
nur mit anderem Kennbuchstaben:
  Temperaturfuehler_Kreis_{zustand}    30 × 30, „T“
  Drucksensor_Kreis_{zustand}          30 × 30, „p“
  Drucksensor_Manometer_{zustand}      34 × 34, Manometer mit kleinem „p“
  Feuchtefuehler_Kreis_{zustand}       30 × 30, „rF“
  _normal / _stoerung wie beim Differenzdrucksensor

Leitungen: Fuehlerleitung_{lage}.svg, eine einzelne Leitung für Fühler mit nur einem Anschluss
(Tauchfühler, Druckanschluss). Rahmen und Kopfmitte genau wie bei Wirkleitungen_{lage}.svg, damit die Köpfe an
derselben Stelle sitzen. Die Leitung beginnt 14 px neben der Kopfmitte unter dem Kopfrand (scheint so auch beim
pulsierenden Störungskopf nicht durch) und läuft senkrecht bzw. waagerecht zum Rand.
  oben    100 × 70, Kopfmitte (50, 20), Leitung (50, 34)–(50, 70)
  unten   100 × 70, Kopfmitte (50, 50), Leitung (50, 36)–(50, 0)
  links   70 × 100, Kopfmitte (20, 50), Leitung (34, 50)–(70, 50)
  rechts  70 × 100, Kopfmitte (50, 50), Leitung (36, 50)–(0, 50)
Für Fühler mit zwei Anschlüssen bleiben die Wirkleitungen aus tools/differenzdrucksensor.py nutzbar.
"""
from differenzdrucksensor import GRAU, KOEPFE, LEITUNGEN, TITEL, kopf, rahmen, schreiben, zahl, ZIEL

START = 14  # Abstand Leitungsanfang–Kopfmitte: liegt unter dem Rand beider Köpfe (Kreis 11,8–14,2, Manometer 13,8–16,2)
# Dateiname: (Titel, Kennzeichen, Varianten)
FUEHLER = {"Temperaturfuehler": ("Temperaturfühler", "T", ["Kreis"]),
           "Drucksensor": ("Drucksensor", "p", ["Kreis", "Manometer"]),
           "Feuchtefuehler": ("Feuchtefühler", "rF", ["Kreis"])}


def leitung(lage: str) -> str:
    """Einzelleitung von der Kopfmitte der Wirkleitungen zum Rand in Richtung Rohr."""
    (w, h), punkte = LEITUNGEN[lage]
    mx = (punkte[1][0] + punkte[2][0]) / 2
    my = (punkte[1][1] + punkte[2][1]) / 2
    dx, dy, ende = {"oben": (0, 1, (mx, h)), "unten": (0, -1, (mx, 0)),
                    "links": (1, 0, (w, my)), "rechts": (-1, 0, (0, my))}[lage]
    d = f"M{zahl(mx + dx * START)},{zahl(my + dy * START)} L{zahl(ende[0])},{zahl(ende[1])}"
    return rahmen(w, h, f"Fühlerleitung, Sensor {lage}",
                  f'<path d="{d}" fill="none" stroke="{GRAU}" stroke-width="1.2"/>')


def main() -> None:
    ZIEL.mkdir(parents=True, exist_ok=True)
    for datei, (titel, zeichen, varianten) in FUEHLER.items():
        for variante in varianten:
            assert variante in KOEPFE
            for zustand in TITEL:
                schreiben(f"{datei}_{variante}_{zustand}.svg", kopf(variante, zustand, zeichen, titel))
    for lage in LEITUNGEN:
        schreiben(f"Fuehlerleitung_{lage}.svg", leitung(lage))


if __name__ == "__main__":
    main()
