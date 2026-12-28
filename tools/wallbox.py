"""Erzeugt symbole/elektro/ladestationen/Wallbox_Elektroauto_{aus,freigabe,an,stoerung}.svg.

Wallbox an der Wand, davor ein Elektroauto, leicht in 3D im Stil der geöffneten Wärmepumpe.
Statisch, gedacht für kleine Displays (z. B. Loytec), auf denen die Werte (Leistung, Energie)
daneben stehen. Aufruf: python tools/wallbox.py

Zustände (gleiche Größe), angezeigt über die runde Fläche mit dem Blitz und das Ladekabel:
  _aus         frei, neutral, Kabel hängt als Schlaufe unter der Wallbox
  _freigabe    Auto verbunden und ladebereit, gelb
  _an          lädt, grün mit weißem Blitz
  _stoerung    rot, Warndreieck
"""
import math
from pathlib import Path

from waermepumpe_geoeffnet import D, KONTUR, RAND, U, f, flaeche, punkt, quader
from zustandsfarben import BETRIEB, FREIGABE, STOERUNG

FARBEN = {"aus": None, "freigabe": FREIGABE, "an": BETRIEB, "stoerung": STOERUNG}
TITEL = {"aus": "frei", "freigabe": "verbunden, ladebereit", "an": "lädt", "stoerung": "Störung"}

B, H, T = 182, 190, 76                  # Stellplatz: Breite, Wandhöhe, Tiefe bis zur Wand
PLATTE = 8                              # Dicke von Wand und Boden
BOX_X, BOX_Y, BOX_B, BOX_H, BOX_T = 14, 10, 80, 88, 20
AUTO_X, AUTO_Z, AUTO_T = 36, 8, 50      # Auto: Abstand links und vorn, Breite in die Tiefe
R = 30                                  # Radius der Zustandsfläche

DUNKEL, REIFEN, GLAS = "#2E3740", "#20262C", "#3C4A58"
LACK, LACK_RAND = "#4F93D2", "#1F4E7C"
# Seitenprofil des Autos, Heck links, Front rechts; y = 0 ist die Fahrbahn
PROFIL = [(2, -14), (0, -36), (5, -44), (16, -66), (28, -72), (72, -72), (84, -66), (102, -46), (132, -38), (139, -30), (140, -14)]
# (Profilkante ab Punkt, Farbe): Heckscheibe, Dachkanten, Dach, Frontscheibe, Haube, Front
KANTEN = ((2, "#A9C9E6"), (3, "#86B8E4"), (4, "#A9D0F0"), (5, "#86B8E4"), (6, "#BFDDF2"), (7, "#86B8E4"), (8, "#6FA8DC"), (9, "#3C78B2"))


def ebene(teile: list[str], z: float) -> list[str]:
    """Teile in Frontkoordinaten auf die Ebene in Tiefe z legen."""
    return [f'<g transform="matrix({U[0]} {U[1]} 0 1 {f(z * D[0])} {f(z * D[1])})">'] + ["  " + t for t in teile] + ["</g>"]


def anzeige(x: float, y: float, zustand: str) -> list[str]:
    """Runde Zustandsfläche, 5 Einheiten vor der Wallbox, mit Blitz oder Warndreieck."""
    vx, vy = -D[0] / U[0], -(D[1] - D[0] / U[0] * U[1])     # 1 Einheit nach vorn, in Frontkoordinaten
    n = math.hypot(vx, vy)
    px, py = -vy / n * R, vx / n * R
    a, b = x + vx * 5, y + vy * 5
    farbe = FARBEN[zustand]
    s = [f'<path d="M{f(x + px)},{f(y + py)} L{f(a + px)},{f(b + py)} A{R},{R} 0 0 0 {f(a - px)},{f(b - py)} '
         f'L{f(x - px)},{f(y - py)} A{R},{R} 0 0 0 {f(x + px)},{f(y + py)} Z" fill="#4A5561" stroke="{DUNKEL}" stroke-width="1.8" stroke-linejoin="round"/>',
         f'<circle cx="{f(a)}" cy="{f(b)}" r="{R}" fill="#A3ACB5" stroke="{DUNKEL}" stroke-width="1.8"/>',
         f'<circle cx="{f(a)}" cy="{f(b)}" r="{R - 4}" fill="{"url(#gZ)" if farbe else "#C9CFD5"}" stroke="{farbe[2] if farbe else "#5B6671"}" stroke-width="1.8"/>',
         f'<g transform="translate({f(a)} {f(b)}) scale({f(R / 34)})">']
    if zustand == "stoerung":
        s += [f'  <path d="M0,-34 L36,28 H-36 Z" fill="{STOERUNG[1]}" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/>',
              '  <rect x="-4" y="-16" width="8" height="25" rx="4" fill="#FFFFFF"/>',
              '  <circle cx="0" cy="18" r="4.6" fill="#FFFFFF"/>']
    else:
        blitz, rand = {"aus": ("#55606D", "#333D48"), "freigabe": ("#55606D", "#5E4B00"), "an": ("#FFFFFF", BETRIEB[2])}[zustand]
        s.append(f'  <path d="M5,-24 L-15,4 H-2 L-6,24 L15,-5 H2 Z" fill="{blitz}" stroke="{rand}" stroke-width="1.8" stroke-linejoin="round"/>')
    return s + ["</g>"]


def kabel(zustand: str) -> tuple[list[str], list[str]]:
    """Ladekabel (hinter Wallbox und Auto) und Stecker (vor dem Auto)."""
    z = T - BOX_T / 2
    px, py = punkt(BOX_X + 12, BOX_Y + BOX_H, z)
    qx, qy = punkt(AUTO_X + 9, H - 34, AUTO_Z)               # Ladedose hinten am Auto
    stecker = []
    if zustand == "aus":
        ex, ey = punkt(BOX_X + 44, BOX_Y + BOX_H, z)
        d = f"M{f(px)},{f(py)} c0,30 {f(ex - px)},30 {f(ex - px)},{f(ey - py)}"
    else:
        x = qx - 24                                          # Bogen um das Heck
        d = (f"M{f(px)},{f(py)} C{f(px)},{f(py + 30)} {f(x)},{f(py + 14)} {f(x)},{f(qy - 14)} "
             f"C{f(x)},{f(qy + 12)} {f(qx - 14)},{f(qy + 4)} {f(qx - 8)},{f(qy + 2)}")
        stecker = [f'<path d="M{f(qx - 12)},{f(qy - 3)} l13,-4 v11 l-13,3 Z" fill="#566270" stroke="{DUNKEL}" stroke-width="1.6" stroke-linejoin="round"/>']
    return [f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            for c, w in ((REIFEN, 6.5), ("#4A5561", 3.9), ("#8D99A6", 1.2))], stecker


def auto() -> list[str]:
    """Kompaktes Elektroauto: Seitenprofil in die Tiefe gezogen, davor die Seite mit Fenstern und Rädern."""
    x, y, z0, z1 = AUTO_X, H, AUTO_Z, AUTO_Z + AUTO_T
    p = [(x + a, y + b) for a, b in PROFIL]

    def auf_kante(i, k0, k1, za, zb, fill, stroke):
        """Fläche auf der Profilkante i, von Anteil k0 bis k1 und Tiefe za bis zb."""
        (a, b), (c, d) = p[i], p[i + 1]
        u, v = ((a + (c - a) * k, b + (d - b) * k) for k in (k0, k1))
        return flaeche([(*u, za), (*v, za), (*v, zb), (*u, zb)], fill, stroke)

    s = ebene([f'<ellipse cx="{x + 110}" cy="{y - 14}" rx="13" ry="14" fill="{REIFEN}"/>'], z1 - 4)
    s += [auf_kante(i, 0, 1, z0, z1, farbe, LACK_RAND) for i, farbe in KANTEN]
    s.append(auf_kante(6, .1, .92, z0 + 5, z1 - 5, GLAS, DUNKEL))                   # Frontscheibe
    s += [auf_kante(9, .08, .42, za, za + 10, "#FFF6CF", LACK_RAND) for za in (z0 + 3, z1 - 13)]    # Scheinwerfer
    s.append(auf_kante(9, .62, 1, z0 + 3, z1 - 3, DUNKEL, DUNKEL))                  # Stoßfänger
    umriss = " L".join(f"{a},{b}" for a, b in p)
    seite = [f'<path d="M{umriss} Z" fill="{LACK}" stroke="{LACK_RAND}" stroke-width="2" stroke-linejoin="round"/>',
             f'<path d="M{x + 12},{y - 46} L{x + 21},{y - 63} L{x + 30},{y - 67} H{x + 49} V{y - 46} Z '
             f'M{x + 54},{y - 46} V{y - 67} H{x + 71} L{x + 80},{y - 62} L{x + 95},{y - 46} Z" fill="{GLAS}" stroke="{DUNKEL}" stroke-width="1.6" stroke-linejoin="round"/>',
             f'<path d="M{x + 51.5},{y - 44} V{y - 16} M{x + 58},{y - 38} H{x + 66}" stroke="{LACK_RAND}" stroke-width="1.8" stroke-linecap="round"/>',
             f'<path d="M{x + 4},{y - 14} H{x + 138}" stroke="{DUNKEL}" stroke-width="4"/>']
    for a in (x + 31, x + 110):
        seite += [f'<path d="M{a - 17},{y - 13} A17,17 0 0 1 {a + 17},{y - 13} Z" fill="{REIFEN}"/>',
                  f'<circle cx="{a}" cy="{y - 13}" r="13.5" fill="#333B44" stroke="{REIFEN}" stroke-width="1.8"/>',
                  f'<circle cx="{a}" cy="{y - 13}" r="7.5" fill="#C9CFD5" stroke="{KONTUR}" stroke-width="1.4"/>']
    return s + ebene(seite, z0)


def svg(zustand: str) -> str:
    leitung, stecker = kabel(zustand)
    s = quader(0, 0, B, H, T, T + PLATTE, "#ECEEF0", "url(#gS)", "#FAFBFB")                  # Wand
    s += quader(0, H, B, H + PLATTE, 0, T + PLATTE, "#A9B0B7", "#8E969E", "#C9CDD1")         # Boden
    s += leitung
    s += quader(BOX_X, BOX_Y, BOX_X + BOX_B, BOX_Y + BOX_H, T - BOX_T, T, "#F6F7F8", "url(#gS)", "#FFFFFF")
    s += ebene(anzeige(BOX_X + BOX_B / 2 + 2, BOX_Y + BOX_H / 2, zustand), T - BOX_T)
    s += auto() + stecker

    ecken = [punkt(x, y, z) for x in (0, B) for y, z in ((0, T), (0, T + PLATTE), (H + PLATTE, 0), (H + PLATTE, T + PLATTE))]
    x0 = math.floor(min(p[0] for p in ecken)) - RAND
    y0 = math.floor(min(p[1] for p in ecken)) - RAND
    b = math.ceil(max(p[0] for p in ecken)) + RAND - x0
    h = math.ceil(max(p[1] for p in ecken)) + RAND - y0
    verlaeufe = [("gS", "#B9BEC3", "#979DA3")]
    if FARBEN[zustand]:
        verlaeufe.append(("gZ", *FARBEN[zustand][:2]))
    defs = "\n    ".join(f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{o}"/><stop offset="1" stop-color="{u}"/></linearGradient>'
                         for i, o, u in verlaeufe)
    inhalt = "\n    ".join(s)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{b}" height="{h}" viewBox="0 0 {b} {h}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">Wallbox mit Elektroauto, {TITEL[zustand]}</title>\n'
            f'  <defs>\n    {defs}\n  </defs>\n  <g transform="translate({-x0} {-y0})">\n    {inhalt}\n  </g>\n</svg>\n')


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "symbole" / "elektro" / "ladestationen"
    out.mkdir(parents=True, exist_ok=True)
    for zustand in FARBEN:
        p = out / f"Wallbox_Elektroauto_{zustand}.svg"
        p.write_text(svg(zustand), encoding="utf-8", newline="\n")
        print(p)
