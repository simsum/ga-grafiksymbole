#!/usr/bin/env python3
"""Erzeugt symbole/fun/hydraulik/erzeuger/Fun_Gastherme_vorne_<zustand>_animiert.svg.

Fun-Variante der Gastherme (tools/gastherme.py, Vorderansicht): gleiche Größe (120 × 166) und Anschlusspunkte
(VL x = 30, Gas x = 60, RL x = 90), Gehäuse, Abgasstutzen, Bedienfeld und Flansche wie die normale Gastherme.
Die Frontplatte bekommt ein Gesicht, das Schauglas mit dem Brenner sitzt als „Bauch“ darunter.
Gesichtszüge und Effekte wie bei der Fun-Wärmepumpe (tools/fun_waermepumpe.py). Animation per SMIL.

  _aus       Augen zu, schläft; „Zzz“ steigt auf; Schauglas dunkel
  _an        große Augen (blinzeln), Lächeln, Bäckchen; Flammen im Schauglas flackern, LED grün
  _freigabe  Zündvorgang (Schleife 4 s): ein Streichholz wird angerissen (Funken), an das Schauglas gehalten,
             „Puff“, die Flammen gehen an, das Streichholz wird ausgepustet (Rauchfaden), die Flammen gehen
             wieder aus; Gesicht erst gespannt (Brauen hoch, runder Mund), ab dem Zünden strahlend; LED gelb pulsierend
  _stoerung  X-Augen, Zickzack-Mund; Therme wackelt, Rauch steigt aus dem Abgasstutzen,
             Warndreieck im Schauglas, rote Status-LED blinkt

Ohne Animation bleiben Gesicht, Zustandsanzeigen und Effekte (in Ausgangslage) sichtbar.
Aufruf: python tools/fun_gastherme.py
"""
import math
from pathlib import Path

import gastherme as gt
from fun_waermepumpe import BRAUN, augen, mund, rauch, zzz
from zustandsfarben import AUS, FREIGABE

ZIEL = Path(__file__).resolve().parent.parent / "symbole" / "fun" / "hydraulik" / "erzeuger"
GX, GY, GR = 60, 84, 17          # Schauglas
WACKELN = ('<animateTransform attributeName="transform" type="rotate" '
           'values="0 60 160;-2 60 160;2 60 160;-1.2 60 160;0 60 160" dur="0.6s" repeatCount="indefinite"/>')
TITEL = {"aus": "aus", "freigabe": "Freigabe (Zündvorgang)", "an": "Betrieb", "stoerung": "Störung"}
ZYKLUS = 4.0                     # Dauer des Zündvorgangs (Freigabe)


def schauglas(z: str) -> str:
    s = f'<circle cx="{GX}" cy="{GY}" r="{GR}" fill="#2B3440" stroke="#6B7480" stroke-width="2"/>'
    if z == "an":
        s += (f'<circle cx="{GX}" cy="{GY}" r="{GR - 2}" fill="url(#gGl)" opacity="0.35">'
              '<animate attributeName="opacity" values="0.3;0.5;0.3" dur="1.4s" repeatCount="indefinite"/></circle>')
        s += gt.flamme(GX - 8, GY + 8, 0.55, 0) + gt.flamme(GX, GY + 8, 0.72, 0.2) + gt.flamme(GX + 8, GY + 8, 0.55, 0.4)
    s += f'<rect x="{GX - 13}" y="{GY + 8}" width="26" height="4" rx="1.5" fill="#8A94A0" stroke="#55606D" stroke-width="1"/>'
    if z == "stoerung":
        s += ('<g><animate attributeName="opacity" values="1;0.15" dur="1s" calcMode="discrete" repeatCount="indefinite"/>'
              f'<path d="M{GX},{GY - 13} L{GX + 13},{GY + 9} L{GX - 13},{GY + 9} Z" fill="#D7302B" stroke="#FFFFFF" stroke-width="2" stroke-linejoin="round"/>'
              f'<rect x="{GX - 1.6}" y="{GY - 6}" width="3.2" height="9" rx="1.6" fill="#FFFFFF"/>'
              f'<circle cx="{GX}" cy="{GY + 5.5}" r="1.8" fill="#FFFFFF"/></g>')
    return s


def anim(kt: list[float], werte: str, typ: str = "", attr: str = "opacity", modus: str = "") -> str:
    """SMIL-Animation über den Zündzyklus; typ gesetzt → animateTransform."""
    k = ";".join(f"{x:g}" for x in kt)
    m = f' calcMode="{modus}"' if modus else ""
    if typ:
        return (f'<animateTransform attributeName="transform" type="{typ}" values="{werte}" keyTimes="{k}" '
                f'dur="{ZYKLUS:g}s"{m} repeatCount="indefinite"/>')
    return f'<animate attributeName="{attr}" values="{werte}" keyTimes="{k}" dur="{ZYKLUS:g}s"{m} repeatCount="indefinite"/>'


def streichholz() -> str:
    """Streichholz, Kopf im eigenen Ursprung, Stiel nach rechts unten. Ohne Animation: brennend neben dem Schauglas."""
    holz = ('<line x1="0" y1="0" x2="15" y2="13" stroke="#B07A3A" stroke-width="3.6" stroke-linecap="round"/>'
            '<line x1="0" y1="0" x2="15" y2="13" stroke="#F0CF8E" stroke-width="2.2" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="0" rx="3.2" ry="2.6" transform="rotate(41)" fill="#C8302A" stroke="#7A1A15" stroke-width="0.9"/>')
    flamme = ('<g>' + anim([0, .23, .24, .6, .62, 1], "0;0;1;1;0;0")
              + '<g transform="translate(-1 -1.5)"><g><animateTransform attributeName="transform" type="scale" '
              'values="1 1;0.85 1.2;1 1" dur="0.35s" repeatCount="indefinite"/>'
              '<path d="M0,0 C-4,-1 -4,-6 0,-12 C4,-6 4,-1 0,0 Z" fill="url(#gF)"/>'
              '<path d="M0,0 C-1.6,-.5 -1.5,-2.6 0,-4.6 C1.5,-2.6 1.6,-.5 0,0 Z" fill="#FFF3B0"/></g></g></g>')
    faden = ('<g opacity="0" fill="none" stroke="#9AA0A6" stroke-width="1.4" stroke-linecap="round">'
             + anim([0, .6, .63, .8, 1], "0;0;0.9;0;0")
             + '<path d="M0,-2 c-3,-3 3,-5 0,-8 c-3,-3 2,-5 0,-7">'
             + anim([0, .6, .8, 1], "0 0;0 0;0 -6;0 -6", "translate") + '</path></g>')
    # kommt von rechts unten, reißt an (bei 0,24), hält die Flamme ans Schauglas (0,45), zieht sich zurück
    bahn = anim([0, .1, .18, .22, .24, .45, .6, .75, 1],
                "100 100;96 98;95 93;90 99;89 100;76 91;76 91;96 98;100 100", "translate")
    sichtbar = anim([0, .08, .75, .82, 1], "0;1;1;0;0")
    return f'<g transform="translate(82 93)">{bahn}<g>{sichtbar}{holz}{flamme}{faden}</g></g>'


def funken() -> str:
    s = '<g opacity="0">' + anim([0, .21, .23, .29, 1], "0;0;1;0;0")
    for dx, dy in ((-6, -3), (-2, -7), (4, -6), (-7, 3), (5, 1)):
        s += ('<circle cx="90" cy="100" r="1.2" fill="#FFC93C">'
              + anim([0, .21, .29, 1], f"0 0;0 0;{dx} {dy};{dx} {dy}", "translate") + '</circle>')
    return s + '</g>'


def puff() -> str:
    """Zündstern im Schauglas."""
    pts = " ".join(f"{(15 if i % 2 == 0 else 7) * math.cos(math.pi * i / 8):.1f},{(15 if i % 2 == 0 else 7) * math.sin(math.pi * i / 8):.1f}"
                   for i in range(16))
    return (f'<g transform="translate({GX} {GY + 2})"><g opacity="0">' + anim([0, .44, .46, .56, 1], "0;0;0.95;0;0")
            + '<g>' + anim([0, .44, .56, 1], "0.3;0.3;1.6;1.6", "scale")
            + f'<polygon points="{pts}" fill="#FFE27A" stroke="#F29A38" stroke-width="1.2" stroke-linejoin="round"/></g></g></g>')


def zuendflammen() -> str:
    """Flammen im Schauglas, ploppen beim Zünden auf und gehen vor dem Neustart wieder aus. Ohne Animation unsichtbar."""
    kt = [0, .45, .5, .54, .9, .97, 1]
    s = (f'<circle cx="{GX}" cy="{GY}" r="{GR - 2}" fill="url(#gGl)" opacity="0">'
         + anim(kt, "0;0;0.6;0.4;0.4;0;0") + '</circle>')
    s += (f'<g transform="translate({GX} {GY + 8})"><g transform="scale(0)">' + anim(kt, "0 0;0 0;1.25 1.25;1 1;1 1;0 0;0 0", "scale")
          + gt.flamme(-8, 0, 0.55, 0) + gt.flamme(0, 0, 0.72, 0.2) + gt.flamme(8, 0, 0.55, 0.4) + '</g></g>')
    return s


def gesicht_freigabe() -> str:
    gespannt = ('<g>' + anim([0, .47, 1], "1;0;1", modus="discrete")
                + f'<ellipse cx="60" cy="59" rx="3.6" ry="4.4" fill="#C8463C" stroke="{BRAUN}" stroke-width="1.6"/>'
                f'<path d="M37,34 q6,-4 12,-1 M71,33 q6,-3 12,1" fill="none" stroke="{BRAUN}" stroke-width="1.6" stroke-linecap="round"/></g>')
    froh = '<g opacity="0">' + anim([0, .47, 1], "0;1;0", modus="discrete") + mund(60, 58, "laecheln", 18) + '</g>'
    return augen(60, 46, 34, "auf", 7) + gespannt + froh


def freigabe() -> str:
    glas = schauglas("aus")
    i = glas.index("<rect")                     # Brennerrost über die Flammen legen
    led_alt = f'fill="{AUS[2]}" stroke="#4D4D4D" stroke-width="1">'
    led_neu = (f'fill="{FREIGABE[1]}" stroke="#4D4D4D" stroke-width="1">'
               '<animate attributeName="opacity" values="1;0.35;1" dur="1.6s" repeatCount="indefinite"/>')
    bedien = gt.bedienfeld(116, 28, "aus")
    assert bedien.count(led_alt) == 1
    return (gesicht_freigabe() + glas[:i] + zuendflammen() + glas[i:] + bedien.replace(led_alt, led_neu)
            + puff() + funken() + streichholz())


def svg(z: str) -> str:
    if z == "freigabe":
        s = (gt.abgas() + gt.flansch(30, gt.FL["rot"]) + gt.flansch(60, gt.FL["gelb"]) + gt.flansch(90, gt.FL["blau"])
             + gt.gehaeuse()
             + '<rect x="13" y="31" width="94" height="80" rx="3" fill="#E9EBED" stroke="#B5B5B5" stroke-width="1.2"/>'
             + freigabe())
        return gt.svg(s, f"Fun: Gastherme (Wandgerät), Vorderansicht, {TITEL[z]}") + "\n"
    gesicht = {"aus": augen(60, 47, 34, "zu", 7) + mund(60, 60, "schlaf"),
               "an": augen(60, 46, 34, "auf", 7) + mund(60, 58, "laecheln", 18),
               "stoerung": augen(60, 47, 34, "x", 7) + mund(60, 61, "zickzack", 18)}[z]
    effekt = {"aus": zzz(84, 44), "an": "", "stoerung": rauch(80, 28)}[z]
    s = (gt.abgas() + gt.flansch(30, gt.FL["rot"]) + gt.flansch(60, gt.FL["gelb"]) + gt.flansch(90, gt.FL["blau"])
         + gt.gehaeuse()
         + '<rect x="13" y="31" width="94" height="80" rx="3" fill="#E9EBED" stroke="#B5B5B5" stroke-width="1.2"/>'
         + gesicht + schauglas(z) + gt.bedienfeld(116, 28, z) + effekt)
    if z == "stoerung":
        s = f"<g>{WACKELN}{s}</g>"
    return gt.svg(s, f"Fun: Gastherme (Wandgerät), Vorderansicht, {TITEL[z]}") + "\n"


def main() -> None:
    ZIEL.mkdir(parents=True, exist_ok=True)
    for z in ("aus", "freigabe", "an", "stoerung"):
        p = ZIEL / f"Fun_Gastherme_vorne_{z}_animiert.svg"
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(svg(z))
        print(p)


if __name__ == "__main__":
    main()
