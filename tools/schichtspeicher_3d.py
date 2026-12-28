"""Erzeugt symbole/hydraulik/speicher/Schichtspeicher_Schichten_{leer,halb,voll}.svg.

Stehender Speicher, leicht in 3D: Deckel, vier auseinandergezogene Schichten und Fußplatte.
Statisch und ohne Anschlüsse, gedacht für kleine Displays (z. B. Loytec), auf denen die
Temperaturen daneben stehen. Aufruf: python tools/schichtspeicher_3d.py

Ladezustände (gleiche Größe), angezeigt über die Farbe der Schichten:
  _leer   alle Schichten kalt (blau)
  _halb   oben warm (rot), unten kalt (blau)
  _voll   warm (rot), nur die unterste Schicht lauwarm
"""
from pathlib import Path

from waermepumpe_geoeffnet import KONTUR, f

B, H = 128, 234
CX, R, RY = 64, 56, 0.3            # Mitte, Radius der Schichten, Ellipsenhöhe je Radius
N, HOEHE, LUECKE, OBEN = 4, 27, 13, 35

# Lage der Grenze zwischen warm und kalt (0 = oben, 1 = unten)
LADUNG = {"leer": -0.12, "halb": 0.5, "voll": 0.94}
TITEL = {"leer": "leer (kalt)", "halb": "halb geladen", "voll": "geladen"}
# Farbe je Abstand zur Grenze, dazwischen gemischt
SKALA = ((-.24, "#D9433B"), (-.10, "#E8894A"), (0, "#EFCB8E"), (.10, "#B5CFEA"), (.26, "#4A84CC"))

GLANZ = ('<linearGradient id="gR" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000000" stop-opacity="0.12"/>'
         '<stop offset="0.3" stop-color="#FFFFFF" stop-opacity="0.35"/><stop offset="0.6" stop-color="#FFFFFF" stop-opacity="0"/>'
         '<stop offset="1" stop-color="#000000" stop-opacity="0.28"/></linearGradient>')


def misch(a: str, b: str, t: float) -> str:
    return "#" + "".join(f"{round(int(a[i:i+2], 16) * (1 - t) + int(b[i:i+2], 16) * t):02X}" for i in (1, 3, 5))


def farbe(pos: float, zustand: str) -> str:
    d = pos - LADUNG[zustand]
    if d <= SKALA[0][0]:
        return SKALA[0][1]
    for (a, ca), (b, cb) in zip(SKALA, SKALA[1:]):
        if d <= b:
            return misch(ca, cb, (d - a) / (b - a))
    return SKALA[-1][1]


def verlauf(zustand: str, a: float, b: float, name: str) -> str:
    stopps = "".join(f'<stop offset="{f(i / 12)}" stop-color="{farbe(a + (b - a) * i / 12, zustand)}"/>' for i in range(13))
    return f'<linearGradient id="{name}" x1="0" y1="0" x2="0" y2="1">{stopps}</linearGradient>'


def zylinder(r: float, y0: float, y1: float, fill: str, rand: str, deckel: str) -> list[str]:
    """Stehender Zylinder; y0/y1 = Mitte der oberen/unteren Ellipse."""
    e, li, re = f(r * RY), f(CX - r), f(CX + r)
    d = f"M{li},{f(y0)} A{f(r)},{e} 0 0 1 {re},{f(y0)} V{f(y1)} A{f(r)},{e} 0 0 1 {li},{f(y1)} Z"
    return [f'<path d="{d}" fill="{fill}" stroke="{rand}" stroke-width="1.8" stroke-linejoin="round"/>',
            f'<path d="{d}" fill="url(#gR)"/>',
            f'<ellipse cx="{CX}" cy="{f(y0)}" rx="{f(r)}" ry="{e}" fill="{deckel}" stroke="{rand}" stroke-width="1.8"/>']


def fuesse(r: float, y: float) -> list[str]:
    return [f'<path d="M{f(CX + k * r - 6)},{f(y + dy - 10)} h12 v18 a6,2.4 0 0 1 -12,0 Z" fill="#4A4F55" stroke="#2E3237" stroke-width="1.6" stroke-linejoin="round"/>'
            for k, dy in ((-.72, r * RY * .69), (.72, r * RY * .69), (0, r * RY))]


def svg(zustand: str) -> str:
    platte = 193
    s = fuesse(R + 4, platte + 9) + zylinder(R + 4, platte, platte + 9, "#C3C8CD", KONTUR, "#EDEFF1")
    defs = [GLANZ]
    for i in reversed(range(N)):            # von unten nach oben, obere Teile liegen vorn
        y, a, b = OBEN + i * (HOEHE + LUECKE), i / N, (i + 1) / N
        defs.append(verlauf(zustand, a, b, f"gT{i}"))
        s += zylinder(R, y, y + HOEHE, f"url(#gT{i})", misch(farbe((a + b) / 2, zustand), "#20262C", .55),
                      misch(farbe(a, zustand), "#FFFFFF", .5))
    s += zylinder(R + 4, 21, 27, "#C3C8CD", KONTUR, "#FAFBFB")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{B}" height="{H}" viewBox="0 0 {B} {H}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">Schichtspeicher, Schichten auseinandergezogen, {TITEL[zustand]}</title>\n'
            '  <defs>\n    ' + "\n    ".join(defs) + '\n  </defs>\n  ' + "\n  ".join(s) + '\n</svg>\n')


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "symbole" / "hydraulik" / "speicher"
    for zustand in LADUNG:
        p = out / f"Schichtspeicher_Schichten_{zustand}.svg"
        p.write_text(svg(zustand), encoding="utf-8", newline="\n")
        print(p)
