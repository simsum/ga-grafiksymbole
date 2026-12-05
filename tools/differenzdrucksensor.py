#!/usr/bin/env python3
"""Erzeugt den runden Differenzdrucksensor unter symbole/hydraulik/sensoren/, Kopf und Wirkleitungen getrennt.

Aufruf: python tools/differenzdrucksensor.py
Danach „Δp“ in Pfade umwandeln:
  powershell -ExecutionPolicy Bypass -File tools/text_zu_pfad.ps1 symbole/hydraulik/sensoren/Differenzdrucksensor_*.svg

Kopf: Differenzdrucksensor_{variante}_{zustand}.svg (ohne Lage, Inhalt immer aufrecht)
  Kreis       30 × 30, Kreis r = 13 um (15, 15) mit „Δp“, wie der Antriebskreis der Ventile
  Manometer   34 × 34, Kreis r = 15 um (17, 17) mit Skalenbogen, Zeiger und kleinem „Δp“
  _normal     hellgraue Füllung, dunkle Schrift und Skala
  _stoerung   rote Füllung pulsiert weich (1,4 s), grauer Rand bleibt fest, Inhalt weiß

Wirkleitungen: Wirkleitungen_{lage}.svg, für beide Köpfe gleich und auch für andere Fühler nutzbar.
  Lage = Seite, auf der der Kopf sitzt. Die Leitung läuft durch die Kopfmitte durch, der Kopf deckt sie ab.
  oben    100 × 70, Kopfmitte (50, 20), Enden (20, 70) und (80, 70)
  unten   100 × 70, Kopfmitte (50, 50), Enden (20, 0)  und (80, 0)
  links   70 × 100, Kopfmitte (20, 50), Enden (70, 20) und (70, 80)
  rechts  70 × 100, Kopfmitte (50, 50), Enden (0, 20)  und (0, 80)
"""
from pathlib import Path

from zustandsfarben import AUS, STOERUNG

ZIEL = Path(__file__).resolve().parent.parent / "symbole" / "hydraulik" / "sensoren"
GRAU, DUNKEL, HELL = AUS[2], "#666666", "#F2F2F2"
TITEL = {"normal": "Normal", "stoerung": "Störung"}
KOEPFE = {"Kreis": (30, 13), "Manometer": (34, 15)}  # Kantenlänge, Radius
# Wirkleitung je Lage: Größe, Punktfolge (Kopfmitte liegt auf dem mittleren Abschnitt)
LEITUNGEN = {"oben": ((100, 70), [(20, 70), (20, 20), (80, 20), (80, 70)]),
             "unten": ((100, 70), [(20, 0), (20, 50), (80, 50), (80, 0)]),
             "links": ((70, 100), [(70, 20), (20, 20), (20, 80), (70, 80)]),
             "rechts": ((70, 100), [(0, 20), (50, 20), (50, 80), (0, 80)])}


def zahl(v: float) -> str:
    return f"{v:g}"


def rahmen(w: int, h: int, titel: str, inhalt: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">\n'
            f'  <title>{titel}</title>\n  {inhalt}\n</svg>\n')


def puls() -> str:
    return ('<animate attributeName="opacity" values="1;0.4;1" keyTimes="0;0.5;1" calcMode="spline" '
            'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" dur="1.4s" repeatCount="indefinite"/>')


def inhalt(variante: str, c: float, farbe: str, zeichen: str = "Δp") -> str:
    if variante == "Kreis":
        return (f'<text x="{zahl(c)}" y="{zahl(c + 4.5)}" text-anchor="middle" font-family="Arial" font-size="12" '
                f'fill="{farbe}">{zeichen}</text>')
    hy = c - 1.5  # Zeigerdrehpunkt
    return (f'<path d="M{zahl(c - 8.5)},{zahl(hy)} A9,9 0 0 1 {zahl(c + 8.5)},{zahl(hy)}" fill="none" stroke="{farbe}" '
            'stroke-width="1" stroke-linecap="round"/>'
            f'<path d="M{zahl(c - 6)},{zahl(hy - 5.4)} l1,1 M{zahl(c)},{zahl(hy - 8)} v1.4 M{zahl(c + 6)},{zahl(hy - 5.4)} l-1,1" '
            f'stroke="{farbe}" stroke-width="0.8"/>'
            f'<line x1="{zahl(c)}" y1="{zahl(hy)}" x2="{zahl(c + 5)}" y2="{zahl(hy - 6)}" stroke="{farbe}" stroke-width="1.2" '
            'stroke-linecap="round"/>'
            f'<circle cx="{zahl(c)}" cy="{zahl(hy)}" r="1.3" fill="{farbe}"/>'
            f'<text x="{zahl(c)}" y="{zahl(c + 9)}" text-anchor="middle" font-family="Arial" font-size="7.5" '
            f'fill="{farbe}">{zeichen}</text>')


def kopf(variante: str, zustand: str, zeichen: str = "Δp", name: str = "Differenzdrucksensor") -> str:
    """Runder Kopf; auch von tools/fuehler.py für Temperatur-, Druck- und Feuchtefühler genutzt."""
    a, r = KOEPFE[variante]
    c = a / 2
    kreis = f'cx="{zahl(c)}" cy="{zahl(c)}" r="{r}"'
    if zustand == "stoerung":
        oben, unten, _ = STOERUNG
        s = (f'<defs><linearGradient id="gD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{oben}"/>'
             f'<stop offset="1" stop-color="{unten}"/></linearGradient></defs>'
             f'<g>{puls()}<circle {kreis} fill="url(#gD)"/></g>'
             f'<circle {kreis} fill="none" stroke="{GRAU}" stroke-width="2.4"/>' + inhalt(variante, c, "#FFFFFF", zeichen))
    else:
        s = f'<circle {kreis} fill="{HELL}" stroke="{GRAU}" stroke-width="2.4"/>' + inhalt(variante, c, DUNKEL, zeichen)
    return rahmen(a, a, f"{name} ({variante}), {TITEL[zustand]}", s)


def leitung(lage: str) -> str:
    (w, h), punkte = LEITUNGEN[lage]
    d = "M" + " L".join(f"{zahl(x)},{zahl(y)}" for x, y in punkte)
    return rahmen(w, h, f"Wirkleitungen, Sensor {lage}",
                  f'<path d="{d}" fill="none" stroke="{GRAU}" stroke-width="1.2"/>')


def schreiben(name: str, text: str) -> None:
    with open(ZIEL / name, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(name)


def main() -> None:
    ZIEL.mkdir(parents=True, exist_ok=True)
    for variante in KOEPFE:
        for zustand in TITEL:
            schreiben(f"Differenzdrucksensor_{variante}_{zustand}.svg", kopf(variante, zustand))
    for lage in LEITUNGEN:
        schreiben(f"Wirkleitungen_{lage}.svg", leitung(lage))


if __name__ == "__main__":
    main()
