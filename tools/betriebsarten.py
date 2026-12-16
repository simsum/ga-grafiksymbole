#!/usr/bin/env python3
"""Erzeugt die Grafiken für ein Betriebsarten-Dropdown (z. B. Loytec-Display) in drei Ausführungen.

Betriebsarten (Nummer = Reihenfolge in der Auswahl):
  01 Automatik, 02 Bis abends weg, 03 Heute weg, 04 Wochenende weg, 05 2 Tage weg, 06 5 Tage weg,
  07 7 Tage weg, 08 14 Tage weg, 09 Sommerbetrieb

Je Betriebsart drei Dateien: Eintrag in der Liste (normal), Eintrag ausgewählt und Kopf (geschlossenes
Dropdown mit Pfeil rechts, zeigt die aktuelle Betriebsart).

- Tableau-Zeile (240 × 56) unter symbole/bedienung/tableau/
  Taste_Betriebsart_<NN>_<Betriebsart>_{normal,gedrueckt,kopf}.svg  (gedrückt = ausgewählt, hellgrün)
- Fun-Button (280 × 72) unter symbole/fun/navigation/
  Fun_Button_Betriebsart_<NN>_<Betriebsart>_{normal,aktiv,kopf}.svg  (Blau der Zeitprogramm-Buttons)
- Flach (240 × 48) unter symbole/bedienung/dropdown/
  Dropdown_Betriebsart_<NN>_<Betriebsart>_{normal,ausgewaehlt,kopf}.svg  (ausgewählt blau, Schrift weiß)

Piktogramme: A mit Kreispfeilen (Automatik), Sonnenuntergang, offene Tür (wie tools/anwesenheit.py),
Kalender mit markiertem Wochenende, Koffer mit Zahlenplakette (Tage), Sonne mit durchgestrichener Flamme
(Sommerbetrieb).

Benötigt fonttools (pip install fonttools).
Aufruf: python tools/betriebsarten.py [--arial Pfad/zu/arialbd.ttf] [--chewy Pfad/zu/Chewy-Regular.ttf]
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

from anwesenheit import BRAUN, DUNKEL, FUN_BLAU, HELL, VERLAUF, arial_laden, text
from anwesenheit import piktogramm as piktogramm_anwesenheit
from monatsleiste import schrift_laden, zahl

ROOT = Path(__file__).resolve().parent.parent
ZIEL_TABLEAU = ROOT / "symbole" / "bedienung" / "tableau"
ZIEL_FUN = ROOT / "symbole" / "fun" / "navigation"
ZIEL_FLACH = ROOT / "symbole" / "bedienung" / "dropdown"

# (Name im Dateinamen, Text, Piktogramm)
BETRIEBSARTEN = [
    ("Automatik", "Automatik", "automatik"),
    ("BisAbendsWeg", "Bis abends weg", "abends"),
    ("HeuteWeg", "Heute weg", "heute"),
    ("WochenendeWeg", "Wochenende weg", "wochenende"),
    ("2TageWeg", "2 Tage weg", "tage2"),
    ("5TageWeg", "5 Tage weg", "tage5"),
    ("7TageWeg", "7 Tage weg", "tage7"),
    ("14TageWeg", "14 Tage weg", "tage14"),
    ("Sommerbetrieb", "Sommerbetrieb", "sommer"),
]


def piktogramm(name: str, arial: TTFont, kontur: str = DUNKEL) -> str:
    """Piktogramm im 100 × 100-Feld, immer mit dicken Linien (kleine Darstellung)."""
    w = 6.0
    if name == "automatik":     # A im Kreis, zwei grüne Kreispfeile
        return (f'<path d="M80,38 A33,33 0 0 0 22,32 M20,62 A33,33 0 0 0 78,68 M84,22 L82,40 L65,35 M16,78 L18,60 L35,65" fill="none" stroke="#3AA84A" stroke-width="{zahl(w + 1.5)}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<circle cx="50" cy="50" r="20" fill="#FFFFFF" stroke="{kontur}" stroke-width="{zahl(w)}"/>'
                f'<path d="M41,62 L50,37 L59,62 M44.5,53 H55.5" fill="none" stroke="{kontur}" stroke-width="{zahl(w)}" stroke-linecap="round" stroke-linejoin="round"/>')
    if name == "wochenende":    # Kalender, die beiden letzten Spalten (Sa/So) orange markiert
        teile = [f'<rect x="14" y="20" width="72" height="68" rx="7" fill="#FFFFFF" stroke="{kontur}" stroke-width="{zahl(w)}"/>',
                 f'<path d="M14,27 a7,7 0 0 1 7,-7 H79 a7,7 0 0 1 7,7 V38 H14 Z" fill="#E8401C" stroke="{kontur}" stroke-width="{zahl(w)}" stroke-linejoin="round"/>',
                 f'<path d="M32,12 V26 M68,12 V26" stroke="{kontur}" stroke-width="{zahl(w + 1)}" stroke-linecap="round"/>']
        for r in range(3):
            for c in range(5):
                teile.append(f'<rect x="{zahl(21 + c * 12.4)}" y="{45 + r * 13}" width="8.4" height="8.4" rx="1.5" fill="{"#FFB347" if c >= 3 else "#C8C8C8"}"/>')
        teile.append('<rect x="55.5" y="42" width="26" height="42" rx="4" fill="none" stroke="#F29A00" stroke-width="3"/>')
        return "".join(teile)
    if name.startswith("tage"):  # Koffer (nach links gerückt) mit runder Zahlenplakette
        d = text(arial, name[4:], 30, 76, 47, "mitte", 26)
        return (f'<path d="M30,26 V16 a4,4 0 0 1 4,-4 H50 a4,4 0 0 1 4,4 V26" fill="none" stroke="{kontur}" stroke-width="{zahl(w)}"/>'
                f'<rect x="12" y="26" width="60" height="58" rx="7" fill="#E8401C" stroke="{kontur}" stroke-width="{zahl(w)}"/>'
                '<path d="M28,30 V80 M56,30 V80" stroke="#FFFFFF" stroke-width="5" opacity=".8"/>'
                f'<circle cx="24" cy="91" r="5" fill="{kontur}"/><circle cx="60" cy="91" r="5" fill="{kontur}"/>'
                f'<circle cx="76" cy="37" r="20" fill="#FFFFFF" stroke="{kontur}" stroke-width="{zahl(w)}"/><path d="{d}" fill="{kontur}"/>')
    if name == "sommer":        # Sonne, darunter durchgestrichene Flamme (Heizung aus)
        strahlen = "".join(f'<path d="M{zahl(40 + dx * 22)},{zahl(40 + dy * 22)} l{zahl(dx * 10)},{zahl(dy * 10)}"/>'
                           for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (.71, .71), (-.71, .71), (.71, -.71), (-.71, -.71)))
        return (f'<g stroke="#F29A00" stroke-width="{zahl(w)}" stroke-linecap="round">{strahlen}</g>'
                f'<circle cx="40" cy="40" r="16" fill="#FFD23A" stroke="{kontur}" stroke-width="{zahl(w)}"/>'
                f'<path d="M74,94 C60,94 56,84 58,76 C60,68 66,66 66,56 C74,62 72,68 76,70 C78,66 80,64 80,60 C88,68 90,76 88,82 C86,90 80,94 74,94 Z" fill="#FF8A00" stroke="{kontur}" stroke-width="{zahl(w - 1)}" stroke-linejoin="round"/>'
                f'<path d="M54,56 L94,96" stroke="#E8401C" stroke-width="{zahl(w + 1.5)}" stroke-linecap="round"/>')
    return piktogramm_anwesenheit(name, kontur, breit=True)


def pfeil(x: float, y: float, farbe: str, s: float = 1) -> str:
    """Dropdown-Pfeil (Winkel nach unten), Mitte x/y."""
    return (f'<path d="M{zahl(x - 7 * s)},{zahl(y - 3.5 * s)} L{zahl(x)},{zahl(y + 3.5 * s)} L{zahl(x + 7 * s)},{zahl(y - 3.5 * s)}" '
            f'fill="none" stroke="{farbe}" stroke-width="{zahl(3 * s)}" stroke-linecap="round" stroke-linejoin="round"/>')


def svg_kopf(b: int, h: int, titel: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{b}" height="{h}" viewBox="0 0 {b} {h}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">{titel}</title>\n  ')


def tableau(arial: TTFont, titel: str, zeile: str, pikto: str, gedrueckt: bool, kopf: bool) -> str:
    b, h = 240, 56
    dy = 2 if gedrueckt else 0
    rand = "#3E7F33" if gedrueckt else "#8C8C8C"
    farben = ("#C8F0C0", "#7FC870") if gedrueckt else ("#FAFAFA", "#D6D6D6")
    licht = (f'<path d="M10,7.4 H{b - 10}" stroke="#000000" stroke-width="2.4" stroke-linecap="round" opacity=".15"/>' if gedrueckt
             else f'<path d="M10,3.4 H{b - 10}" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity=".9"/>')
    ende = 196 if kopf else 230
    teile = [f'<defs>{VERLAUF.format(*farben)}</defs>\n  ',
             f'<rect x="1" y="4" width="{b - 2}" height="{h - 4}" rx="10" fill="#000000" opacity=".35"/>',
             f'<rect x=".8" y="{zahl(.8 + dy)}" width="{zahl(b - 1.6)}" height="{zahl(h - 5.6)}" rx="10" fill="url(#k)" stroke="{rand}" stroke-width="1.6"/>', licht,
             f'<rect x="8" y="{7 + dy}" width="40" height="40" rx="7" fill="#FFFFFF" fill-opacity="{".45" if gedrueckt else ".6"}" stroke="{rand}" stroke-opacity=".45" stroke-width="1.2"/>',
             f'<g transform="translate(10,{9 + dy}) scale(0.36)">{piktogramm(pikto, arial)}</g>',
             f'<path d="{text(arial, zeile, 17, 58, 33.5 + dy, "links", ende - 58)}" fill="#1A1A1A"/>']
    if kopf:
        teile += [f'<path d="M204,{9 + dy} V{43 + dy}" stroke="{rand}" stroke-opacity=".5" stroke-width="1.2"/>', pfeil(221, 26 + dy, DUNKEL)]
    return svg_kopf(b, h, titel) + "".join(teile) + "\n</svg>\n"


def fun(arial: TTFont, chewy: TTFont, zeile: str, pikto: str, zustand: str, kopf: bool) -> str:
    z = FUN_BLAU[zustand]
    dy = z["dy"]
    v0, v1, v2 = z["verlauf"]
    d = text(chewy, zeile, 38, 143, 43.3 + dy, "mitte", 136) if kopf else text(chewy, zeile, 38, 164, 43.3 + dy, "mitte", 187)
    rand = f'\n  {z["rand"]}' if z["rand"] else ""
    pfeil_kreis = (f'\n  <circle cx="244" cy="{36 + dy}" r="17" fill="{HELL}" stroke="{BRAUN}" stroke-width="3.5"/>{pfeil(244, 37.5 + dy, BRAUN, 1.15)}'
                   if kopf else "")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 72" width="280" height="72">
  <defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{v0}"/><stop offset=".5" stop-color="{v1}"/><stop offset="1" stop-color="{v2}"/></linearGradient></defs>
  <rect x="6" y="{z["schatten_y"]}" width="270" height="60" rx="26" fill="#1a0d00" opacity=".45"/>
  <rect x="4" y="{z["knopf_y"]}" width="270" height="60" rx="26" fill="url(#bg)" stroke="{BRAUN}" stroke-width="5"/>
  <path d="M30,{8 + z["knopf_y"]} H244" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity=".55"/>{rand}
  <g transform="translate(40,{36 + dy})"><circle r="21" fill="#fff8d6" stroke="{BRAUN}" stroke-width="3.5"/>
   <g transform="scale(.32) translate(-50,-52)">{piktogramm(pikto, arial, BRAUN)}</g></g>{pfeil_kreis}
  <g>
    <path d="{d}" fill="none" stroke="{BRAUN}" stroke-width="5" stroke-linejoin="round"/>
    <path d="{d}" fill="{HELL}"/></g>
</svg>
'''


def flach(arial: TTFont, titel: str, zeile: str, pikto: str, ausgewaehlt: bool, kopf: bool) -> str:
    b, h = 240, 48
    ende = 200 if kopf else 230
    teile = [f'<rect x="1" y="1" width="{b - 2}" height="{h - 2}" rx="8" fill="{"#2C84DE" if ausgewaehlt else "#FFFFFF"}" stroke="{"#1A5AA8" if ausgewaehlt else "#B4B4B4"}" stroke-width="1.5"/>',
             f'<circle cx="25" cy="24" r="18" fill="#FFFFFF" stroke="{"#FFFFFF" if ausgewaehlt else "#DCDCDC"}" stroke-width="1.5"/>',
             f'<g transform="translate(10,9) scale(0.3)">{piktogramm(pikto, arial)}</g>',
             f'<path d="{text(arial, zeile, 17, 52, 30, "links", ende - 52)}" fill="{"#FFFFFF" if ausgewaehlt else DUNKEL}"/>']
    if kopf:
        teile += [f'<path d="M206,10 V38" stroke="{"#FFFFFF" if ausgewaehlt else "#DCDCDC"}" stroke-width="1.5"/>',
                  pfeil(222, 24, "#FFFFFF" if ausgewaehlt else "#2C84DE")]
    return svg_kopf(b, h, titel) + "".join(teile) + "\n</svg>\n"


def main() -> int:
    args = sys.argv[1:]
    opt = {args[i]: Path(args[i + 1]) for i in range(0, len(args) - 1, 2)}
    arial = arial_laden(opt.get("--arial"))
    chewy = schrift_laden(opt.get("--chewy"))
    ZIEL_FLACH.mkdir(parents=True, exist_ok=True)
    dateien = []
    for nr, (name, zeile, pikto) in enumerate(BETRIEBSARTEN, 1):
        basis = f"Betriebsart_{nr:02d}_{name}"
        for zs, aus, kopf, text_zs in (("normal", False, False, "normal"), ("gedrueckt", True, False, "ausgewählt"),
                                        ("kopf", False, True, "Dropdown-Kopf")):
            titel = f"Betriebsart {zeile} ({text_zs})"
            dateien.append((ZIEL_TABLEAU / f"Taste_{basis}_{zs}.svg", tableau(arial, titel, zeile, pikto, aus, kopf)))
            dateien.append((ZIEL_FUN / f"Fun_Button_{basis}_{'aktiv' if aus else zs}.svg",
                            fun(arial, chewy, zeile, pikto, "aktiv" if aus else "normal", kopf)))
            dateien.append((ZIEL_FLACH / f"Dropdown_{basis}_{'ausgewaehlt' if aus else zs}.svg", flach(arial, titel, zeile, pikto, aus, kopf)))
    for ziel, inhalt in dateien:
        ziel.write_text(inhalt, encoding="utf-8", newline="\n")
        print(ziel.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
