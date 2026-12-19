#!/usr/bin/env python3
"""Erzeugt die Leckagesensoren (Wassermelder) unter symbole/hydraulik/sensoren/.

Aufbau und Zustände wie der Kanalrauchmelder (tools/kanalrauchmelder.py): Fläche in Zustandsfarbe als
senkrechter Verlauf, fester grauer Rand 1,2 px, Inhalt dunkelgrau; nur die Füllung pulsiert.
Aufruf: python tools/leckagesensor.py

Leckagesensor_Plakette_{zustand}.svg   40 × 40
  Plakette 21 × 21 (rx 4) bei (9,5 | 1,5) mit Tropfen und Wellenlinie, zwei Elektroden führen
  senkrecht zur Bodenlinie (y = 38,5). Fühlerspitzen bei x = 14 und x = 26.
Leckagesensor_Boden_{zustand}.svg      44 × 24
  Flacher Bodensensor (Puck 30 × 13, rx 4) mit zwei Kontaktpunkten, kurze Füße auf der Bodenlinie (y = 22,5).

Zustände (Farben aus zustandsfarben.py):
  _normal     hellgrau, statisch
  _trocken    grün, kein Wasser erkannt (Überwachung in Ordnung), statisch
  _wartung    gelb, Füllung pulsiert weich (1,4 s), dunkles Warndreieck
  _alarm      rot, Füllung pulsiert schnell (0,6 s), Inhalt weiß; Tropfen fallen zum Boden, eine blaue Pfütze
              breitet sich aus, Alarmwellen neben dem Gerät blinken (2 Hz)
  _stoerung   rot, Füllung pulsiert weich (1,4 s), rotes Warndreieck (z. B. Kabelbruch)
"""
from pathlib import Path

from zustandsfarben import AUS, BETRIEB, FREIGABE, STOERUNG

ZIEL = Path(__file__).resolve().parent.parent / "symbole" / "hydraulik" / "sensoren"
GRAU, DUNKEL, BODEN, WASSER = AUS[2], "#4D4D4D", "#9AA0A6", "#3D79C6"
FARBEN = {"normal": AUS, "trocken": BETRIEB, "wartung": FREIGABE, "alarm": STOERUNG, "stoerung": STOERUNG}
TITEL = {"normal": "Normal", "trocken": "Trocken", "wartung": "Wartung", "alarm": "Leckage-Alarm",
         "stoerung": "Störung"}
DAUER = {"alarm": "0.6s", "wartung": "1.4s", "stoerung": "1.4s"}


def puls(dur: str, tief: float = 0.4) -> str:
    return (f'<animate attributeName="opacity" values="1;{tief};1" keyTimes="0;0.5;1" calcMode="spline" '
            f'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" dur="{dur}" repeatCount="indefinite"/>')


def blink(dur: str) -> str:
    return f'<animate attributeName="opacity" values="1;0.15" dur="{dur}" calcMode="discrete" repeatCount="indefinite"/>'


def verlauf(zustand: str) -> str:
    oben, unten, _ = FARBEN[zustand]
    return (f'<defs><linearGradient id="gL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{oben}"/>'
            f'<stop offset="1" stop-color="{unten}"/></linearGradient></defs>')


def flaeche(x: float, y: float, b: float, h: float, zustand: str) -> str:
    """Fläche in Zustandsfarbe (pulsiert je Zustand) und fester grauer Rand darüber."""
    feld = f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="4" fill="url(#gL)"/>'
    s = f'<g>{puls(DAUER[zustand])}{feld}</g>' if zustand in DAUER else feld
    return s + f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="4" fill="none" stroke="{GRAU}" stroke-width="1.2"/>'


def warndreieck(cx: float, cy: float, zustand: str, k: float = 1.0) -> str:
    f = DUNKEL if zustand == "wartung" else "#E2231A"
    return (f'<g>{puls("1.4s")}<path d="M{cx},{cy - 7.5 * k:g} L{cx + 8 * k:g},{cy + 6 * k:g} L{cx - 8 * k:g},{cy + 6 * k:g} Z" '
            f'fill="{f}" stroke="#FFFFFF" stroke-width="{1.4 * k:g}" stroke-linejoin="round"/>'
            f'<rect x="{cx - 0.8 * k:g}" y="{cy - 3.8 * k:g}" width="{1.6 * k:g}" height="{5.6 * k:g}" rx="{0.8 * k:g}" fill="#FFFFFF"/>'
            f'<circle cx="{cx}" cy="{cy + 3.6 * k:g}" r="{0.9 * k:g}" fill="#FFFFFF"/></g>')


def alarmwellen(l: float, r: float, cy: float, h: float = 5) -> str:
    """Zwei Bögen je Seite wie beim Kanalrauchmelder, blinken mit 2 Hz."""
    return (f'<g fill="none" stroke="{STOERUNG[1]}" stroke-width="1.4" stroke-linecap="round">{blink("0.5s")}'
            f'<path d="M{l},{cy - h:g} q-2,{h:g} 0,{2 * h:g}"/>'
            f'<path d="M{l - 2.5:g},{cy - h * 1.5:g} q-2.5,{h * 1.5:g} 0,{h * 3:g}" stroke-opacity="0.6"/>'
            f'<path d="M{r},{cy - h:g} q2,{h:g} 0,{2 * h:g}"/>'
            f'<path d="M{r + 2.5:g},{cy - h * 1.5:g} q2.5,{h * 1.5:g} 0,{h * 3:g}" stroke-opacity="0.6"/></g>')


def pfuetze(cx: float, y: float, rx_max: float) -> str:
    """Blaue Pfütze unter der Bodenlinie, breitet sich aus und bleibt kurz stehen."""
    return (f'<ellipse cx="{cx}" cy="{y}" rx="{rx_max}" ry="2" fill="{WASSER}" opacity="0.7">'
            f'<animate attributeName="rx" values="{rx_max * 0.35:g};{rx_max};{rx_max}" keyTimes="0;0.6;1" dur="1.8s" '
            'repeatCount="indefinite"/></ellipse>')


def tropfen_fallen(cx: float, y0: float, y1: float) -> str:
    s = ""
    for b in ("0s", "0.45s"):
        s += (f'<circle cx="{cx}" cy="{y0}" r="1.3" fill="{WASSER}" opacity="0"><animate attributeName="cy" '
              f'values="{y0};{y1}" dur="0.9s" begin="{b}" repeatCount="indefinite"/><animate attributeName="opacity" '
              f'values="1;1;0" keyTimes="0;0.8;1" dur="0.9s" begin="{b}" repeatCount="indefinite"/></circle>')
    return s


def datei(b: int, h: int, titel: str, inhalt: list[str]) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{b}" height="{h}" viewBox="0 0 {b} {h}" role="img">\n'
            f'  <title>{titel}</title>\n  ' + "".join(inhalt) + '\n</svg>\n')


def plakette(zustand: str) -> str:
    """Plakette mit Tropfen und Welle, zwei Elektroden zur Bodenlinie."""
    s = [verlauf(zustand)]
    if zustand == "alarm":
        s.append(pfuetze(20, 38.5, 16))
    s.append(f'<path d="M14,23 V36 M26,23 V36" stroke="{GRAU}" stroke-width="2.2" stroke-linecap="round"/>')
    s.append(f'<line x1="4" y1="38.5" x2="36" y2="38.5" stroke="{BODEN}" stroke-width="1"/>')
    s.append(flaeche(9.5, 1.5, 21, 21, zustand))
    if zustand in ("wartung", "stoerung"):
        s.append(warndreieck(20, 12, zustand))
    else:
        f = "#FFFFFF" if zustand == "alarm" else DUNKEL
        s.append(f'<path d="M20,4.5 C20,4.5 16.5,8.8 16.5,11 a3.5,3.5 0 0 0 7,0 C23.5,8.8 20,4.5 20,4.5z" fill="{f}"/>'
                 f'<path d="M13,18 q1.75,-1.5 3.5,0 t3.5,0 t3.5,0 t3.5,0" fill="none" stroke="{f}" stroke-width="1.6" '
                 'stroke-linecap="round"/>')
    if zustand == "alarm":
        s.append(tropfen_fallen(20, 24, 37))
        s.append(alarmwellen(8, 32, 12))
    return datei(40, 40, f"Leckagesensor mit Elektroden, {TITEL[zustand]}", s)


def boden(zustand: str) -> str:
    """Flacher Bodensensor mit zwei Kontaktpunkten, Füße auf der Bodenlinie."""
    s = [verlauf(zustand)]
    if zustand == "alarm":
        s.append(pfuetze(22, 22.5, 20))
    s.append(f'<path d="M16,19 V22 M28,19 V22" stroke="{GRAU}" stroke-width="1.6"/>')
    s.append(f'<line x1="2" y1="22.5" x2="42" y2="22.5" stroke="{BODEN}" stroke-width="1"/>')
    s.append(flaeche(7, 6, 30, 13, zustand))
    if zustand in ("wartung", "stoerung"):
        s.append(warndreieck(22, 12.8, zustand, 0.72))
    else:
        f = "#FFFFFF" if zustand == "alarm" else "#666666"
        s.append(f'<circle cx="16" cy="12.5" r="1.6" fill="{f}"/><circle cx="28" cy="12.5" r="1.6" fill="{f}"/>')
    if zustand == "alarm":
        s.append(alarmwellen(4.5, 39.5, 12.5, 4))
    return datei(44, 24, f"Leckagesensor Boden, {TITEL[zustand]}", s)


def main() -> None:
    ZIEL.mkdir(parents=True, exist_ok=True)
    for f in ZIEL.glob("Leckagesensor_*.svg"):
        f.unlink()
    for name, fn in (("Plakette", plakette), ("Boden", boden)):
        for zustand in FARBEN:
            p = ZIEL / f"Leckagesensor_{name}_{zustand}.svg"
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write(fn(zustand))
            print(p.name)


if __name__ == "__main__":
    main()
