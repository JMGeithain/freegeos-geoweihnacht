# GeoWeihnacht 1.3.6

**Version 1.3.6 (29. Dezember 2026):** Ursache des Schraffurbands beim wiederholten Info-Öffnen gefunden und behoben: Der GString des Info-Logos fehlte die Endemarke `GSEndString()` (die Programmsymbole hatten sie schon). Minimal-App unter ISUI 1280×1024: ohne Endemarke 8/8 Varianten mit Artefakten ab dem 2. Öffnen, mit Endemarke zweimal 5× pixelgleich sauber, Logo sichtbar und transparent; PackBits, Moniker in Interface, ohne Maske, color4, kleineres Logo und GIT_NOTIFICATION blieben alle fehlerhaft. Nur diese eine Zeile im Logo plus Versionsnummer geändert, sonst unverändert. Lokal, nichts hochgeladen; Johannes' Retest entscheidet.

**Version 1.3.5 (28. Dezember 2026):** Beim zweiten Öffnen des Info-Fensters lag ein diagonales Schraffurband über Dialog und Kalender (Schraffur der modalen Oberfläche, gleiches Band auch bei EG). Jetzt wird der Zeichen-Zustand (Raster/Muster/Mischart) vor jedem Malen und vor jeder Bitmap-Ausgabe zurückgesetzt, und beim Freilegen (Info öffnen/schließen) wird nur noch die fertige HugeBitmap ausgegeben statt das ganze Bild neu zu malen. ESC-Verhalten aus 1.3.4 und KI-Zeile aus 1.3.3 bleiben, sonst unverändert.

Ein Adventskalender für FreeGEOS (PC/GEOS 2.x und neuer), der jedes
Jahr wieder verwendet werden kann. GeoWeihnacht liest das Systemdatum,
berechnet die vier Adventssonntage selbst und öffnet jeden Tag vom
1. Dezember bis zum 6. Januar eine kleine Überraschung: eine
Geschichte, ein Gedicht, ein Rätsel, eine Bastel- oder Backidee, ein
Weihnachtslied mit gezeichnetem Notenblatt und Abspiel-Knopf oder ein
kleines Spiel.

![Kalender](bilder/kalender.png)

## Was drin ist

- **41 Einträge**: Türchen für den 1.–24. Dezember, Zusatz-Türchen für
  den 27.–30. Dezember („Zwischen den Jahren“) und den 2.–5. Januar
  sowie eigene Knöpfe mit berechnetem Datum für den 1., 2., 3. und
  4. Advent (mit großem Adventskranz-Bild und genau 1, 2, 3 bzw. 4
  brennenden Kerzen, die übrigen unangezündet daneben), Heiligabend,
  den 1. und 2. Weihnachtsfeiertag, Silvester, Neujahr und die
  Heiligen Drei Könige. Die Adventssonntage haben eigene Inhalte,
  auch wenn sie auf ein Dezemberdatum fallen.
- **Weihnachtsgeschichte (Lukas 2)**: Lukas 2,1–20 vollständig in der
  Lutherbibel 1912 (gemeinfrei, wie in der GeoBibel), mit Versnummern,
  scrollbar. Sie ist der Hauptinhalt am Heiligabend und zusätzlich
  jederzeit über den roten Knopf „Weihnachtsgeschichte (Lukas 2)“
  oben rechts, das Menü, die Werkzeugleiste oder die Taste **L**
  erreichbar. Von dort führt ein Knopf zu „Stille Nacht“ als
  Notenblatt.

  ![Lukas 2](bilder/lukas.png)

- **9 gemeinfreie Weihnachtslieder** mit Notenblatt (echter
  Violinschlüssel aus Johannes' Notensatz-App, Notenlinien,
  Notenköpfe und Hälse, Vorzeichen, Liedtext darunter) und
  Abspiel-Knopf; die klingende Note leuchtet rot: Alle Jahre wieder,
  Kling, Glöckchen, Lasst uns froh und munter sein, Leise rieselt der
  Schnee, O Tannenbaum, Es ist ein Ros entsprungen (23. Dezember),
  Ihr Kinderlein, kommet, Stille Nacht und O du fröhliche. Klang über
  eine FM-Stimme wie bei GeoDrum; Instrument (Spieluhr,
  Glockenspiel, Klavier) und Lautstärke stehen im Menü „Klang“.

  ![Notenblatt](bilder/notenblatt.png)

  ### Melodien in 1.2 (erste Takte, Dauer in Sechzehnteln)

  Alle neun Melodien wurden in 1.2 Note für Note gegen veröffentlichte
  Notenvorlagen geprüft (Quelle je Lied als Kommentar in
  `tools/gen_inhalt.py`); die vollständige lesbare Notenliste steht in
  `test/melodien.txt`, dazu je Lied eine MIDI-Datei in `test/midi/`
  (erzeugt von `tools/make_midi.py`). Dauer-Einheit ist jetzt das
  Sechzehntel (4 = Viertel, 2 = Achtel, 1 = Sechzehntel, 6 =
  punktierte Viertel, 8 = halbe Note, 12 = punktierte Halbe), damit
  Punktierungen und Sechzehntel-Figuren exakt klingen; Haltebögen
  (`~`) werden ohne neuen Anschlag gespielt und im Notenblatt als
  Bogen gezeichnet. Der Host-Test enthält je Lied die erwartete Ton-
  und Dauerfolge ausdrücklich, damit eine falsche Note künftig
  auffällt.

  | Lied | Tonart/Takt | Anfang (Noten:Dauer) | Quelle |
  | --- | --- | --- | --- |
  | Alle Jahre wieder | C-Dur, 4/4 | G4:6 A4:2 G4:4 F4:4 E4:8 D4:8 | LilyPond-Wiki, „Alle Jahre wieder“ |
  | Kling, Glöckchen | F-Dur, 2/4 | C5:4 A4:2 Bb4:2 C5:1 D5:1 C5:1 D5:1 C5:4 | Wikipedia (en), LilyPond-Melodie |
  | Lasst uns froh und munter sein | C-Dur, 4/4 | G4:4 G4:4 G4:2 A4:2 G4:2 F4:2 E4:4 | Wikipedia (en), LilyPond (D-Dur, transponiert) |
  | Leise rieselt der Schnee | C-Dur, 6/8 | E5:4 E5:2 D5:2 E5:2 D5:2 C5:6~ C5:4 R:2 | Wikipedia (de), Notenbeispiel G-Dur, transponiert |
  | O Tannenbaum | G-Dur, 3/4, Achtel-Auftakt | D4:2 G4:3 G4:1 G4:4 A4:4 B4:3 B4:1 B4:6 | Wikipedia (de), LilyPond-Notenbeispiel |
  | Es ist ein Ros entsprungen | F-Dur | C5:8 C5:4 C5:4 D5:4 C5:4 C5:8 A4:8 Bb4:8 | CPDL, Praetorius-Satz 1609 (Sopran, LilyPond) |
  | Ihr Kinderlein, kommet | C-Dur, 2/4, Achtel-Auftakt | G4:2 G4:4 E4:2 G4:2 G4:4 E4:2 | LilyPond-Wiki, Sopran |
  | Stille Nacht | C-Dur, 6/8 | G4:3 A4:1 G4:2 E4:6 (2×) D5:4 D5:2 B4:6 | LilyPond-Wiki, Fassung in C-Dur |
  | O du fröhliche | C-Dur, 4/4 | G4:8 A4:8 G4:6 F4:2 E4:4 F4:4 | Wikipedia (en), LilyPond-Melodie |

  Bei „O du fröhliche“ waren in der Mitte („gnadenbringende“) zwei
  Noten rhythmisch vertauscht: Das A4 war eine Viertel statt einer
  halben Note, das folgende hohe C5 eine halbe Note statt einer
  Viertel; jetzt steht dort A4:8 B4:4 C5:4.

  ![4. Advent](bilder/advent.png)

- **4 Spielprinzipien**, per Maus und Tastatur, mit Punktestand,
  Neustart und Gewinn-/Ende-Zustand: Memory mit Weihnachtssymbolen,
  Schneeflocken/Sterne/Feuerwerk fangen (Silvester), Lichterkette
  merken (Tasten 1–4) und Kugelraten.

  ![Spiel](bilder/spiel.png) ![Silvester](bilder/silvester.png)

- **20 Lesetexte**: eigens für GeoWeihnacht geschriebene Geschichten,
  ein Gedicht, Rätsel, Bastel- und Backideen, dazu festliche Texte zu
  den Feiertagen, Neujahr und den Heiligen Drei Königen.

## Kalender-Logik

- Die Saison läuft vom 1. Advent bis zum 6. Januar. Vergangene und
  das heutige Türchen öffnen sich; zukünftige zeigen ein Schloss und
  „noch X Tage“ und öffnen sich nicht. Geöffnete Türchen werden
  cremefarben markiert und in der GEOS.INI (Abschnitt
  `[GeoWeihnacht]`) für die laufende Saison gespeichert; in der
  nächsten Saison fangen alle wieder geschlossen an.
- **Rückblick** (7. Januar bis 31. August): Alle Türchen der
  vergangenen Saison sind offen, mit Countdown bis zum 1. Advent.
- **Vorfreude** (1. September bis zum Tag vor dem 1. Advent): Die
  Türchen bleiben verschlossen, mit Countdown. Die
  Weihnachtsgeschichte (Lukas 2) und „Stille Nacht“ sind immer offen.
- **Test-Schalter**: Menü „Kalender“ → „Test: alle Türchen öffnen“
  öffnet zum Prüfen auch zukünftige Tage. Er ist bei jedem Start aus,
  wird nicht gespeichert und markiert nichts als geöffnet.
- Wichtig: Die Systemuhr muss stimmen, sonst stimmt der Kalender nicht.

## Bedienung

- Türchen anklicken oder mit den Pfeiltasten wählen und Eingabe/
  Leertaste drücken. **L** öffnet die Weihnachtsgeschichte, **ESC**
  geht zurück, **F11** schaltet Vollbild, **F1** ruft die Hilfe.
- Lesetexte: Pfeile hoch/runter und Bild auf/ab scrollen, oder die
  Pfeil-Knöpfe am Rollbalken.
- Lieder: „Abspielen“/„Stopp“ oder Leertaste.
- Spiele: Maus oder Pfeiltasten; **R** oder „Neu starten“ mischt neu,
  bei den Lichtern die Tasten **1–4**, beim Fangen Leertaste/Klick
  zum Starten.
- Das Fenster startet mit 640 × 450 und lässt sich frei bis
  bildschirmfüllend vergrößern (Minimum 520 × 400). Menü „Ansicht“
  wechselt zwischen 16 Farben und Echtfarben. Das Info-Fenster
  (Menü „File“) schließt auch mit ESC – nur das Info-Fenster, das Programm läuft weiter.

## Installation

Nur **eine** der beiden Dateien in den Ordner **WORLD** kopieren und
im GeoManager **GeoWeihnacht** öffnen:

- [`fertig/gweihn.geo`](https://github.com/JMGeithain/freegeos-geoweihnacht/raw/refs/heads/main/fertig/gweihn.geo)
  (67.768 Byte) – normale Fassung, Download-Link
- [`fertig/gweihnec.geo`](https://github.com/JMGeithain/freegeos-geoweihnacht/raw/refs/heads/main/fertig/gweihnec.geo)
  (81.252 Byte) – EC-Fassung (mit Fehlerprüfung, zum Testen),
  Download-Link

Dazu die echte GeoWrite-Hilfe
[`fertig/GWEIHN.000`](https://github.com/JMGeithain/freegeos-geoweihnacht/raw/refs/heads/main/fertig/GWEIHN.000)
(16.936 Byte, Langname „GeoWeihnacht Hilfe“) in den Ordner
**USERDATA\HELP** kopieren. Quelle ist
`hilfe/HILFE-VORSCHLAG.TXT` (Kontext TOC), Vorschau:
![Hilfe](bilder/hilfe.png)

**F1 und Fragezeichen-Knopf** öffnen dieselbe Hilfe (Kontext TOC)
über die Oberfläche des Hauptfensters. In 1.3 stürzte F1 noch mit
KR-09 ab, sobald eine Hilfedatei vorhanden war; 1.3.1 behebt das
(siehe unten), die Hilfedatei darf also installiert bleiben.

Die Dateinamen sind wegen DOS 8.3 kurz; das Programm heißt
GeoWeihnacht. Symbol-Kennung (Token) `GWEI`, Hersteller-ID 16506.
Zeigt der GeoManager ein veraltetes oder falsches Symbol, den Ordner
aktualisieren bzw. den GeoManager neu starten; die Kennung wird beim
ersten Start eingetragen.

Einstellungen (Farben, Lautstärke, Instrument, geöffnete Türchen)
stehen in der GEOS.INI im Abschnitt `[GeoWeihnacht]`.

## Technik und Tests

- Quelltext in `GeoWeihnacht/` (`gweihn.goc`, `wlogic.goh` für
  Kalender/Geometrie/Spielregeln, `winhalt.goh` für die Inhalte),
  ausführlich auf Deutsch kommentiert. Die Inhalte erzeugt
  `tools/gen_inhalt.py`; dabei wird Lukas 2,1–20 gegen die
  GeoBibel-Daten (Luther 1912) geprüft, falls vorhanden. Das Symbol
  (64×40, 48×30, 32×20 und 15×15 Mini/Listenansicht) erzeugt
  `tools/make_icon.py`.
- **Schriften (1.1)**: Fast alle gezeichneten Texte nutzen jetzt die
  Systemschriftarten Berkeley (Fließtext, Geschichten, Lukas 2,
  Liedtexte, Einleitungen, Datum), Esquire (Knöpfe, Sonderknopf-Namen,
  Statuszeile, Tonart), Bison (Punktestand, Zusatz-Türchen-Daten,
  Kugelzahlen, Seitenzahl) und University (Programmname,
  Eintrags-Titel, große Türchenzahlen, Lichtnummern). Die Größen
  werden auf die in den Schriftdateien vorhandenen Bitmap-Größen
  gerundet, damit GEOS nicht unscharf skalieren muss; fehlt eine
  Schriftdatei, fällt GEOS auf seine Ersatzschrift zurück. Die
  Einfärbung bleibt wie in 1.0, weil die Textfarbe unabhängig von
  der Schrift gesetzt wird. Einzige Ausnahme: Menüs, Werkzeugleiste
  und Info-Dialog sind echte UI-Objekte und folgen dem eingestellten
  UI-Stil.
- **Echtzeit und Teilbilder (1.1)**: In 1.0 wurde bei jedem Ton das
  ganze Bild neu gemalt und der nächste Timer erst danach gestellt;
  kleine Verzögerungen summierten sich, die rote Note hinkte hinter
  der Musik her und eine Spielsekunde wurde länger als eine Sekunde.
  Jetzt richten sich Lied- und Spielzeit an der absoluten
  Systemzeit (`TimerGetCount`) aus: Überholte Noten werden
  übersprungen statt nachgeholt, Spielschritte werden aus der
  wirklich verstrichenen Zeit gerechnet (Nachholen begrenzt). Nach
  Rainers Metronom-Muster wird das neue Bild zuerst in eine
  bleibende, wiederverwendete HugeBitmap gemalt (`BMF_4BIT` bei
  16 Farben, `BMF_24BIT|BMT_COMPLEX` bei Echtfarben) und dann mit
  `GrDrawHugeBitmap` am Stück ausgegeben; bei Tonwechseln und in
  den Spielen nur der geänderte Bereich (alte/neue Note,
  Spielfeld, Karten, Kugeln, Punktestand). Schlägt die Bitmap fehl,
  wird wie bisher direkt gezeichnet. Freigegeben wird sie beim
  Größen-/Farbwechsel und beim Beenden.

- **Melodien und Lichter-Spiel (1.2)**: In 1.0/1.1 waren die
  Lieddauern in Achteln gerastert; Sechzehntel, punktierte Achtel
  und mehrere Phrasenenden gingen verloren und die Melodien
  „holperten“. Jetzt ist die Dauer-Einheit das Sechzehntel, alle
  neun Melodien sind gegen die oben genannten Vorlagen korrigiert,
  und das Notenblatt zeichnet dazu offene Köpfe, Hälse, ein oder
  zwei Fähnchen, Punkte und Haltebögen. Das frühere Lied am
  23. Dezember ist durch „Es ist ein Ros entsprungen“ ersetzt
  (Titel, Text, Melodie, Notenblatt und Einleitung). Beim Spiel
  „Lichterkette merken“ begann die Vorführung früher von selbst
  kurz nach dem Öffnen und nach einer geschafften Runde fast ohne
  Pause; jetzt wartet das Spiel im Ruhezustand auf den ausdrücklichen
  „Start“-Knopf, zeigt dann „Gut aufpassen …“, sperrt Eingaben
  während der Vorführung und stoppt alte Timer beim Verlassen und
  Neustart sicher. Auch die anderen Spiele wurden auf denselben
  Timer-Fehler geprüft.
- **Absturz-Härtung (1.3)**: Johannes meldete bei „O du fröhliche“
  (1. Feiertag, Test-Modus, kleines Fenster, rote Note in der
  dritten Zeile) die Systemmeldung „Fehlercode: KR-09“. KR-09 ist
  im PC/GEOS-Kern `KS_ILLEGAL_HANDLE`: Irgendwo wurde mit einem
  ungültigen, veralteten oder schon freigegebenen Handle
  gearbeitet. In Basebox ließ sich der Absturz nicht nachstellen –
  weder mit der exakten 1.2-Datei klein und maximiert in beiden
  Fassungen noch mit Zurück-Klick während des Abspielens, schnellem
  Abspielen/Stoppen/Zurück, F11 und Farbwechsel während des Liedes
  oder unter Speicherdruck (2 MB, GeoWrite daneben). Die konkrete
  Stelle ist damit nicht bewiesen; 1.3 härtet deshalb alle
  Handle-Lebenszyklen, statt nur eine vermutete Stelle zu flicken:
  Jede Wiedergabe trägt eine laufende Nummer, veraltete Noten- und
  Stopp-Meldungen werden verworfen (vorher konnte eine alte
  999-Stopp-Meldung ein neues Lied in der Anzeige beenden);
  Sound-Rückgaben werden ausgewertet und die Stimme bei einem
  Treiberfehler einmal frisch belegt statt mit einem möglicherweise
  toten Handle weiterzuarbeiten; Timer werden erst aus der
  Buchführung genommen und dann gestoppt, nie zweimal, und alte
  Timer-Meldungen lösen keinen Schritt mehr aus; der
  HugeBitmap-Puffer wird nur noch vom UI-Thread freigegeben, dem er
  gehört (vorher auch vom Prozess-Thread beim Beenden, parallel zum
  Zeichnen), merkt sich seine Clipboard-Datei und gibt Teilbilder
  nur mit geklemmtem, nicht leerem Rechteck aus; Noten-, Eintrags-
  und Liednummern werden vor jedem Zugriff geprüft (u. a. las
  `ActionLabel` im Kalender mit `sEntry = -1` vor dem Anfang der
  Eintragsliste); die Inhalts-Ressource ist nicht mehr verwerfbar
  (`no-discard` in `gweihn.gp`) und der Stack ist 8000 statt 6000
  Byte. Ob das den Absturz auf Johannes' System behebt, entscheidet
  sein Retest.
- Host-Prüfstand `test/main.c`: 6.586 Prüfungen, 0 Fehler
  (Adventssonntage 2023–2028 und 2020–2040, Saison-Phasen,
  Türchen-Logik, Geometrie bei drei Fenstergrößen, Inhalte, Lieder,
  Spielregeln, Schriftgrößen-Rundung, Echtzeit-Spielschritte,
  lückenlose Lied-Zeitpläne aller neun Lieder und seit 1.3 die
  Schutzprüfungen gegen veraltete Wiedergabe-Meldungen, ungültige
  Noten-/Eintragsnummern und verdrehte Teilbild-Rechtecke; der neue
  Prüfstand schlägt auf dem 1.2-Stand fehl, weil es diese
  Prüfungen dort nicht gab, und läuft auch mit
  AddressSanitizer/UBSan sauber). Bauen:
  `gcc -Wall -Wextra -o harness main.c && ./harness`
- **Sprechende Variablennamen (1.3.2, 27. Dezember 2026)**:
  Nur Umbenennung, Verhalten unverändert. Aus kurzen Namen
  wie `sVol`, `sBufBlock`, `CL_RED`, `W`/`H`, `memCards`
  und `playIdx` wurden `volumeSetting`, `bufferBitmapBlock`,
  `COLOR_RED`, `canvasWidth`/`canvasHeight`, `memoryCards`
  und `playingNoteIndex` (rund 220 Bezeichner in
  `gweihn.goc`, `wlogic.goh`, `winhalt.goh` samt Generator
  `tools/gen_inhalt.py` und Host-Test). Ressourcen-, Token-
  und Nachrichtennamen sowie alle sichtbaren Texte bleiben
  unverändert (String-Literale mechanisch gegen den
  1.3.1-Stand verglichen, einzige Änderung die
  Versionsanzeige); Hilfe `GWEIHN.000` und der F1-Fix aus
  1.3.1 sind unverändert enthalten. Geprüft: Host-Test
  6.586 Prüfungen, 0 Fehler (auch mit
  AddressSanitizer/UBSan); normale und EC-Fassung gebaut
  (Compiler 0 Warnungen/0 Fehler, gleiche Dateigrößen wie
  1.3.1); in Basebox (800 × 600) Start und Kalender,
  Türchen 9 mit Lied Abspielen/Stopp, F1-Hilfe im Kalender
  und in der Liedansicht (normal und EC), Info „Version
  1.3.2“ mit ESC geschlossen, sauber beendet. Noch nicht
  hochgeladen – erst Johannes' Retest.
- **F1-Hilfe (1.3.1, 25. Dezember 2026)**: Mit installierter
  Hilfedatei stürzte F1 in 1.3 mit KR-09 ab (auch mit minimaler
  Test-Hilfe), der Fragezeichen-Knopf oben rechts öffnete dieselbe
  Hilfe dagegen sauber. Ursache: Der eigene F1-Zweig rief
  `HelpSendHelpNotification()` mit String-Literalen aus dem
  beweglichen, verwerfbaren DrawCode-Segment auf. Diese Routine
  alloziert zuerst ihren Benachrichtigungs-Block – dabei können
  bewegliche Ressourcen verschoben werden – und kopiert die Texte
  erst danach über die alten Zeiger, die dann ins Leere zeigen.
  Beim Metronom liegt derselbe Aufruf im festen Standardsegment
  und geht, bei GeoDrum im beweglichen Segment und F1 bleibt
  wirkungslos. GeoWeihnacht löst die Hilfe jetzt gar nicht mehr
  selbst aus: F1 geht wie eine unbekannte Taste per
  `MSG_META_FUP_KBD_CHAR` an die Oberfläche weiter, die sie über
  `ATTR_GEN_HELP_FILE` (Programmobjekt) und
  `ATTR_GEN_HELP_CONTEXT "TOC"` (Hauptfenster) öffnet – genau der
  Weg des Fragezeichen-Knopfs, also nur eine einzige
  Hilfe-Auslösung und kein Doppel-Öffnen. In Basebox mit
  installierter Hilfe geprüft (800 × 600 und 640 × 480, normale
  und EC-Fassung, Compiler 0 Warnungen/0 Fehler): F1 öffnet die
  Hilfe im Kalender und in der Liedansicht, Contents und Scrollen
  gehen, Schließen lässt das Programm heil weiter bedienen,
  Fragezeichen-Knopf ebenso, Türchen „1. Feiertag“ mit
  Abspielen/Stopp und Info „Version 1.3.1“ (ESC schließt) ohne
  Regression. Screenshots farbkorrigiert in `shots131/`.
- In FreeGEOS/Basebox wirklich getestet (16. Dezember 2026, Version
  1.3, exakte Auslieferungsdateien in WORLD): „O du fröhliche“ im
  Test-Modus mehrfach vollständig durchgespielt, klein wie auf
  Johannes' Screenshot und maximiert, normale und EC-Fassung,
  dazu Stopp/Neustart, Zurück zum Kalender während des Abspielens
  und wieder hinein, schnelles Abspielen/Stoppen/Zurück, F11 und
  Menüwechsel während des Liedes; alle anderen acht Lieder
  mindestens einmal bis zum Ende; Info-Fenster zeigt Version 1.3
  und schließt mit ESC. Mit der 1.2-Datei wurde vorher vergeblich
  versucht, den KR-09-Absturz nachzustellen (siehe oben), auch
  unter Speicherdruck mit 2 MB. Die Screenshots in `bilder/` sind
  farbkorrigiert (Basebox vertauscht Rot/Blau in Aufnahmen).
- Ehrliche Grenzen: Der Klang lief in Basebox ohne Tonaufnahme
  (Dummy-Audio); ob Lautstärke, Instrument, Synchronität der
  Notenanzeige und Spieltempo auf dem Zielsystem stimmen, muss dort
  bestätigt werden. Ohne FM-Stimme läuft ein Lied stumm mit
  Noten-Hervorhebung weiter. Der Linker meldet große Segmente
  (feste Daten ca. 22 KB, weil alle Texte im Programm stehen); in
  Basebox mit 16 MB lief alles, auf sehr knappen Systemen bitte
  Rückmeldung geben.

## Bauen

Mit dem FreeGEOS-SDK (bluewaysw/pcgeos):

```
copy GeoWeihnacht %LOCAL_ROOT%\Appl\GWeihn
cd %LOCAL_ROOT%\Appl\GWeihn
mkmf
pmake depend
pmake gweihn.geo
pmake
```

Der Ordnername im SDK bestimmt den Geode-Namen, darum kurz `GWeihn`.

## Rechte

Geschichten, Gedicht, Rätsel und Ideen sind eigens für GeoWeihnacht
geschrieben. Lieder und Melodien sind gemeinfrei (u. a. Wilhelm Hey/
Friedrich Silcher, Karl Enslin, Eduard Ebel, Ernst Anschütz,
Melodie Köln/Speyer 1599, Satz Michael Praetorius (1609),
Christoph von Schmid/J. A. P. Schulz,
Joseph Mohr/Franz Xaver Gruber, Johannes Daniel Falk). Lukas 2 in
der Lutherbibel 1912 ist gemeinfrei. Lizenz: siehe `LICENSE`
(Apache-2.0).

## English summary

GeoWeihnacht 1.3.2 is a reusable Advent calendar for FreeGEOS. It reads
the system date, computes the four Sundays of Advent, and unlocks a
daily surprise from 1 December to 6 January: stories, poems, riddles,
craft and baking ideas, nine public-domain Christmas songs with drawn
sheet music and playback, and four mouse/keyboard games (memory,
catching snowflakes/stars/fireworks, light-sequence memory, number
guessing). Special buttons cover the Advent Sundays (large wreath
picture with exactly 1-4 lit candles), Christmas Eve, both Christmas holidays, New Year's Eve,
New Year's Day and Epiphany. The Christmas story (Luke 2:1–20,
Luther 1912, public domain) is the Christmas Eve highlight and is
always available via its own button. Version 1.2 corrects all nine
melodies note by note against published scores (sixteenth-note
durations, dots and ties), replaces one song with "Es ist ein Ros
entsprungen", and the light-sequence game now waits for an explicit
Start before showing its sequence. Version 1.3 hardens every handle
lifecycle after a KR-09 (illegal handle) crash reported during
"O du fröhliche" playback on real hardware: playback generation
numbers reject stale note/stop messages, sound-driver errors are
checked and the voice is re-allocated instead of reused blindly,
timers and the drawing buffer are only released by their owning
thread, and note/entry/rectangle bounds are checked before use. It uses the system fonts Berkeley, Esquire, Bison and University for almost all drawn
text (colours unchanged), a real treble clef taken from the
Notensatz app, and real-time song/game timing with partial
HugeBitmap redraws. Copy one of `fertig/gweihn.geo`
or `fertig/gweihnec.geo` into `WORLD`, copy the genuine GeoWrite
help file `fertig/GWEIHN.000` (long name "GeoWeihnacht Hilfe")
into `USERDATA\HELP`, and open GeoWeihnacht in the GeoManager.
Version 1.3.1 fixes the F1 crash (KR-09 with a help file
installed): the program no longer calls
HelpSendHelpNotification() with string literals from its movable
DrawCode segment, but passes F1 up to the interface, which opens
the same help as the question-mark button. A clearly labelled test switch in the Calendar menu opens
all doors for checking; it is off by default and never saved.
