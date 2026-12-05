#!/usr/bin/env python3
"""Erzeugt Anzeigen für „Rücklaufbegrenzung aktiv“ unter symbole/anzeigen/ruecklaufbegrenzung/.

Gedacht für einen Bool: Normalzustand `_aus`, Begrenzung greift `_aktiv`. Zwei Teile, die zusammen gelesen
werden („Rücklauf zu warm, darum Ventil gedeckelt“):

  Ruecklaufbegrenzung_Fuehler_{lage}_{zustand}.svg
      Rücklauf-Temperaturfühler im Format der bestehenden Fühler (35 × 20 bzw. 20 × 35):
      kurze graue Leitung, Kreis r = 8,4 mit „T“.
      _aus     wie ein normaler Fühler: #F2F2F2, Kontur #808080 1,2 px, „T“ #666666
      _aktiv   orange Füllung pulsiert weich (1,4 s), grauer Rand und Leitung bleiben fest, „T“ weiß
      Lage = Seite der Leitung (Anschluss ans Rohr): links, rechts, oben, unten

  Ruecklaufbegrenzung_Ventil_{zustand}.svg
      20 × 20, Kreis wie am Fühler, darin ein Pfeil nach oben, der gegen einen Anschlag stößt
      (= Ventilhub oben gedeckelt). Zum Platzieren neben dem M-Antrieb oder dem Stellwert.
      _aus     grau wie der Fühler (oder in Niagara per visible ausblenden)
      _aktiv   orange, pulsiert gleich wie der Fühler
      _leer    leer und transparent, gleiche Größe (Normalzustand ohne Anzeige, per image-Binding)

Orange = Rücklauffarbe der Flansche (#F29A38), nach unten dunkler. Text als Pfad (Arial-„T“).
Aufruf: python tools/ruecklaufbegrenzung.py
"""
from pathlib import Path

ZIEL = Path(__file__).resolve().parent.parent / "symbole" / "anzeigen" / "ruecklaufbegrenzung"
GRAU, HELL, DUNKEL = "#808080", "#F2F2F2", "#666666"
ORANGE = ("#FFD29A", "#E8861E")        # Verlauf oben, unten
R, STRICH = 8.4, 1.2
LANG, KURZ = 35, 20
TITEL = {"aus": "Normal", "aktiv": "Rücklaufbegrenzung aktiv"}
# „T“ (Arial 14) als Pfad, Kreismitte (25, 10)
T_PFAD = "M25.65 6.43V15H24.35V6.43H21.04V5.37H28.95V6.43Z"
# Lage: (Breite, Höhe, Kreismitte, Leitungsende am Rand)
LAGEN = {"links": (LANG, KURZ, (LANG - 10, 10), (0, 10)),
         "rechts": (LANG, KURZ, (10, 10), (LANG, 10)),
         "oben": (KURZ, LANG, (10, LANG - 10), (10, 0)),
         "unten": (KURZ, LANG, (10, 10), (10, LANG))}


def zahl(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".")


def rahmen(w: int, h: int, titel: str, inhalt: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">\n'
            f'  <title>{titel}</title>\n  {inhalt}\n</svg>\n')


PULS = ('<animate attributeName="opacity" values="1;0.45;1" keyTimes="0;0.5;1" calcMode="spline" '
        'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" dur="1.4s" repeatCount="indefinite"/>')


def kreis(cx: float, cy: float, zustand: str) -> tuple[str, str]:
    """Kreis im Zustand; liefert (SVG, Farbe für das Zeichen)."""
    k = f'cx="{zahl(cx)}" cy="{zahl(cy)}" r="{zahl(R)}"'
    if zustand == "aktiv":
        oben, unten = ORANGE
        return (f'<defs><linearGradient id="gR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{oben}"/>'
                f'<stop offset="1" stop-color="{unten}"/></linearGradient></defs>'
                f'<g>{PULS}<circle {k} fill="url(#gR)"/></g>'
                f'<circle {k} fill="none" stroke="{GRAU}" stroke-width="{zahl(STRICH)}"/>', "#FFFFFF")
    return f'<circle {k} fill="{HELL}" stroke="{GRAU}" stroke-width="{zahl(STRICH)}"/>', DUNKEL


def fuehler(lage: str, zustand: str) -> str:
    w, h, (cx, cy), (ex, ey) = LAGEN[lage]
    sx = cx + (R if ex > cx else -R if ex < cx else 0)
    sy = cy + (R if ey > cy else -R if ey < cy else 0)
    s = (f'<path d="M{zahl(ex)},{zahl(ey)} L{zahl(sx)},{zahl(sy)}" fill="none" stroke="{GRAU}" '
         f'stroke-width="{zahl(STRICH)}"/>')
    k, farbe = kreis(cx, cy, zustand)
    s += k + f'<path transform="translate({zahl(cx - 25)},{zahl(cy - 10)})" d="{T_PFAD}" fill="{farbe}"/>'
    return rahmen(w, h, f"Rücklauffühler, Anschluss {lage}, {TITEL[zustand]}", s)


def ventil(zustand: str) -> str:
    k, farbe = kreis(10, 10, zustand)
    # Anschlag oben, Pfeil von unten stößt dagegen
    s = k + (f'<path d="M5.6,5.6 H14.4" stroke="{farbe}" stroke-width="1.6"/>'
             f'<path d="M10,15.4 V9.6" stroke="{farbe}" stroke-width="1.4"/>'
             f'<path d="M10,6.6 L7.1,10 H12.9 Z" fill="{farbe}"/>')
    return rahmen(20, 20, f"Ventilhub begrenzt, {TITEL[zustand]}", s)


def schreiben(name: str, text: str) -> None:
    with open(ZIEL / name, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(name)


def main() -> None:
    ZIEL.mkdir(parents=True, exist_ok=True)
    for zustand in TITEL:
        for lage in LAGEN:
            schreiben(f"Ruecklaufbegrenzung_Fuehler_{lage}_{zustand}.svg", fuehler(lage, zustand))
        schreiben(f"Ruecklaufbegrenzung_Ventil_{zustand}.svg", ventil(zustand))
    schreiben("Ruecklaufbegrenzung_Ventil_leer.svg", rahmen(20, 20, "Ventilhub begrenzt, leer (keine Anzeige)",
                                                     '<rect width="20" height="20" fill="none"/>'))


if __name__ == "__main__":
    main()
