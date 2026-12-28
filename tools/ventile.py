#!/usr/bin/env python3
"""Erzeugt Durchgangs- und Dreiwegeventile mit Motor unter symbole/hydraulik/armaturen/.

  durchgangsventile/Durchgangsventil_{lage}_{stufe}.svg             30 x 40 bzw. 40 x 30
  dreiwegeventile/Dreiwegeventil_{lage}_AB_{seite}_{stufe}.svg      30 x 46 bzw. 46 x 30

lage   waagerecht_oben, waagerecht_unten, senkrecht_links, senkrecht_rechts (Rohrachse und Seite des Motors)
stufe  00 bis 11, passend zum Enum `symbolState` des HvacAnalogActuatorDriver:
       0 = geschlossen, 1 bis 10 = 10 bis 100 %, 11 = Störung

Die Stellung steht doppelt im Symbol: grüner Ring um das M (im Uhrzeigersinn) und Füllung des Ventilkörpers vom
Rohrende zur Mitte. Störung: Motorkreis rot, pulsierend, mit Warndreieck; Ventilkörper grau.

Das Dreiwegeventil arbeitet wie ein 3-Weg-Hubventil: A und AB liegen im Durchgang, B gegenüber dem Motor.
0 % = B-AB offen, 100 % = A-AB offen, dazwischen gegenläufig. AB führt immer die gemeinsame Menge und ist deshalb
gleichbleibend hellgrün. {seite} ist die Lage von AB. Gilt für Mischen (A + B nach AB) und Verteilen (AB nach A + B).

Aufruf: python tools/ventile.py
"""
import math
from pathlib import Path

from zustandsfarben import BETRIEB, STOERUNG

ZIEL = Path(__file__).resolve().parent.parent / "symbole" / "hydraulik" / "armaturen"
GRAU, HELL, DUNKEL, KOERPER = "#808080", "#F2F2F2", "#666666", "#999999"
HELLGRUEN, GRUEN = BETRIEB[:2]
LAGEN = ("waagerecht_oben", "waagerecht_unten", "senkrecht_links", "senkrecht_rechts")
# Ordinale von symbolState mit Datei-Zusatz
STUFEN = {2: ["00_zu"] + [f"{i:02d}_{i * 10}" for i in range(1, 10)] + ["10_auf", "11_stoerung"],
          3: [f"{i:02d}_{i * 10}" for i in range(11)] + ["11_stoerung"]}
BREITE, LAENGE = 30, {2: 40, 3: 46}
MITTE, MOTOR, ACHSE = 15, 13.1, 30.7              # Rohrmitte x, Motormitte y, Rohrachse y (Motor oben)
R, HOCH = 12.2, 8.2                               # Radius Motorkreis, halbe Höhe des Ventilkörpers
L = 13.7                                          # Mitte bis Rohrende
M = [(-7.5,8.6),(-7.5,-8.6),(-2.4,-8.6),(0,1.6),(2.4,-8.6),(7.5,-8.6),(7.5,8.6),(4.3,8.6),(4.3,-3.4),
     (1.5,6.6),(-1.5,6.6),(-4.3,-3.4),(-4.3,8.6)]
PULS = ('<animate attributeName="opacity" values="1;0.35;1" keyTimes="0;0.5;1" calcMode="spline" '
        'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" dur="1.4s" repeatCount="indefinite"/>')


def z(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".")


def verlauf(name: str, *stopps: tuple[float, str]) -> str:
    return (f'<linearGradient id="{name}" x1="0" y1="0" x2="0" y2="1">'
            + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stopps) + "</linearGradient>")


def seite(lage: str, ab: int) -> str:
    return (("links", "rechts") if lage.startswith("waagerecht") else ("oben", "unten"))[ab > 0]


def ventil(wege: int, lage: str, n: int, ab: int = 1) -> str:
    """wege: 2 oder 3; n: symbolState 0..11; ab: Seite des Tors AB (nur Dreiwege), 1 = rechts/unten, -1 = links/oben."""
    lang = LAENGE[wege]
    w, h = (BREITE, lang) if lage.startswith("waagerecht") else (lang, BREITE)
    stoerung, t = n == 11, n / 10

    def pkt(x: float, y: float) -> tuple[float, float]:
        """Gezeichnet wird mit waagerechtem Rohr und Motor oben; nur Punkte drehen, damit Licht und M aufrecht bleiben."""
        return {"waagerecht_oben": (x, y), "waagerecht_unten": (x, lang - y),
                "senkrecht_links": (y, x), "senkrecht_rechts": (lang - y, x)}[lage]

    s = ["<defs>" + verlauf("gV", (0, "#E6E6E6"), (.07, "#E0E0E0"), (1, "#999999"))
         + (verlauf("gR", (0, STOERUNG[0]), (1, STOERUNG[1])) if stoerung else "") + "</defs>"]

    def poly(punkte, rest: str) -> None:
        s.append('<polygon points="' + " ".join(",".join(map(z, pkt(*p))) for p in punkte) + f'" {rest}/>')

    def tor(richtung: int, offen: float, farbe: str = GRUEN) -> None:
        """richtung: -1/1 = Durchgang, 0 = Abzweig B; offen 0..1, die Füllung wächst vom Rohrende zur Mitte."""
        def p(d, q):
            return (MITTE + richtung * d, ACHSE + q) if richtung else (MITTE + q, ACHSE + d)
        dreieck = [p(0, 0), p(L, -HOCH), p(L, HOCH)]
        poly(dreieck, 'fill="url(#gV)"')
        if offen > 0 and not stoerung:
            i = (L - .75) * (1 - offen)
            k = i * HOCH / L
            poly([p(L, -HOCH), p(i, -k), p(i, k), p(L, HOCH)] if i else dreieck, f'fill="{farbe}"')
        poly(dreieck, f'fill="none" stroke="{KOERPER}" stroke-width="1.5" stroke-linejoin="round"')

    if wege == 3:
        tor(0, 1 - t)
        tor(-ab, t)
        tor(ab, 1, HELLGRUEN)
    else:
        tor(-1, t)
        tor(1, t)

    (ax, ay), (ex, ey) = pkt(MITTE, MOTOR + R), pkt(MITTE, ACHSE)
    s.append(f'<path d="M{z(ax)},{z(ay)} L{z(ex)},{z(ey)}" stroke="{GRAU}" stroke-width="1.9" stroke-linecap="round"/>')

    cx, cy = pkt(MITTE, MOTOR)
    k = f'cx="{z(cx)}" cy="{z(cy)}"'
    s.append(f'<circle {k} r="{z(R)}" fill="{HELL}"/>')
    if stoerung:
        s.append(f'<g>{PULS}<circle {k} r="{z(R)}" fill="url(#gR)"/></g>')
        m_skala, m_farbe = .71, "#FFFFFF"
    else:
        m_skala, m_farbe = .56, DUNKEL
        dicke = 3.2
        r = R - .6 - dicke / 2
        ring = f'fill="none" stroke-width="{z(dicke)}"'
        if n < 10:
            s.append(f'<circle {k} r="{z(r)}" {ring} stroke="#D2D2D2"/>')
        if n == 10:
            s.append(f'<circle {k} r="{z(r)}" {ring} stroke="{GRUEN}"/>')
        elif n:
            g = 2 * math.pi * t
            s.append(f'<path d="M{z(cx)},{z(cy - r)} A{z(r)},{z(r)} 0 {int(t > .5)} 1 '
                     f'{z(cx + r * math.sin(g))},{z(cy - r * math.cos(g))}" {ring} stroke="{GRUEN}"/>')
    s.append(f'<circle {k} r="{z(R)}" fill="none" stroke="{GRAU}" stroke-width="1.5"/>')
    s.append('<polygon points="' + " ".join(f"{z(cx + x * m_skala)},{z(cy + y * m_skala)}" for x, y in M) + f'" fill="{m_farbe}"/>')

    if stoerung:                                  # Warndreieck in der freien Ecke am Motor
        x, y = {"waagerecht_oben": (24.6, 5.2), "waagerecht_unten": (24.6, lang - 5),
                "senkrecht_links": (5.6, 24.9), "senkrecht_rechts": (lang - 5.6, 24.9)}[lage]
        s.append(f'<path d="M{z(x)},{z(y - 4.3)} L{z(x + 4.7)},{z(y + 4)} H{z(x - 4.7)} Z" fill="#E2231A" stroke="#FFFFFF" '
                 f'stroke-width="1" stroke-linejoin="round"/><rect x="{z(x - .6)}" y="{z(y - 1.7)}" width="1.2" height="3" '
                 f'fill="#FFFFFF"/><circle cx="{z(x)}" cy="{z(y + 2.5)}" r="0.7" fill="#FFFFFF"/>')

    titel = ("Durchgangsventil " if wege == 2 else "Dreiwegeventil ") + lage.replace("_", ", Motor ")
    if wege == 3:
        titel += f", AB {seite(lage, ab)}"
    if stoerung:
        titel += ", Störung"
    elif wege == 2:
        titel += f", {n * 10} % offen" if n else ", geschlossen"
    else:
        titel += f", Stellung {n * 10} %"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">{titel}</title>\n  ' + "\n  ".join(s) + "\n</svg>\n")


def schreiben(gruppe: str, name: str, text: str) -> None:
    pfad = ZIEL / gruppe / f"{name}.svg"
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_text(text, encoding="utf-8", newline="\n")
    print(pfad)


def main() -> None:
    for lage in LAGEN:
        for n in range(12):
            schreiben("durchgangsventile", f"Durchgangsventil_{lage}_{STUFEN[2][n]}", ventil(2, lage, n))
            for ab in (1, -1):
                schreiben("dreiwegeventile", f"Dreiwegeventil_{lage}_AB_{seite(lage, ab)}_{STUFEN[3][n]}", ventil(3, lage, n, ab))


if __name__ == "__main__":
    main()
