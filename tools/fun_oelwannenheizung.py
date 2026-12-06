#!/usr/bin/env python3
"""Erzeugt symbole/fun/hydraulik/erzeuger/Fun_Oelwannenheizung_<zustand>_animiert.svg (116 × 46).

Fun-Symbol für die Ölwannenheizung (Kurbelgehäuseheizung) der Wärmepumpe: eine Ölwanne mit Gesicht, die unter dem
Gerät hängt, darunter ein kleines Lagerfeuer. Gedacht zum Anbau unter die Fun-Wärmepumpe (tools/fun_waermepumpe.py):
Breite = Lüfterfeld der Wärmepumpe, sodass die Anschlüsse frei bleiben. Platzierung relativ zur Wärmepumpe (180 × 168):
  _rechts  x = 10, y = 156      _links  x = 54, y = 156
Gesichtszüge wie bei der Fun-Wärmepumpe. Animation per SMIL.

  _aus       Holzscheite kalt, dünner Rauchfaden; Wanne schläft („z“ steigen auf), Öl zäh und dunkel
  _freigabe  Glut glimmt in den Scheiten, Funken springen; Wanne schaut erwartungsvoll nach unten
  _an        Lagerfeuer brennt und flackert, Ölblasen steigen auf; Wanne strahlt zufrieden mit Bäckchen
  _stoerung  Feuer viel zu groß, schwarzer Qualm, Öl spritzt über; X-Augen, Zickzack-Mund, Wanne wackelt

Ohne Animation bleiben Gesicht, Feuer und Effekte (in Ausgangslage) sichtbar.
Aufruf: python tools/fun_oelwannenheizung.py
"""
from pathlib import Path

from fun_waermepumpe import BRAUN, augen, mund

W, H = 116, 46
CX = 58                     # Mitte
WY, WH = 5, 17              # Wanne oben / Höhe
FY = 41                     # Feuer: Boden der Holzscheite
ZIEL = Path(__file__).resolve().parent.parent / "symbole" / "fun" / "hydraulik" / "erzeuger"
TITEL = {"aus": "aus", "freigabe": "Freigabe", "an": "Betrieb (heizt)", "stoerung": "Störung (überhitzt)"}

DEFS = ('<defs>'
        '<linearGradient id="gW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E6E6E6"/>'
        '<stop offset="1" stop-color="#9C9C9C"/></linearGradient>'
        '<linearGradient id="gF" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#E0302A"/>'
        '<stop offset="0.45" stop-color="#F29A38"/><stop offset="1" stop-color="#FFD34D"/></linearGradient>'
        '</defs>')


# ---------- Wanne ----------
def wanne(zustand: str) -> str:
    oel = {"aus": "#4A3410", "freigabe": "#6B4A12", "an": "#C98A1A", "stoerung": "#D9A21E"}[zustand]
    s = ('<g fill="#8C8C8C" stroke="#666666" stroke-width="1">'   # Aufhängung am Grundrahmen
         f'<rect x="16" y="0" width="5" height="{WY + 3}" rx="1"/><rect x="{W - 21}" y="0" width="5" height="{WY + 3}" rx="1"/></g>')
    s += (f'<path d="M3,{WY} H{W - 3} L{W - 12},{WY + WH} H12 Z" fill="url(#gW)" stroke="#808080" stroke-width="1.6" stroke-linejoin="round"/>'
          f'<rect x="2" y="{WY - 1.5}" width="{W - 4}" height="4" rx="1.5" fill="#BFBFBF" stroke="#808080" stroke-width="1.2"/>'
          f'<path d="M6,{WY + 4} H{W - 6}" stroke="{oel}" stroke-width="2.4" stroke-linecap="round"/>')
    # Ablassschraube
    s += f'<rect x="{W - 22}" y="{WY + WH - 1}" width="6" height="3" rx="1" fill="#8C8C8C" stroke="#666666" stroke-width="0.8"/>'
    return s


EY, MY = WY + 10, WY + 14   # Augen / Mund (y)


def gesicht(zustand: str) -> str:
    if zustand == "aus":
        return augen(CX, EY, 16, "zu", 3.6) + mund(CX, MY, "schlaf")
    if zustand == "freigabe":
        s = ""
        for x in (CX - 8, CX + 8):
            s += (f'<ellipse cx="{x}" cy="{EY}" rx="3.6" ry="4" fill="#FFFFFF" stroke="{BRAUN}" stroke-width="1.3"/>'
                  f'<circle cx="{x}" cy="{EY + 1.8}" r="1.8" fill="#3B2413"/>')
        return s + f'<ellipse cx="{CX}" cy="{MY + 1}" rx="1.8" ry="2.2" fill="#C8463C" stroke="{BRAUN}" stroke-width="1.2"/>'
    if zustand == "an":
        s = "".join(f'<path d="M{x - 3.6},{EY + 1} q3.6,-4.8 7.2,0" fill="none" stroke="{BRAUN}" stroke-width="1.8" stroke-linecap="round"/>'
                    for x in (CX - 8, CX + 8))
        return s + mund(CX, MY - 1, "laecheln", 9)
    return augen(CX, EY, 16, "x", 3.4) + mund(CX, MY + 1, "zickzack", 10)


# ---------- Feuer ----------
def scheite(glut: bool) -> str:
    s = (f'<g stroke="#5A3313" stroke-width="1" stroke-linejoin="round">'
         f'<rect x="{CX - 13}" y="{FY - 4}" width="26" height="4.5" rx="2.2" fill="#9A6332" transform="rotate(-14 {CX} {FY - 2})"/>'
         f'<rect x="{CX - 13}" y="{FY - 4}" width="26" height="4.5" rx="2.2" fill="#8A5428" transform="rotate(14 {CX} {FY - 2})"/></g>')
    if glut:
        for i, (dx, dy) in enumerate(((-5, -3), (0, -1.5), (5, -3), (-2, -4), (3, -4.5))):
            s += (f'<circle cx="{CX + dx}" cy="{FY + dy}" r="1.3" fill="#FF6A13">'
                  f'<animate attributeName="opacity" values="0.3;1;0.3" dur="1s" begin="{i * 0.2:.1f}s" repeatCount="indefinite"/></circle>')
    return s


def flamme(x: float, y: float, s: float, b: float) -> str:
    return (f'<g transform="translate({x} {y}) scale({s})"><g>'
            f'<animateTransform attributeName="transform" type="scale" values="1 1;0.9 1.15;1.06 0.9;1 1" dur="0.6s" begin="{b}s" repeatCount="indefinite"/>'
            '<path d="M0,0 C-6,-1 -6,-8 0,-17 C6,-8 6,-1 0,0 Z" fill="url(#gF)" stroke="#C0392B" stroke-width="0.6"/>'
            '<path d="M0,0 C-2.6,-0.6 -2.4,-4 0,-7.5 C2.4,-4 2.6,-0.6 0,0 Z" fill="#FFF3B0"/></g></g>')


def feuer(zustand: str) -> str:
    if zustand == "an":
        return flamme(CX - 6, FY - 2, 0.7, 0.2) + flamme(CX + 6, FY - 2, 0.7, 0.4) + flamme(CX, FY - 2, 1.0, 0) + scheite(True)
    if zustand == "stoerung":   # viel zu groß, schlägt bis an die Wanne
        return (flamme(CX - 11, FY - 2, 0.85, 0.3) + flamme(CX + 11, FY - 2, 0.85, 0.1)
                + flamme(CX - 5, FY - 2, 1.1, 0.2) + flamme(CX + 5, FY - 2, 1.1, 0.45) + flamme(CX, FY - 2, 1.3, 0) + scheite(True))
    return scheite(zustand == "freigabe")


# ---------- Effekte ----------
def faden() -> str:
    return ('<g fill="none" stroke="#9AA0A6" stroke-width="1.2" stroke-linecap="round" opacity="0.8">'
            '<animate attributeName="opacity" values="0;0.8;0" dur="3s" repeatCount="indefinite"/>'
            f'<path d="M{CX},{FY - 5} c-2,-2 2,-3 0,-5 c-2,-2 1.5,-3 0,-4.5">'
            '<animateTransform attributeName="transform" type="translate" values="0 2;0 -2" dur="3s" repeatCount="indefinite"/></path></g>')


def zeta(x: float, y: float, g: float, b: float) -> str:
    return (f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.2;0.7;1" dur="2.4s" begin="{b}s" repeatCount="indefinite"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;5 -7" dur="2.4s" begin="{b}s" repeatCount="indefinite"/>'
            f'<path d="M{x},{y} h{g} l-{g},{g} h{g}" fill="none" stroke="{BRAUN}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{x},{y} h{g} l-{g},{g} h{g}" fill="none" stroke="#FFFFFF" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></g>')


def funke(x: float, y: float, dx: float, dy: float, b: float) -> str:
    return (f'<circle cx="{x}" cy="{y}" r="1.1" fill="#FFD34D" stroke="#E07B22" stroke-width="0.5" opacity="0">'
            f'<animate attributeName="opacity" values="0;1;0" dur="1.1s" begin="{b}s" repeatCount="indefinite"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx} {dy}" dur="1.1s" begin="{b}s" repeatCount="indefinite"/></circle>')


def blase(x: float, b: float) -> str:
    """Ölblase auf dem Ölstand, wächst und platzt."""
    return (f'<circle cx="{x}" cy="{WY + 3}" r="1.6" fill="#E0A63A" stroke="#8A5A10" stroke-width="0.7" opacity="0">'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.2;0.8;1" dur="1.6s" begin="{b}s" repeatCount="indefinite"/>'
            f'<animate attributeName="r" values="1;1.8;2.4" dur="1.6s" begin="{b}s" repeatCount="indefinite"/>'
            f'<animate attributeName="cy" values="{WY + 3};{WY - 1}" dur="1.6s" begin="{b}s" repeatCount="indefinite"/></circle>')


def qualm(x: float, b: float) -> str:
    return (f'<g opacity="0"><animate attributeName="opacity" values="0;0.95;0" dur="1.8s" begin="{b}s" repeatCount="indefinite"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;{-6 if x < CX else 6} -6" dur="1.8s" begin="{b}s" repeatCount="indefinite"/>'
            f'<path d="M{x - 4},{FY - 6} a3,3 0 0 1 2.5,-4 a3.6,3.6 0 0 1 6,1.2 a2.8,2.8 0 0 1 -0.8,5 h-6.6 a2.2,2.2 0 0 1 -1.1,-2.2 z" '
            'fill="#5A5A5A" stroke="#333333" stroke-width="1" stroke-linejoin="round"/></g>')


def spritzer(x: float, dx: float, b: float) -> str:
    return (f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.7;1" dur="1.2s" begin="{b}s" repeatCount="indefinite"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx} 3;{dx * 1.6} 12" dur="1.2s" begin="{b}s" repeatCount="indefinite"/>'
            f'<path d="M{x},{WY - 1} q2.2,2.8 0,4.6 q-2.2,-1.8 0,-4.6 z" fill="#D9A21E" stroke="{BRAUN}" stroke-width="0.8" stroke-linejoin="round"/></g>')


WACKELN = (f'<animateTransform attributeName="transform" type="rotate" values="0 {CX} 0;-1.5 {CX} 0;1.5 {CX} 0;-1 {CX} 0;0 {CX} 0" '
           'dur="0.6s" repeatCount="indefinite"/>')


def svg(zustand: str) -> str:
    effekt = {"aus": faden() + zeta(CX + 17, WY + 9, 3.4, 0) + zeta(CX + 22, WY + 7, 2.6, 1.2),
              "freigabe": funke(CX - 3, FY - 5, -4, -8, 0) + funke(CX + 3, FY - 5, 5, -7, 0.4) + funke(CX, FY - 6, 1, -9, 0.8),
              "an": blase(24, 0) + blase(40, 0.6) + blase(80, 1.0) + blase(94, 0.3),
              "stoerung": qualm(CX - 26, 0) + qualm(CX + 26, 0.6) + qualm(CX - 30, 1.2)
                          + spritzer(8, -3, 0) + spritzer(W - 8, 3, 0.4) + spritzer(20, -2, 0.8)}[zustand]
    huelle = WACKELN if zustand == "stoerung" else ""
    vorn = feuer(zustand) + f'<g>{huelle}{wanne(zustand)}{gesicht(zustand)}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">'
            f'<title>Fun: Ölwannenheizung (Ölwanne mit Lagerfeuer), {TITEL[zustand]}</title>{DEFS}\n'
            f'  {vorn}\n  {effekt}\n</svg>\n')


def main() -> None:
    ZIEL.mkdir(parents=True, exist_ok=True)
    for zustand in ("aus", "freigabe", "an", "stoerung"):
        p = ZIEL / f"Fun_Oelwannenheizung_{zustand}_animiert.svg"
        p.write_text(svg(zustand), encoding="utf-8", newline="\n")
        print(p)


if __name__ == "__main__":
    main()
