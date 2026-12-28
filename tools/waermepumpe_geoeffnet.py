"""Erzeugt symbole/hydraulik/erzeuger/Waermepumpe_Luft_Wasser_geoeffnet.svg.

Außengerät Luft/Wasser-Wärmepumpe, leicht in 3D und ohne Frontblende: Verdampfer, davor der
Lüfter, rechts der Verdichter. Statisch und ohne Anschlüsse, gedacht für kleine Displays
(z. B. Loytec), auf denen die Werte daneben stehen. Aufruf: python tools/waermepumpe_geoeffnet.py
"""
import math
from pathlib import Path

B, H, T = 160, 128, 52          # Gerät: Breite, Höhe, Tiefe
U = (0.88, 0.20)                # Breitenachse auf dem Bildschirm (x, y je Einheit)
D = (0.80, -0.36)               # Tiefenachse; die Höhe bleibt senkrecht
KONTUR = "#7F868D"
LX, LY, LR = 64, 58, 43         # Lüfter: Mitte und Radius in Frontkoordinaten
RAND = 3

DEFS = '''  <defs>
    <linearGradient id="gS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9BEC3"/><stop offset="1" stop-color="#979DA3"/></linearGradient>
    <linearGradient id="gV" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#566270"/><stop offset="0.35" stop-color="#8D99A6"/><stop offset="1" stop-color="#38424D"/></linearGradient>
  </defs>'''


def f(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".")


def punkt(x: float, y: float, z: float = 0) -> tuple[float, float]:
    """Gerätekoordinaten (y nach unten, z nach hinten) auf den Bildschirm."""
    return x * U[0] + z * D[0], x * U[1] + y + z * D[1]


def flaeche(punkte, fill: str, stroke: str = KONTUR) -> str:
    d = " L".join(f"{f(x)},{f(y)}" for x, y in (punkt(*p) for p in punkte))
    return f'<path d="M{d} Z" fill="{fill}" stroke="{stroke}" stroke-width="1.8" stroke-linejoin="round"/>'


def quader(x0, y0, x1, y1, z0, z1, vorn, seite, oben, stroke=KONTUR) -> list[str]:
    return [flaeche([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], oben, stroke),
            flaeche([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], seite, stroke),
            flaeche([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], vorn, stroke)]


def innenraum() -> list[str]:
    """Rückwand, linke Wand und Boden, sichtbar durch die offene Front (Frontkoordinaten, kein clipPath nötig)."""
    x0, y0, x1, y1 = 5, 5, B - 5, H - 5
    dx = D[0] / U[0] * T                    # Versatz der Rückwand in Frontkoordinaten
    dy = -(D[1] - D[0] / U[0] * U[1]) * T
    xi, yi = f(x0 + dx), f(y1 - dy)
    rahmen = f'x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"'
    return [f'<rect {rahmen} fill="#A9B0B7"/>',
            f'<path d="M{x0},{y0} L{xi},{y0} V{yi} L{x0},{y1} Z" fill="#8E969E"/>',
            f'<path d="M{x0},{y1} L{xi},{yi} H{x1} V{y1} Z" fill="#6D757D"/>',
            f'<rect {rahmen} fill="none" stroke="{KONTUR}" stroke-width="1.6"/>']


def verdampfer() -> list[str]:
    x0, y0, x1, y1 = 14, 10, 114, H - 20
    s = [f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#CFE3F2" stroke="#5F86A3" stroke-width="1.6"/>']
    s += [f'<line x1="{x}" y1="{y0 + 3}" x2="{x}" y2="{y1 - 3}" stroke="#7FA9C6" stroke-width="2"/>' for x in range(x0 + 10, x1, 10)]
    return s


def luefter() -> list[str]:
    s = [f'<circle cx="{LX}" cy="{LY}" r="{LR}" fill="#2B3440" fill-opacity="0.28" stroke="#3C4651" stroke-width="2.2"/>']
    for a in range(0, 360, 72):
        s.append(f'<path d="M0,-6 C-15,-12 -19,-31 -7,-40 C7,-42 14,-32 11,-21 C9,-13 5,-9 0,-6 Z" transform="translate({LX} {LY}) rotate({a})" '
                 f'fill="#55606D" stroke="#333D48" stroke-width="1.4"/>')
    s.append(f'<circle cx="{LX}" cy="{LY}" r="9" fill="#A3ACB5" stroke="#4A5561" stroke-width="1.4"/>')
    return s


def verdichter(x=138, r=13, oben=62, unten=H - 11) -> list[str]:
    (cx, y0), (_, y1) = punkt(x, oben), punkt(x, unten)
    li, re, e = f(cx - r), f(cx + r), f(r * 0.42)
    kuppel = f(y0 - r * 0.95)
    return [f'<path d="M{li},{f(y0)} C{li},{kuppel} {re},{kuppel} {re},{f(y0)} V{f(y1)} A{r},{e} 0 0 1 {li},{f(y1)} Z" '
            f'fill="url(#gV)" stroke="#2E3740" stroke-width="1.8"/>',
            f'<path d="M{li},{f(y0 + 4)} A{r},{e} 0 0 0 {re},{f(y0 + 4)}" fill="none" stroke="#2E3740" stroke-width="1.4"/>']


def svg() -> str:
    s = []
    for x in (12, B - 34):                  # Füße
        s += quader(x, H, x + 22, H + 7, 4, T - 4, "#4A4F55", "#33383D", "#4A4F55", "#2E3237")
    s += quader(0, 0, B, H, 0, T, "#E3E6E9", "url(#gS)", "#FAFBFB")
    trennwand = f'<rect x="117" y="5" width="4" height="{H - 10}" fill="#E3E6E9" stroke="{KONTUR}" stroke-width="1.2"/>'
    s.append(f'<g transform="matrix({U[0]} {U[1]} 0 1 0 0)">')
    s += ["  " + t for t in innenraum() + verdampfer() + luefter() + [trennwand]]
    s.append("</g>")
    s += verdichter()

    ecken = [punkt(x, y, z) for x in (0, B) for y in (0, H) for z in (0, T)]
    ecken += [punkt(x, H + 7, 4) for x in (12, B - 12)]
    x0 = math.floor(min(p[0] for p in ecken)) - RAND
    y0 = math.floor(min(p[1] for p in ecken)) - RAND
    b = math.ceil(max(p[0] for p in ecken)) + RAND - x0
    h = math.ceil(max(p[1] for p in ecken)) + RAND - y0
    inhalt = "\n    ".join(s)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{b}" height="{h}" viewBox="0 0 {b} {h}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">Luft/Wasser-Wärmepumpe Außengerät, geöffnet: Verdampfer, Lüfter und Verdichter</title>\n'
            f'{DEFS}\n  <g transform="translate({-x0} {-y0})">\n    {inhalt}\n  </g>\n</svg>\n')


if __name__ == "__main__":
    p = Path(__file__).resolve().parent.parent / "symbole" / "hydraulik" / "erzeuger" / "Waermepumpe_Luft_Wasser_geoeffnet.svg"
    p.write_text(svg(), encoding="utf-8", newline="\n")
    print(p)
