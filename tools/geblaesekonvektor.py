#!/usr/bin/env python3
"""Erzeugt symbole/lueftung/klimageraete/Geblaesekonvektor_Truhe[_<Betriebsart>]_<stufe>[_animiert].svg.

Gebläsekonvektor als Wandtruhe in der Ansicht, Stil wie der Klimakonvektor: graues Gehäuse mit
leichtem Verlauf, Ausblasgitter oben, Bedienfeld mit Status-LED. Auf der Front links unten ein
kleiner Lüfter (Flügel wie Ventilator `Fluegel`) und daneben ein Stufenbalken mit 10 Segmenten.

  Stufe 0 … 10   Stufe 0: Lüfter grau, LED grau, keine Luftpfeile. Ab 1: Lüfter grün, LED grün,
                 erreichte Segmente grün, Luftpfeile über dem Gitter werden mit der Stufe länger.
  Betriebsart    ohne Zusatz neutral (Pfeile grau), `Heizen` (rot), `Kuehlen` (blau),
                 Farben wie die Umschaltpfeile.
  _animiert      Lüfter dreht, je höher die Stufe, desto schneller; Luftpfeile steigen auf.
                 Stufe 0 bleibt statisch, damit jede Stufe eine animierte Datei hat.
  _stoerung      Lüfter und Balken grau, Warndreieck und LED blinken (wie beim Klimakonvektor).

Alle Dateien 160 × 100, Gehäuse immer an derselben Stelle (Umschalten per Enum-Binding auf `image`).
Aufruf: python tools/geblaesekonvektor.py [Zielordner]
"""
import sys
from pathlib import Path

from zustandsfarben import AUS, BETRIEB, STOERUNG

ROOT = Path(__file__).resolve().parent.parent
B, H = 160, 100
ARTEN = {"": ("neutral", "#9AA3AD"), "Heizen": ("heizen", "#E0463C"), "Kuehlen": ("kühlen", "#2F7FD8")}
SEGMENT_LEER = "#C4C8CC"
FLUEGEL = "M0,0 C-1.5,-3 -2.5,-6 0,-8.4 C2.2,-6.5 2,-3 0,0 Z"
BLINKEN = '<animate attributeName="opacity" values="1;0.15" dur="1s" calcMode="discrete" repeatCount="indefinite"/>'


def z(x: float) -> str:
    return f"{x:.2f}".rstrip("0").rstrip(".")


def luftpfeile(stufe: int, farbe: str, animiert: bool) -> str:
    laenge = 4 + stufe * 0.8
    teile = []
    for i, x in enumerate((55, 75, 95)):
        pfad = f'<path d="M{x},26 q-2.5,{z(-laenge / 2)} 0,{z(-laenge)}"/>'
        if animiert:
            pfad = (f'<g opacity="0">{pfad}'
                    f'<animateTransform attributeName="transform" type="translate" values="0 2;0 -3" dur="1.2s" begin="{z(i * 0.4)}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.2;0.75;1" dur="1.2s" begin="{z(i * 0.4)}s" repeatCount="indefinite"/></g>')
        teile.append(pfad)
    return f'<g stroke="{farbe}" stroke-width="2.2" fill="none" stroke-linecap="round">{"".join(teile)}</g>'


def svg(titel: str, stufe: int, pfeilfarbe: str | None, animiert: bool, stoerung: bool) -> str:
    an = stufe > 0 and not stoerung
    lf = BETRIEB if an else AUS
    if stoerung:
        led = f'<circle cx="140" cy="33" r="1.8" fill="{STOERUNG[1]}">{BLINKEN}</circle>'
    else:
        led = f'<circle cx="140" cy="33" r="1.8" fill="{BETRIEB[1] if an else AUS[1]}"/>'
    fluegel = (f'<g fill="#FFFFFF" fill-opacity="0.6" stroke="#FFFFFF" stroke-opacity="0.85" stroke-width="0.6">'
               + "".join(f'<path d="{FLUEGEL}" transform="rotate({a})"/>' for a in (0, 120, 240)) + "</g>")
    if animiert and an:
        fluegel = (f'<g>{fluegel}<animateTransform attributeName="transform" type="rotate" from="0" to="360" '
                   f'dur="{z(3 / stufe)}s" repeatCount="indefinite"/></g>')
    teile = [
        f'<defs><linearGradient id="gG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0F1F2"/><stop offset="1" stop-color="#D2D5D8"/></linearGradient>'
        f'<linearGradient id="gF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{lf[0]}"/><stop offset="1" stop-color="{lf[1]}"/></linearGradient></defs>',
    ]
    if an:
        teile.append(luftpfeile(stufe, pfeilfarbe, animiert))
    teile += [
        '<rect x="6" y="28" width="148" height="10" rx="2" fill="#F7F8F9" stroke="#999999" stroke-width="1.6"/>',
        '<g stroke="#808080" stroke-width="0.9"><line x1="40" y1="31" x2="110" y2="31"/><line x1="40" y1="33" x2="110" y2="33"/><line x1="40" y1="35" x2="110" y2="35"/></g>',
        '<rect x="120" y="30" width="24" height="6" rx="1" fill="#2B3440"/>' + led,
        '<rect x="6" y="37" width="148" height="56" rx="2" fill="url(#gG)" stroke="#999999" stroke-width="2"/>',
        f'<g transform="translate(28,72)"><circle r="11" fill="url(#gF)" stroke="#808080" stroke-width="1.6"/>{fluegel}<circle r="2" fill="#808080"/></g>',
    ]
    for i in range(10):
        h = 4 + i * 1.4
        farbe = BETRIEB[1] if i < stufe and an else SEGMENT_LEER
        teile.append(f'<rect x="{46 + i * 5}" y="{z(82 - h)}" width="3.6" height="{z(h)}" rx="0.8" fill="{farbe}"/>')
    if stoerung:
        teile.append(f'<g><path d="M120,52 L134,78 H106 Z" fill="{STOERUNG[1]}" stroke="{STOERUNG[2]}" stroke-width="1.2" stroke-linejoin="round"/>'
                     f'<rect x="118.8" y="60" width="2.4" height="9" rx="1" fill="#FFFFFF"/><circle cx="120" cy="73" r="1.5" fill="#FFFFFF"/>{BLINKEN}</g>')
    body = "\n  ".join(teile)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{B}" height="{H}" viewBox="0 0 {B} {H}" role="img" aria-labelledby="title">\n'
            f'  <title id="title">{titel}</title>\n  {body}\n</svg>\n')


def dateien():
    for art, (artname, farbe) in ARTEN.items():
        praefix = "Geblaesekonvektor_Truhe" + (f"_{art}" if art else "")
        for stufe in range(11):
            for animiert in (False, True):
                name = f"{praefix}_{stufe}{'_animiert' if animiert else ''}"
                titel = f"Gebläsekonvektor Truhe, {artname}, Stufe {stufe}{', animiert' if animiert else ''}"
                yield name, svg(titel, stufe, farbe, animiert, False)
    yield "Geblaesekonvektor_Truhe_stoerung", svg("Gebläsekonvektor Truhe, Störung", 0, None, True, True)


def main() -> int:
    ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "symbole" / "lueftung" / "klimageraete"
    ziel.mkdir(parents=True, exist_ok=True)
    for name, inhalt in dateien():
        p = ziel / f"{name}.svg"
        p.write_text(inhalt, encoding="utf-8", newline="\n")
        print(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
