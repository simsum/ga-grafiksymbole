#!/usr/bin/env python3
"""Erzeugt Drucktasten im Stil der Radios der 60er Jahre (gebürstetes Metall) für kleine Displays
unter symbole/bedienung/radiotasten/:

- Radiotaste_{Aus,PV,MinPV,Jetzt}_{normal,gedrueckt}.svg, 88 × 116
  Piktogramm und Text als Gravur. `gedrueckt` (= aktiv): Taste sitzt tiefer im Schacht, die
  Vorderkante taucht ab, der Streifen oben leuchtet grün.
- Radiotaste_Leer_{normal,gedrueckt}.svg: ohne Piktogramm und Text, für ein Niagara-Label.
- Radiotaste_Rahmen_4.svg, 392 × 156: heller Rahmen um vier Tasten, erste Taste bei x 20 / y 20.

Jede Taste bringt ihren Teil des dunklen Schachts mit, die Tasten werden daher lückenlos aneinandergereiht.

Schrift: Jost, Strichstärke 600 (Google Fonts, SIL Open Font License), als Pfad. Datei „Jost[wght].ttf“
nach tools/.schriften/ laden (https://github.com/google/fonts/tree/main/ofl/jost).

Benötigt fonttools (pip install fonttools).
Aufruf: python tools/radiotasten.py [--jost Pfad/zu/Jost[wght].ttf]
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

from anwesenheit import text

ROOT = Path(__file__).resolve().parent.parent
ZIEL = ROOT / "symbole" / "bedienung" / "radiotasten"
JOST = ROOT / "tools" / ".schriften" / "Jost[wght].ttf"

B, H = 88, 116          # Kachel einer Taste
RAND = 20               # Breite des Rahmens um den Tastensatz
RAHMEN = (4,)           # Rahmen für so viele Tasten
SCHRIFTGROESSE = 19
GRAVUR, GRAVUR_LICHT = "#22262A", "#FFFFFF"

# (Dateiname, Beschriftung)
TASTEN = [("Aus", "aus"), ("PV", "PV"), ("MinPV", "min.PV"), ("Jetzt", "jetzt"), ("Leer", "")]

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


def gravur(font: TTFont, name: str, beschriftung: str, y_piktogramm: float, y_text: float) -> list[str]:
    """Piktogramm und Text, darunter 1 px versetzt die helle Kante der Gravur."""
    s = []
    for farbe, dy in ((GRAVUR_LICHT, 1), (GRAVUR, 0)):
        if name in PIKTOGRAMME:
            s.append(f'<path transform="translate(24 {y_piktogramm + dy})" d="{PIKTOGRAMME[name]}" fill="none" '
                     f'stroke="{farbe}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
        if beschriftung:
            s.append(f'<path d="{text(font, beschriftung, SCHRIFTGROESSE, B / 2, y_text + dy, breite_max=B - 19)}" fill="{farbe}"/>')
    return s


def svg(breite: int, hoehe: int, titel: str, defs: str, s: list[str]) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{breite}" height="{hoehe}" viewBox="0 0 {breite} {hoehe}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">{titel}</title>\n  <defs>{defs}</defs>\n  ' + "\n  ".join(s) + "\n</svg>\n")


def taste(font: TTFont, name: str, beschriftung: str, gedrueckt: bool) -> str:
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
    s += gravur(font, name, beschriftung, y + (21 if gedrueckt else 17), k - (8 if gedrueckt else 6))
    titel = f"Radiotaste {beschriftung or 'ohne Beschriftung'}, {'gedrückt (aktiv)' if gedrueckt else 'nicht gedrückt'}"
    return svg(B, H, titel, d, s)


def rahmen(anzahl: int) -> str:
    """Heller Kunststoffrahmen mit Chromkante und dunklem Schacht."""
    b, h = anzahl * B + 2 * RAND, H + 2 * RAND
    d = verlauf("k", (0, "#F4F1E8"), (1, "#CFCABD")) + verlauf("m", (0, "#FFFFFF"), (.5, "#9AA0A6"), (1, "#5F656B"))
    return svg(b, h, f"Rahmen für {anzahl} Radiotasten", d, [
        f'<rect x=".8" y=".8" width="{b - 1.6}" height="{h - 1.6}" rx="10" fill="url(#k)" stroke="#8E897C" stroke-width="1.6"/>',
        f'<rect x="{RAND - 2.5}" y="{RAND - 2.5}" width="{anzahl * B + 5}" height="{H + 5}" rx="4" fill="#17191C" stroke="url(#m)" stroke-width="4"/>'])


def main() -> None:
    pfad = Path(sys.argv[sys.argv.index("--jost") + 1]) if "--jost" in sys.argv else JOST
    if not pfad.exists():
        sys.exit(f"Schrift nicht gefunden: {pfad} (siehe Kopf dieses Skripts)")
    font = instantiateVariableFont(TTFont(pfad), {"wght": 600})
    ZIEL.mkdir(parents=True, exist_ok=True)
    for name, beschriftung in TASTEN:
        for zustand in ("normal", "gedrueckt"):
            (ZIEL / f"Radiotaste_{name}_{zustand}.svg").write_text(
                taste(font, name, beschriftung, zustand == "gedrueckt"), encoding="utf-8", newline="\n")
    for n in RAHMEN:
        (ZIEL / f"Radiotaste_Rahmen_{n}.svg").write_text(rahmen(n), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
