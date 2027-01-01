# Symbolkatalog

Geplante und vorhandene Symbole mit Abmessungen und Anschlusspunkten. Alle Koordinaten in px, bezogen auf die linke obere Ecke des Bildes.

Status: Das Repository enthält die Symbole unter `symbole/` (nur SVG, Schrift als Pfad). Übersichtsgrafiken mit Hinweisen: [uebersicht/](uebersicht/). Die Tabellen beschreiben die Vorgaben. Das Volumenstromregler-Rund-Set heißt `Volumenstromregler_rund_*`, liegende Schichtspeicher `Schichtspeicher_*_liegend`.

## Allgemein

Fachübergreifende Symbole (Wasser, Luft, Strom) unter `symbole/allgemein/flusspfeile/` und `symbole/allgemein/trennung/`.

### Flusspfeile

24 × 14 (waagerecht), 14 × 24 (senkrecht), passend zu 12-px-Rohren; auch auf Luftkanälen und Stromleitungen einsetzbar. Position: Leitungsmitte − 7.

Variante `_an` (z. B. `Flusspfeil_rechts_an`), gleiche Größe: drei helle Punkte laufen in Flussrichtung durch den Pfeil (SMIL, 1,2 s). Ohne Animation normaler Pfeil. Für „fließt“ / „steht“ per `image`-Binding zwischen `Flusspfeil_rechts.svg` und `…_an.svg` umschalten, z. B. gekoppelt an den Pumpen- oder Ventilatorbetrieb.

### Flusspfeile mit Bogen (90°)

- 24 × 24, gleiche Schaft- und Spitzenbreite wie die geraden Flusspfeile, Bogen außen r = 7, innen r = 3.
- `Flusspfeil_Knick_<vorher>_<nachher>`: erst die Flussrichtung vor dem Bogen, dann danach, z. B. `Flusspfeil_Knick_rechts_unten` (fließt nach rechts, biegt nach unten ab). Acht Richtungen: `rechts_unten`, `rechts_oben`, `links_unten`, `links_oben`, `unten_rechts`, `unten_links`, `oben_rechts`, `oben_links`.
- Position: Schnittpunkt der Rohrachsen im Bild – (17, 7): `rechts_unten`, `oben_links`; (17, 17): `rechts_oben`, `unten_links`; (7, 7): `links_unten`, `oben_rechts`; (7, 17): `links_oben`, `unten_rechts`.
- Variante `_an` wie bei den geraden Pfeilen: helle Punkte laufen um den Bogen bis in die Spitze (SMIL, 1,4 s).

### Flusspfeile diagonal (45°)

- `Flusspfeil_diagonal_{rechts_oben,rechts_unten,links_unten,links_oben}`: gerader Flusspfeil für diagonale Leitungen, derselbe Pfeil wie `Flusspfeil_rechts`, um 45° gedreht. Richtung = Flussrichtung.
- 24 × 24, Pfeilmitte im Bildmittelpunkt (12, 12): mit der Mitte auf die Rohrachse setzen (Position: Achspunkt − 12).
- Variante `_an` wie bei den geraden Pfeilen: helle Punkte laufen in Flussrichtung durch den Pfeil (SMIL, 1,2 s). Erzeugt mit `tools/flusspfeile_diagonal.py`.

### Trennung / Durchführung (Decke, Wand)

- Schraffiertes Band (zwei Randlinien, Schraffur 45°), 16 px stark, Hintergrund transparent – Leitungen werden darübergelegt.
- `Trennung_<Länge>_{waagerecht,senkrecht}` mit Länge 60, 120, 180, 240, 300 px (waagerecht L × 16, senkrecht 16 × L).
- Ohne Zusatz hell (`#C8C8D0`, für dunkle Hintergründe), `_dunkel` (`#555555`, für helle Hintergründe).
- Nicht verzerrt skalieren: passende Länge wählen, damit die Schraffur gleichmäßig bleibt.

### Aufstellplatten (`symbole/allgemein/aufstellung/`)

3D-angedeutete Aufstellflächen, die in Px unter stehende Geräte gelegt werden (Pufferspeicher, Schichtspeicher, Kessel …). Alle 180 × 30, transparenter Hintergrund, Kontur `#5A5A5A` wie die Speicher, ohne `clipPath`.

| Symbol | Darstellung |
|---|---|
| `Aufstellplatte_Beton` | Rechteckiger Betonsockel: helle Oberseite in Perspektive, dunklere Vorderkante |
| `Aufstellplatte_rund` | Rundes Podest: ovale Oberseite, zylindrischer Mantel, passt zu runden Speichern |
| `Aufstellplatte_Stahl` | Flache Stahlplatte mit zwei Schraubenköpfen und weichem Kontaktschatten |

- Aufstellpunkt: Die Füße stehen bei y = 9 (Mitte der Oberseite).
- Platzierung unter einem 144 px breiten Speicher (z. B. `Pufferspeicher_WT_stehend`): Platte bei x = x<sub>Speicher</sub> − 18, y = y<sub>Speicher</sub> + 336 − 9 (Fußunterkante des Speichers bei y = 336). Die Platte liegt in Px **unter** dem Speicher (zuerst einfügen).
- Erzeugt mit `tools/aufstellplatten.py`.

### Bereiche (`symbole/allgemein/bereiche/`)

Zum optischen Gliedern einer Px-Seite, z. B. Bereich Wärmepumpe | Bereich Puffer. Halbtransparent, damit sie auf dem bisherigen grauen und auf hellen Hintergründen funktionieren. Nicht zu verwechseln mit `Trennung_*` (Wand-/Deckendurchführung).

**Trennlinien** `Trennlinie_<Design>_<Länge>_{waagerecht,senkrecht}`: Längen 120, 240, 360, 480, 600; 8 px stark (waagerecht L × 8, senkrecht 8 × L), Linie mittig. Hinter die Symbole legen. Wegen der Strich- und Punktmuster passende Länge wählen statt verzerrt zu skalieren.

| Design | Darstellung |
|---|---|
| `Rille` | dunkle und helle 1-px-Linie übereinander, wirkt eingeprägt |
| `RilleVerlauf` | wie `Rille`, an den Enden weich auslaufend |
| `VerlaufHell` | weiße Linie (75 %), Enden weich |
| `VerlaufDunkel` | graue Linie (50 %), Enden weich |
| `gestrichelt` | grau (50 %), Strich 8 / Lücke 5 |
| `punktiert` | runde Punkte im Abstand 7 |
| `Doppel` | zwei feine graue Linien |
| `Band` | heller, weicher Streifen mit feiner Mittellinie |

**Bereichsflächen** `Bereich_{hell,dunkel,Kopfzeile}_<B>x<H>`: 240x240, 300x400, 400x300, 400x600, 600x400, 800x500; Ecken r = 10. Als unterste Ebene hinter ein Anlagenteil legen.

| Art | Darstellung |
|---|---|
| `hell` | Weiß 22 %, heller Rand; hebt den Bereich auf dem grauen Hintergrund leicht an |
| `dunkel` | Schwarz 7 % mit heller Innenkante; wirkt eingelassen |
| `Kopfzeile` | Weiß 55 %, Rand `#B9BFC6`, oben 30 px abgesetzter Streifen für ein Titel-Label (z. B. „Wärmepumpe“); gedacht für den hellen Seitenhintergrund |

**Seitenhintergrund** `Hintergrund_hell_1920x1080`: ruhiger Verlauf `#EEF0F2` → `#DDE1E5` (senkrecht), frei skalierbar (`preserveAspectRatio="none"`). Alternativ dieselben Farben direkt als Hintergrund der Px-Seite setzen.

**Übersichts- und Legendenseiten** (Bausteine ohne Text, Überschriften als Niagara-Label; erzeugt mit `tools/bereiche.py`):

- Variante Karten: `Hintergrund_hell_1920x1080` + `Titelband_dunkel_1920x54` (wie `Kopfzeile_dunkel`, frei skalierbar) + je Kategorie eine `Karte_Kopfzeile_<B>x<H>` (Breite 240/300, Höhe 300/400/500/600/800; Kopfstreifen 30 px für die Überschrift, Inhalt ab y = 40). Neue Kategorie = weitere Karte daneben oder darunter.
- Variante Rahmen: `Hintergrund_Rahmen_dunkel_<B>x<H>` (1920 × 1080, 1280 × 800, 1024 × 768; Titel oben im 50-px-Streifen, helle Arbeitsfläche ab x = 14, y = 50) + Kategorie-Reiter `Reiter_<farbe>_<B>` (28 px hoch, Breite 160/200/240; Farben gruen, blau, orange, rot, gelb, grau) + Spaltentrenner `Trennlinie_gestrichelt_<L>_senkrecht`.

**Raster für seitenverhältnistreu skalierende Displays** (z. B. LOYTEC LWEB/LVIS): Dort lässt sich eine Grafik nur proportional skalieren, Linienstärke, Eckenradius und Strichmuster wachsen mit. Darum das passende Format direkt aus den Untergruppen wählen:

- `trennlinien_<design>/Trennlinie_<Design>_<Länge>_{waagerecht,senkrecht}` (Ordner klein geschrieben, z. B. `trennlinien_rilleverlauf/`): alle 8 Designs in den Längen 40 … 1200 in 40er-Schritten sowie 1280, 1440, 1600, 1920; weiterhin 8 px stark.
- `flaechen_hell/Bereich_hell_<B>x<H>`, `flaechen_dunkel/Bereich_dunkel_<B>x<H>`: Breite und Höhe je 100 … 600 in 50er-Schritten sowie 700, 800, 1000, 1200, alle Kombinationen (225 Formate je Art); Ecken r = 10, Rand 1,2 px.
- Die bisherigen Dateien direkt in `bereiche/` bleiben unverändert für bestehende Seiten erhalten; gleich große Dateien im Raster sind identisch.

- Erzeugt mit `tools/bereiche.py`.

### Kopfzeilen (`symbole/allgemein/kopfzeilen/`)

Hintergründe für die Kopfzeile einer Px-Seite, 1920 × 100, ohne Schrift. Texte, Werte und die Beschriftung der Legende-Taste kommen als Niagara-Labels darüber, die (transparenten) Logos auf die Logo-Felder. Die Außenwerte sind eigene Felder (`Kopfzeilenwert_…`), damit nur die vorhandenen Werte angelegt werden. Erzeugt mit `tools/kopfzeilen.py`.

| Kopfzeile | Logo-Felder (x, y, B, H) | Label-Bereiche (Vorschlag) | Legende-Taste |
|---|---|---|---|
| `Kopfzeile_hell` | Kunde 24, 18, 180, 64; Firma 1696, 10, 200, 52 | Kunde/Standort 224, 16, 660 × 34; Wertfelder ab x = 224, y = 60, Abstand 132; Trennstrich x = 900; Anlage 920, 18, 740 × 34; Unterzeile 920, 56, 740 × 24 | 1806, 68, 90 × 22 |
| `Kopfzeile_dunkel` | Kunde 24, 18, 180, 64; Firma 1590, 18, 200, 64 | Kunde klein 224, 14, 760 × 16; Anlage 224, 32, 760 × 32; Unterzeile 224, 64, 760 × 22; Wertfelder y = 21, rechtsbündig bis x = 1570, Abstand 108 | 1806, 38, 90 × 24 |
| `Kopfzeile_zweizeilig` | Kunde 24, 33, 180, 58; Firma 1590, 33, 200, 58 | Statuszeile y = 0 … 26 (Wertfelder y = 3, rechtsbündig bis x = 1896, Abstand 170); Kunde › Anlage 224, 36, 1340 × 30; Unterzeile 224, 66, 1340 × 22 | 1806, 50, 90 × 24 |

| Wertfeld | Größe | Label |
|---|---|---|
| `Kopfzeilenwert_{Temperatur,Feuchte,Luftdruck,CO2}_hell` | 124 × 22, weißer Chip mit Symbol links | Wert x = 24 … 120 |
| `Kopfzeilenwert_…_dunkel` | 100 × 58, dunkle Kachel, Symbol oben links | Bezeichnung y = 5 … 21 (ab x = 22), Wert y = 25 … 51 |
| `Kopfzeilenwert_…_zweizeilig` | 130 × 20, transparent, Symbol links | Bezeichnung und Wert ab x = 14 |

Symbole: Thermometer (Temperatur), blauer Tropfen (Feuchte), Druckanzeige (Luftdruck), zwei Blasen (CO₂).

Vollständige Beispiele mit erfundener Firma und Anlage (nur zur Veranschaulichung, PNG unter `docs/beispiele/`), jeweils auch mit nummerierter Erklärung (`…_erklaert.png`):

![Kopfzeile hell, erklärt](beispiele/Kopfzeile_hell_Beispiel_erklaert.png)
![Kopfzeile dunkel, erklärt](beispiele/Kopfzeile_dunkel_Beispiel_erklaert.png)
![Kopfzeile zweizeilig, erklärt](beispiele/Kopfzeile_zweizeilig_Beispiel_erklaert.png)

## Lüftung

| Symbol | Größe | Hinweise |
|---|---|---|
| Klimakonvektor (Kanalgerät, Draufsicht) (`Klimakonvektor_{richtung}_{aus,an,stoerung}`) | 160 × 90 (rechts/links), 90 × 160 (oben/unten) | Pfeil = Ausblasrichtung; Wärmetauscher, zwei Radialventilatoren, Ausblasgitter, Status-LED; ohne Anschlüsse. `_an`: Laufräder drehen, Luftpfeile laufen; `_stoerung`: Warndreieck und LED blinken. `Klimakonvektor_{richtung}` (ohne Zustand) bleibt aus Kompatibilität und entspricht `_aus`. Erzeugt mit `tools/klimakonvektor.py` |
| Gebläsekonvektor Truhe, Ansicht (`Geblaesekonvektor_Truhe[_{Heizen,Kuehlen}]_{0..10}[_animiert]`, `Geblaesekonvektor_Truhe_stoerung`) | 160 × 100, alle Dateien gleich groß | Wandtruhe im Stil des Klimakonvektors: Gehäuse, Ausblasgitter oben, Bedienfeld mit Status-LED; auf der Front ein kleiner Lüfter (Flügel wie Ventilator `Fluegel`) und ein Stufenbalken mit 10 Segmenten. Stufe 0: Lüfter und LED grau, keine Luftpfeile; ab 1 grün, erreichte Segmente grün, Luftpfeile über dem Gitter werden mit der Stufe länger (neutral grau, `Heizen` rot `#E0463C`, `Kuehlen` blau `#2F7FD8`). `_animiert`: Lüfter dreht, schneller mit jeder Stufe (3 s / Stufe je Umdrehung), Luftpfeile steigen auf; Stufe 0 bleibt still. `_stoerung`: grau, Warndreieck und LED blinken. Umschalten per Enum-Binding auf `image`. Erzeugt mit `tools/geblaesekonvektor.py` |
| Volumenstromregler rund (`Volumenstromregler_rund_{richtung}_{aus,an,stoerung}`) | 140 × 80 / 80 × 140 | Rohr mit Rundungsverlauf und grauen Flanschplatten, Klappe, Kompaktregler mit Status-LED; links/oben gespiegelt, damit der Regler oben bzw. rechts sitzt. `_an`: Klappe pendelt (regelt), Luftpfeile laufen; `_stoerung`: Warndreieck und LED blinken. Name ohne Zustand bleibt aus Kompatibilität und entspricht `_aus`. Erzeugt mit `tools/volumenstromregler.py` |
| Volumenstromregler eckig (`Volumenstromregler_eckig_{richtung}_{aus,an,stoerung}`) | 140 × 80 / 80 × 140 | Rechteckkanal mit grauen Flanschplatten, drei gegenläufige Lamellen, Kompaktregler mit Status-LED; Zustände wie rund |
| Deckenluftdurchlass rund (Hallen-Lochblech) | quadratisch | Kreis füllt die Bildfläche, ohne Stellhebel |
| WRG Kreuzstrom-Plattenwärmetauscher | 400 × 480 (im Schema ca. 331 × 399) | Kein Rahmen; Anschlüsse links/rechts bei y = 46,5 und y = 435,5, Kanalhöhe 24; Varianten mit/ohne Bypass |
| WRG mit Flanschen (`WRG_Platte_mit_Bypass_PlusMinus_Flansch`) | 400 × 480 | Wie oben, zusätzlich Flansch (6 × 34) an allen vier Anschlüssen ganz außen am Symbolrand; Kanäle enden am Flansch. Bestehender Kanal im Schema muss an der Flanschkante enden |
| Rotationswärmetauscher, Kanäle links/rechts (`WRG_Rotation_senkrecht_{aus,an,stoerung}`) | 80 × 400 | Rad von außen gesehen (Lauffläche), links leicht schräg die Stirnseite mit Speichen; Kanalachsen y = 60 (oben, Abluft/Fortluft) und y = 340 (unten, Außenluft/Zuluft), Kanäle 20 px setzen an der Gehäusekante x = 10 bzw. 70 an. Mittelsteg mit Nabe bei y = 200 |
| Rotationswärmetauscher, Kanäle oben/unten (`WRG_Rotation_waagerecht_{aus,an,stoerung}`) | 400 × 80 | Wie oben um 90° gedreht: Kanalachsen x = 60 und x = 340, Kanäle setzen an der Gehäusekante y = 10 bzw. 70 an |
| Rotationswärmetauscher, Vorderansicht (`WRG_Rotation_vorne_{aus,an,stoerung}`) | 180 × 180 | Rahmen, Rad mit acht Speichen, Kreuzsteg und Nabe; Gerätebild ohne Kanalanschluss |
| Klappe, ein Blatt, senkrecht/waagerecht (`lueftung/klappen/Klappe_klein_senkrecht_1_zu` bis `_5_auf`, `Klappe_klein_waagerecht_…`) | klein 30 × 60 / 60 × 30, groß 40 × 80 / 80 × 40 | Fünf Stellungen 1_zu, 2_25, 3_50, 4_75, 5_auf (Blattwinkel zur Kanalachse 90° / 67,5° / 45° / 22,5° / 0°); Kanal verläuft entlang der langen Seite; grau, Statusfarbe über Niagara. Abgeleitet von AC0531 und AC0532 (M, L); große Variante `Klappe_gross_senkrecht_…`, `Klappe_gross_waagerecht_…` |
| Klappe, drei Blätter, senkrecht/waagerecht (`Klappe_3blatt_klein_senkrecht_…`, `Klappe_3blatt_klein_waagerecht_…`, groß: `Klappe_3blatt_gross_…`) | klein 30 × 60 / 60 × 30, groß 40 × 80 / 80 × 40 | Drei Blätter, Blattlänge nimmt Richtung „auf“ ab. Abgeleitet von AC0511/AC0521 (senkrecht) und AC0512/AC0522 (waagerecht), M und L. Waagerechte Klappen kippen wie das Original AC0532 nach „\“, senkrechte nach „/“ |

Klappen: Blattwinkel zur Kanalachse, zu = quer, auf = längs. Die Klappen stammen aus der SBC-Icon-Galerie (Honeywell) und werden von `tools/klappen.py` erzeugt.

WRG-Luftwege: Außenluft oben links (grün) → Zuluft unten rechts (rot); Abluft oben rechts → Fortluft unten links (orange).

Rotationswärmetauscher: `_aus` Rad steht; `_an` Rad dreht (SMIL), Lamellen laufen perspektivisch über die Rundung, die Speichen der Stirnseite drehen mit, Pfeile zeigen die Drehrichtung; `_stoerung` Rad steht, rotes Warndreieck blinkt (1 Hz). Motor nicht eingezeichnet, dafür das M-Symbol daneben setzen. Erzeugt mit `tools/wrg_rotation.py`.

### Ventilatoren (`symbole/lueftung/ventilatoren/`)

- 60 × 60, aufgebaut wie die Pumpe: Kreis in Zustandsfarbe, statt des Dreiecks das Ventilatorzeichen (zwei Linien, die in Förderrichtung zusammenlaufen). Außenring und Linien immer grau `#808080`. Erzeugt mit `tools/ventilator.py`.
- `Ventilator_{richtung}_{zustand}`: Zustände und Animation wie bei der Pumpe (`_aus`, `_freigabe`, `_an`, `_an_punkte`, `_stoerung`); bei `_an` dreht der weiße Ring, helle Luftpfeile wandern zur engen Seite.
- `Ventilator_Fluegel_{richtung}_{zustand}`: statt des drehenden Rings ein angedeutetes Lüfterrad (drei helle Flügel), dreht bei `_an`; Luftpfeile und Punkte dunkel.
- Richtungen `oben`, `rechts`, `unten`, `links` (Förderrichtung, fest gedreht). Mittig auf die Kanalachse setzen.

### Filter (`symbole/lueftung/filter/`)

- `rechts`, `links`: 40 × 80 für waagerechte Kanäle, Kanalachse y = 40. `oben`, `unten`: 80 × 40 für senkrechte Kanäle, Kanalachse x = 40. Richtung = Strömungsrichtung. Erzeugt mit `tools/filter.py`.
- `Filter_<richtung>`: Luftfilter wie im bestehenden Anlagenbild, graues Gehäuse mit hellem Keil (Spitze in Strömungsrichtung); statisch.
- `Filter_Taschen_<richtung>`: Taschenfilter von vorn, Rahmen mit zwei Zellen übereinander, Stege zwischen den Taschen. Graue Staubteilchen fliegen von der Anströmseite heran und werden aufgefangen (SMIL).
- `_verschmutzt` (beide): Filterfläche bräunlich mit Schmutzflecken, Staub bleibt hängen, Filterfläche blinkt leicht gelb (`#E3B200`, 1 Hz wie Störung). Ohne Animation bleibt der verschmutzte Filter erkennbar.

### Kanalrauchmelder (`symbole/lueftung/rauchmelder/`)

- `Kanalrauchmelder_<lage>_<zustand>`: kompakt wie der Frostschutzwächter, eckige Plakette 24 × 24 in Zustandsfarbe mit festem grauem Rand, darin „RM“ (Pfad, dunkelgrau `#4D4D4D`); ein schlankes Messrohr führt zur Kanalmitte. Erzeugt mit `tools/kanalrauchmelder.py`.
- Alle Dateien 40 × 40, in jedem Zustand und jeder Lage gleich groß; Plakette und Rohr liegen je Lage immer an derselben Stelle. Lage = Seite des Kanals, auf der das Gerät sitzt: `oben` (Rohrende x = 20, y = 40), `unten` (x = 20, y = 0), `links` (x = 40, y = 20), `rechts` (x = 0, y = 20).

| Zustand | Suffix | Darstellung |
|---|---|---|
| Normal | `_normal` | hellgrau, „RM“, statisch |
| Luftstrom in Ordnung | `_luftstrom` | grün, „RM“, helle Punkte steigen im Messrohr zur Plakette |
| Wartung | `_wartung` | gelb, Füllung pulsiert weich (1,4 s), dunkles Warndreieck |
| Alarm | `_alarm` | rot, Füllung pulsiert schnell (0,6 s), statt „RM“ quellen graue Rauchballen auf, Alarmwellen blinken (2 Hz) |
| Störung | `_stoerung` | rot wie alle Störungen, Füllung pulsiert weich (1,4 s), rotes Warndreieck |

### Volumenstrommesser (`symbole/lueftung/volumenstrommesser/`)

- `Volumenstrommesser_<lage>_<zustand>`: aufgebaut wie der Kanalrauchmelder, aber mit rundem Kopf (d = 24): Füllung in Zustandsfarbe, fester grauer Rand, darin ein Zeigerinstrument; schlankes Messrohr mit Messöffnungen zur Kanalmitte. Erzeugt mit `tools/volumenstrommesser.py`.
- Alle Dateien 40 × 40, Kopf und Rohr je Lage immer an derselben Stelle. Lagen wie beim Kanalrauchmelder: `oben` (Rohrende x = 20, y = 40), `unten` (x = 20, y = 0), `links` (x = 40, y = 20), `rechts` (x = 0, y = 20).
- `_normal`: hellgrau, Zeiger steht. `_messung`: grün, Zeiger pendelt ruhig (weich, 6 s). `_stoerung`: rot, Füllung pulsiert weich (1,4 s), Warndreieck.

### Frostschutzwächter (`symbole/lueftung/frostschutz/`)

- `Frostschutzwaechter_{normal,frostgefahr}`: 68 × 80 zum Überlegen auf ein Heizregister (40 × 80). Die linken 40 px decken das Register ab; im Px mit derselben linken oberen Ecke wie das Register einsetzen. Hintergrund transparent. Erzeugt mit `tools/frostschutz.py`.
- Rechts oben außerhalb des Registers eine eckige Plakette (24 × 24, Zustandsfarbe, fester grauer Rand, weiße Schneeflocke), aus der das Kupfer-Kapillarrohr in runden Bögen über das Register läuft.
- `_normal`: grün, statisch. `_frostgefahr`: rot, Plakette pulsiert schnell (0,6 s), Schneeflocke dreht sich, Kapillarrohr vereist und pulsiert, Eiskristalle blitzen auf.

## Hydraulik

### Umschaltventil-Pfeile

- 40 × 40, quadratisch einsetzen; Knick auf den Kreuzungspunkt der Rohrachsen.
- Richtungen: `links-oben`, `rechts-oben`, `oben-links`, `oben-rechts`.
- Farben: `rot`, `blau`, `grau`.
- Vorlaufventil: heizen `links-oben_rot`, kühlen `rechts-oben_blau`. Rücklaufventil: heizen `oben-links_rot`, kühlen `oben-rechts_blau`.

### Schichtspeicher liegend (`Schichtspeicher_{Heizung,Kaelte}_liegend[_beschriftet]`)

- Heizung 800 × 160 (6 Zonen A–F), Kälte 800 × 136 (5 Zonen A–E), Zonenhöhe 24.
- Zonenmitte y = Oberkante + 20 + 24 × (Zone − 1).
- Varianten ohne und mit Beschriftung.

### Schichtspeicher stehend (`Schichtspeicher_{Heizung,Kaelte}_stehend`)

Beide 144 × 338, ohne Beschriftung, Tankkörper x = 2 … 142. Heizung 6 Zonen à 44 px, Kälte 5 Zonen à 52,8 px.

| Zone | Heizung (y) | Kälte (y) |
|---|---|---|
| A | 52 | 56 |
| B | 96 | 109 |
| C | 140 | 162 |
| D | 184 | 215 |
| E | 228 | 268 |
| F | 272 | – |

Farben Heizung (oben → unten): `#D7302B`, `#E8642C`, `#F29A38`, `#F5C542`, `#8DB8E3`, `#3D79C6`.
Farben Kälte (oben → unten): `#3A8C4E`, `#6DB07B`, `#A8D2B4`, `#7CA6DE`, `#2E6BC2`.

### Schichtspeicher in 3D, Schichten auseinandergezogen (`Schichtspeicher_Schichten_{leer,halb,voll}`)

- 128 × 234, im Stil der geöffneten Wärmepumpe: Deckel, vier getrennte Schichten und Fußplatte, ohne Anschlüsse und ohne Beschriftung.
- Ladezustand über die Farbe: `_leer` blau, `_halb` oben rot und unten blau, `_voll` rot mit lauwarmer unterster Schicht. Alle gleich groß, per `image`-Binding austauschbar.
- Statisch. Gedacht für kleine Displays (z. B. Loytec), die Temperaturen stehen als Labels daneben. Schichtmitte am Rand bei y = 49, 89, 129, 169.
- Erzeugt mit `tools/schichtspeicher_3d.py`.

### Heizkessel mit Brenner (neutral)

- Seitenansicht 240 × 143, Brenner links oder rechts. Flansch-Oberkante y = 5.
  - Brenner links: Vorlauf x = 130, Rücklauf x = 170.
  - Brenner rechts: Vorlauf x = 110, Rücklauf x = 70.
- Vorderansicht 140 × 143: Vorlauf x = 42, Rücklauf x = 98, Abgas mittig dahinter.

### Gastherme (Wandgerät)

Wandhängende Gastherme, Vorderansicht, neutral gezeichnet, ohne Logos. Abgasstutzen oben mittig, drei Anschlüsse als angedeutete Flansche an der Unterkante. Zwei Darstellungen mit gleicher Größe und gleichen Anschlusspunkten:

- `Gastherme_vorne_*`: geschlossenes Gehäuse mit Schauglas (Brenner) und Bedienfeld.
- `Gastherme_Schnitt_vorne_*`: offenes Gehäuse mit Ausdehnungsgefäß, Wärmetauscher (Rohrwendel, Brennkammer), Gebläse, Gasventil und Leitungen innen.

| Symbol | Größe | Anschlusspunkte (x; y = Unterkante) |
|---|---|---|
| `Gastherme_vorne_aus` | 120 × 166 | VL 30, Gas 60, RL 90; y = 166 |
| `Gastherme_Schnitt_vorne_aus` | 120 × 166 | VL 30, Gas 60, RL 90; y = 166 |

| Zustand | Suffix | Darstellung |
|---|---|---|
| aus | `_aus` | Brenner aus, Status-LED grau |
| Betrieb | `_an` | Flammen flackern, Brennkammer glüht, im Schnitt dreht das Gebläse; Status-LED grün (SMIL) |
| Störung | `_stoerung` | rotes Warndreieck und rote Status-LED blinken (1 Hz) |

Flanschfarben: VL `#D7302B`, Gas `#F2C230`, RL `#2E6BC2`. Erzeugt mit `tools/gastherme.py`.

### Brennerflamme (animiert, zum Überlegen)

- `Brenner_Flamme_{links,rechts}_{1..5}_animiert`: 114 × 68, transparent, ohne Kessel. Alle zehn Dateien haben dieselbe Größe und dieselbe Wurzelposition, damit Niagara beim Umschalten nichts verschiebt.
- Fünf Flammenlängen (26, 46, 66, 86, 106 px ab Kesseltür) für Leistungsstufen; mit wachsender Länge wird die Flamme auch breiter.
- Stufe 0 / Brenner aus: `Brenner_Flamme_{links,rechts}_0` (und gleichlautend `_0_animiert`), leeres transparentes SVG in derselben Größe 114 × 68. So kann das Bild per Binding auf die Stufe 0 … 5 umschalten, ohne es auszublenden.
- Aufbau aus fünf Schichten (rot, orange, gelb, hell, blauer Ansatz), Umriss flackert per SMIL (`animate d`); nur Verläufe und Deckkraft, keine Filter.
- `links`: Flamme zeigt nach rechts, über `Kessel_Brenner_links` legen; `rechts`: Flamme zeigt nach links, über `Kessel_Brenner_rechts`.
- Position relativ zur linken oberen Ecke des Kessel-Symbols (240 × 143): `links` bei x = 78, y = 52; `rechts` bei x = 48, y = 52. Die Flammenwurzel liegt dann an der Kesseltür (x = 82 bzw. 158) auf Brennerhöhe (y = 86).
- Statische Variante ohne Zusatz, `Brenner_Flamme_{links,rechts}_{1..5}` (gleiche Größe, ohne Animation), wenn SMIL nicht dargestellt wird oder Ruhe gewünscht ist.
- Erzeugt mit `tools/flamme.py`.

### Brennerrauch (animiert, zum Überlegen)

- `Brenner_Rauch_animiert`: 64 × 96, transparent, ein Symbol für beide Kessel. Sechs weiche graue Rauchwolken steigen versetzt vom Abgasstutzen auf, wachsen, schwanken leicht und blenden aus (SMIL, keine Filter). Zusammen mit der Flamme bei „Brenner an“ einblenden.
- Statische Variante ohne Zusatz, `Brenner_Rauch` (gleiche Größe, Wolken über die Aufstiegshöhe verteilt).
- Brenner aus: `Brenner_Rauch_leer` (und gleichlautend `Brenner_Rauch_leer_animiert`), leeres transparentes SVG in derselben Größe 64 × 96. So kann ein Boolean-Binding zwischen `leer` und Rauch umschalten, ohne das Bild auszublenden.
- Position relativ zur linken oberen Ecke des Kessel-Symbols (240 × 143): `Kessel_Brenner_links` bei x = 180, y = −92; `Kessel_Brenner_rechts` bei x = −4, y = −92. Die Mündung liegt im Symbol bei (32, 92), der Rauch ragt über die Oberkante des Kessels hinaus.
- Erzeugt mit `tools/rauch.py`.

### Mehrleitermaschine (luftgekühlt, Monoblock)

Wärmepumpe/Kältemaschine mit mehreren Hydraulikkreisen, neutral gezeichnet, ohne Logos. Jedes Gerät hat immer beide Kreise: Heizen (Kondensatorseite) und Kühlen (Verdampferseite), jeweils mit Vorlauf (VL) und Rücklauf (RL). Die vier Anschlüsse sind nur als angedeutete Flansche an der Unterkante dargestellt, der Schaltschrank sitzt auf der Anschlussseite. „links/rechts“ bezeichnet die Anschlussseite.

| Symbol | Größe | Anschlusspunkte (x; y = Unterkante) |
|---|---|---|
| `Mehrleitermaschine_Seite_links` | 260 × 172 | Heizen VL 18, RL 38; Kühlen VL 66, RL 86; y = 172 |
| `Mehrleitermaschine_Seite_rechts` | 260 × 172 | Heizen VL 242, RL 222; Kühlen VL 194, RL 174; y = 172 |
| `Mehrleitermaschine_Draufsicht_links` | 260 × 124 | Heizen VL 14, RL 32; Kühlen VL 58, RL 76; y = 124 |
| `Mehrleitermaschine_Draufsicht_rechts` | 260 × 124 | Heizen VL 246, RL 228; Kühlen VL 202, RL 184; y = 124 |

Flanschfarben: Heizen VL `#D7302B`, RL `#F29A38`; Kühlen VL `#2E6BC2`, RL `#7CA6DE`. Die Bezeichnung der Kreise erfolgt über Labels, z. B. `WP01-H`, `WP01-K` (siehe Anlagenkennzeichnung im Styleguide).

### Luft/Wasser-Wärmepumpe (Außengerät, Monoblock)

Kompaktes Außengerät mit einem Ventilator, Vorderansicht, neutral gezeichnet, ohne Logos. Ein Hydraulikkreis mit Vorlauf und Rücklauf als angedeutete Flansche an der Unterkante; Serviceklappe auf der Anschlussseite. „links/rechts“ bezeichnet die Anschlussseite.

| Symbol | Größe | Anschlusspunkte (x; y = Unterkante) |
|---|---|---|
| `Waermepumpe_Luft_Wasser_links_aus` | 180 × 168 | VL 20, RL 40; y = 168 |
| `Waermepumpe_Luft_Wasser_rechts_aus` | 180 × 168 | VL 160, RL 140; y = 168 |

Zustandsvarianten, jeweils für `links` und `rechts`, gleiche Größe und Anschlusspunkte:

| Zustand | Suffix | Darstellung |
|---|---|---|
| aus | `_aus` | Lüfter steht |
| Betrieb | `_an` | Lüfter dreht, Windlinien wandern von der Mitte nach außen; animiert per SMIL (läuft in 4.15 in Workbench und Browser) |
| Störung | `_stoerung` | Lüfter steht, rotes Warndreieck mit Ausrufezeichen und rote Status-LED blinken (1 Hz) |
| Abtaubetrieb | `_abtau` | Lüfter steht, Reif auf dem Lüfter, Schneeflocke, Schmelzwassertropfen, blaue Status-LED pulsiert |

Bei `_stoerung` und `_abtau` zeigt auch das Standbild (ohne Animation) den Zustand eindeutig. Zustandswechsel: `image` per Binding auf die passende Datei umschalten, nicht über `animate` (siehe NIAGARA.md).

Flanschfarben: VL `#D7302B`, RL `#F29A38`. Reversibles Gerät mit einem Kreis neutral benennen, z. B. `WP01-SEK` (siehe Anlagenkennzeichnung im Styleguide).

#### Geöffnet, leicht in 3D (für kleine Displays)

- `Waermepumpe_Luft_Wasser_geoeffnet_{aus,freigabe,an,stoerung,abtau}`: 189 × 189, schräg von vorn ohne Frontblende: Verdampfer (hellblau), davor der Lüfter, rechts der Verdichter.
- Zustand über die Lüfterfläche: `_aus` neutral, `_freigabe` gelb, `_an` grün mit weißen Flügeln, `_stoerung` rot mit Warndreieck, `_abtau` blau mit Schneeflocke und Schmelzwassertropfen. Alle gleich groß, per `image`-Binding austauschbar.
- Statisch und ohne Anschlüsse. Gedacht für kleine Displays (z. B. Loytec), die Werte stehen als Labels daneben. Bis etwa 50 px Breite erkennbar.
- Erzeugt mit `tools/waermepumpe_geoeffnet.py`.

### Absperrklappe Wasser

- Waagerecht: mit Antrieb 50 × 65, ohne Antrieb 50 × 30, Rohrachse y = 15 (`Absperrklappe[_ohneAntrieb]_waagerecht_<Stellung>`).
- Senkrecht: mit Antrieb 65 × 50, ohne Antrieb 30 × 50, Rohrachse x = 15, Antrieb rechts (`Absperrklappe[_ohneAntrieb]_senkrecht_<Stellung>`).
- Stellungen: `neutral` (Scheibe schräg, grau), `auf` (waagerecht, grün `#2EAA3A`), `zu` (senkrecht, rot `#E0302A`).
- Endlagen-Marker 16 × 16: `Endlage_auf` (grün, waagerechter Strich), `Endlage_zu` (rot, senkrechter Strich).

### Energieventil

- 80 × 65 (rechts/links), 65 × 80 (oben/unten), Rohrachse 15.
- Ultraschall-Durchflusssensor stromaufwärts vor dem 2-Wege-Ventil, Antrieb unten bzw. rechts.
- Temperaturfühler als eigene Symbole.

### Durchgangs- und Dreiwegeventil mit Motor (`symbole/hydraulik/armaturen/durchgangsventile/`, `…/dreiwegeventile/`)

- `Durchgangsventil_{Lage}_{Stufe}`: 30 × 40 (waagerecht) bzw. 40 × 30 (senkrecht).
- `Dreiwegeventil_{Lage}_AB_{Seite}_{Stufe}`: 30 × 46 bzw. 46 × 30. Abzweig B immer gegenüber dem Motor, `AB_{Seite}` = Lage des gemeinsamen Tors (`rechts`/`links` bzw. `unten`/`oben`).
- Rohrenden 1,3 px vom Rand, Rohrachse:

| Lage (Rohr, Motor) | Durchgangsventil | Dreiwegeventil |
|---|---|---|
| `waagerecht_oben` | y = 30,7 | y = 30,7, B unten bei x = 15 |
| `waagerecht_unten` | y = 9,3 | y = 15,3, B oben bei x = 15 |
| `senkrecht_links` | x = 30,7 | x = 30,7, B rechts bei y = 15 |
| `senkrecht_rechts` | x = 9,3 | x = 15,3, B links bei y = 15 |

- Die Stufe beginnt mit dem Ordinal von `symbolState` (HvacAnalogActuatorDriver), per `image`-Binding zuordnen:

| `symbolState` | Durchgangsventil | Dreiwegeventil |
|---|---|---|
| 0 | `_00_zu` | `_00_0` (B–AB offen, A geschlossen) |
| 1 … 9 | `_01_10` … `_09_90` | `_01_10` … `_09_90` (gegenläufig) |
| 10 | `_10_auf` | `_10_100` (A–AB offen, B geschlossen) |
| 11 | `_11_stoerung` | `_11_stoerung` |

- Stellung als grüner Ring um das M und als Füllung vom Rohrende zur Mitte. Beim Dreiwegeventil ist AB gleichbleibend hellgrün, weil dort immer die gemeinsame Menge fließt. Die Anzeige entspricht dem Hub, nicht der Durchflussmenge.
- Störung: Motorkreis rot und pulsierend mit Warndreieck, Ventilkörper grau (`animate="true"`).
- Das Dreiwegeventil gilt für Mischen (A + B nach AB) und Verteilen (AB nach A + B).
- Erzeugt mit `tools/ventile.py`.

#### Mit Fließanimation (`…/fluss_punkte/`, `…/fluss_pfeile/`)

- `Durchgangsventil_{Lage}_{Stufe}_Fluss_{Richtung}_{punkte,pfeile}`: Stufen `01_10` bis `10_auf`, Richtung `rechts`/`links` bzw. `unten`/`oben`.
- `Dreiwegeventil_{Lage}_AB_{Seite}_{Stufe}_{mischen,verteilen}_{punkte,pfeile}`: Stufen `00_0` bis `10_100`. `mischen` = A + B nach AB, `verteilen` = AB nach A + B.
- Größe, Rohrachse und Ventilkörper wie beim ruhenden Symbol, die Bilder lassen sich ohne Versatz austauschen.
- Ein Zeichen läuft in 6,4 s durchs Ventil. Durchgangsventil: je nach Öffnung 1 bis 4 Zeichen. Dreiwegeventil: immer 4, nach der Stellung auf A und B verteilt.
- `symbolState` meldet nur die Stellung. Das Fließbild deshalb nur zeigen, wenn wirklich etwas fließt (z. B. Pumpe läuft), sonst das ruhende Symbol. Für Störung und geschlossenes Durchgangsventil gibt es nur das ruhende Symbol.

### Zähler

Mit angedeutetem Rollenzählwerk (fünf Rollen, letzte rot).

- Wärmemengenzähler (rote Flamme), Kältemengenzähler (blaue Schneeflocke), Wasserzähler (blauer Tropfen): 60 × 65 waagerecht, 65 × 60 senkrecht, Rohrachse 15.
- Kombinierter Wärme-/Kältemengenzähler (`Waerme_Kaeltemengenzaehler_waagerecht` / `_senkrecht`): Flamme und Schneeflocke nebeneinander im Zählwerkkreis, gleiche Größe und Anschlüsse wie die Einzelzähler.
- Elektrozähler 50 × 60, Rollenzählwerk mit sechs Stellen oben, gelber Blitz unten.

#### Zähler mit Messrad oder Ultraschall (zusätzlich)

- `<Zaehler>_{Messrad,Ultraschall}_{waagerecht,senkrecht}_{aus,an}` für `Waermemengenzaehler` (rote Flamme), `Kaeltemengenzaehler` (blaue Schneeflocke), `Wasserzaehler` (blauer Tropfen) und `Gaszaehler` (gelbe Flamme). Gleiche Größe und Rohrachse wie die Zähler mit Rollenzählwerk: 60 × 65 waagerecht, 65 × 60 senkrecht, Rohrachse 15; runde Plakette mit dem Medium unter bzw. neben dem Rohr (bleibt aufrecht).
- `Messrad`: Gehäuse mit rundem Sichtfenster, darin ein Turbinenrad; `_an` Rad dreht ruhig (3 s).
- `Ultraschall`: zwei schräge Schallköpfe, V-förmiger Schallweg über den Rohrboden; `_an` Köpfe leuchten abwechselnd auf, Schallimpulse laufen den Weg entlang (1,6 s).
- `_aus`: steht. Umschalten bei Durchfluss per `image`-Binding. Erzeugt mit `tools/zaehler_messrad_ultraschall.py`.

### Heiz- und Kältekreis (`symbole/hydraulik/kreise/`)

- `{Heizkreis,Kaeltekreis}_{plastisch,flach}_{aus,an_punkte,an_verlauf,an_beides}`: Ring 70 × 70, Mitte transparent, graue Konturen innen und außen. Rohre setzen links und rechts auf halber Höhe (y = 35) an und gehören nicht zum Symbol. Alle Varianten gleich groß. Erzeugt mit `tools/heiz_kaeltekreis.py`.
- Ringfarben aus den Rohr- und Flanschfarben: Heizkreis Rot `#F04F46` (links, Vorlauf) → Blau `#4A86D4` (rechts, Rücklauf); Kältekreis Kälte-Vorlauf `#2E6BC2` → Kälte-Rücklauf `#7CA6DE`.
- Stil `plastisch` mit hellem Rohrprofil-Streifen und Lichtschimmer, `flach` nur Farbverlauf und Konturen.
- `_aus`: nicht aktiv, statisch. `_an_punkte`: drei helle Punkte kreisen ruhig (18 s). `_an_verlauf`: der Farbverlauf dreht sich langsam um den Ring (24 s). `_an_beides`: beides zusammen.
- Hinweis: `_an_verlauf` und `_an_beides` drehen den Ring als Gruppe (`transform`), nicht per animiertem `gradientTransform` – das zeigt Niagara nicht an. Kältekreis `_an_beides` in Niagara geprüft.

#### Heizkreis mit Heizkörper, leicht in 3D (für kleine Displays)

- `Heizkreis_Heizkoerper_{aus,freigabe,an,stoerung}`: 160 × 234, im Stil der geöffneten Wärmepumpe. Oben der Heizkörper (Rot → Blau), darunter im Vorlauf Pumpe und Dreiwegemischer mit Stellantrieb, im Rücklauf der Wärmemengenzähler.
- Zustand über die Pumpe: `_aus` neutral, `_freigabe` gelb, `_an` grün mit weißem Dreieck, `_stoerung` rot mit Warndreieck. Alle gleich groß, per `image`-Binding austauschbar.
- Statisch. Gedacht für kleine Displays (z. B. Loytec), die Werte stehen als Labels daneben. Der Zustand bleibt bis etwa 64 px Höhe erkennbar.
- Erzeugt mit `tools/heizkreis_heizkoerper.py`.

### Pumpe

- 40 × 40, Kreis mit Förderpfeil (Dreieck). Außenring und Dreieck immer grau `#808080`, nur die Füllung zeigt den Zustand. Erzeugt mit `tools/pumpe.py`.
- `Pumpe_{richtung}_{zustand}`, Richtungen `oben`, `rechts`, `unten`, `links` (Dreieck fest gedreht, Niagara dreht nicht).

| Zustand | Suffix | Darstellung |
|---|---|---|
| aus | `_aus` | grau (`#EDEDED` → `#A6A6A6`) |
| Freigabe | `_freigabe` | gelb (`#FFEB8F` → `#E3B200`), Füllung pulsiert weich (1,4 s), Ring bleibt fest |
| Betrieb | `_an` | grün (`#A8DC96` → `#3E9A3A`), drei lange Segmente drehen, Fließpfeile laufen im Dreieck Richtung Spitze |
| Betrieb, Fließpunkte | `_an_punkte` | wie `_an`, statt der Fließpfeile laufen drei helle Punkte in einer Spur zur Spitze (wie bei `Flusspfeil_*_an`) |
| Störung | `_stoerung` | rot (`#F5A3A0` → `#D7302B`), Füllung pulsiert weich (1,4 s), kleines Warndreieck mit „!“ in der Mitte |

Animation per SMIL. Ohne Animation bleibt die Zustandsfarbe (und bei Störung das Warndreieck) sichtbar. Zustandswechsel über `image`-Binding (siehe NIAGARA.md).

### Anschlüsse (`symbole/hydraulik/anschluesse/`)

Einzelne Flanschanschlüsse zum Anlegen an Geräte oder Leitungen, alle 24 × 24, Rohrbreite 12 px.

| Symbol | Darstellung |
|---|---|
| `Flansch_Geraet_<farbe>_<richtung>` | Geräteflansch wie an der Wärmepumpe: grauer Hals (6 × 5) an der Gerätekante, farbige Flanschplatte (16 × 6) |
| `Flansch_Platte_<achse>` | einzelne graue Flanschplatte (18 × 5) quer zur Rohrachse |
| `Flansch_Paar_<achse>` | zwei graue Flanschplatten mit Schrauben, Rohrverbindung in der Leitung |

- `<richtung>` = Seite, zu der das Rohr abgeht: `unten`, `oben`, `links`, `rechts`. Bei `unten` liegt die Gerätekante bei y = 5, das Rohr setzt mittig bei y = 16 an (x = 12); die anderen Richtungen sind um die Mitte (12, 12) gedreht.
- `<achse>` = Richtung der Rohrachse: `senkrecht` oder `waagerecht`. Die Rohrachse läuft durch die Mitte (12, 12); die Platten werden über das Rohr gelegt.
- Farben (`<farbe>`) wie die Flansche an Wärmepumpe und Mehrleitermaschine:

| Farbe | Wert | Verwendung |
|---|---|---|
| `rot` | `#D7302B` | Heizung Vorlauf |
| `orange` | `#F29A38` | Heizung Rücklauf |
| `blau` | `#2E6BC2` | Kälte Vorlauf |
| `hellblau` | `#7CA6DE` | Kälte Rücklauf |
| `gruen` | `#6BB33A` | Kaltwasser |
| `grau` | `#9A9A9A` | neutral |

- Grauteile `#8C8C8C`, Kontur `#6B6B6B` (1 px), bei den Fun-Flanschen gleich. Erzeugt mit `tools/flansche.py`.

## Elektro

### Wallbox mit Elektroauto (`symbole/elektro/ladestationen/`)

- `Wallbox_Elektroauto_{aus,freigabe,an,stoerung}`: 234 × 272, im Stil der geöffneten Wärmepumpe: Wallbox an der Wand, davor ein Elektroauto.
- Zustand über die runde Fläche mit dem Blitz: `_aus` frei (neutral, Kabel hängt an der Wallbox), `_freigabe` verbunden und ladebereit (gelb), `_an` lädt (grün, Blitz weiß), `_stoerung` rot mit Warndreieck. Außer bei `_aus` steckt das Kabel im Auto. Alle gleich groß, per `image`-Binding austauschbar.
- Statisch. Gedacht für kleine Displays (z. B. Loytec), Leistung und Energie stehen als Labels daneben.
- Erzeugt mit `tools/wallbox.py`.

### PV-Anlage auf dem Dach (`symbole/elektro/photovoltaik/PV_Anlage_Dach_{aus,an,stoerung}`)

- 245 × 195, im Stil der geöffneten Wärmepumpe: Hausdach mit drei Modulen, Wechselrichter an der Wand, ohne Anschlüsse und ohne Beschriftung.
- Zustand über Wechselrichter-Anzeige, Zellen und Sonne: `_aus` (keine Erzeugung) neutral mit dunklen Zellen, `_an` (Erzeugung) grün mit hellblauen Zellen und Sonne, `_stoerung` rot mit Warndreieck. Alle gleich groß, per `image`-Binding austauschbar.
- Statisch. Gedacht für kleine Displays (z. B. Loytec), die Werte stehen als Labels daneben. Oben links bleibt ohne Sonne frei.
- Erzeugt mit `tools/pv_anlage.py`.

### Batteriespeicher (`symbole/elektro/batteriespeicher/Batteriespeicher_Rundzelle_{000,025,050,075,100}`)

- 102 × 172, im Stil des Schichtspeichers: stehende Rundzelle mit Glasmantel, grüner Füllstand in fünf Stufen (Ladung in Prozent im Namen). Alle gleich groß, per `image`-Binding austauschbar.
- Vorschlag Grenzwerte: `_000` unter 12,5 %, `_025` bis 37,5 %, `_050` bis 62,5 %, `_075` bis 87,5 %, darüber `_100`.
- Statisch. Passt im selben Maßstab neben `PV_Anlage_Dach_*`, z. B. PV 128 × 102 und Batterie 53 × 90.
- Erzeugt mit `tools/batteriespeicher.py`.

### Strompreis (`symbole/elektro/strompreis/Strompreis_Anzeige_{guenstig,normal,teuer}`)

- 84 × 24, Hintergrund transparent: dünnes Farbband von „günstig“ bis „teuer“, der Zeiger steht auf dem aktiven Feld. Statisch, per `image`-Binding austauschbar.
- Gehört in den Kopf von `Radiotaste_Rahmen_4_Saftladen_ohne_Linie` bei x = 121 und y = 5. Preis als Label rechtsbündig bei x = 257, Schrift 12 px, Farbe `#2B2018`.
- Die Grenzen zwischen günstig, normal und teuer legt die Visualisierung fest, z. B. im Vergleich zum Tagesdurchschnitt.
- Erzeugt mit `tools/strompreis.py` (benötigt fonttools, Schrift Jost wie bei den Radiotasten).

## Anzeigen

### Reparaturschalter (`symbole/anzeigen/schalter/`)

- `Reparaturschalter_{ein,aus}`: eckige Plakette 24 × 24 (wie Kanalrauchmelder und Brandalarm), darin ein klassischer Hauptschalter mit gelbem Grund, rotem Drehgriff und den Markierungen „I“ und „0“. Beide Dateien gleich groß. Erzeugt mit `tools/reparaturschalter.py`.
- `_ein`: Griff senkrecht auf „I“, Plakette hellgrau, statisch. `_aus`: Griff waagerecht auf „0“, Plakette gelb und pulsiert weich (1,4 s), Vorhängeschloss unten links.

### LEDs (flache Version)

- 32 × 32 inkl. Lichtschein, LED selbst ca. 21 px.
- Zustände: `aus`, `gruen`, `rot`, `blau`, `gelb`.
- Ring dezent hellgrau, gleichmäßige Linsenfarbe, kleiner Glanzpunkt.
- Umschalten über Binding auf `image` eines einzigen Pictures.
- Variante `_animiert` (z. B. `LED_gruen_animiert`, nicht für `aus`): Glanzpunkt blitzt alle 4 s kurz auf (SMIL). Ohne Animation identisch mit der statischen LED.

### LEDs eckig

- 32 × 32 inkl. Lichtschein, Kachel 24 × 24 mit Eckenradius 6, Verlauf hell → Farbe → dunkel, Glanzstreifen oben, schwacher eckiger Farbschein.
- `LED_eckig_{gruen,rot,blau,gelb,aus}`, dazu `_animiert` für die farbigen (Glanzstreifen blitzt alle 4 s kurz auf).
- `aus` ohne Farbschein.

### Punkte (dezent blinkend)

- 12 × 12, kleiner Punkt mit Glanzlicht, z. B. vor Temperaturanzeigen.
- `Punkt_{gruen,blau,gelb,rot}_blinkend`: Füllung wechselt weich Grau `#9A9A9A` → Farbe → Grau (SMIL, 3,5 s). Ohne Animation grau.
- `Punkt_grau`: statisch, für „aus“.
- Farbe per Binding auf `image` umschalten.

### Betriebsart Normal / Leise (z. B. Wärmepumpe)

- 40 × 40, eigenständiges Symbol zum Danebenlegen (Zustand der Wärmepumpe bleibt davon getrennt).
- Vier Motive, je `_normal` und `_leise`, statisch und als `_animiert`:

| Motiv | Normal | Leise |
| --- | --- | --- |
| `Betriebsart_Lautsprecher` | drei grüne Schallbögen | ein kleiner blauer Bogen |
| `Betriebsart_Pegel` | vier grüne Pegelbalken | ein blauer Balken, Rest als Umriss |
| `Betriebsart_SonneMond` | Sonne (dreht langsam) | Mond mit schwebendem „Z“ (Nachtbetrieb) |
| `Betriebsart_Luefter` | Lüfter schnell, zwei Schallbögen | Lüfter langsam, ein blasser Bogen |

- Farben: Normal `#2ECC40`, Leise `#4A86D4`.
- Umschalten über Binding (Boolean oder Enum) auf `image` eines Pictures.

### Freigabe (`symbole/anzeigen/freigabe/`)

- 24 × 24, klein und unaufdringlich, statisch, zum Danebenlegen an Pumpen, Ventile, Erzeuger.
- Farben nach Styleguide „Zustandsfarben“: `_an` = Freigabe (gelb), `_aus` = keine Freigabe (grau).
- Fünf Varianten, je `_an` und `_aus`:

| Variante | Freigabe (`_an`) | keine Freigabe (`_aus`) |
| --- | --- | --- |
| `Freigabe_Haken` | runder Knopf mit weißem Haken | weißer Strich |
| `Freigabe_Schalter` | Kippschalter, Knopf rechts | Knopf links |
| `Freigabe_Schloss` | Schloss offen | Schloss zu |
| `Freigabe_Ein` | Ein-Symbol | Ein-Symbol grau |
| `Freigabe_Punkt` | Punkt mit Ring | Punkt mit Ring grau, am dezentesten |

- Für `Freigabe_Haken` und `Freigabe_Ein` zusätzlich `_an_gedrueckt` und `_aus_gedrueckt`, z. B. als Taster-Rückmeldung oder für den gedrückten Zustand eines Buttons: Verlauf umgedreht (oben dunkel), Schattenbogen innen oben, Zeichen auf 90 % verkleinert und 0,7 px tiefer. Farben wie `_an` bzw. `_aus`.
- Umschalten über Boolean-Binding auf `image`. Erzeugt mit `tools/freigabe.py`.

### Schaltpunkte (`symbole/anzeigen/schaltpunkte/`)

- Marken für den Einschalt- und den Ausschaltpunkt an Speicher- oder Kreisfühlern (z. B. Pufferspeicher T1 … T7), zum Danebenlegen an den Fühler.
- Alle Dateien 20 × 20, Marke mittig bei (10 | 10). Zu jeder Variante (und Richtung) gibt es `_leer`: gleich groß, ohne Inhalt, für Fühler, die gerade kein Schaltpunkt sind. So kann jeder Fühler ein eigenes Picture bekommen, das per Enum- oder Boolean-Binding auf `image` zwischen `_ein`, `_aus` und `_leer` umschaltet, ohne zu springen.
- Farben nach Styleguide „Zustandsfarben“ (ein = Betrieb grün, aus = grau), beim Pfeil die Farben der Umschaltpfeile.

| Variante | Einschaltpunkt (`_ein`) | Ausschaltpunkt (`_aus`) |
| --- | --- | --- |
| `Schaltpunkt_Plakette` | runde Plakette grün mit weißem Ein-Symbol, wie `Freigabe_Ein` | dasselbe grau |
| `Schaltpunkt_IO` | volle Fläche grün mit weißem Rand (Stil Endlage), weißes Normzeichen I | grau (`#808080`), weißes O |
| `Schaltpunkt_Punkt` | großer Fühlerpunkt grün mit Glanz und weißem Rand; direkt auf den Fühlerpunkt legen | dasselbe grau; am dezentesten |
| `Schaltpunkt_Pfeil_{rechts,links,oben,unten}` | Pfeil heizrot `#E0463C` mit weißem Halo, Spitze zeigt in Richtung (auf den Fühler) | neutral `#4D4D4D` |

- Statisch. Erzeugt mit `tools/schaltpunkt.py`.

### Brandalarm (`symbole/anzeigen/alarm/`)

- `Brandalarm_{normal,alarm}`: 40 × 24, eckige Plakette 24 × 24 (wie Kanalrauchmelder und Frostschutzwächter) mittig bei x = 8, links und rechts Platz für Alarmwellen. Beide Dateien gleich groß, Plakette immer an derselben Stelle.
- `_normal`: hellgrau, dunkelgraue Flamme als Umriss, statisch. `_alarm`: rot, Füllung pulsiert schnell (0,6 s), gefüllte Flamme flackert, Alarmwellen blinken (2 Hz).
- Umschalten über Boolean-Binding auf `image`. Erzeugt mit `tools/brandalarm.py`.

### Heizungs-Notschalter (`symbole/anzeigen/alarm/`)

- `Heizungsnotschalter_{normal,ausgeloest}`: aufgebaut wie der Brandalarm, 40 × 24, Plakette 24 × 24 mittig bei x = 8, links und rechts Platz für Alarmwellen. Beide Dateien gleich groß, Plakette immer an derselben Stelle.
- Motiv: Not-Aus-Pilztaster von vorn mit Schaltzeichen im Knopf (Zuleitung mit Drehpunkt, Schaltwippe, fester Gegenkontakt mit Zuleitung).
- `_normal`: hellgrau, Taster und Schaltzeichen als dunkelgrauer Umriss, Kontakt geschlossen, statisch. `_ausgeloest`: rot, Füllung pulsiert (0,6 s), Taster farbig (gelber Ring, roter Knopf, weißes Schaltzeichen, Kontakt offen), Alarmwellen blinken (2 Hz).
- Umschalten über Boolean-Binding auf `image`. Erzeugt mit `tools/heizungsnotschalter.py`.

### Rücklaufbegrenzung (`symbole/anzeigen/ruecklaufbegrenzung/`)

- Für einen Bool „Rücklaufbegrenzung aktiv“ (z. B. Vorlaufregelung, deren Ventilöffnung ein gegenläufiger Regler bei zu warmem Rücklauf nach oben begrenzt). Beide Teile zusammen lesen sich als „Rücklauf zu warm, darum Ventil gedeckelt“.
- `Ruecklaufbegrenzung_Fuehler_{links,rechts,oben,unten}_{aus,aktiv}`: Rücklauf-Temperaturfühler im Format der bestehenden Fühler, 35 × 20 bzw. 20 × 35, kurze graue Leitung (Lage = Anschlussseite), Kreis r = 8,4 mit „T“. `_aus` wie ein normaler Fühler (`#F2F2F2`, Kontur `#808080`, „T“ `#666666`). `_aktiv`: orange Füllung (`#FFD29A` → `#E8861E`, Rücklauf-Orange) pulsiert weich (1,4 s), Rand und Leitung bleiben grau, „T“ weiß.
- `Ruecklaufbegrenzung_Ventil_{aus,aktiv}`: 20 × 20, gleicher Kreis, darin ein Pfeil nach oben gegen einen Anschlag (Ventilhub oben begrenzt). Zum Danebenlegen am M-Antrieb oder Stellwert. `_aus` grau (oder per `visible` ausblenden), `_aktiv` orange, pulsiert wie der Fühler. Dazu `Ruecklaufbegrenzung_Ventil_leer`: leer und transparent, ebenfalls 20 × 20, für ein Boolean-Binding `leer`/`aktiv`, wenn im Normalzustand nichts zu sehen sein soll.
- Umschalten über Boolean-Binding auf `image`. Erzeugt mit `tools/ruecklaufbegrenzung.py`.

### Außenwerte (`symbole/anzeigen/aussenwerte/`)

- Kleine Symbole links vor den Wertfeldern für Außentemperatur (Thermometer) und Außenfeuchte (Tropfen). Statisch, ohne `clipPath`.
- 16 × 16 (passt in die Zeilenhöhe der Wertfelder), dieselbe Zeichnung zusätzlich als 20 × 20 mit Zusatz `_20`. Alle Varianten einer Größe gleich groß, Grafik an derselben Stelle.

| Stil | Dateien | Aussehen |
| --- | --- | --- |
| grau | `Aussentemperatur_grau`, `Aussenfeuchte_grau` | nur graue Konturen `#808080`, am unauffälligsten |
| flach | `Aussentemperatur_flach`, `Aussenfeuchte_flach` | Thermometer rot `#F04F46`, Tropfen blau `#4A86D4` |
| plastisch | `Aussentemperatur_plastisch`, `Aussenfeuchte_plastisch` | wie flach, mit Verlauf und Glanzlicht |
| zustandsabhängig | `Aussentemperatur_{frost,kalt,mild,warm,heiss}`, `Aussenfeuchte_{trocken,normal,feucht}` | Füllstand und Farbe nach Messwert |

- Vorschlag Grenzwerte: Frost < 0 °C, kalt 0–10 °C, mild 10–20 °C, warm 20–28 °C, heiß > 28 °C; trocken < 35 %rF, normal 35–70 %rF, feucht > 70 %rF. Umschalten über `image`-Binding mit Konverter (siehe NIAGARA.md). Erzeugt mit `tools/aussenwerte.py`.
- `Aussenwerte_Leiste_Elfenbein`, 544 × 28 (Leiste 540 × 24, rechts und unten 4 px Schlagschatten): eine Leiste für fünf Werte im Stil der Radios der 60er Jahre, passend zu Elfenbein, Gold und Braun. Statisch, ohne Text. Felder je 108 breit: Temperatur, relative Feuchte, absolute Feuchte, CO₂, Druck. Wert als Label rechtsbündig je Feld bei x = 28 … 99 (nächstes Feld + 108), Schrift 14 px, Farbe `#2B2018`. Als Seitenhintergrund passt Salbei `#B7C2A8`. Erzeugt mit `tools/aussenwerte_leiste.py`.

### Etagen (`symbole/anzeigen/etagen/`)

- `Etagen_Treppe`, 1024 × 600: Grafik für eine ganze Seite auf einem kleinen Display, im Stil der Radios der 60er Jahre passend zu den Radiotasten. Vier Elfenbeinrahmen (392 × 122) mit goldenem Schriftzug und leichtem Schlagschatten, versetzt an einer durchgehenden Treppe mit Handlauf. Hintergrund transparent, als Seitenfarbe passt Salbei `#B7C2A8`. Statisch, in Originalgröße bei x 0 / y 0 einsetzen.
- `Etagen_Sollwertfeld`, 84 × 26: helles Feld als Hintergrund für einen Sollwert, je Raum einmal über die Treppe legen.
- Raumnamen, Werte und Sollwerte kommen als Label bzw. Eingabefeld darüber. Positionen:

| Etage | Rahmen x / y | Raumname ab x | Temperatur rechtsbündig bis x | Feuchte rechtsbündig bis x | Sollwertfeld x | Sollwertfeld y je Raum |
| --- | --- | --- | --- | --- | --- | --- |
| Dachgeschoss | 618 / 72 | 634 | 817 | 895 | 909 | 112, 146 |
| Obergeschoss | 419 / 202 | 435 | 618 | 696 | 710 | 233, 262, 291 |
| Erdgeschoss | 218 / 331 | 234 | 417 | 495 | 509 | 362, 391 |
| Keller | 11 / 467 | 27 | 210 | 288 | 302 | 521 |

- Labels einer Zeile haben dieselbe Oberkante und Höhe (26) wie das Sollwertfeld, senkrecht mittig, Schrift 15 px: Raumname `#1E1A16`, Werte `#3B352D`, Sollwert fett `#5A3A1C`. Im Erdgeschoss ist unter den Räumen Platz für eine Zeile ohne Sollwert (y 420, Schrift 14 px), z. B. Lüfter.
- Als Hintergrund passt `Etagen_Huegel` aus `symbole/anzeigen/hintergrund/`.
- Oben rechts passt `Aussenwerte_Leiste_Elfenbein` (x 474 / y 10), unten rechts `Radiotaste_Rahmen_6_Tagedieb` (x 626 / y 467), oben links `Radio_Ueberschrift_Etagen` (x 10 / y 4). Erzeugt mit `tools/etagen_treppe.py` (benötigt fonttools, Schrift Yellowtail wie bei den Radiotasten).

### Fußzeile (`symbole/anzeigen/fusszeile/`)

- `Fusszeile_Elfenbein`, 452 × 28 (Leiste 448 × 24, rechts und unten 4 px Schlagschatten): Gegenstück zur `Aussenwerte_Leiste_Elfenbein` für die Fußzeile kleiner Displays. Statisch, Werte als Label darüber, 14 px, Farbe `#2B2018`, rechtsbündig.

| Feld | Bereich x | Wert endet bei x | Piktogramm |
| --- | --- | --- | --- |
| Quartal | 0 … 68 | 59 | Buchstabe Q |
| Kalenderwoche | 68 … 136 | 127 | Buchstaben KW |
| Tag im Jahr | 136 … 208 | 199 | Erde auf ihrer Bahn um die Sonne |
| Datum | 208 … 364 | 355 | Kalenderblatt |
| Uhrzeit | 364 … 448 | 439 | Uhr |

- Erzeugt mit `tools/fusszeile.py`.

### Hintergrund (`symbole/anzeigen/hintergrund/`)

- Hintergrundebenen, 1024 × 600, für Seiten kleiner Displays im Stil der 60er Jahre. Statisch, außerhalb der Formen transparent, Farben auf den Seitenhintergrund Salbei `#B7C2A8` abgestimmt. Bei x 0 / y 0 als unterste Ebene einsetzen.
- `Hintergrund_Sonne`: zarte Strahlen über die ganze Seite, unten eine kleine Sonne (Mitte x 470, Radius 86).
- `Hintergrund_Baender`: vier Streifen, zusammen 56 breit, senkrecht bei x 285 … 341, dann im Bogen waagerecht bei y 351 … 407 bis zum rechten Rand. Labels und Symbole neben die Streifen legen.
- `Etagen_Huegel`, 1024 × 600: drei grüne Hügelflächen (`#93A075`, `#84926A`, `#76855F`) rechts unten, sonst transparent. Optional, bei x 0 / y 0 zwischen Seitenhintergrund und `Etagen_Treppe` legen.
- Erzeugt mit `tools/hintergrund.py`.

### Raumliste (`symbole/anzeigen/raumliste/`)

- Kleine Symbole als Spaltenköpfe über den Wert- und Sollwertfeldern einer Raumliste. Nur Icon, ohne Text. Statisch.
- 16 × 16 (passt in die Zeilenhöhe der Wertfelder), dieselbe Zeichnung zusätzlich als 20 × 20 mit Zusatz `_20`. Kontur `#4F5A66` (etwas dunkler als sonst, damit sie auf farbigem Hintergrund trägt), Füllung weiß.

| Datei | Spalte | Aussehen |
| --- | --- | --- |
| `Raumliste_Raumtemperatur` | Raumtemperatur | Haus mit rotem Thermometer |
| `Raumliste_Ventil` | Ventilstellung | Ventil mit Antrieb |
| `Raumliste_Luefter` | Lüfter | Ventilator mit blauen Flügeln |
| `Raumliste_Sollwert` | Sollwert | Thermometer orange mit Soll-Pfeil |

- Erzeugt mit `tools/raumliste.py`.

### Türen und Fenster (`symbole/anzeigen/tueren_fenster/`)

- Kleine Zustandssymbole für Türen und Fenster, gleiche Machart wie die Außenwerte: 16 × 16, dieselbe Zeichnung zusätzlich als 20 × 20 mit Zusatz `_20`. Statisch, ohne `clipPath`, ohne Animation. `auf` und `zu` einer Art sind gleich groß und liegen an derselben Stelle.
- Dateien: `<Symbol>_{zu,auf}_{grau,flach,plastisch}[_20]`

| Symbol | zu | auf |
| --- | --- | --- |
| `Haustuer` | Türblatt mit Fenster und Griff | Türblatt aufgeschwenkt, heller Durchgang |
| `Schiebetuer` | zwei Glasflügel | ein Flügel hinter den anderen geschoben, heller Durchgang |
| `Fenster` | zwei Flügel, Fensterbank | rechter Flügel nach innen gedreht |
| `Dachfenster` | Klappfenster mit Griffleiste oben | oben angeschlagen, unten nach außen geklappt |

| Stil | Aussehen |
| --- | --- |
| grau | nur graue Konturen `#808080` |
| flach | Türblatt blau `#4AA8F0` (wie die Tür bei den Anwesenheits-Tasten), Glas hellblau, offener Durchgang hellgelb |
| plastisch | wie flach, mit Verläufen |

- Umschalten über `image`-Binding (Boolean: `true` = auf). Erzeugt mit `tools/tueren_fenster.py`.

## Bedienung

### Tableau (`symbole/bedienung/tableau/`)

Tasten und Wertfeld für Bedientableaus (Raumbedienung), hellgrau mit Schatten, Piktogramm in einem hellen Feld; Beschriftung als Pfad.

| Symbol | Größe | Darstellung |
|---|---|---|
| `Taste_<Funktion>_klein_{normal,gedrueckt}[_beschriftet]` | 152 × 76 | Piktogramm rechts, Beschriftung links |
| `Taste_<Funktion>_gross_{normal,gedrueckt}[_beschriftet]` | 152 × 160 | Piktogramm oben, Beschriftung unten |
| `Wertfeld_klein` | 152 × 44 | leeres Feld für einen Wert (Niagara-Label darüber) |

- Funktionen klein: `Dimmen20`, `Dimmen40`, `Dimmen60`, `Dimmen80`, `Dimmen100` (Balken), `JalousieAb`, `JalousieAuf`, `MultimediaEin`, `MultimediaAus`, `Leer`. Groß: `JalousieAb`, `JalousieAuf`, `LichtEin`, `LichtAus`, `Leer`.
- `_normal`: Taste oben, hell. `_gedrueckt`: Taste dunkler und um 2 px nach unten versetzt (Schatten bleibt), Piktogramm dunkler. Beide Zustände gleich groß; Umschalten per `image`-Binding beim Drücken.
- `_beschriftet`: zusätzlich mit Text (als Pfad), z. B. „20 %“, „AB“, „AUF“, „EIN“, „AUS“. `Leer` ohne Piktogramm und ohne beschriftete Variante.
- Anwesenheit (nur `_beschriftet`, klein und groß): `BisAbendsWeg` (Sonnenuntergang), `HeuteWeg` (offene Tür mit Pfeil), `TageWeg` (Koffer), `WiederZuhause` (Haus mit Herz). `_gedrueckt` steht hier für „aktiv“: klein grau mit grüner Leiste unter dem Text, groß ganz hellgrün. Bei `TageWeg` steht die Zahl nicht im SVG, sondern in einem leeren weißen Feld für ein Niagara-Label: klein x 12, y 13, 44 × 22 (y 15 gedrückt), groß x 14, y 112, 40 × 26 (y 114 gedrückt). Erzeugt mit `tools/anwesenheit.py` (benötigt fonttools, Arial fett oder Liberation Sans Bold).
- Betriebsarten-Dropdown: `Taste_Betriebsart_<NN>_<Betriebsart>_{normal,gedrueckt,kopf}`, 240 × 56, Piktogramm links in hellem Feld, Text einzeilig. `_gedrueckt` = ausgewählter Eintrag (hellgrün, 2 px tiefer), `_kopf` = geschlossenes Dropdown mit Trennstrich und Pfeil rechts. Betriebsarten siehe [Dropdown](#dropdown-symbolebedienungdropdown). Erzeugt mit `tools/betriebsarten.py`.

### Dropdown (`symbole/bedienung/dropdown/`)

Flache Einträge für Auswahllisten (z. B. Loytec-Display), 240 × 48: weiße Zeile mit grauem Rand, Piktogramm in einem Kreis links, Text Arial fett (als Pfad).

- `Dropdown_Betriebsart_<NN>_<Betriebsart>_{normal,ausgewaehlt,kopf}`: `ausgewaehlt` blau (`#2C84DE`) mit weißer Schrift, `kopf` mit Trennstrich und blauem Pfeil rechts (geschlossenes Dropdown, zeigt die aktuelle Betriebsart).
- Die Nummer gibt die Reihenfolge in der Auswahl vor, damit die Dateien sortiert in der richtigen Reihenfolge stehen: `01_Automatik` (A mit Kreispfeilen), `02_BisAbendsWeg` (Sonnenuntergang), `03_HeuteWeg` (offene Tür), `04_WochenendeWeg` (Text „WE weg“, Kalender mit markiertem Sa/So), `05_2TageWeg`, `06_5TageWeg`, `07_7TageWeg`, `08_14TageWeg` (Koffer mit Zahl), `09_Sommerbetrieb` (Text „Sommer“, Sonne und durchgestrichene Flamme). Die Zahl steht hier fest im SVG.
- Dieselben Betriebsarten gibt es als Tableau-Zeile (`symbole/bedienung/tableau/Taste_Betriebsart_*`) und als Fun-Button (`symbole/fun/navigation/Fun_Button_Betriebsart_*`). Erzeugt mit `tools/betriebsarten.py` (benötigt fonttools).

### Radiotasten (`symbole/bedienung/radiotasten/`)

Drucktasten im Stil der Radios der 60er Jahre für kleine Displays (z. B. Loytec), gebürstetes Metall, statisch.

- `Radiotaste_{Aus,PV,MinPV,Jetzt}_{normal,gedrueckt}`: 60 × 78, Lademodus der Wallbox, Beschriftung „aus“, „PV“, „min.PV“, „jetzt“ mit Piktogramm. `_gedrueckt` (= aktiv): Taste sitzt tiefer, der Streifen oben leuchtet grün. Beide gleich groß, per `image`-Binding austauschbar.
- `Radiotaste_Betriebsart_<NN>_<Betriebsart>_{normal,gedrueckt}`: 60 × 78, sechs Betriebsarten des Zeitprogramms, Nummern und Namen wie beim [Dropdown](#dropdown-symbolebedienungdropdown). Beschriftung „auto“, „bis abends“, „heute weg“, „WE weg“, „2 Tage“ (mit Koffer) und „Sommer“.
- `Radiotaste_Leer_{normal,gedrueckt}`: ohne Piktogramm und Text, für eigene Beschriftung per Niagara-Label.
- Rahmen mit goldenem Schriftzug wie der Gerätename am Radio:
  - `Radiotaste_Rahmen_4_{Saftladen,Wallbox}`: 272 × 132 (Rahmen 268 × 128, rechts und unten 4 px Schlagschatten), vier Tasten, `Radiotaste_Rahmen_4` ohne Schriftzug
  - `Radiotaste_Rahmen_4_Saftladen_ohne_Linie`: wie oben, ohne goldene Linie im Kopf, dort ist Platz für die [Strompreis-Anzeige](#strompreis-symboleelektrostrompreisstrompreis_anzeige_guenstignormalteuer)
  - `Radiotaste_Rahmen_6_{Tagedieb,Zeitprogramm}`: 392 × 132 (Rahmen 388 × 128, Schlagschatten wie oben), sechs Tasten in einer Reihe
- Die Tasten liegen über dem Rahmen, die erste bei x = 14 und y = 36, jede weitere 60 px rechts. Sie stoßen lückenlos aneinander.
- `Radio_Ueberschrift_{Uebersicht,Waermepumpe,Heizung,Pufferspeicher,PV_Anlage,PV_Vorhersage,Etagen}`: Überschrift im selben Stil, goldener Schriftzug mit kurzer Zierleiste (64 px), Hintergrund transparent. Einheitlich 42 px hoch mit gleicher Grundlinie, Breite nach Text, damit die Schrift mit `scale=fitRatio` bei gleicher Höhe überall gleich groß ist. Weitere Begriffe in der Liste `UEBERSCHRIFTEN` ergänzen.
- Schriften (Google Fonts, als Pfad): Tasten Jost, Strichstärke 600 (SIL Open Font License), Schriftzüge Yellowtail (Apache License 2.0). Erzeugt mit `tools/radiotasten.py` (benötigt fonttools). Weitere Tasten in der Liste `TASTEN`, weitere Rahmenbreiten und Schriftzüge in `RAHMEN` ergänzen.

## Fun

Verspielte Cartoon-Symbole unter `symbole/fun/` (Gruppen wie in der Hauptstruktur: `anzeigen/`, `hydraulik/pumpen/`, `hydraulik/speicher/`, `navigation/`), 48 × 48, dunkelbraune Kontur `#3B2412`, animiert per SMIL. Zum Danebenstellen von Messwerten.

**Zeichensatz Fun:** Beschriftungen im Fun-Stil (Buttons, Monatsleiste) verwenden **Chewy** (Google Fonts, Apache License 2.0, [github.com/google/fonts/tree/main/apache/chewy](https://github.com/google/fonts/tree/main/apache/chewy)).

- Darstellung wie auf den Buttons: helle Füllung `#fffbe6`, darunter dieselbe Form als braune Kontur `#2b1600` (Buttons 5 px, Monatsleiste 4 px), `stroke-linejoin="round"`.
- Immer als Pfad, nie als `<text>`. Umwandeln mit fonttools wie in `tools/monatsleiste.py`; die Schriftdatei wird nicht eingecheckt (Download nach `tools/.schriften/`).
- Bei den Buttons wurde die Schrift nachträglich durch Vergleich der Buchstabenformen bestimmt; „Räume“ ist dort aus Buchstaben der anderen Buttons zusammengesetzt.

| Symbol | Dateien | Vorschlag Umschaltung |
|---|---|---|
| Außentemperatur | `Fun_Thermometer_kalt` (zittert, Schal), `_mild` (lächelt), `_warm` (Sonnenbrille, schwitzt) | kalt < 5 °C, mild 5–25 °C, warm > 25 °C |
| Außenfeuchte | `Fun_Tropfen_trocken` (durstig), `_normal` (hüpft), `_nass` (Schnorchel) | trocken < 35 %RH, normal 35–70 %RH, nass > 70 %RH |
| Außen-CO₂ | `Fun_CO2_Blase` (Schrift als Pfad) | – |
| Pufferspeicher | `Fun_Pufferspeicher_WT_stehend` (Cartoon-Variante von `hydraulik/speicher/Pufferspeicher_WT_stehend`, liegt in `fun/hydraulik/speicher/`, gleiche Größe) | – |

Umschalten über `image`-Binding mit Konverter (siehe NIAGARA.md).

### Fun-Datum und Uhrzeit (`symbole/fun/anzeigen/`)

Passend zu den Ausgängen des Niagara-Bausteins `date-time-info` (Modul `niagara-modules`, `utils/date-time-info`). 48 × 48 wie die übrigen Fun-Anzeigen, alle Varianten einer Familie deckungsgleich. Erzeugt mit `tools/fun_datum_zeit.py`.

| Symbol | Dateien | Umschaltung (Ausgang von `date-time-info`) |
|---|---|---|
| Tageszeit | `Fun_Sonne_tag` (lacht, Strahlen drehen), `Fun_Sonne_daemmerung` (guckt über den Horizont, Sterne), `Fun_Mond_nacht` (schläft, Z steigen auf) | `isDay` → tag; sonst `isCivilTwilight` → daemmerung; sonst nacht |
| Sonnenaufgang | `Fun_Sonnenaufgang` (halbe Sonne wach, Pfeil steigt) | fest vor `sunrise` |
| Sonnenuntergang | `Fun_Sonnenuntergang` (halbe Sonne müde, Pfeil sinkt) | fest vor `sunset` |
| Wochentag | `Fun_Kalender_werktag` (liest, Stift tippt), `Fun_Kalender_wochenende` (Sonnenbrille, Konfetti) | `isWeekend` |
| Zeitumstellung | `Fun_Wecker_sommerzeit` (Sonnen-Plakette, klingelt), `Fun_Wecker_winterzeit` (Schneeflocken-Plakette, bibbert) | `isDaylightSaving` |
| Jahreszeit | `Fun_Jahreszeit_{fruehling,sommer,herbst,winter}` (Baum mit Blüten, Äpfeln, fallenden Blättern, Schnee) | `month` meteorologisch: 3–5 Frühling, 6–8 Sommer, 9–11 Herbst, 12–2 Winter |
| Kalenderwoche + Wochentag | `Fun_Wochenraupe_{1..7}` (140 × 56; Raupe mit sieben Segmenten Mo–So, heutiger Tag gelb und hüpft, Wochenende heller; hält ein leeres Schild für die KW) | `weekday`; KW-Zahl als Label auf dem Schild |
| Gerade/ungerade KW | `Fun_Kalenderwoche_gerade` (zwei Figuren Hand in Hand), `_ungerade` (eine Figur winkt) | `calendarWeek` mod 2 = 0 → gerade |
| Erdbahn | `Fun_Erdbahn_{1..12}` (72 × 48; Erde mit Gesicht auf der Bahn um die Sonne, Januar vorne unten, Lauf gegen den Uhrzeigersinn) | `month` |
| Silvester-Countdown | `Fun_Rakete_ruhe` (schläft), `_bald` (zappelt, Lunte funkt), `_start` (fliegt, Flamme, Feuerwerk) | `daysRemainingInYear` = 0 → start; ≤ 30 → bald; sonst ruhe |

- Label-Flächen: Schild der Wochenraupe x = 22 … 86, y = 4 … 24.
- Feste Teile: Tageszeit-Sonne Mitte (24, 24); Horizont y = 34 bei Dämmerung, Aufgang und Untergang; Kalenderblatt (auch gerade/ungerade KW) x = 8 … 40, y = 9 … 42; Weckergehäuse Mitte (24, 27), r = 14, Plakette Mitte (36, 36,5); Baum mit Krone y ≈ 5 … 33, Stamm bis y = 44.
- Ohne Animation bleiben Gesicht, Pfeile und Plaketten sichtbar; Z, Konfetti, Blätter, Schneeflocken und das Feuerwerk erscheinen nur animiert.
- Für die Tageszeit eignet sich ein Enum oder eine Zahl (z. B. 0 = Nacht, 1 = Dämmerung, 2 = Tag), die im Wiresheet aus `isDay` und `isCivilTwilight` gebildet und per Konverter auf `image` gebunden wird (siehe NIAGARA.md).

### Fun-Gastherme (`symbole/fun/hydraulik/erzeuger/`)

- `Fun_Gastherme_vorne_{aus,freigabe,an,stoerung}_animiert`: 120 × 166, gleiche Größe und Anschlusspunkte wie `Gastherme_vorne_*` (VL 30, Gas 60, RL 90; y = 166), daher per `image`-Binding austauschbar.
- Gehäuse, Bedienfeld und Flansche wie die normale Gastherme; die Frontplatte bekommt ein Gesicht, das Schauglas sitzt darunter.
- `_aus`: Augen zu, „Zzz“ steigt auf, Schauglas dunkel. `_an`: große Augen (blinzeln), Lächeln, Bäckchen, Flammen flackern, LED grün. `_freigabe`: Zündvorgang als Schleife (4 s): ein Streichholz wird angerissen, an das Schauglas gehalten, „Puff“, die Flammen gehen an, das Streichholz wird ausgepustet, die Flammen gehen wieder aus; Gesicht erst gespannt, dann strahlend, LED gelb pulsierend. `_stoerung`: X-Augen, Zickzack-Mund, Therme wackelt, Rauch steigt auf, Warndreieck im Schauglas, rote LED blinkt.
- Ohne Animation bleiben Gesicht und Zustandsanzeigen sichtbar (`_freigabe`: brennendes Streichholz neben dem dunklen Schauglas). Erzeugt mit `tools/fun_gastherme.py` (baut auf `tools/gastherme.py` und `tools/fun_waermepumpe.py` auf).

### Fun-Pumpen

- `Fun_Pumpe_{oben,rechts,unten,links}_{aus,freigabe,an,stoerung}`: 40 × 40, gleiche Größe, Richtungen und Zustandsfarben wie die Pumpen unter `symbole/hydraulik/pumpen/`, daher per `image`-Binding austauschbar. Pumpensymbol mit demselben grauen Außenring und grauen Förderdreieck wie die normale Pumpe (Effekte kräftig dunkel umrandet `#3B2412`), dazu eine kleine Animation (SMIL).
- Das Förderdreieck zeigt in allen Zuständen die Förderrichtung, wie bei den Standard-Pumpen.
- `_aus`: zwei „z“ steigen auf. `_freigabe`: Funken blinken. `_an`: blaue Wasserblasen wandern über das Dreieck in Förderrichtung (Blasen nur im Betrieb). `_stoerung`: Pumpe wackelt, Dampfwolken steigen auf, Schweißperlen spritzen ab, Warndreieck in der Mitte.
- Erzeugt mit `tools/fun_pumpe.py` (baut auf `tools/pumpe.py` auf). Ohne Animation bleibt das Symbol mit allen Effekten sichtbar.

### Fun-Flansche, undicht (`symbole/fun/hydraulik/anschluesse/`)

- `Fun_Flansch_Geraet_<richtung>_undicht_animiert`, `Fun_Flansch_Platte_<achse>_undicht_animiert`, `Fun_Flansch_Paar_<achse>_undicht_animiert`: dieselben Formen wie die normalen Flansche (grau, Kontur `#6B6B6B` wie die normalen).
- An der tiefsten Kante bildet sich ein Wassertropfen, fällt nach unten und zerplatzt (SMIL, 2,4 s, Tropfen immer senkrecht nach unten, unabhängig von der Richtung).
- 24 × 36: oben deckungsgleich mit den normalen 24 × 24-Symbolen, darunter 12 px Platz für den Tropfen. Damit lassen sie sich an derselben Position gegen die normalen Flansche tauschen (z. B. bei Leckage-Meldung).
- Ohne Animation hängt ein kleiner Tropfen an der Kante. Erzeugt mit `tools/flansche.py`.

### Fun-Wärmepumpe (`symbole/fun/hydraulik/erzeuger/`)

- `Fun_Waermepumpe_Luft_Wasser_{rechts,links}_{aus,an,stoerung,abtau}_animiert`: 180 × 168, gleiche Größe und Anschlusspunkte wie `Waermepumpe_Luft_Wasser_*`, daher per `image`-Binding austauschbar.
- Gehäuse wie die normale Wärmepumpe (graue Konturen); der Lüfter wird zum Gesicht (Nabe = Nase), Gesichtszüge weiß mit brauner Außenkontur.

| Zustand | Gesicht | Animation |
| --- | --- | --- |
| `_aus` | Augen zu, schläft | „Zzz“ steigt auf |
| `_an` | große Augen (blinzeln), Lächeln, Bäckchen | Lüfter dreht, Windlinien |
| `_stoerung` | X-Augen, Zickzack-Mund | Gerät wackelt, Rauch steigt aus dem Lüfter, Warndreieck im Schaltkasten, rote LED blinkt |
| `_abtau` | besorgte Augen, Zähneklappern | Gerät zittert, Eiszapfen, Reif auf dem Lüfter, Schneeflocke im Schaltkasten, blaue LED |

- Ohne Animation bleiben Gesicht und Zustandsanzeigen sichtbar. Erzeugt mit `tools/fun_waermepumpe.py` (baut auf `tools/waermepumpe.py` auf).

### Fun-Ölwannenheizung (`symbole/fun/hydraulik/erzeuger/`)

- `Fun_Oelwannenheizung_{aus,freigabe,an,stoerung}_animiert`: 116 × 46, Ölwanne mit Gesicht, darunter ein kleines Lagerfeuer. Anbau unter die Fun-Wärmepumpe (Breite = Lüfterfeld, die Anschlüsse bleiben frei): bei `_rechts` an x = 10, y = 156, bei `_links` an x = 54, y = 156 (relativ zur Wärmepumpe).
- `_aus`: Scheite kalt, dünner Rauchfaden, Wanne schläft („z“), Öl dunkel. `_freigabe`: Glut glimmt, Funken springen, Wanne schaut gespannt nach unten. `_an`: Feuer flackert, Öl goldgelb mit Blasen, Wanne grinst zufrieden. `_stoerung`: Feuer viel zu groß, schwarzer Qualm, Öl spritzt über, X-Augen, Wanne wackelt.
- Ohne Animation bleiben Gesicht, Feuer und Glut sichtbar. Erzeugt mit `tools/fun_oelwannenheizung.py` (Gesichtszüge aus `tools/fun_waermepumpe.py`).

### Monatsleiste

- `Fun_Monatsleiste`: 1200 × 64, statisch, Stil der Fun-Buttons (Kontur `#2b1600`, Glanzstreifen, Schatten, abgerundete Enden).
- Zwölf gleich breite Monatsfelder (je 99 px, Leiste x = 4 … 1192), Jahreszeitenfarben: Winter blau-violett, Frühling grün, Sommer braun bis grau, Herbst lila. Dicke Trennstriche zwischen den Quartalen.
- Monatsnamen in der Schrift der Fun-Buttons (Chewy, Google Fonts, Apache License 2.0), helle Füllung `#fffbe6` mit brauner Kontur wie auf den Buttons, als Pfade (kein `<text>`, unabhängig von installierten Schriften).
- Für den Jahresfortschritt einen Balken (z. B. kitPx-Bargraph, 0–365) mit gleicher Breite darunterlegen.
- Erzeugt mit `tools/monatsleiste.py` (benötigt fonttools; lädt `Chewy-Regular.ttf` beim ersten Aufruf nach `tools/.schriften/`, alternativ `--schrift <Pfad>`).

### Buttons

Unter `symbole/fun/navigation/`, 280 × 72, Cartoon-Stil passend zu den Fun-Symbolen. Beschriftung als Pfad (kein `<text>`).

- `Fun_Button_{Uebersicht,Heizung,Waermepumpe,Puffer,PV,Raeume}_{normal,aktiv}`: mit Icon und Beschriftung. „Räume“ ist aus Buchstaben der anderen Buttons zusammengesetzt (R = P mit ergänztem Bein).
- `Fun_Button_{Waerme,Strom,Ereignisse}_{normal,aktiv}`: Icons Thermometer mit Wärmewellen, Blitz mit Gesicht, Logbuch (Klemmbrett mit grünem, rotem und orangem Eintrag). Beschriftung in Chewy mit derselben Größe und Lage wie bei den vorhandenen Buttons (38 px, Textmitte x = 164, Grundlinie y = 43,3, `aktiv` + 3 px). Erzeugt mit `tools/fun_buttons.py` (benötigt fonttools, Schrift wie bei `tools/monatsleiste.py`).
- `Fun_Button_{Beleuchtung,Beleuchtung_Schuko,Schuko}_{normal,aktiv}`: Icons Glühbirne mit Gesicht und Lichtstrahlen, Schuko-Steckdose mit Gesicht (Steckerlöcher als Augen), bei `Beleuchtung_Schuko` beide verkleinert nebeneinander. Ebenfalls mit `tools/fun_buttons.py` erzeugt. „Beleuchtung + Schuko“ ist zweizeilig (2 × 25 px, Grundlinien 11,5 px über und 12 px unter der normalen), weil der Text einzeilig auf rund 22 px schrumpfen würde.
- `Fun_Button_Zeitprogramm_{Aussenbeleuchtung,Weihnachtsbeleuchtung,Waermepumpe,Raeume,Teichpumpe}_{normal,aktiv}`: gleicher Aufbau, aber himmelblau (`normal` `#c8ebff` → `#71c6ff` → `#2f8fe0`, `aktiv` `#71b8ff` → `#2c84de` → `#1a5aa8` mit hellblauem Rand), damit sich Zeitprogramme von der normalen Navigation abheben. Zweizeilig „Zeitprogramm“ + Thema (Teichpumpe: „Teichpumpe / Blubber“). Icon: verkleinertes Motiv (Gartenlaterne, Tannenbaum mit Lichtern, Lüfter wie bei Wärmepumpe, Tür wie bei Räume, Teich mit Springbrunnen) mit Uhr rechts unten. Ebenfalls mit `tools/fun_buttons.py` erzeugt.
- `Fun_Button_{BisAbendsWeg,HeuteWeg,TageWeg,WiederZuhause}_{normal,aktiv}`: Anwesenheits-Buttons im Blau der Zeitprogramm-Buttons, Icons wie bei den gleichnamigen Tableau-Tasten. Bei `TageWeg` ein leeres helles Feld vor dem Text (x 72, y 17, 50 × 38, `aktiv` + 3 px) für die Anzahl als Niagara-Label. Erzeugt mit `tools/anwesenheit.py`.
- `Fun_Button_Betriebsart_<NN>_<Betriebsart>_{normal,aktiv,kopf}`: Betriebsarten-Dropdown im Blau der Zeitprogramm-Buttons (Betriebsarten und Nummern siehe [Dropdown](#dropdown-symbolebedienungdropdown)). `kopf` = geschlossenes Dropdown mit Pfeil im Kreis rechts, Text dafür schmaler (Mitte x 143, max. 136 px). Erzeugt mit `tools/betriebsarten.py`.
- `Fun_Button_Leer_{normal,aktiv}`: ohne Icon und Text, für eigene Beschriftung per Niagara-Label.
- `normal` gelb, `aktiv` orange mit hellem Rand und 3 px nach unten versetzt (gedrückt).
- `Fun_Button_Welle_{fliesst,atmet,punkte,funken}`: 280 × 20, animierte Wellenlinie unter einem `normal`-Button als Alternative zu `aktiv`. `fliesst` und `atmet` verformen die Linie (SMIL `animate d`, im Browser geprüft, Workbench ungeprüft), `punkte` und `funken` bewegen nur Punkte.

### Schriftzüge

Unter `symbole/fun/schriftzuege/`, nur die Beschriftung im Stil der Fun-Buttons, ohne Knopf und Icon. Zum Beschriften von Anlagenteilen und Gebäudebereichen auf Fun-Seiten.

- Anlagenteile: `Fun_Schriftzug_{Waermepumpe,Pufferspeicher,Gastherme,Heizkreis,Heizung,PV_Anlage,Wallbox}`.
- Seiten/Themen: `Fun_Schriftzug_{PV_Vorhersage,Allgemein}`.
- Gebäudebereiche: `Fun_Schriftzug_{Keller,Erdgeschoss,Obergeschoss,Dachgeschoss,Dachboden,Spitzboden,Heizungsraum,Garage}`.
- Außenbereiche: `Fun_Schriftzug_{Garten,Terrasse,Gartenhaus,Eingang}`.
- Alle: Chewy 38 px wie auf den Buttons, helle Füllung `#fffbe6` mit 5 px brauner Kontur `#2b1600`, als Pfade (kein `<text>`). Hintergrund transparent.
- Einheitlich 48 px hoch mit gleicher Grundlinie, Breite nach Text (z. B. Keller 97, Wärmepumpe 206, Pufferspeicher 232), damit die Schrift mit `scale=fitRatio` bei gleicher Höhe überall gleich groß ist.
- Erzeugt mit `tools/schriftzuege.py` (benötigt fonttools, Schrift wie bei `tools/monatsleiste.py`). Weitere Begriffe in der Liste `SCHRIFTZUEGE` ergänzen; der Rahmen ist fest, damit vorhandene Schriftzüge beim Ergänzen gleich bleiben.
