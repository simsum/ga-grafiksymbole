#!/usr/bin/env python3
"""Erzeugt die Anwesenheits-Tasten „Bis abends weg“, „Heute weg“, „Tage weg“ und „Wieder zuhause“
in drei Ausführungen, jeweils mit einem Zustand für inaktiv und aktiv:

- Tableau klein (152 × 76) unter symbole/bedienung/tableau/
  Taste_<Funktion>_klein_{normal,gedrueckt}_beschriftet.svg
  Text zweizeilig links, Piktogramm rechts. `gedrueckt` (= aktiv): Taste grau, 2 px tiefer, grüne
  Leiste unter dem Text (bei `normal` grau und blass).
- Tableau groß (152 × 160) unter symbole/bedienung/tableau/
  Taste_<Funktion>_gross_{normal,gedrueckt}_beschriftet.svg
  Piktogramm oben, Text einzeilig unten. `gedrueckt` (= aktiv): ganze Taste hellgrün, 2 px tiefer.
- Fun-Button (280 × 72) unter symbole/fun/navigation/
  Fun_Button_<Funktion>_{normal,aktiv}.svg
  Aufbau wie tools/fun_buttons.py, in den Farben der Zeitprogramm-Buttons (himmelblau / kräftiges Blau).

Bei „Tage weg“ steht die Zahl nicht im SVG: Vor dem Text liegt ein leeres weißes Feld, über das die
Anzahl als Niagara-Label gelegt wird (Lage siehe docs/SYMBOLKATALOG.md).

Piktogramme: Sonnenuntergang (bis abends), offene Tür mit Pfeil nach draußen (heute), Koffer (Tage),
Haus mit Herz (wieder zuhause).

Schriften als Pfad: Tableau in Arial fett wie die vorhandenen Tasten (Liberation Sans Bold hat dieselben
Maße und wird verwendet, wenn Arial nicht da ist), Fun-Buttons in Chewy (wie tools/fun_buttons.py).

Benötigt fonttools (pip install fonttools).
Aufruf: python tools/anwesenheit.py [--arial Pfad/zu/arialbd.ttf] [--chewy Pfad/zu/Chewy-Regular.ttf]
"""
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from monatsleiste import schrift_laden, zahl

ROOT = Path(__file__).resolve().parent.parent
ZIEL_TABLEAU = ROOT / "symbole" / "bedienung" / "tableau"
ZIEL_FUN = ROOT / "symbole" / "fun" / "navigation"

ARIAL_KANDIDATEN = [
    Path("C:/Windows/Fonts/arialbd.ttf"),
    Path("/usr/share/fonts/truetype/msttcorefonts/Arial_Bold.ttf"),
    Path("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
    Path("/usr/share/fonts/liberation-sans/LiberationSans-Bold.ttf"),
]

DUNKEL = "#2E2E2E"      # Piktogramm-Kontur wie bei den Tableau-Tasten
TEXT_TABLEAU = "#1A1A1A"
BRAUN = "#2b1600"       # Kontur Fun-Buttons
HELL = "#fffbe6"        # Schrift Fun-Buttons

# (Funktion, Text klein zweizeilig, Text einzeilig, Piktogramm); None = leeres Feld für das Label
TASTEN = [
    ("BisAbendsWeg", ("Bis abends", "weg"), "Bis abends weg", "abends"),
    ("HeuteWeg", ("Heute", "weg"), "Heute weg", "heute"),
    ("TageWeg", (None, "Tage weg"), "Tage weg", "tage"),
    ("WiederZuhause", ("Wieder", "zuhause"), "Wieder zuhause", "zuhause"),
]


def piktogramm(name: str, kontur: str = DUNKEL, breit: bool = False) -> str:
    """Piktogramm im 100 × 100-Feld (wie bei den Tableau-Tasten). breit = dickere Linien für kleine Darstellung."""
    w = 6.0 if breit else 4.5
    if name == "abends":    # Sonnenuntergang: halbe Sonne am Horizont, Strahlen, Pfeil nach unten
        return (f'<path d="M50,20 V44 M40,34 L50,44 L60,34" fill="none" stroke="{kontur}" stroke-width="{zahl(w)}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M22,72 A28,28 0 0 1 78,72 Z" fill="#FFB347" stroke="{kontur}" stroke-width="{zahl(w)}" stroke-linejoin="round"/>'
                f'<path d="M12,56 L19,60 M88,56 L81,60 M26,36 L31,42 M74,36 L69,42" stroke="#F29A00" stroke-width="{zahl(w)}" stroke-linecap="round"/>'
                f'<path d="M8,72 H92 M24,82 H76 M38,91 H62" stroke="{kontur}" stroke-width="{zahl(w)}" stroke-linecap="round"/>')
    if name == "heute":     # offene Tür mit grünem Pfeil nach draußen
        return (f'<path d="M20,88 V12 H62 V30 M62,70 V88 Z" fill="none" stroke="{kontur}" stroke-width="{zahl(w)}" stroke-linejoin="round" stroke-linecap="round"/>'
                f'<path d="M20,12 L46,20 V96 L20,88 Z" fill="#4AA8F0" stroke="{kontur}" stroke-width="{zahl(w)}" stroke-linejoin="round"/>'
                f'<circle cx="38" cy="56" r="3.5" fill="{kontur}"/>'
                f'<path d="M58,50 H92 M80,38 L92,50 L80,62" fill="none" stroke="#3AA84A" stroke-width="{zahl(w + 2)}" stroke-linecap="round" stroke-linejoin="round"/>')
    if name == "tage":      # roter Koffer mit Griff, Streifen und Rädern
        return (f'<path d="M38,26 V16 a4,4 0 0 1 4,-4 H58 a4,4 0 0 1 4,4 V26" fill="none" stroke="{kontur}" stroke-width="{zahl(w)}"/>'
                f'<rect x="20" y="26" width="60" height="58" rx="7" fill="#E8401C" stroke="{kontur}" stroke-width="{zahl(w)}"/>'
                '<path d="M36,30 V80 M64,30 V80" stroke="#FFFFFF" stroke-width="5" opacity=".8"/>'
                f'<circle cx="32" cy="91" r="5" fill="{kontur}"/><circle cx="68" cy="91" r="5" fill="{kontur}"/>')
    if name == "zuhause":   # Haus mit Herz
        return (f'<path d="M10,50 L50,14 L90,50" fill="none" stroke="{kontur}" stroke-width="{zahl(w)}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M22,42 V88 H78 V42" fill="#FFF3C4" stroke="{kontur}" stroke-width="{zahl(w)}" stroke-linejoin="round"/>'
                f'<path d="M50,80 C30,66 32,50 42,50 C46,50 49,53 50,56 C51,53 54,50 58,50 C68,50 70,66 50,80 Z" fill="#E8401C" stroke="{kontur}" stroke-width="{zahl(w - 1)}" stroke-linejoin="round"/>')
    raise KeyError(name)


def text(font: TTFont, t: str, groesse: float, x: float, y: float, ausrichtung: str = "mitte",
         breite_max: float | None = None) -> str:
    """Eine Zeile als Pfad, Grundlinie bei y. Zu lange Texte werden auf breite_max verkleinert."""
    upm = font["head"].unitsPerEm
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    breite = sum(hmtx[cmap[ord(c)]][0] for c in t)
    s = groesse / upm
    if breite_max:
        s = min(s, breite_max / breite)
    x0 = {"mitte": x - breite * s / 2, "links": x, "rechts": x - breite * s}[ausrichtung]
    pen = SVGPathPen(gs, zahl)
    for c in t:
        g = cmap[ord(c)]
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x0, y)))
        x0 += hmtx[g][0] * s
    return pen.getCommands()


VERLAUF = '<linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{}"/><stop offset="1" stop-color="{}"/></linearGradient>'
VERLAUF_FELD = ('<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DCDCDC"/>'
                '<stop offset=".25" stop-color="#FFFFFF"/><stop offset="1" stop-color="#F7F7F7"/></linearGradient>')


def wertfeld(x: float, y: float, b: float, h: float) -> str:
    """Leeres Feld für das Niagara-Label (wie Wertfeld_klein, kleiner)."""
    return f'<rect x="{zahl(x)}" y="{zahl(y)}" width="{zahl(b)}" height="{zahl(h)}" rx="5" fill="url(#w)" stroke="#8C8C8C" stroke-width="1.2"/>'


def tableau_rahmen(hoehe: int, gedrueckt: bool, oben: str, unten: str, rand: str) -> str:
    dy = 2 if gedrueckt else 0
    licht = ('<path d="M10,7.4 H142" stroke="#000000" stroke-width="2.4" stroke-linecap="round" opacity=".18"/>' if gedrueckt
             else '<path d="M10,3.4 H142" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity=".9"/>')
    return (f'<defs>{VERLAUF.format(oben, unten)}{VERLAUF_FELD}</defs>\n  '
            f'<rect x="1" y="4" width="150" height="{hoehe - 4}" rx="10" fill="#000000" opacity=".35"/>'
            f'<rect x=".8" y="{zahl(.8 + dy)}" width="150.4" height="{zahl(hoehe - 5.6)}" rx="10" fill="url(#k)" stroke="{rand}" stroke-width="1.6"/>{licht}')


def svg_kopf(b: int, h: int, titel: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{b}" height="{h}" viewBox="0 0 {b} {h}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">{titel}</title>\n  ')


def tableau_klein(font: TTFont, titel: str, zeilen: tuple, pikto: str, gedrueckt: bool) -> str:
    dy = 2 if gedrueckt else 0
    rand = "#6E6E6E" if gedrueckt else "#8C8C8C"
    farben = ("#C2C2C2", "#9E9E9E") if gedrueckt else ("#FAFAFA", "#D6D6D6")
    teile = [tableau_rahmen(76, gedrueckt, *farben, rand),
             f'<rect x="88" y="{8 + dy}" width="56" height="56" rx="8" fill="#FFFFFF" fill-opacity="{".25" if gedrueckt else ".6"}" stroke="{rand}" stroke-opacity=".45" stroke-width="1.2"/>',
             f'<g transform="translate(92,{12 + dy}) scale(0.48)">{piktogramm(pikto)}</g>',
             f'<rect x="12" y="{62 + dy}" width="66" height="5" rx="2.5" fill="{"#3AD14A" if gedrueckt else "#8C8C8C"}"{"" if gedrueckt else " opacity=\".35\""}/>']
    oben, unten = zeilen
    teile.append(wertfeld(12, 13 + dy, 44, 22) if oben is None
                 else f'<path d="{text(font, oben, 15, 12, 30 + dy, "links", 70)}" fill="{TEXT_TABLEAU}"/>')
    teile.append(f'<path d="{text(font, unten, 15, 12, 51 + dy, "links", 70)}" fill="{TEXT_TABLEAU}"/>')
    return svg_kopf(152, 76, titel) + "".join(teile) + "\n</svg>\n"


def tableau_gross(font: TTFont, titel: str, zeile: str, pikto: str, gedrueckt: bool) -> str:
    dy = 2 if gedrueckt else 0
    rand = "#3E7F33" if gedrueckt else "#8C8C8C"
    farben = ("#C8F0C0", "#7FC870") if gedrueckt else ("#FAFAFA", "#D6D6D6")
    teile = [tableau_rahmen(160, gedrueckt, *farben, rand).replace('opacity=".18"', 'opacity=".15"'),
             f'<rect x="34" y="{12 + dy}" width="84" height="84" rx="8" fill="#FFFFFF" fill-opacity="{".45" if gedrueckt else ".6"}" stroke="{rand}" stroke-opacity=".45" stroke-width="1.2"/>',
             f'<g transform="translate(40,{18 + dy}) scale(0.72)">{piktogramm(pikto)}</g>']
    if pikto == "tage":
        teile.append(wertfeld(14, 112 + dy, 40, 26))
        teile.append(f'<path d="{text(font, zeile, 17, 60, 132 + dy, "links", 80)}" fill="{TEXT_TABLEAU}"/>')
    else:
        teile.append(f'<path d="{text(font, zeile, 17, 76, 132 + dy, "mitte", 134)}" fill="{TEXT_TABLEAU}"/>')
    return svg_kopf(152, 160, titel) + "".join(teile) + "\n</svg>\n"


# Farben wie die Zeitprogramm-Buttons in tools/fun_buttons.py
FUN_BLAU = {
    "normal": dict(verlauf=("#c8ebff", "#71c6ff", "#2f8fe0"), schatten_y=11, knopf_y=4, dy=0, rand=""),
    "aktiv": dict(verlauf=("#71b8ff", "#2c84de", "#1a5aa8"), schatten_y=8, knopf_y=7, dy=3,
                  rand='<rect x="1.5" y="4.5" width="277" height="60" rx="28" fill="none" stroke="#c8ebff" stroke-width="3" opacity=".9"/>'),
}


def fun_button(font: TTFont, zeile: str, pikto: str, zustand: str) -> str:
    z = FUN_BLAU[zustand]
    dy = z["dy"]
    v0, v1, v2 = z["verlauf"]
    if pikto == "tage":   # Feld für das Label, Text links ausgerichtet dahinter
        feld = f'\n  <rect x="72" y="{17 + dy}" width="50" height="38" rx="12" fill="{HELL}" stroke="{BRAUN}" stroke-width="4"/>'
        d = text(font, zeile, 38, 132, 43.3 + dy, "links", 130)
    else:
        feld = ""
        d = text(font, zeile, 38, 164, 43.3 + dy, "mitte", 187)
    rand = f'\n  {z["rand"]}' if z["rand"] else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 72" width="280" height="72">
  <defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{v0}"/><stop offset=".5" stop-color="{v1}"/><stop offset="1" stop-color="{v2}"/></linearGradient></defs>
  <rect x="6" y="{z["schatten_y"]}" width="270" height="60" rx="26" fill="#1a0d00" opacity=".45"/>
  <rect x="4" y="{z["knopf_y"]}" width="270" height="60" rx="26" fill="url(#bg)" stroke="{BRAUN}" stroke-width="5"/>
  <path d="M30,{8 + z["knopf_y"]} H244" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity=".55"/>{rand}
  <g transform="translate(40,{36 + dy})"><circle r="21" fill="#fff8d6" stroke="{BRAUN}" stroke-width="3.5"/>
   <g transform="scale(.32) translate(-50,-52)">{piktogramm(pikto, BRAUN, breit=True)}</g></g>{feld}
  <g>
    <path d="{d}" fill="none" stroke="{BRAUN}" stroke-width="5" stroke-linejoin="round"/>
    <path d="{d}" fill="{HELL}"/></g>
</svg>
'''


def arial_laden(pfad: Path | None) -> TTFont:
    for p in ([pfad] if pfad else ARIAL_KANDIDATEN):
        if p.exists():
            return TTFont(p)
    sys.exit("Arial fett / Liberation Sans Bold nicht gefunden, bitte mit --arial angeben.")


def main() -> int:
    args = sys.argv[1:]
    opt = {args[i]: Path(args[i + 1]) for i in range(0, len(args) - 1, 2)}
    arial = arial_laden(opt.get("--arial"))
    chewy = schrift_laden(opt.get("--chewy"))
    dateien = []
    for name, zeilen, zeile, pikto in TASTEN:
        for gedrueckt, zs in ((False, "normal"), (True, "gedrueckt")):
            titel = f"Taste {zeile} ({'gedrückt' if gedrueckt else 'normal'}, beschriftet)"
            dateien.append((ZIEL_TABLEAU / f"Taste_{name}_klein_{zs}_beschriftet.svg",
                            tableau_klein(arial, titel, zeilen, pikto, gedrueckt)))
            dateien.append((ZIEL_TABLEAU / f"Taste_{name}_gross_{zs}_beschriftet.svg",
                            tableau_gross(arial, titel, zeile, pikto, gedrueckt)))
        for zustand in FUN_BLAU:
            dateien.append((ZIEL_FUN / f"Fun_Button_{name}_{zustand}.svg", fun_button(chewy, zeile, pikto, zustand)))
    for ziel, inhalt in dateien:
        ziel.write_text(inhalt, encoding="utf-8", newline="\n")
        print(ziel.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
