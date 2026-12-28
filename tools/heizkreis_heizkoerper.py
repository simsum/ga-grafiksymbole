"""Erzeugt symbole/hydraulik/kreise/Heizkreis_Heizkoerper_*.svg.

Gemischter Heizkreis, leicht in 3D und statisch, im Stil der geöffneten Wärmepumpe
(waermepumpe_geoeffnet.py): oben der Heizkörper, darunter im Vorlauf Pumpe und Dreiwegemischer
mit Stellantrieb, im Rücklauf der Wärmemengenzähler. Gedacht für kleine Displays (z. B. Loytec),
auf denen die Werte daneben stehen. Aufruf: python tools/heizkreis_heizkoerper.py

Zustände (gleiche Größe, alle ohne Animation), angezeigt über die Pumpe:
  _aus         neutral
  _freigabe    gelb
  _an          grün, Pumpendreieck weiß
  _stoerung    rot, Warndreieck
"""
import math
from pathlib import Path

from waermepumpe_geoeffnet import D, DEFS, U, f, punkt, quader
from zustandsfarben import BETRIEB, FREIGABE, STOERUNG

GLIEDER, TEILUNG, LUECKE = 8, 20, 4     # Heizkörper: Anzahl, Abstand und Lücke der Glieder
H, T = 84, 20                           # Heizkörper: Höhe und Tiefe
VL, RL = 30, 130                        # Rohrachsen in Frontkoordinaten
UNTEN = 196                             # Unterkante der Rohre
Y_PUMPE, Y_ZAEHLER, Y_MISCHER = 117, 126, 168
R_PUMPE = 23
RAND = 3

# Kontur, Fläche, Glanzlicht
ROT = ("#A8322B", "#E4665E", "#F9C1BC")
BLAU = ("#2C5C9C", "#5B92D6", "#BFD8F4")
GLIED_ROT, GLIED_BLAU = "#EE8079", "#7FAEE6"

# Eine Tiefeneinheit nach vorn, ausgedrückt in Frontkoordinaten
VX, VY = -D[0] / U[0], -(D[1] - D[0] / U[0] * U[1])

FARBEN = {"aus": None, "freigabe": FREIGABE, "an": BETRIEB, "stoerung": STOERUNG}
TITEL = {"aus": "aus", "freigabe": "Freigabe", "an": "Betrieb", "stoerung": "Störung"}


def misch(a: str, b: str, t: float) -> str:
    """Farbe zwischen a (t = 0) und b (t = 1)."""
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t):02X}" for i in (1, 3, 5))


def ebene(teile: list[str], z: float = 0) -> list[str]:
    """Frontkoordinaten in der Tiefe z auf den Bildschirm legen."""
    return [f'<g transform="matrix({U[0]} {U[1]} 0 1 {f(z * D[0])} {f(z * D[1])})">'] + ["  " + t for t in teile] + ["</g>"]


def rohr(d: str, farbe, b: float = 9) -> list[str]:
    return [f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{f(w)}" stroke-linejoin="round"/>'
            for c, w in zip(farbe, (b, b - 2.6, b * 0.2))]


def scheibe(x, y, r, t, seite, rand, vorn, sw) -> tuple[list[str], float, float]:
    """Zylinder, der t Einheiten nach vorn steht. Liefert die Teile und die Mitte der Vorderseite."""
    n = math.hypot(VX, VY)
    px, py = -VY / n * r, VX / n * r
    a, b = x + VX * t, y + VY * t
    mantel = (f"M{f(x + px)},{f(y + py)} L{f(a + px)},{f(b + py)} A{r},{r} 0 0 0 {f(a - px)},{f(b - py)} "
              f"L{f(x - px)},{f(y - py)} A{r},{r} 0 0 0 {f(x + px)},{f(y + py)} Z")
    return [f'<path d="{mantel}" fill="{seite}" stroke="{rand}" stroke-width="{sw}" stroke-linejoin="round"/>',
            f'<circle cx="{f(a)}" cy="{f(b)}" r="{r}" fill="{vorn}" stroke="{rand}" stroke-width="{sw}"/>'], a, b


def pumpe(x, y, r, zustand: str) -> list[str]:
    """Umwälzpumpe, Förderrichtung nach oben; die Vorderseite trägt die Zustandsfarbe."""
    farbe = FARBEN[zustand]
    s = [f'<rect x="{x - 9}" y="{y + k}" width="18" height="6" rx="1.5" fill="#8D99A6" stroke="#38424D" stroke-width="1.4"/>'
         for k in (-r - 6, r)]
    gehaeuse, a, b = scheibe(x, y, r, 9, "#4A5561", "#2E3740", "#A3ACB5", 1.8)
    s += gehaeuse
    q = r - 3.5
    flaeche, kontur = ("url(#gZ)", farbe[2]) if farbe else ("#C9CFD5", "#5B6671")
    s.append(f'<circle cx="{f(a)}" cy="{f(b)}" r="{q}" fill="{flaeche}" stroke="{kontur}" stroke-width="1.8"/>')
    if zustand == "stoerung":
        return s + [f'<g transform="translate({f(a)} {f(b)}) scale({f(r / 34)})">',
                    f'  <path d="M0,-34 L36,28 H-36 Z" fill="{STOERUNG[1]}" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/>',
                    '  <rect x="-4" y="-16" width="8" height="25" rx="4" fill="#FFFFFF"/>',
                    '  <circle cx="0" cy="18" r="4.6" fill="#FFFFFF"/>',
                    '</g>']
    h = q * 0.86
    dreieck = {"an": f'fill="#FFFFFF" stroke="{BETRIEB[2]}"',
               "freigabe": 'fill="#55606D" stroke="#5E4B00"'}.get(zustand, 'fill="#55606D" stroke="#333D48"')
    s.append(f'<path d="M{f(a)},{f(b - h)} L{f(a + h * 0.8)},{f(b + h * 0.52)} H{f(a - h * 0.8)} Z" {dreieck} stroke-width="1.4" stroke-linejoin="round"/>')
    return s


def mischer(x, y, g: float = 15) -> list[str]:
    """Dreiwegemischer mit Beimischung von rechts; Stellantrieb (M als Pfad) nach vorn."""
    s = [f'<path d="M{x},{y} L{f(x + a * g)},{f(y + b * g)} L{f(x + c * g)},{f(y + d * g)} Z" fill="url(#gV)" stroke="#2E3740" stroke-width="1.5" stroke-linejoin="round"/>'
         for a, b, c, d in ((-0.75, -1.15, 0.75, -1.15), (-0.75, 1.15, 0.75, 1.15), (1.15, -0.75, 1.15, 0.75))]
    antrieb, a, b = scheibe(x, y, 11, 13, "#8E969E", "#4A5561", "#F2F2F2", 1.5)
    s += antrieb
    s.append(f'<path d="M{f(a - 4.6)},{f(b + 5)} V{f(b - 5)} L{f(a)},{f(b + 1.6)} L{f(a + 4.6)},{f(b - 5)} V{f(b + 5)}" '
             f'fill="none" stroke="#4A5561" stroke-width="2.2" stroke-linejoin="round"/>')
    return s


def zaehler(x, y) -> list[str]:
    """Wärmemengenzähler: Messstrecke im Rohr, davor das Rechenwerk mit Anzeige."""
    b, h, t = 28, 26, 9
    x0, y0 = x - b / 2, y - 14
    a, o = x0 + VX * t, y0 + VY * t
    return [f'<rect x="{x - 8}" y="{y - 25}" width="16" height="50" rx="2" fill="url(#gV)" stroke="#2E3740" stroke-width="1.5"/>',
            f'<path d="M{f(x0)},{f(y0)} H{f(x0 + b)} V{f(y0 + h)} L{f(a + b)},{f(o + h)} H{f(a)} V{f(o)} Z" fill="#979DA3" stroke="#4A5561" stroke-width="1.5" stroke-linejoin="round"/>',
            f'<rect x="{f(a)}" y="{f(o)}" width="{b}" height="{h}" rx="1.5" fill="#F2F3F4" stroke="#4A5561" stroke-width="1.5"/>',
            f'<rect x="{f(a + 4)}" y="{f(o + 5)}" width="{b - 8}" height="9" fill="#5F7568"/>',
            f'<path d="M{f(a + 5)},{f(o + 20)} H{f(a + b - 5)}" stroke="#9AA1A8" stroke-width="2.4"/>']


def heizkoerper() -> list[str]:
    """Glieder von Rot (Vorlauf) nach Blau (Rücklauf); Blick von rechts, daher rechte Glieder zuletzt."""
    s = []
    for i in range(GLIEDER):
        t = i / (GLIEDER - 1)
        vorn, kontur = misch(GLIED_ROT, GLIED_BLAU, t), misch(ROT[0], BLAU[0], t)
        x = i * TEILUNG
        s += quader(x, 0, x + TEILUNG - LUECKE, H, 0, T, vorn, misch(vorn, kontur, 0.55), misch(vorn, "#FFFFFF", 0.6), kontur)
        s += ebene([f'<path d="M{x + 5},8 V{H - 8}" stroke="#FFFFFF" stroke-opacity="0.6" stroke-width="3" stroke-linecap="round"/>'])
    return s


def svg(zustand: str) -> str:
    mitte = T / 2                           # Rohre liegen in der Mitte der Heizkörpertiefe
    s = ebene(rohr(f"M{RL},{Y_MISCHER} H{VL}", BLAU) + rohr(f"M{RL},{H - 4} V{UNTEN}", BLAU)
              + rohr(f"M{VL},{H - 4} V{UNTEN}", ROT), mitte)
    s += heizkoerper()
    s += ebene(pumpe(VL, Y_PUMPE, R_PUMPE, zustand) + mischer(VL, Y_MISCHER) + zaehler(RL, Y_ZAEHLER), mitte)

    breite = GLIEDER * TEILUNG - LUECKE
    ecken = [punkt(x, y, z) for x in (0, breite) for y in (0, H) for z in (0, T)]
    ecken += [punkt(VL - 5, UNTEN, mitte), punkt(RL + 5, UNTEN, mitte)]
    x0 = math.floor(min(p[0] for p in ecken)) - RAND
    y0 = math.floor(min(p[1] for p in ecken)) - RAND
    b = math.ceil(max(p[0] for p in ecken)) + RAND - x0
    h = math.ceil(max(p[1] for p in ecken)) + RAND - y0
    inhalt = "\n    ".join(s)
    # gS (Gehäuseseite der Wärmepumpe) wird hier nicht gebraucht
    defs = "\n".join(z for z in DEFS.splitlines() if 'id="gS"' not in z)
    if FARBEN[zustand]:
        oben, unten, _ = FARBEN[zustand]
        defs = defs.replace("  </defs>", f'    <linearGradient id="gZ" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{oben}"/><stop offset="1" stop-color="{unten}"/></linearGradient>\n  </defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{b}" height="{h}" viewBox="0 0 {b} {h}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">Heizkreis mit Heizkörper, Pumpe, Dreiwegemischer und Wärmemengenzähler, {TITEL[zustand]}</title>\n'
            f'{defs}\n  <g transform="translate({-x0} {-y0})">\n    {inhalt}\n  </g>\n</svg>\n')


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "symbole" / "hydraulik" / "kreise"
    for zustand in FARBEN:
        p = out / f"Heizkreis_Heizkoerper_{zustand}.svg"
        p.write_text(svg(zustand), encoding="utf-8", newline="\n")
        print(p)
