#!/usr/bin/env python3
"""Erzeugt Temperatur-, Druck- und Feuchtefühler unter symbole/hydraulik/sensoren/ im 35 × 20-Format.

Aufruf: python tools/fuehler.py
Danach die Kennbuchstaben in Pfade umwandeln:
  powershell -ExecutionPolicy Bypass -File tools/text_zu_pfad.ps1 symbole/hydraulik/sensoren/Temperaturfuehler_*.svg symbole/hydraulik/sensoren/Drucksensor_*.svg symbole/hydraulik/sensoren/Feuchtefuehler_*.svg

Aufbau wie die bestehenden Fühler: kurze graue Leitung zum Rohr, daran ein Kreis mit Kennbuchstabe.
  {Fuehler}_{lage}_{zustand}.svg
  Fühler    Temperaturfuehler „T“, Drucksensor „p“, Feuchtefuehler „rF“
  Lage      Seite der Leitung (= Anschluss ans Rohr); Kennbuchstabe bleibt immer aufrecht
            links   35 × 20, Leitung (0, 10)–(16,6, 10), Kreismitte (25, 10)
            rechts  35 × 20, Leitung (35, 10)–(18,4, 10), Kreismitte (10, 10)
            oben    20 × 35, Leitung (10, 0)–(10, 16,6), Kreismitte (10, 25)
            unten   20 × 35, Leitung (10, 35)–(10, 18,4), Kreismitte (10, 10)
  Kreis     r = 8,4, Füllung #F2F2F2, Kontur #808080 1,2 px, Buchstabe #666666 (Arial)
  Leitung   #808080 1,2 px, endet am Kreisrand (scheint beim pulsierenden Störungskopf nicht durch)
  _normal   hellgrau
  _stoerung rote Füllung pulsiert weich (1,4 s), grauer Rand und Leitung bleiben fest, Buchstabe weiß
"""
from differenzdrucksensor import DUNKEL, GRAU, HELL, TITEL, ZIEL, puls, rahmen, schreiben, zahl
from zustandsfarben import STOERUNG

R, STRICH = 8.4, 1.2
LANG, KURZ = 35, 20
# Dateiname: (Titel, Kennzeichen, Schriftgröße, Grundlinie unter Kreismitte)
FUEHLER = {"Temperaturfuehler": ("Temperaturfühler", "T", 14, 5),
           "Drucksensor": ("Drucksensor", "p", 14, 2.2),
           "Feuchtefuehler": ("Feuchtefühler", "rF", 12, 4.3)}
# Lage: (Breite, Höhe, Kreismitte, Leitungsende am Rand)
LAGEN = {"links": (LANG, KURZ, (LANG - 10, 10), (0, 10)),
         "rechts": (LANG, KURZ, (10, 10), (LANG, 10)),
         "oben": (KURZ, LANG, (10, LANG - 10), (10, 0)),
         "unten": (KURZ, LANG, (10, 10), (10, LANG))}


def fuehler(datei: str, lage: str, zustand: str) -> str:
    titel, zeichen, groesse, grund = FUEHLER[datei]
    w, h, (cx, cy), (ex, ey) = LAGEN[lage]
    # Leitung vom Rand bis zum Kreisrand
    sx = cx + (R if ex > cx else -R if ex < cx else 0)
    sy = cy + (R if ey > cy else -R if ey < cy else 0)
    s = (f'<path d="M{zahl(ex)},{zahl(ey)} L{zahl(sx)},{zahl(sy)}" fill="none" stroke="{GRAU}" '
         f'stroke-width="{zahl(STRICH)}"/>')
    kreis = f'cx="{zahl(cx)}" cy="{zahl(cy)}" r="{zahl(R)}"'
    if zustand == "stoerung":
        oben, unten, _ = STOERUNG
        s += (f'<defs><linearGradient id="gF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{oben}"/>'
              f'<stop offset="1" stop-color="{unten}"/></linearGradient></defs>'
              f'<g>{puls()}<circle {kreis} fill="url(#gF)"/></g>'
              f'<circle {kreis} fill="none" stroke="{GRAU}" stroke-width="{zahl(STRICH)}"/>')
        farbe = "#FFFFFF"
    else:
        s += f'<circle {kreis} fill="{HELL}" stroke="{GRAU}" stroke-width="{zahl(STRICH)}"/>'
        farbe = DUNKEL
    s += (f'<text x="{zahl(cx)}" y="{zahl(cy + grund)}" text-anchor="middle" font-family="Arial" '
          f'font-size="{groesse}" fill="{farbe}">{zeichen}</text>')
    return rahmen(w, h, f"{titel}, Anschluss {lage}, {TITEL[zustand]}", s)


def main() -> None:
    ZIEL.mkdir(parents=True, exist_ok=True)
    for datei in FUEHLER:
        for lage in LAGEN:
            for zustand in TITEL:
                schreiben(f"{datei}_{lage}_{zustand}.svg", fuehler(datei, lage, zustand))


if __name__ == "__main__":
    main()
