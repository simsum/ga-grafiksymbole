# ga-grafiksymbole

Freie SVG-Symbole für Px-Grafiken der Gebäudeautomation (Niagara 4) – Lüftung, Heizung, Kälte, Hydraulik und Anzeigen.

Die Symbole sind für den Einsatz in Niagara Px als `Picture` mit `scale = fitRatio` gedacht. Alle Symbole liegen ausschließlich als SVG vor, auch die animierten (SMIL); Schrift ist immer als Pfad gezeichnet.

## Inhalt

```
symbole/                 nur SVG-Dateien, immer in symbole/<Fachbereich>/<Gruppe>/
  allgemein/             Fachübergreifend (Wasser, Luft, Strom)
    flusspfeile/         Flusspfeile gerade, diagonal (45°) und mit Bogen
    trennung/            Trennung/Durchführung (Decke, Wand)
    aufstellung/         Aufstellplatten unter stehenden Geräten (Beton, rund, Stahl)
    kopfzeilen/          Kopfzeilen-Hintergründe (hell, dunkel, zweizeilig) und Felder für Außenwerte
    bereiche/            Dezente Trennlinien (8 Designs), Bereichsflächen, heller Seitenhintergrund
      trennlinien_<design>/  Trennlinien in 34 Längen (40 … 1920) für seitenverhältnistreue Displays
      flaechen_{hell,dunkel}/ Bereichsflächen im Raster 100 … 1200 (225 Formate je Art)
  lueftung/
    klimageraete/        Klimakonvektor, Gebläsekonvektor Truhe (Stufe 0 … 10, neutral/heizen/kühlen, Störung)
    ventilatoren/        Ventilatoren in vier Richtungen und fünf Zuständen, auch mit Lüfterflügel
    filter/              Luftfilter und Taschenfilter, sauber und verschmutzt
    rauchmelder/         Kanalrauchmelder (normal, Luftstrom, Wartung, Alarm, Störung)
    frostschutz/         Frostschutzwächter mit Kapillarrohr zum Überlegen auf das Heizregister
    volumenstrommesser/  Volumenstrommesser mit rundem Kopf (normal, Messung, Störung)
    luftdurchlaesse/     Deckenluftdurchlass
    volumenstromregler/  Volumenstromregler rund und eckig
    wrg/                 Wärmerückgewinnung (Plattenwärmetauscher, Rotationswärmetauscher)
    klappen/             Lüftungsklappen (ein und drei Blätter, klein und groß) in fünf Stellungen
  hydraulik/
    armaturen/           Absperrklappe, Energieventil, Endlagen
    armaturen/durchgangsventile/  Durchgangsventile mit Motor, vier Lagen, Stellung 0 … 100 % in Zehnerstufen und Störung
    armaturen/dreiwegeventile/    Dreiwegeventile mit Motor, vier Lagen, Tor AB auf beiden Seiten, Stufen wie Durchgangsventil
    armaturen/…/fluss_punkte/, fluss_pfeile/  Dieselben Ventile mit ruhiger Fließanimation (Punkte bzw. Pfeile), je Fließrichtung
    pumpen/              Pumpen in vier Richtungen und vier Zuständen
    erzeuger/            Kessel, Gastherme, Brenner (Flamme, Rauch, je auch leer), Wärmepumpe (auch geöffnet in 3D für kleine Displays), Mehrleitermaschine
    speicher/            Pufferspeicher, Schichtspeicher (auch in 3D mit getrennten Schichten für kleine Displays)
    zaehler/             Wärme-, Kälte-, Wasser-, Gas- und Elektrozähler, auch mit Messrad oder Ultraschall
    kreise/              Heiz- und Kältekreis (Ring), plastisch und flach, statisch und animiert; Heizkreis mit Heizkörper in 3D für kleine Displays
    anschluesse/         Einzelne Flanschanschlüsse: Geräteflansch (6 Farben, 4 Richtungen), Flanschplatte, Flanschpaar
  elektro/
    batteriespeicher/    Batterie als Rundzelle mit Füllstand in 3D für kleine Displays (0, 25, 50, 75, 100 %)
    ladestationen/       Wallbox mit Elektroauto in 3D für kleine Displays (frei, verbunden, lädt, Störung)
    photovoltaik/        PV-Anlage auf dem Dach mit Wechselrichter, in 3D für kleine Displays (keine Erzeugung, Erzeugung, Störung)
    strompreis/          Kleine Anzeige günstig/normal/teuer mit Farbband und Zeiger, passend zum Radiotasten-Rahmen „Saftladen“
  anzeigen/
    led/                 LEDs rund und eckig, statisch und animiert
    schalter/            Reparaturschalter (Ein, Aus)
    punkte/              Dezent blinkende Punkte
    betriebsart/         Betriebsart Normal/Leise
    freigabe/            Freigabe / keine Freigabe, 24 × 24, fünf Varianten, Haken und Ein auch gedrückt
    schaltpunkte/        Marken für Ein- und Ausschaltpunkt an Fühlern, 20 × 20, vier Varianten, je mit leerer Datei
    alarm/               Brandalarm (normal, Alarm), Heizungs-Notschalter (normal, ausgelöst)
    aussenwerte/         Thermometer und Tropfen vor Außentemperatur und -feuchte (grau, flach, plastisch, zustandsabhängig), Leiste für fünf Außenwerte
    etagen/              Seitengrafik 1024 × 600 für eine Etagen-Seite im Stil der 60er Jahre: vier Rahmen an einer Treppe, dazu Sollwertfeld (84 × 26)
    fusszeile/           Fußzeilen-Leiste für Quartal, Kalenderwoche, Tag im Jahr, Datum, Uhrzeit, passend zur Außenwertleiste
    hintergrund/         Dezente Hintergrundebenen 1024 × 600 im Stil der 60er Jahre: Sonne mit Strahlen und Bänder im Bogen für Übersichtsseiten, Hügel für die Etagen-Seite
    raumliste/           Spaltenköpfe für Raumlisten: Raumtemperatur, Ventil, Lüfter, Sollwert (16 × 16 und 20 × 20)
    ruecklaufbegrenzung/ Rücklaufbegrenzung aktiv: Rücklauffühler (35 × 20, 4 Lagen) und Ventilhub-Badge (20 × 20), je aus/aktiv, Badge auch leer
    tueren_fenster/      Haustür, Schiebetür, Fenster, Dachfenster je auf/zu, 16 × 16 und 20 × 20 (grau, flach, plastisch)
  fun/                   Verspielte Cartoon-Symbole, animiert, Gruppen wie in der Hauptstruktur
    anzeigen/            Außentemperatur, -feuchte, CO₂; Tageszeit, Sonnenauf-/-untergang, Wochenende, Sommer-/Winterzeit, Jahreszeit, Kalenderwoche, Erdbahn, Silvester
    hydraulik/pumpen/    Fun-Pumpen
    hydraulik/speicher/  Fun-Pufferspeicher
    hydraulik/anschluesse/  Fun-Flansche, undicht (tropfen)
    hydraulik/erzeuger/  Fun-Wärmepumpe mit Gesicht im Lüfter (aus, Betrieb, Störung, Abtauen), Fun-Gastherme (auch Freigabe mit Zündvorgang), Fun-Ölwannenheizung (Anbau unter die Wärmepumpe)
    navigation/          Navigationsbuttons 280 × 72 (normal/aktiv), Zeitprogramm-, Anwesenheits- und Betriebsarten-Buttons in Blau, Monatsleiste
    schriftzuege/        Reine Schriftzüge im Stil der Buttons (Anlagenteile, Themen, Geschosse, Außenbereiche)
  bedienung/
    dropdown/            Flache Dropdown-Einträge 240 × 48 (Betriebsarten: normal, ausgewählt, Kopf mit Pfeil)
    radiotasten/         Drucktasten wie an Radios der 60er Jahre 60 × 78 (Wallbox, Betriebsarten des Zeitprogramms, leer; normal/gedrückt) mit beschrifteten Rahmen, Überschriften im selben Stil
    tableau/             Tasten (Dimmen, Jalousie, Licht, Multimedia, Anwesenheit, Betriebsarten, leer) und Wertfeld für Bedientableaus
  topologie/
    automation/          Controller, I/O-Module, GLT-Leitrechner
    netzwerk/            Ethernet-Switches
    schaltschraenke/     Schaltschränke
    feldgeraete/         Energieventile, Energie- und Wasserzähler, BSK-Modbus-Modul
    geraete/             Allgemeine Geräte
docs/
  STYLEGUIDE.md          Farben, Strichstärken, Proportionen
  NIAGARA.md             Einbindung in Px, Positionierung, Fallstricke
  SYMBOLKATALOG.md       Abmessungen und Anschlusspunkte je Symbol
  uebersicht/            Übersichtsgrafik je Symbolgruppe (SVG, animierte Symbole laufen mit)
tools/
  check_symbols.py       Prüft symbole/ auf Regeln (nur SVG, kein <text>, Namensschema)
  text_zu_pfad.ps1       Wandelt <text> in einer SVG in Pfade um (Windows)
  pumpe.py               Erzeugt die Pumpensymbole unter symbole/hydraulik/pumpen/
  reparaturschalter.py   Erzeugt den Reparaturschalter unter symbole/anzeigen/schalter/
  zaehler_messrad_ultraschall.py  Erzeugt die Zähler mit Messrad und Ultraschall unter symbole/hydraulik/zaehler/
  heiz_kaeltekreis.py    Erzeugt Heiz- und Kältekreis unter symbole/hydraulik/kreise/
  heizkreis_heizkoerper.py  Erzeugt den Heizkreis mit Heizkörper (leicht 3D, statisch, vier Zustände) unter symbole/hydraulik/kreise/
  rauch.py               Erzeugt den Brennerrauch unter symbole/hydraulik/erzeuger/ (animiert, statisch, leer)
  flamme.py              Erzeugt die Brennerflammen unter symbole/hydraulik/erzeuger/ (animiert + statisch)
  fun_pumpe.py           Erzeugt die Fun-Pumpen unter symbole/fun/hydraulik/pumpen/ (baut auf pumpe.py auf)
  waermepumpe.py         Erzeugt die Wärmepumpen-Symbole unter symbole/hydraulik/erzeuger/
  waermepumpe_geoeffnet.py  Erzeugt die geöffnete Wärmepumpe (leicht 3D, statisch, ohne Anschlüsse, fünf Zustände) unter symbole/hydraulik/erzeuger/
  schichtspeicher_3d.py  Erzeugt den Schichtspeicher mit getrennten Schichten (leicht 3D, statisch, drei Ladezustände) unter symbole/hydraulik/speicher/
  wallbox.py             Erzeugt die Wallbox mit Elektroauto (leicht 3D, statisch, vier Zustände) unter symbole/elektro/ladestationen/
  pv_anlage.py           Erzeugt die PV-Anlage auf dem Dach (leicht 3D, statisch, drei Zustände) unter symbole/elektro/photovoltaik/
  batteriespeicher.py    Erzeugt den Batteriespeicher als Rundzelle (leicht 3D, statisch, fünf Ladestufen) unter symbole/elektro/batteriespeicher/
  strompreis.py          Erzeugt die Strompreis-Anzeige (drei Zustände) unter symbole/elektro/strompreis/
  ventile.py             Erzeugt Durchgangs- und Dreiwegeventile mit Motor unter symbole/hydraulik/armaturen/
  gastherme.py           Erzeugt die Gastherme (Vorderansicht und Schnitt) unter symbole/hydraulik/erzeuger/
  klappen.py             Erzeugt die Klappensymbole unter symbole/lueftung/klappen/
  wrg_rotation.py        Erzeugt die Rotationswärmetauscher unter symbole/lueftung/wrg/
  ventilator.py          Erzeugt die Ventilatoren unter symbole/lueftung/ventilatoren/ (baut auf pumpe.py auf)
  filter.py              Erzeugt die Luftfilter unter symbole/lueftung/filter/
  kanalrauchmelder.py    Erzeugt die Kanalrauchmelder unter symbole/lueftung/rauchmelder/
  frostschutz.py         Erzeugt die Frostschutzwächter unter symbole/lueftung/frostschutz/
  volumenstrommesser.py  Erzeugt die Volumenstrommesser unter symbole/lueftung/volumenstrommesser/
  monatsleiste.py        Erzeugt symbole/fun/navigation/Fun_Monatsleiste.svg (Schrift Chewy als Pfade, fonttools)
  zip_erstellen.py       Packt symbole/ und LICENSE in dist/ga-grafiksymbole.zip (von der Action genutzt)
  freigabe.py            Erzeugt die Freigabe-Anzeigen unter symbole/anzeigen/freigabe/
  schaltpunkt.py         Erzeugt die Schaltpunkt-Marken unter symbole/anzeigen/schaltpunkte/
  geblaesekonvektor.py   Erzeugt den Gebläsekonvektor (Truhe) unter symbole/lueftung/klimageraete/
  brandalarm.py          Erzeugt die Brandalarm-Anzeige unter symbole/anzeigen/alarm/
  heizungsnotschalter.py Erzeugt die Heizungs-Notschalter-Anzeige unter symbole/anzeigen/alarm/
  aussenwerte.py         Erzeugt die Außenwert-Symbole unter symbole/anzeigen/aussenwerte/
  aussenwerte_leiste.py  Erzeugt die Leiste für fünf Außenwerte im Stil der 60er Jahre unter symbole/anzeigen/aussenwerte/
  etagen_treppe.py       Erzeugt die Seitengrafik mit Etagen an einer Treppe und das Sollwertfeld unter symbole/anzeigen/etagen/
  fusszeile.py           Erzeugt die Fußzeilen-Leiste unter symbole/anzeigen/fusszeile/ (baut auf aussenwerte_leiste.py auf)
  hintergrund.py         Erzeugt die Hintergrundebenen Sonne, Bänder und Hügel unter symbole/anzeigen/hintergrund/
  raumliste.py           Erzeugt die Spaltenkopf-Symbole für Raumlisten unter symbole/anzeigen/raumliste/
  ruecklaufbegrenzung.py Erzeugt die Anzeigen zur Rücklaufbegrenzung unter symbole/anzeigen/ruecklaufbegrenzung/
  tueren_fenster.py      Erzeugt die Tür- und Fenstersymbole unter symbole/anzeigen/tueren_fenster/
  schatten.py            Gemeinsamer leichter Schlagschatten für Leisten und Rahmen im Stil der 60er Jahre
  zustandsfarben.py      Einheitliche Zustandsfarben (aus, Freigabe, Betrieb, Störung) für alle Erzeuger
  fun_waermepumpe.py     Erzeugt die Fun-Wärmepumpe unter symbole/fun/hydraulik/erzeuger/ (baut auf waermepumpe.py auf)
  fun_gastherme.py       Erzeugt die Fun-Gastherme unter symbole/fun/hydraulik/erzeuger/ (baut auf gastherme.py auf)
  fun_oelwannenheizung.py  Erzeugt die Fun-Ölwannenheizung unter symbole/fun/hydraulik/erzeuger/ (Anbau unter die Fun-Wärmepumpe)
  fun_datum_zeit.py      Erzeugt die Fun-Symbole zu Datum, Uhrzeit und Sonnenstand unter symbole/fun/anzeigen/
  schriftzuege.py        Erzeugt die Fun-Schriftzüge unter symbole/fun/schriftzuege/ (Schrift Chewy als Pfade, fonttools)
  flansche.py            Erzeugt die Flanschanschlüsse unter symbole/hydraulik/anschluesse/ und die Fun-Varianten
  aufstellplatten.py     Erzeugt die Aufstellplatten unter symbole/allgemein/aufstellung/
  flusspfeile_diagonal.py  Erzeugt die diagonalen Flusspfeile (45°) unter symbole/allgemein/flusspfeile/
  bereiche.py            Erzeugt Trennlinien, Bereichsflächen und Seitenhintergrund unter symbole/allgemein/bereiche/
  kopfzeilen.py          Erzeugt Kopfzeilen und Außenwert-Felder unter symbole/allgemein/kopfzeilen/
  anwesenheit.py         Erzeugt die Anwesenheits-Tasten (Tableau klein/groß) und Fun-Buttons (blau)
  betriebsarten.py       Erzeugt die Betriebsarten-Dropdowns (Tableau, Fun-Button blau, flach)
  radiotasten.py         Erzeugt die Radio-Drucktasten und ihren Rahmen unter symbole/bedienung/radiotasten/
  uebersichten.py        Erzeugt die Übersichtsgrafiken in docs/uebersicht/ aus den SVGs (ohne Zusatzpakete)
```

## Download

Alle Symbole inklusive Verzeichnisstruktur als ein Archiv:
[ga-grafiksymbole.zip](https://github.com/simsum/ga-grafiksymbole/releases/latest/download/ga-grafiksymbole.zip)
(aktueller Stand, siehe auch [Releases](https://github.com/simsum/ga-grafiksymbole/releases)). Das Archiv enthält den Ordner `symbole/` und die Lizenz.

Es wird bei jeder Änderung an `symbole/` automatisch von einer GitHub Action gebaut (`.github/workflows/zip.yml`) und liegt als Anhang am Release `latest`, nicht im Repository.

## Übersicht der Symbole

Jede Grafik zeigt alle Symbole einer Gruppe mit Dateinamen und Größe. Die Symbole sind direkt eingebettet, animierte Symbole bewegen sich daher auch hier (im Browser; die GitHub-App zeigt je nach Version nur ein Standbild).

### Allgemein – `symbole/allgemein`

**Flusspfeile** (`flusspfeile`)
![Flusspfeile](docs/uebersicht/Uebersicht_allgemein_flusspfeile.svg)

**Trennung** (`trennung`)
![Trennung](docs/uebersicht/Uebersicht_allgemein_trennung.svg)

**Aufstellplatten** (`aufstellung`)
![Aufstellplatten](docs/uebersicht/Uebersicht_allgemein_aufstellung.svg)

**Kopfzeilen** (`kopfzeilen`)
![Kopfzeilen](docs/uebersicht/Uebersicht_allgemein_kopfzeilen.svg)

**Bereiche** (`bereiche`)
![Bereiche](docs/uebersicht/Uebersicht_allgemein_bereiche.svg)

Raster für Displays, die nur seitenverhältnistreu skalieren (z. B. LOYTEC): [Flächen hell](docs/uebersicht/Uebersicht_allgemein_bereiche_flaechen_hell.svg), [Flächen dunkel](docs/uebersicht/Uebersicht_allgemein_bereiche_flaechen_dunkel.svg); Trennlinien [Rille](docs/uebersicht/Uebersicht_allgemein_bereiche_trennlinien_rille.svg), [RilleVerlauf](docs/uebersicht/Uebersicht_allgemein_bereiche_trennlinien_rilleverlauf.svg), [VerlaufHell](docs/uebersicht/Uebersicht_allgemein_bereiche_trennlinien_verlaufhell.svg), [VerlaufDunkel](docs/uebersicht/Uebersicht_allgemein_bereiche_trennlinien_verlaufdunkel.svg), [gestrichelt](docs/uebersicht/Uebersicht_allgemein_bereiche_trennlinien_gestrichelt.svg), [punktiert](docs/uebersicht/Uebersicht_allgemein_bereiche_trennlinien_punktiert.svg), [Doppel](docs/uebersicht/Uebersicht_allgemein_bereiche_trennlinien_doppel.svg), [Band](docs/uebersicht/Uebersicht_allgemein_bereiche_trennlinien_band.svg)

### Lüftung – `symbole/lueftung`

**Ventilatoren** (`ventilatoren`)
![Ventilatoren](docs/uebersicht/Uebersicht_lueftung_ventilatoren.svg)

**Filter** (`filter`)
![Filter](docs/uebersicht/Uebersicht_lueftung_filter.svg)

**Kanalrauchmelder** (`rauchmelder`)
![Kanalrauchmelder](docs/uebersicht/Uebersicht_lueftung_rauchmelder.svg)

**Volumenstrommesser** (`volumenstrommesser`)
![Volumenstrommesser](docs/uebersicht/Uebersicht_lueftung_volumenstrommesser.svg)

**Frostschutz** (`frostschutz`)
![Frostschutz](docs/uebersicht/Uebersicht_lueftung_frostschutz.svg)

**Klimageräte** (`klimageraete`)
![Klimageräte](docs/uebersicht/Uebersicht_lueftung_klimageraete.svg)

**Luftdurchlässe** (`luftdurchlaesse`)
![Luftdurchlässe](docs/uebersicht/Uebersicht_lueftung_luftdurchlaesse.svg)

**Volumenstromregler** (`volumenstromregler`)
![Volumenstromregler](docs/uebersicht/Uebersicht_lueftung_volumenstromregler.svg)

**Wärmerückgewinnung** (`wrg`)
![WRG](docs/uebersicht/Uebersicht_lueftung_wrg.svg)

**Klappen** (`klappen`)
![Klappen](docs/uebersicht/Uebersicht_lueftung_klappen.svg)

### Hydraulik – `symbole/hydraulik`

**Armaturen** (`armaturen`)
![Armaturen](docs/uebersicht/Uebersicht_hydraulik_armaturen.svg)

**Durchgangsventile** (`armaturen/durchgangsventile`)
![Durchgangsventile](docs/uebersicht/Uebersicht_hydraulik_armaturen_durchgangsventile.svg)

**Dreiwegeventile** (`armaturen/dreiwegeventile`)
![Dreiwegeventile](docs/uebersicht/Uebersicht_hydraulik_armaturen_dreiwegeventile.svg)

Mit Fließanimation (große Grafiken, nur verlinkt): Durchgangsventile mit [Punkten](docs/uebersicht/Uebersicht_hydraulik_armaturen_durchgangsventile_fluss_punkte.svg) und [Pfeilen](docs/uebersicht/Uebersicht_hydraulik_armaturen_durchgangsventile_fluss_pfeile.svg), Dreiwegeventile mit [Punkten](docs/uebersicht/Uebersicht_hydraulik_armaturen_dreiwegeventile_fluss_punkte.svg) und [Pfeilen](docs/uebersicht/Uebersicht_hydraulik_armaturen_dreiwegeventile_fluss_pfeile.svg)

**Pumpen** (`pumpen`)
![Pumpen](docs/uebersicht/Uebersicht_hydraulik_pumpen.svg)

**Erzeuger** (`erzeuger`)
![Erzeuger](docs/uebersicht/Uebersicht_hydraulik_erzeuger.svg)

**Speicher** (`speicher`)
![Speicher](docs/uebersicht/Uebersicht_hydraulik_speicher.svg)

**Heiz- und Kältekreis** (`kreise`)
![Kreise](docs/uebersicht/Uebersicht_hydraulik_kreise.svg)

**Zähler** (`zaehler`)
![Zähler](docs/uebersicht/Uebersicht_hydraulik_zaehler.svg)

**Anschlüsse** (`anschluesse`)
![Anschlüsse](docs/uebersicht/Uebersicht_hydraulik_anschluesse.svg)

### Elektro – `symbole/elektro`

**Batteriespeicher** (`batteriespeicher`)
![Batteriespeicher](docs/uebersicht/Uebersicht_elektro_batteriespeicher.svg)

**Ladestationen** (`ladestationen`)
![Ladestationen](docs/uebersicht/Uebersicht_elektro_ladestationen.svg)

**Photovoltaik** (`photovoltaik`)
![Photovoltaik](docs/uebersicht/Uebersicht_elektro_photovoltaik.svg)

**Strompreis** (`strompreis`)
![Strompreis](docs/uebersicht/Uebersicht_elektro_strompreis.svg)

### Anzeigen – `symbole/anzeigen`

**Schalter** (`schalter`)
![Schalter](docs/uebersicht/Uebersicht_anzeigen_schalter.svg)

**LEDs** (`led`)
![LEDs](docs/uebersicht/Uebersicht_anzeigen_led.svg)

**Punkte** (`punkte`)
![Punkte](docs/uebersicht/Uebersicht_anzeigen_punkte.svg)

**Betriebsart** (`betriebsart`)
![Betriebsart](docs/uebersicht/Uebersicht_anzeigen_betriebsart.svg)

**Freigabe** (`freigabe`)
![Freigabe](docs/uebersicht/Uebersicht_anzeigen_freigabe.svg)

**Schaltpunkte** (`schaltpunkte`)
![Schaltpunkte](docs/uebersicht/Uebersicht_anzeigen_schaltpunkte.svg)

**Alarm** (`alarm`)
![Alarm](docs/uebersicht/Uebersicht_anzeigen_alarm.svg)

**Rücklaufbegrenzung** (`ruecklaufbegrenzung`)
![Rücklaufbegrenzung](docs/uebersicht/Uebersicht_anzeigen_ruecklaufbegrenzung.svg)

**Etagen** (`etagen`)
![Etagen](docs/uebersicht/Uebersicht_anzeigen_etagen.svg)

**Fußzeile** (`fusszeile`)
![Fußzeile](docs/uebersicht/Uebersicht_anzeigen_fusszeile.svg)

**Hintergrund** (`hintergrund`)
![Hintergrund](docs/uebersicht/Uebersicht_anzeigen_hintergrund.svg)

**Raumliste** (`raumliste`)
![Raumliste](docs/uebersicht/Uebersicht_anzeigen_raumliste.svg)

### Fun – `symbole/fun`

**Anzeigen** (`anzeigen`)
![Fun-Anzeigen](docs/uebersicht/Uebersicht_fun_anzeigen.svg)

**Pumpen** (`hydraulik/pumpen`)
![Fun-Pumpen](docs/uebersicht/Uebersicht_fun_hydraulik_pumpen.svg)

**Speicher** (`hydraulik/speicher`)
![Fun-Speicher](docs/uebersicht/Uebersicht_fun_hydraulik_speicher.svg)

**Anschlüsse** (`hydraulik/anschluesse`)
![Fun-Anschlüsse](docs/uebersicht/Uebersicht_fun_hydraulik_anschluesse.svg)

**Erzeuger** (`hydraulik/erzeuger`)
![Fun-Erzeuger](docs/uebersicht/Uebersicht_fun_hydraulik_erzeuger.svg)

**Navigation** (`navigation`)
![Fun-Navigation](docs/uebersicht/Uebersicht_fun_navigation.svg)

**Schriftzüge** (`schriftzuege`)
![Fun-Schriftzüge](docs/uebersicht/Uebersicht_fun_schriftzuege.svg)

### Bedienung – `symbole/bedienung`

**Dropdown** (`dropdown`)
![Dropdown](docs/uebersicht/Uebersicht_bedienung_dropdown.svg)

**Radiotasten** (`radiotasten`)
![Radiotasten](docs/uebersicht/Uebersicht_bedienung_radiotasten.svg)

**Tableau** (`tableau`)
![Tableau](docs/uebersicht/Uebersicht_bedienung_tableau.svg)

### Topologie – `symbole/topologie`

**Automation: Controller, I/O-Module, Leitrechner** (`automation`)
![Automation](docs/uebersicht/Uebersicht_topologie_automation.svg)

**Netzwerk** (`netzwerk`)
![Netzwerk](docs/uebersicht/Uebersicht_topologie_netzwerk.svg)

**Allgemeine Geräte** (`geraete`)
![Geräte](docs/uebersicht/Uebersicht_topologie_geraete.svg)

**Feldgeräte: Energieventile, Energie- und Wasserzähler, BSK-Modbus-Modul** (`feldgeraete`)
![Feldgeräte](docs/uebersicht/Uebersicht_topologie_feldgeraete.svg)

**Schaltschränke** (`schaltschraenke`)
![Schaltschränke](docs/uebersicht/Uebersicht_topologie_schaltschraenke.svg)

## Verwendung in Niagara

1. SVG-Dateien nach `file:^px/GraphicTemplates/symbole/` in der Station kopieren.
2. In Px ein `Picture` anlegen, `image` auf die Datei setzen, `scale = fitRatio`.
3. Beschriftungen und Werte als Niagara-Label darüberlegen (die Symbole enthalten bewusst keinen Text).

Details: [docs/NIAGARA.md](docs/NIAGARA.md).

## Konventionen

- Keine Texte, Nummern oder Herstellerlogos in den Symbolen.
- Symbole mit Richtung gibt es in allen vier Richtungen.
- Symbole einer Familie haben identische Abmessungen.
- Dateinamen: `Symbol[_Variante][_Größe]_Ausrichtung[_Zustand][_Zusatz].svg`, nur Unterstriche (Niagara mag keine Bindestriche), Umlaute ausgeschrieben, z. B. `Klimakonvektor_rechts.svg`, `Absperrklappe_ohneAntrieb_senkrecht_auf.svg`. Details im [Styleguide](docs/STYLEGUIDE.md#dateinamen).
- Bestehende Symbole werden nur nach Rückfrage umbenannt, da Px-Seiten auf die Dateinamen verweisen. Frühere Umbenennungen stehen in [docs/MIGRATION.csv](docs/MIGRATION.csv) (alter Pfad;neuer Pfad).

Siehe [docs/STYLEGUIDE.md](docs/STYLEGUIDE.md) und [CONTRIBUTING.md](CONTRIBUTING.md).

## Haftung und Marken

Die Symbole sind eigenständig gezeichnet und neutral gehalten. „Niagara“, „Honeywell“ und weitere genannte Namen sind Marken ihrer jeweiligen Inhaber. Dieses Projekt steht in keiner Verbindung zu diesen Unternehmen und enthält keine Dateien aus deren Symbolbibliotheken. Bezeichnungen wie „Honeywell-Stil“ beschreiben nur die visuelle Anmutung.

Die Nutzung erfolgt auf eigene Verantwortung, ohne Gewähr.

## Lizenz

[Creative Commons Namensnennung 4.0 International (CC BY 4.0)](LICENSE)

Die Symbole dürfen frei genutzt, verändert und weitergegeben werden, auch kommerziell, wenn die Urheberschaft genannt wird, zum Beispiel: „Symbole: Sven Steinmeier, https://github.com/simsum/ga-grafiksymbole, CC BY 4.0“. Änderungen sind kenntlich zu machen.
