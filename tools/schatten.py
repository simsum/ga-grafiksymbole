"""Leichter Schlagschatten nach rechts unten für Leisten und Rahmen im Stil der 60er Jahre.

Aus gestapelten Rechtecken statt Filter, damit ihn auch einfache SVG-Darstellungen zeigen. Er ragt rechts und
unten um SCHATTEN px über die Fläche hinaus; der Ursprung oben links und damit alle Label-Positionen bleiben.
"""
SCHATTEN = 4


def schlagschatten(x: float, y: float, b: float, h: float, rx: float) -> str:
    """Schatten für eine Fläche b × h bei (x, y), vor der Fläche ausgeben."""
    return "".join(f'<rect x="{x + 2 - e:g}" y="{y + 3 - e:g}" width="{b - 1 + 2 * e:g}" height="{h - 1 + 2 * e:g}" '
                   f'rx="{rx + e:g}" fill="#1E1A10" opacity=".09"/>' for e in (0, .5, 1, 1.5, 2))
