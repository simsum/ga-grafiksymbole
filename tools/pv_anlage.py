"""Erzeugt symbole/elektro/photovoltaik/PV_Anlage_Dach_*.svg.

Hausdach mit drei PV-Modulen, der Wechselrichter hängt an der Wand. Leicht in 3D und statisch, im Stil
der geöffneten Wärmepumpe (nutzt deren Projektion), gedacht für kleine Displays (z. B. Loytec), auf
denen die Werte daneben stehen. Aufruf: python tools/pv_anlage.py

Zustände (gleiche Größe, alle ohne Animation), angezeigt über Wechselrichter, Zellen und Sonne:
  _aus         keine Erzeugung: Anzeige neutral, Zellen dunkel
  _an          Erzeugung: Anzeige grün, Zellen hellblau, Sonne hinter dem Dach
  _stoerung    Störung: Anzeige rot mit Warndreieck, Zellen dunkel
"""
import math
from pathlib import Path

from waermepumpe_geoeffnet import DEFS, KONTUR, U, f, flaeche, punkt, quader
from zustandsfarben import BETRIEB, STOERUNG

B, H, T = 146, 62, 96           # Haus: Breite, Wandhöhe, Tiefe
NEIGUNG = 40                    # Dachneigung in Grad
TRAUFE, ORTGANG = 9, 7          # Dachüberstand vorn/hinten und seitlich
DICKE = 5.4                     # Dachhaut
SONNE = (22, -64, 17)           # Mitte und Radius auf dem Bildschirm
RAND = 3

FARBEN = {"aus": None, "an": BETRIEB, "stoerung": STOERUNG}
TITEL = {"aus": "keine Erzeugung", "an": "Erzeugung", "stoerung": "Störung"}
ZIEGEL = ("#B4695A", "#7E4A3C", "#8F5546")      # Oberseite, rechte Kante, vordere Kante
ZIEGEL_RAND = "#5E3429"
ALU = ("#F4F6F7", "#AEB5BC", "#C9CED3")

SIN, COS = math.sin(math.radians(NEIGUNG)), math.cos(math.radians(NEIGUNG))
TAN = SIN / COS
FIRST = -T / 2 * TAN                            # Höhe des Giebels über der Wandoberkante
LAENGE = (T / 2 + TRAUFE) / COS                 # Dachfläche von der Traufe bis zum First


def dach(x: float, s: float, n: float = 0) -> tuple[float, float, float]:
    """Punkt der vorderen Dachfläche: s = hangaufwärts ab der Traufe, n = Abstand nach oben."""
    return x, TRAUFE * TAN - s * SIN - n * COS, -TRAUFE + s * COS - n * SIN


def platte(x0, s0, x1, s1, n0, n1, farben, rand=KONTUR) -> list[str]:
    oben, seite, vorn = farben
    return [flaeche([dach(x0, s0, n0), dach(x1, s0, n0), dach(x1, s0, n1), dach(x0, s0, n1)], vorn, rand),
            flaeche([dach(x1, s0, n0), dach(x1, s1, n0), dach(x1, s1, n1), dach(x1, s0, n1)], seite, rand),
            flaeche([dach(x0, s0, n1), dach(x1, s0, n1), dach(x1, s1, n1), dach(x0, s1, n1)], oben, rand)]


def in_dachebene(s1: float, n: float, teile: list[str]) -> list[str]:
    """Gruppe in der Dachebene; Ursprung bei s1, y zeigt hangabwärts."""
    ox, oy = punkt(*dach(0, s1, n))
    ux, uy = punkt(*dach(0, s1 - 1, n))
    return [f'<g transform="matrix({U[0]} {U[1]} {ux - ox:.4f} {uy - oy:.4f} {f(ox)} {f(oy)})">'] + ["  " + t for t in teile] + ["</g>"]


def zellen(x: float, b: float, h: float, an: bool, nx=3, ny=5, rahmen=3) -> list[str]:
    linie, kontur, glanz = ("#BFE0FA", "#174A80", 0.22) if an else ("#7C8DA3", "#1B2838", 0.09)
    x, y, b, h = x + rahmen, rahmen, b - 2 * rahmen, h - 2 * rahmen
    raster = [f"M{f(x + b * i / nx)},{f(y)} v{f(h)}" for i in range(1, nx)] + [f"M{f(x)},{f(y + h * i / ny)} h{f(b)}" for i in range(1, ny)]
    return [f'<rect x="{f(x)}" y="{f(y)}" width="{f(b)}" height="{f(h)}" fill="url(#gP)" stroke="{kontur}" stroke-width="1.2"/>',
            f'<path d="{" ".join(raster)}" fill="none" stroke="{linie}" stroke-width="1.1"/>',
            f'<path d="M{f(x + b * .12)},{f(y)} h{f(b * .26)} L{f(x + b * .2)},{f(y + h)} h{f(-b * .2)} V{f(y + h * .55)} Z" fill="#FFFFFF" fill-opacity="{glanz}"/>']


def module(an: bool) -> list[str]:
    s, breite, unten, oben = [], 43.3, 7, LAENGE - 7
    for i in range(3):
        x = 4 + i * (breite + 4)
        s += platte(x, unten, x + breite, oben, 7, 11, ALU)
        s += in_dachebene(oben, 11, zellen(x, breite, oben - unten, an))
    return s


def wechselrichter(zustand: str, x=84, y=11, b=40, h=46, t=12) -> list[str]:
    """Gehäuse vor der Wand; die runde Anzeige trägt die Zustandsfarbe."""
    s = quader(x, y, x + b, y + h, -t, 0, "#E9ECEE", "url(#gS)", "#FAFBFB", "#5B6671")
    ox, oy = punkt(0, 0, -t)
    cx, cy, r = x + b / 2, y + h * 0.44, b * 0.37
    farbe = FARBEN[zustand]
    fuellung, rand = ("url(#gZ)", farbe[2]) if farbe else ("#C9CFD5", "#5B6671")
    g = [f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fuellung}" stroke="{rand}" stroke-width="1.8"/>']
    if zustand == "stoerung":
        g += [f'<g transform="translate({f(cx)} {f(cy)}) scale({f(r / 37)})">',
              f'  <path d="M0,-34 L36,28 H-36 Z" fill="{STOERUNG[1]}" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/>',
              '  <rect x="-4" y="-16" width="8" height="25" rx="4" fill="#FFFFFF"/>',
              '  <circle cx="0" cy="18" r="4.6" fill="#FFFFFF"/>',
              '</g>']
    else:
        blitz, kontur = ("#FFFFFF", farbe[2]) if farbe else ("#55606D", "#333D48")
        q = r / 17
        ecken = " L".join(f"{f(cx + a * q)},{f(cy + c * q)}" for a, c in ((3, -13), (-8, 2.5), (-1.2, 2.5), (-3.5, 13), (8, -3), (1.2, -3)))
        g.append(f'<path d="M{ecken} Z" fill="{blitz}" stroke="{kontur}" stroke-width="1.2" stroke-linejoin="round"/>')
    g.append(f'<path d="M{f(x + b * .25)},{f(y + h * .9)} H{f(x + b * .75)}" stroke="#8D99A6" stroke-width="2.6" stroke-linecap="round"/>')
    return s + [f'<g transform="matrix({U[0]} {U[1]} 0 1 {f(ox)} {f(oy)})">'] + ["  " + t for t in g] + ["</g>"]


def haus() -> list[str]:
    return [flaeche([(B, 0, 0), (B, H, 0), (B, H, T), (B, 0, T), (B, FIRST, T / 2)], "url(#gS)"),
            flaeche([(0, 0, 0), (B, 0, 0), (B, H, 0), (0, H, 0)], "#E3E6E9")]


def dachhaut() -> list[str]:
    li, re = -ORTGANG, B + ORTGANG
    first_li, first_re = (li, FIRST - 7, T / 2), (re, FIRST - 7, T / 2)
    # von der hinteren Dachhälfte ist nur die Stirnkante am Giebel zu sehen
    s = [flaeche([(re, FIRST, T / 2), dach(re, LAENGE, DICKE), first_re, (re, TRAUFE * TAN - 7, T + TRAUFE), (re, TRAUFE * TAN, T + TRAUFE)], ZIEGEL[1], ZIEGEL_RAND)]
    s += platte(li, 0, re, LAENGE, 0, DICKE, ZIEGEL, ZIEGEL_RAND)
    s.append(flaeche([dach(li, LAENGE, DICKE), dach(re, LAENGE, DICKE), first_re, first_li], "#C98374", ZIEGEL_RAND))
    return s + in_dachebene(LAENGE, DICKE, [f'<path d="M{li},{f(LAENGE * i / 6)} H{re}" stroke="{ZIEGEL[2]}" stroke-width="1.4"/>' for i in range(1, 6)])


def sonne() -> list[str]:
    cx, cy, r = SONNE
    strahlen = " ".join(f"M{f(cx + math.cos(w) * r * 1.32)},{f(cy + math.sin(w) * r * 1.32)} L{f(cx + math.cos(w) * r * 1.75)},{f(cy + math.sin(w) * r * 1.75)}"
                        for w in (math.pi * i / 4 for i in range(8)))
    return [f'<path d="{strahlen}" fill="none" stroke="#C98A00" stroke-width="6.4" stroke-linecap="round"/>',
            f'<path d="{strahlen}" fill="none" stroke="#FFC928" stroke-width="3.6" stroke-linecap="round"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#gO)" stroke="#C98A00" stroke-width="1.8"/>']


def verlauf(name: str, oben: str, unten: str) -> str:
    return f'    <linearGradient id="{name}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{oben}"/><stop offset="1" stop-color="{unten}"/></linearGradient>\n'


def svg(zustand: str) -> str:
    an = zustand == "an"
    s = (sonne() if an else []) + haus() + wechselrichter(zustand) + dachhaut() + module(an)

    ecken = [punkt(x, H, z) for x in (0, B) for z in (0, T)] + [punkt(B + ORTGANG, TRAUFE * TAN, T + TRAUFE)]
    ecken += [punkt(*dach(x, t, n)) for x in (-ORTGANG, B + ORTGANG) for t in (0, LAENGE) for n in (0, 12)]
    cx, cy, r = SONNE                           # Platz der Sonne bleibt in allen Zuständen frei
    ecken += [(cx - r * 1.9, cy - r * 1.9), (cx + r * 1.9, cy + r * 1.9)]
    x0 = math.floor(min(p[0] for p in ecken)) - RAND
    y0 = math.floor(min(p[1] for p in ecken)) - RAND
    b = math.ceil(max(p[0] for p in ecken)) + RAND - x0
    h = math.ceil(max(p[1] for p in ecken)) + RAND - y0

    extra = verlauf("gP", "#4FA3E8", "#1E62AE") if an else verlauf("gP", "#40536B", "#26364A")
    if FARBEN[zustand]:
        extra += verlauf("gZ", *FARBEN[zustand][:2])
    if an:
        extra += verlauf("gO", "#FFE36B", "#FFB81C")
    defs = "\n".join(z for z in DEFS.splitlines() if 'id="gV"' not in z).replace("  </defs>", extra + "  </defs>")
    inhalt = "\n    ".join(s)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{b}" height="{h}" viewBox="0 0 {b} {h}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">PV-Anlage auf dem Dach mit Wechselrichter, {TITEL[zustand]}</title>\n'
            f'{defs}\n  <g transform="translate({-x0} {-y0})">\n    {inhalt}\n  </g>\n</svg>\n')


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "symbole" / "elektro" / "photovoltaik"
    out.mkdir(parents=True, exist_ok=True)
    for zustand in FARBEN:
        p = out / f"PV_Anlage_Dach_{zustand}.svg"
        p.write_text(svg(zustand), encoding="utf-8", newline="\n")
        print(p)
