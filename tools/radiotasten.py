#!/usr/bin/env python3
"""Erzeugt Drucktasten im Stil der Radios der 60er Jahre (gebürstetes Metall) für kleine Displays
unter symbole/bedienung/radiotasten/:

- Radiotaste_{Aus,PV,MinPV,Jetzt}_{normal,gedrueckt}.svg, 60 × 78
  Piktogramm und Text als Gravur. `gedrueckt` (= aktiv): Taste sitzt tiefer im Schacht, die
  Vorderkante taucht ab, der Streifen oben leuchtet grün.
- Radiotaste_Betriebsart_<NN>_<Betriebsart>_{normal,gedrueckt}.svg, 60 × 78
  Dieselbe Ausführung für sechs Betriebsarten des Zeitprogramms, Nummern und Namen wie in tools/betriebsarten.py.
- Radiotaste_Leer_{normal,gedrueckt}.svg: ohne Piktogramm und Text, für ein Niagara-Label.
- Radiotaste_Rahmen_{4,6}[_<Schriftzug>].svg: heller Rahmen mit leichtem Schlagschatten um vier (272 × 132) oder
  sechs Tasten (392 × 132) in einer Reihe, erste Taste bei x 14 / y 36. Im Kopf der Schriftzug als goldenes Emblem wie der
  Gerätename am Radio, ohne Zusatz leer. Mit `_ohne_Linie` entfällt die goldene Zierleiste hinter dem Schriftzug, dort
  ist Platz für eine Anzeige (strompreis.py).
- Radio_Ueberschrift_<Thema>.svg, 42 hoch, Breite nach Text: Überschrift im selben Stil, Schriftzug mit
  kurzer Zierleiste, Hintergrund transparent.

Jede Taste bringt ihren Teil des dunklen Schachts mit, die Tasten werden daher lückenlos aneinandergereiht.

Schriften als Pfad (beide Google Fonts), Dateien nach tools/.schriften/ laden:
- Tasten: Jost, Strichstärke 600 (SIL Open Font License), „Jost[wght].ttf“,
  https://github.com/google/fonts/tree/main/ofl/jost
- Schriftzug: Yellowtail (Apache License 2.0), „Yellowtail-Regular.ttf“,
  https://github.com/google/fonts/tree/main/apache/yellowtail

Benötigt fonttools (pip install fonttools).
Aufruf: python tools/radiotasten.py
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

from anwesenheit import text
from schatten import SCHATTEN, schlagschatten

ROOT = Path(__file__).resolve().parent.parent
ZIEL = ROOT / "symbole" / "bedienung" / "radiotasten"
SCHRIFTEN = ROOT / "tools" / ".schriften"
JOST = SCHRIFTEN / "Jost[wght].ttf"
YELLOWTAIL = SCHRIFTEN / "Yellowtail-Regular.ttf"

KACHEL_B, KACHEL_H = 60, 78     # Kachel einer Taste im SVG
B, H = 90, 117          # Zeichenraster einer Taste, wird auf die Kachel verkleinert
RAND, KOPF = 14, 36     # Rahmen seitlich und unten, Kopf mit Schriftzug
# (Tasten je Reihe, Reihen, Schriftzug)
RAHMEN = [(4, 1, ""), (4, 1, "Wallbox"), (4, 1, "Saftladen"), (6, 1, "Zeitprogramm"), (6, 1, "Tagedieb")]
OHNE_LINIE = [(4, 1, "Saftladen")]     # zusätzlich ohne Zierleiste im Kopf
# (Dateiname, Schriftzug)
UEBERSCHRIFTEN = [("Uebersicht", "Übersicht"), ("Waermepumpe", "Wärmepumpe"), ("Heizung", "Heizung"),
                  ("Pufferspeicher", "Pufferspeicher"), ("PV_Anlage", "PV-Anlage"),
                  ("PV_Vorhersage", "PV Vorhersage"), ("Etagen", "Etagen")]
UEBERSCHRIFT_H = 42
EMBLEM_GROESSE = 27     # Schriftgröße der goldenen Schriftzüge
LEISTE, LEISTE_ABSTAND = 64, 9     # Länge der Zierleiste (Überschriften), Abstand zum Schriftzug
SCHRIFTGROESSE = 21
SCHRIFTGROESSE_BETRIEBSART = 18    # längere Texte, werden bei Bedarf weiter verkleinert
GRAVUR, GRAVUR_LICHT = "#22262A", "#FFFFFF"

# (Dateiname, Beschriftung)
TASTEN = [("Aus", "aus"), ("PV", "PV"), ("MinPV", "min.PV"), ("Jetzt", "jetzt"), ("Leer", "")]
BETRIEBSARTEN = [("01_Automatik", "auto"), ("02_BisAbendsWeg", "bis abends"), ("03_HeuteWeg", "heute weg"),
                 ("04_WochenendeWeg", "WE weg"), ("05_2TageWeg", "2 Tage"), ("09_Sommerbetrieb", "Sommer")]

# Piktogramme als Linien im Feld 40 × 40
PIKTOGRAMME = {
    # Ein/Aus-Zeichen
    "Aus": "M20,5 V19 M12.5,9.5 A13.5,13.5 0 1 0 27.5,9.5",
    # Solarmodul mit Sonne
    "PV": "M10,19 H35 L38,36 H5 Z M21.5,19 V36 M7.7,27.5 H36.5 M9,10.5 A4,4 0 0 1 17,10.5 A4,4 0 0 1 9,10.5 Z "
          "M13,2.5 V3 M4.8,10.5 H5.3 M20.7,10.5 H21.2 M7.2,4.7 L7.5,5 M18.8,4.7 L18.5,5",
    # Solarmodul mit kleinem Blitz (Mindestleistung aus dem Netz)
    "MinPV": "M10,19 H35 L38,36 H5 Z M21.5,19 V36 M7.7,27.5 H36.5 M24,1.5 L18,8.5 H26 L20,15",
    # großer Blitz
    "Jetzt": "M23,3 L8,23 H19 L16,37 L32,16 H21 Z",
    # A mit Kreispfeilen
    "01_Automatik": "M6,17 A14.5,14.5 0 0 1 32,12 M34,23 A14.5,14.5 0 0 1 8,28 M33,5 V13 H25 M7,35 V27 H15 "
                    "M15,26 L20,13.5 L25,26 M16.8,22 H23.2",
    # Sonnenuntergang
    "02_BisAbendsWeg": "M4,28 H36 M10,34 H30 M10,28 A10,10 0 0 1 30,28 M20,4 V13 M16,9.5 L20,13.5 L24,9.5 "
                       "M5,18 L8.5,20 M35,18 L31.5,20",
    # offene Tür mit Pfeil nach draußen
    "03_HeuteWeg": "M20,35 H7 V5 H24 V12 M24,28 V35 H20 M7,5 L16,9 V38 L7,35 M20,20 H36 M31,15 L36,20 L31,25",
    # Kalender mit markiertem Wochenende
    "04_WochenendeWeg": "M5,9 H35 V35 H5 Z M5,16 H35 M12,5 V11 M28,5 V11 M21,21 H30 V29 H21 Z M11,22 V22.1 M11,29 V29.1",
    # Koffer
    "05_2TageWeg": "M5,13 H35 V34 H5 Z M14,13 V6 H26 V13 M12,13 V34 M28,13 V34",
    # Sonne
    "09_Sommerbetrieb": "M13,20 A7,7 0 0 1 27,20 A7,7 0 0 1 13,20 Z M20,4 V8 M20,32 V36 M4,20 H8 M32,20 H36 "
                        "M8.7,8.7 L11.5,11.5 M28.5,28.5 L31.3,31.3 M31.3,8.7 L28.5,11.5 M11.5,28.5 L8.7,31.3",
}


def verlauf(kennung: str, *stufen, quer: bool = False) -> str:
    """Linearer Verlauf; stufen = (Position, Farbe[, Deckkraft])."""
    richtung = 'x2="1" y2="0"' if quer else 'x2="0" y2="1"'
    return f'<linearGradient id="{kennung}" x1="0" y1="0" {richtung}>{_stufen(stufen)}</linearGradient>'


def leuchten(kennung: str, *stufen) -> str:
    return f'<radialGradient id="{kennung}">{_stufen(stufen)}</radialGradient>'


def _stufen(stufen) -> str:
    return "".join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a[0]}"' if a else "") + "/>"
                   for o, c, *a in stufen)


def gravur(font: TTFont, name: str, beschriftung: str, groesse: float,
           y_piktogramm: float, y_text: float) -> list[str]:
    """Piktogramm und Text, darunter 1 px versetzt die helle Kante der Gravur."""
    s = []
    for farbe, dy in ((GRAVUR_LICHT, 1), (GRAVUR, 0)):
        if name in PIKTOGRAMME:
            s.append(f'<path transform="translate({B // 2 - 20} {y_piktogramm + dy})" d="{PIKTOGRAMME[name]}" fill="none" '
                     f'stroke="{farbe}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
        if beschriftung:
            s.append(f'<path d="{text(font, beschriftung, groesse, B / 2, y_text + dy, breite_max=B - 17)}" fill="{farbe}"/>')
    return s


def svg(breite: int, hoehe: int, titel: str, defs: str, s: list[str]) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{breite}" height="{hoehe}" viewBox="0 0 {breite} {hoehe}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">{titel}</title>\n  <defs>{defs}</defs>\n  ' + "\n  ".join(s) + "\n</svg>\n")


def taste(font: TTFont, name: str, beschriftung: str, gedrueckt: bool, groesse: float = SCHRIFTGROESSE) -> str:
    # Oberkante, Knick zur Vorderkante, Unterkante
    y, k, u = (9, 95, 109) if gedrueckt else (4, 82, 108)
    d = verlauf("sch", (0, "#0C0D0F"), (1, "#24272B"))
    if gedrueckt:
        d += verlauf("f", (0, "#9FA4A9"), (.35, "#C9CDD1"), (.6, "#BFC3C8"), (1, "#AEB3B8"))
        d += verlauf("v", (0, "#C9CDD1"), (.2, "#8E949A"), (1, "#5F656B"))
    else:
        d += verlauf("f", (0, "#C3C8CC"), (.3, "#F7F8F9"), (.55, "#DDE0E3"), (1, "#EEF0F1"))
        d += verlauf("v", (0, "#FFFFFF"), (.2, "#B4B9BE"), (1, "#5F656B"))
    s = [f'<rect width="{B}" height="{H}" fill="url(#sch)"/>',
         f'<rect x="4" y="{y}" width="{B - 8}" height="{u - y}" rx="3" fill="url(#v)" stroke="#3A3E43" stroke-width="1.2"/>',
         f'<rect x="4.6" y="{y + .6}" width="{B - 9.2}" height="{k - y - .6}" rx="2.6" fill="url(#f)"/>']
    for i in range(6, k - y - 3, 4):            # Bürststrich
        s.append(f'<path d="M7,{y + i} H{B - 7}" stroke="{"#FFFFFF" if i % 8 else "#7C8288"}" stroke-width=".8" opacity=".28"/>')
    if gedrueckt:                               # Schatten von Rahmen und Nachbartaste, Streifen leuchtet
        d += verlauf("so", (0, "#000000", .55), (1, "#000000", 0)) + verlauf("sl", (0, "#000000", .32), (1, "#000000", 0), quer=True)
        d += verlauf("l", (0, "#D9FFC9"), (.5, "#6FDB52"), (1, "#3E9A3A")) + leuchten("h", (0, "#7CF05A", .75), (1, "#7CF05A", 0))
        s += [f'<rect x="4" y="{y}" width="{B - 8}" height="26" rx="2.6" fill="url(#so)"/>',
              f'<rect x="4" y="{y}" width="9" height="{k - y}" rx="2.6" fill="url(#sl)"/>',
              f'<ellipse cx="{B // 2}" cy="{y + 11}" rx="40" ry="13" fill="url(#h)"/>']
    else:
        d += verlauf("l", (0, "#2F4A2C"), (1, "#4D6B48"))
    s.append(f'<rect x="14" y="{y + 7}" width="{B - 28}" height="7" rx="3.5" fill="url(#l)" stroke="#2B2F33" stroke-width="1.3"/>')
    s += gravur(font, name, beschriftung, groesse, y + (21 if gedrueckt else 17), k - (8 if gedrueckt else 6))
    titel = f"Radiotaste {beschriftung or 'ohne Beschriftung'}, {'gedrückt (aktiv)' if gedrueckt else 'nicht gedrückt'}"
    return svg(KACHEL_B, KACHEL_H, titel, d,
               [f'<g transform="scale({KACHEL_B / B:.5f})">'] + ["  " + z for z in s] + ["</g>"])


def textbreite(font: TTFont, schriftzug: str) -> float:
    cmap, hmtx = font.getBestCmap(), font["hmtx"]
    return sum(hmtx[cmap[ord(c)]][0] for c in schriftzug) * EMBLEM_GROESSE / font["head"].unitsPerEm


def emblem(font: TTFont, schriftzug: str, x: float, y: float, leiste_bis: float) -> tuple[str, list[str]]:
    """Schriftzug als goldenes Metall-Emblem ab x (Grundlinie y), dahinter eine Zierleiste bis leiste_bis."""
    d = verlauf("e", (0, "#FFE9A6"), (.45, "#D9A233"), (1, "#8F5F12"))
    pfad = text(font, schriftzug, EMBLEM_GROESSE, x, y, "links")
    ab = x + textbreite(font, schriftzug) + LEISTE_ABSTAND
    s = [f'<path d="M{ab:.1f},{y - 6} H{leiste_bis:g}" stroke="#4A2C14" stroke-width="3.6" stroke-linecap="round"/>',
         f'<path d="M{ab:.1f},{y - 6.3:.1f} H{leiste_bis:g}" stroke="#E3B24A" stroke-width="1.8" stroke-linecap="round"/>',
         f'<path d="{pfad}" fill="#3A200C" stroke="#3A200C" stroke-width="2.6" stroke-linejoin="round"/>',
         f'<path d="{pfad}" fill="url(#e)"/>']
    return d, s


def rahmen(spalten: int, reihen: int = 1, schriftzug: str = "", font: TTFont | None = None, linie: bool = True) -> str:
    """Heller Kunststoffrahmen mit Chromkante und dunklem Schacht, im Kopf der Schriftzug."""
    bs, hs = spalten * KACHEL_B, reihen * KACHEL_H      # Schacht
    b, h = bs + 2 * RAND, KOPF + hs + RAND
    d = verlauf("k", (0, "#F4F1E8"), (1, "#CFCABD")) + verlauf("m", (0, "#FFFFFF"), (.5, "#9AA0A6"), (1, "#5F656B"))
    s = [schlagschatten(0, 0, b, h, 8),
         f'<rect x=".6" y=".6" width="{b - 1.2}" height="{h - 1.2}" rx="8" fill="url(#k)" stroke="#8E897C" stroke-width="1.2"/>',
         f'<rect x="{RAND - 1.7}" y="{KOPF - 1.7}" width="{bs + 3.4}" height="{hs + 3.4}" rx="3" fill="#17191C" stroke="url(#m)" stroke-width="2.8"/>']
    if schriftzug:
        d2, s2 = emblem(font, schriftzug, RAND + 1, 23, b - RAND)
        d, s = d + d2, s + (s2 if linie else s2[2:])    # s2 beginnt mit den zwei Pfaden der Zierleiste
    titel = f"Rahmen für {spalten * reihen} Radiotasten" + (f", Schriftzug {schriftzug}" if schriftzug else "")
    return svg(b + SCHATTEN, h + SCHATTEN, titel, d, s)


def ueberschrift(schriftzug: str, font: TTFont) -> str:
    """Schriftzug mit kurzer Zierleiste, Breite nach Text, Hintergrund transparent."""
    ende = round(5 + textbreite(font, schriftzug) + LEISTE_ABSTAND + LEISTE)
    d, s = emblem(font, schriftzug, 5, 29, ende)
    return svg(ende + 3, UEBERSCHRIFT_H, f"Überschrift {schriftzug}", d, s)


def main() -> None:
    for pfad in (JOST, YELLOWTAIL):
        if not pfad.exists():
            sys.exit(f"Schrift nicht gefunden: {pfad} (siehe Kopf dieses Skripts)")
    jost = instantiateVariableFont(TTFont(JOST), {"wght": 600})
    yellowtail = TTFont(YELLOWTAIL)
    ZIEL.mkdir(parents=True, exist_ok=True)
    tasten = [(n, n, b, SCHRIFTGROESSE) for n, b in TASTEN]
    tasten += [(f"Betriebsart_{n}", n, b, SCHRIFTGROESSE_BETRIEBSART) for n, b in BETRIEBSARTEN]
    for datei, name, beschriftung, groesse in tasten:
        for zustand in ("normal", "gedrueckt"):
            (ZIEL / f"Radiotaste_{datei}_{zustand}.svg").write_text(
                taste(jost, name, beschriftung, zustand == "gedrueckt", groesse), encoding="utf-8", newline="\n")
    for spalten, reihen, schriftzug, linie in [(*r, True) for r in RAHMEN] + [(*r, False) for r in OHNE_LINIE]:
        anordnung = f"{spalten}x{reihen}" if reihen > 1 else f"{spalten}"
        zusatz = "_" + schriftzug.replace(" ", "_") if schriftzug else ""
        zusatz += "" if linie else "_ohne_Linie"
        (ZIEL / f"Radiotaste_Rahmen_{anordnung}{zusatz}.svg").write_text(
            rahmen(spalten, reihen, schriftzug, yellowtail, linie), encoding="utf-8", newline="\n")
    for name, schriftzug in UEBERSCHRIFTEN:
        (ZIEL / f"Radio_Ueberschrift_{name}.svg").write_text(
            ueberschrift(schriftzug, yellowtail), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
