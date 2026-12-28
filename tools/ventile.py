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

Dazu Varianten mit Fließanimation, gleiche Größe und gleicher Ventilkörper (nur zeigen, wenn wirklich etwas fließt):

  durchgangsventile/fluss_{art}/Durchgangsventil_{lage}_{stufe}_Fluss_{richtung}_{art}.svg            Stufe 01 bis 10
  dreiwegeventile/fluss_{art}/Dreiwegeventil_{lage}_AB_{seite}_{stufe}_{betrieb}_{art}.svg            Stufe 00 bis 10

art       punkte (Fließpunkte) oder pfeile (Winkel), weiß mit dunklem Rand
richtung  rechts/links bzw. unten/oben
betrieb   mischen (A + B nach AB) oder verteilen (AB nach A + B)
Ein Zeichen braucht 6,4 s durchs Ventil (bewusst ruhig). Beim Durchgangsventil sind je nach Öffnung 1 bis 4 Zeichen
unterwegs; beim Dreiwegeventil immer 4, nach der Stellung auf A und B verteilt.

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
FLUSS_DAUER, FLUSS_PLAETZE = 6.4, 4               # Sekunden je Durchlauf, höchstens gleichzeitig laufende Zeichen
FLUSS_HELL, FLUSS_RAND = "#FFFFFF", "#2A2A2A"
PULS = ('<animate attributeName="opacity" values="1;0.35;1" keyTimes="0;0.5;1" calcMode="spline" '
        'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" dur="1.4s" repeatCount="indefinite"/>')


def z(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".")


def verlauf(name: str, *stopps: tuple[float, str]) -> str:
    return (f'<linearGradient id="{name}" x1="0" y1="0" x2="0" y2="1">'
            + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stopps) + "</linearGradient>")


def seite(lage: str, ab: int) -> str:
    return (("links", "rechts") if lage.startswith("waagerecht") else ("oben", "unten"))[ab > 0]


def punkt(wege: int, lage: str, x: float, y: float) -> tuple[float, float]:
    """Gezeichnet wird mit waagerechtem Rohr und Motor oben; nur Punkte drehen, damit Licht und M aufrecht bleiben."""
    lang = LAENGE[wege]
    return {"waagerecht_oben": (x, y), "waagerecht_unten": (x, lang - y),
            "senkrecht_links": (y, x), "senkrecht_rechts": (lang - y, x)}[lage]


def fluss(art: str, wege: int, lage: str, n: int, ab: int, richtung: int) -> str:
    """Laufende Zeichen über dem Ventilkörper.

    richtung: Durchgangsventil 1 = nach rechts/unten, -1 = nach links/oben; Dreiwegeventil 1 = Mischen, -1 = Verteilen.
    """
    e = L - 1.6
    mitte, links, rechts, unten = (punkt(wege, lage, MITTE + x, ACHSE + y) for x, y in ((0, 0), (-e, 0), (e, 0), (0, e)))
    if wege == 2:
        anzahl = max(1, round(FLUSS_PLAETZE * n / 10))
        bahnen = [(links, rechts, i / anzahl) for i in range(anzahl)]
    else:
        tor_a, tor_ab = (links, rechts) if ab > 0 else (rechts, links)
        ueber_a = round(FLUSS_PLAETZE * n / 10)
        if 0 < n < 10:                            # beide Wege offen: über jeden läuft mindestens ein Zeichen
            ueber_a = min(FLUSS_PLAETZE - 1, max(1, ueber_a))
        bahnen = [(tor_a if (i + 1) * ueber_a // FLUSS_PLAETZE > i * ueber_a // FLUSS_PLAETZE else unten, tor_ab, i / FLUSS_PLAETZE)
                  for i in range(FLUSS_PLAETZE)]
    if richtung < 0:
        bahnen = [(b, a, p) for a, b, p in bahnen]

    s = []
    for a, b, phase in bahnen:
        # negativer Start: die Zeichen sind beim Umschalten des Bildes sofort verteilt
        takt = f'dur="{z(FLUSS_DAUER)}s" begin="{z(-phase * FLUSS_DAUER) if phase else 0}s" repeatCount="indefinite"'
        lauf = (f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.12;0.88;1" {takt}/>'
                f'<animateTransform attributeName="transform" type="translate" '
                f'values="{";".join(f"{z(x)} {z(y)}" for x, y in (a, mitte, b))}" {takt}/>')
        if art == "punkte":
            zeichen = f'<circle r="1.7" fill="{FLUSS_HELL}" stroke="{FLUSS_RAND}" stroke-width="0.7"/>'
        else:
            w1, w2 = (math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) for p, q in ((a, mitte), (mitte, b)))
            winkel = 'd="M-1.6,-2.5 L1.2,0 L-1.6,2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"'
            pfade = (f'<path {winkel} stroke="{FLUSS_RAND}" stroke-width="2.9"/>'
                     f'<path {winkel} stroke="{FLUSS_HELL}" stroke-width="1.5"/>')
            if abs(w1 - w2) < .01:
                zeichen = f'<g transform="rotate({z(w1)})">{pfade}</g>'
            else:                                 # am Knick in der Mitte umschwenken
                zeichen = (f'<g><animateTransform attributeName="transform" type="rotate" calcMode="discrete" '
                           f'values="{z(w1)};{z(w2)}" keyTimes="0;0.5" {takt}/>{pfade}</g>')
        s.append(f'<g opacity="0">{lauf}{zeichen}</g>')
    return "\n  ".join(s)


def ventil(wege: int, lage: str, n: int, ab: int = 1, art: str = "", richtung: int = 1) -> str:
    """wege: 2 oder 3; n: symbolState 0..11; ab: Seite des Tors AB (nur Dreiwege), 1 = rechts/unten, -1 = links/oben.

    art: "" = ruhend, sonst Fließanimation "punkte" oder "pfeile" in richtung (siehe fluss)."""
    lang = LAENGE[wege]
    w, h = (BREITE, lang) if lage.startswith("waagerecht") else (lang, BREITE)
    stoerung, t = n == 11, n / 10

    def pkt(x: float, y: float) -> tuple[float, float]:
        return punkt(wege, lage, x, y)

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
    if art:
        s.append(fluss(art, wege, lage, n, ab, richtung))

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
    if art:
        titel += (f", Fluss nach {seite(lage, richtung)}" if wege == 2 else ", Mischen" if richtung > 0 else ", Verteilen")
        titel += ", Fließpunkte" if art == "punkte" else ", Fließpfeile"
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
            name = f"Durchgangsventil_{lage}_{STUFEN[2][n]}"
            schreiben("durchgangsventile", name, ventil(2, lage, n))
            if 0 < n < 11:
                for art in ("punkte", "pfeile"):
                    for richtung in (1, -1):
                        schreiben(f"durchgangsventile/fluss_{art}", f"{name}_Fluss_{seite(lage, richtung)}_{art}",
                                  ventil(2, lage, n, 1, art, richtung))
            for ab in (1, -1):
                name = f"Dreiwegeventil_{lage}_AB_{seite(lage, ab)}_{STUFEN[3][n]}"
                schreiben("dreiwegeventile", name, ventil(3, lage, n, ab))
                if n < 11:
                    for art in ("punkte", "pfeile"):
                        for richtung, betrieb in ((1, "mischen"), (-1, "verteilen")):
                            schreiben(f"dreiwegeventile/fluss_{art}", f"{name}_{betrieb}_{art}", ventil(3, lage, n, ab, art, richtung))


if __name__ == "__main__":
    main()
