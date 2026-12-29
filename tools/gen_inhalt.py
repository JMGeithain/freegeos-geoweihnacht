#!/usr/bin/env python3
"""Inhalte von GeoWeihnacht erzeugen: GeoWeihnacht/winhalt.goh.

Hier stehen alle 41 Kalendereintraege (1. Dezember bis
6. Januar plus vier Adventssonntage), der immer erreichbare
Eintrag "Weihnachtsgeschichte (Lukas 2)" und das Lied
"Stille Nacht" als Sondereintrag. Geschichten, Gedichte,
Raetsel und Ideen sind eigens fuer GeoWeihnacht geschrieben.
Die Lieder sind gemeinfreie traditionelle Weihnachtslieder;
Melodien und erste Strophen folgen den ueberlieferten
Fassungen. Die Weihnachtsgeschichte ist Lukas 2,1-20 in der
Lutherbibel 1912 (gemeinfrei). Wenn die GeoBibel-Datenbank
im Workspace vorhanden ist, prueft dieses Skript den Text
Vers fuer Vers gegen sie und bricht bei Abweichung ab.

Aufruf:  python3 tools/gen_inhalt.py
"""
import os, struct, sys

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)

# ------------------------------------------------------------------
# Weihnachtsgeschichte: Lukas 2,1-20, Lutherbibel 1912.
# Wortlaut aus der GeoBibel-Datenbank (BIBEL.DAT, Luther 1912,
# Quelle eBible.org deu1912), unten gegen sie geprueft.
# ------------------------------------------------------------------
LUKAS_VERSE = [
    "Es begab sich aber zu der Zeit, daß ein Gebot von dem Kaiser Augustus ausging, daß alle Welt geschätzt würde.",
    "Und diese Schätzung war die allererste und geschah zu der Zeit, da Cyrenius Landpfleger von Syrien war.",
    "Und jedermann ging, daß er sich schätzen ließe, ein jeglicher in seine Stadt.",
    "Da machte sich auch auf Joseph aus Galiläa, aus der Stadt Nazareth, in das jüdische Land zur Stadt Davids, die da heißt Bethlehem, darum daß er von dem Hause und Geschlechte Davids war,",
    "auf daß er sich schätzen ließe mit Maria, seinem vertrauten Weibe, die ward schwanger.",
    "Und als sie daselbst waren, kam die Zeit, da sie gebären sollte.",
    "Und sie gebar ihren ersten Sohn und wickelte ihn in Windeln und legte ihn in eine Krippe; denn sie hatten sonst keinen Raum in der Herberge.",
    "Und es waren Hirten in derselben Gegend auf dem Felde bei den Hürden, die hüteten des Nachts ihre Herde.",
    "Und siehe, des HERRN Engel trat zu ihnen, und die Klarheit des HERRN leuchtete um sie; und sie fürchteten sich sehr.",
    "Und der Engel sprach zu ihnen: Fürchtet euch nicht! siehe, ich verkündige euch große Freude, die allem Volk widerfahren wird;",
    "denn euch ist heute der Heiland geboren, welcher ist Christus, der HERR, in der Stadt Davids.",
    "Und das habt zum Zeichen: ihr werdet finden das Kind in Windeln gewickelt und in einer Krippe liegen.",
    "Und alsbald war da bei dem Engel die Menge der himmlischen Heerscharen, die lobten Gott und sprachen:",
    "Ehre sei Gott in der Höhe und Frieden auf Erden und den Menschen ein Wohlgefallen.",
    "Und da die Engel von ihnen gen Himmel fuhren, sprachen die Hirten untereinander: Laßt uns nun gehen gen Bethlehem und die Geschichte sehen, die da geschehen ist, die uns der HERR kundgetan hat.",
    "Und sie kamen eilend und fanden beide, Maria und Joseph, dazu das Kind in der Krippe liegen.",
    "Da sie es aber gesehen hatten, breiteten sie das Wort aus, welches zu ihnen von diesem Kinde gesagt war.",
    "Und alle, vor die es kam, wunderten sich der Rede, die ihnen die Hirten gesagt hatten.",
    "Maria aber behielt alle diese Worte und bewegte sie in ihrem Herzen.",
    "Und die Hirten kehrten wieder um, priesen und lobten Gott um alles, was sie gehört und gesehen hatten, wie denn zu ihnen gesagt war.",
]

def check_lukas_against_geobibel():
    """Lukas-Text gegen BIBEL.DAT der GeoBibel pruefen, falls da."""
    candidates = [
        os.path.join(root, "..", "geoworks-geobibel", "BIBEL.DAT"),
        os.path.expanduser("~/workspace/geoworks-geobibel/BIBEL.DAT"),
    ]
    path = next((p for p in candidates if os.path.exists(p)), None)
    if not path:
        print("Hinweis: keine GeoBibel-BIBEL.DAT gefunden, "
              "Lukas-Text nicht gegengeprueft.")
        return
    data = open(path, "rb").read()
    assert data[:4] == b"GBIB", "BIBEL.DAT: falscher Kopf"
    idx_off, = struct.unpack("<I", data[8:12])
    # Buch 41 = Lukas, erstes Kapitel (0-basiert) aus der Buchtabelle
    first_chap, = struct.unpack("<H", data[16 + 41 * 3 + 1:16 + 41 * 3 + 3])
    chap = first_chap + 1                     # Kapitel 2
    off, = struct.unpack("<I", data[idx_off + (chap * 2) * 8:
                                     idx_off + (chap * 2) * 8 + 4])
    hdr = data[off:off + 16]
    assert hdr[:2] == b"GR" and hdr[3] == 0 and hdr[4] == 41 \
        and hdr[5] == 2, "BIBEL.DAT: falscher Datensatzkopf"
    comp_len, raw_len = struct.unpack("<HH", hdr[8:12])
    comp = data[off + 16:off + 16 + comp_len]
    # LZ77 wie in GeoBibel (siehe deren build_bibel_dat.py)
    out, i = bytearray(), 0
    while i < len(comp) and len(out) < raw_len:
        ctrl = comp[i]; i += 1
        if ctrl < 128:
            out.extend(comp[i:i + ctrl + 1]); i += ctrl + 1
        else:
            length = (ctrl & 0x0F) + 3
            o = (((ctrl >> 4) & 7) << 8 | comp[i]) + 1; i += 1
            start = len(out) - o
            for k in range(length):
                out.append(out[start + k])
    verses = bytes(out).decode("mac_roman").split("\n")
    for n, want in enumerate(LUKAS_VERSE, 1):
        got = verses[n - 1].strip()
        if got != want:
            raise SystemExit(
                f"Lukas 2,{n} weicht von GeoBibel ab:\n"
                f"  hier:    {want}\n  GeoBibel:{got}")
    print("Lukas 2,1-20 gegen GeoBibel (Luther 1912) geprueft: "
          "alle 20 Verse gleich.")

LUKAS_TEXT = (
    "Die Weihnachtsgeschichte nach Lukas, Kapitel 2, Verse 1 bis 20.\n"
    "Übersetzung: Lutherbibel 1912 (gemeinfrei), wie in der GeoBibel.\n\n"
    + "\n\n".join(f"{n}  {v}" for n, v in enumerate(LUKAS_VERSE, 1))
    + "\n\nFrohe Weihnachten! Mit dem Knopf oben rechts kannst du "
      "anschließend 'Stille Nacht' als Notenblatt öffnen und "
      "abspielen lassen."
)

# ------------------------------------------------------------------
# Lieder. Noten als "Ton:Dauer" in SECHZEHNTELN (Version 1.2),
# R = Pause, "~" hinter der Dauer = Haltebogen zur naechsten
# Note gleicher Tonhoehe. Englische Tonnamen (B = H, Bb = B),
# Zahl = Oktave (C4 = mittleres C). unit = Millisekunden je
# Sechzehntel; eine Viertelnote dauert also 4*unit.
#
# Warum Sechzehntel? In 1.0/1.1 war die kleinste Einheit ein
# Achtel. Dadurch fielen punktierte Achtel mit Sechzehntel
# (Stille Nacht, O Tannenbaum), die Sechzehntel-Figur bei
# "klingelingeling" und mehrere Punktierungen weg oder wurden
# auf Achtel gestreckt - die Melodien "holperten", wie Johannes
# am 16.12.2026 meldete. Alle neun Lieder sind fuer 1.2 Note
# fuer Note gegen die unten je Lied genannte Vorlage geprueft
# (Tonhoehe UND Dauer); die erwarteten Folgen stehen zusaetzlich
# ausdruecklich im Host-Test (test/main.c) und als MIDI-Dateien
# unter test/midi/ (tools/make_midi.py).
# ------------------------------------------------------------------
SONGS = [
    # 0 Alle Jahre wieder (C-Dur, 4/4)
    # Vorlage: LilyPond-Wiki "Alle Jahre wieder/score"
    # (lilypond.miraheze.org): g4. a8 g4 f4 e2 d2 |
    # c4 d8 e8 f4 e4 d2. r4 | e4 g4 a4 g4 c'2 h4 a4 |
    # g4 f8 e8 f4 g4 e2. r4. Anfang also punktierte Viertel
    # plus Achtel (in 1.1 zwei gleich lange Viertel), die
    # Phrasenenden punktierte Halbe plus Viertelpause.
    dict(title="Alle Jahre wieder", unit=125, key="C-Dur",
         notes="G4:6 A4:2 G4:4 F4:4 E4:8 D4:8 "
               "C4:4 D4:2 E4:2 F4:4 E4:4 D4:12 R:4 "
               "E4:4 G4:4 A4:4 G4:4 C5:8 B4:4 A4:4 "
               "G4:4 F4:2 E4:2 F4:4 G4:4 E4:12 R:4",
         lyrics="Alle Jahre wieder\nkommt das Christuskind\n"
                "auf die Erde nieder,\nwo wir Menschen sind.\n\n"
                "Text: Wilhelm Hey (1837), Melodie: Friedrich Silcher (1842)."),
    # 1 Kling, Gloeckchen (F-Dur, 2/4)
    # Vorlage: englische Wikipedia "Kling, Glöckchen" mit
    # LilyPond-Melodie: c'4 a8 bes8 | c'16 d' c' d' c'4 |
    # bes4 g8 c'8 | a2 | g8 g a f | a4 g4 | bes8 bes c' g |
    # bes4 a4 | g8 g a h | c'4 g4 | a8 d' c' h | d'4 c'4 |
    # dann die ersten vier Takte noch einmal. Das
    # "klingelingeling" sind also vier Sechzehntel plus
    # Viertel; in 1.1 fehlten zwei Wiederholungen und die
    # Figur war auf Achtel gestreckt - darum stimmte schon
    # der Anfang nicht. h = H (Ausweichung nach C-Dur).
    dict(title="Kling, Glöckchen", unit=130, key="F-Dur",
         notes="C5:4 A4:2 Bb4:2 C5:1 D5:1 C5:1 D5:1 C5:4 "
               "Bb4:4 G4:2 C5:2 A4:8 "
               "G4:2 G4:2 A4:2 F4:2 A4:4 G4:4 "
               "Bb4:2 Bb4:2 C5:2 G4:2 Bb4:4 A4:4 "
               "G4:2 G4:2 A4:2 B4:2 C5:4 G4:4 "
               "A4:2 D5:2 C5:2 B4:2 D5:4 C5:4 "
               "C5:4 A4:2 Bb4:2 C5:1 D5:1 C5:1 D5:1 C5:4 "
               "Bb4:4 G4:2 C5:2 A4:8",
         lyrics="Kling, Glöckchen, klingelingeling,\nkling, Glöckchen, kling!\n"
                "Lasst mich ein, ihr Kinder,\nist so kalt der Winter,\n"
                "öffnet mir die Türen,\nlasst mich nicht erfrieren.\n"
                "Kling, Glöckchen, klingelingeling,\nkling, Glöckchen, kling!\n\n"
                "Text: Karl Enslin (1854), Melodie überliefert."),
    # 2 Lasst uns froh und munter sein (C-Dur, 4/4)
    # Vorlage: englische Wikipedia, LilyPond in D-Dur, hier
    # nach C-Dur transponiert: a4 a a8 h8 a8 g8 | fis4 fis
    # fis r | ... Richtig sind Viertel mit Achtelpaaren an
    # den Phrasenenden und Viertelpausen nach "sein" und
    # "freun". In 1.1 war fast alles gleichmaessig in Achteln
    # eingetragen - "bis ins Unkenntliche" (Johannes).
    dict(title="Lasst uns froh und munter sein", unit=120, key="C-Dur",
         notes="G4:4 G4:4 G4:2 A4:2 G4:2 F4:2 E4:4 E4:4 E4:4 R:4 "
               "F4:4 F4:4 F4:2 G4:2 F4:2 E4:2 D4:4 D4:4 D4:4 R:4 "
               "C4:4 D4:4 E4:4 F4:4 G4:2 A4:2 G4:2 A4:2 G4:8 "
               "C5:4 G4:4 G4:2 A4:2 G4:2 F4:2 E4:4 D4:4 G4:8 "
               "C5:4 G4:4 G4:2 A4:2 G4:2 F4:2 E4:4 D4:4 C4:8",
         lyrics="Lasst uns froh und munter sein\nund uns recht von Herzen freun!\n"
                "Lustig, lustig, traleralera!\nBald ist Nikolausabend da,\n"
                "bald ist Nikolausabend da!\n\nVolkslied, 19. Jahrhundert."),
    # 3 Leise rieselt der Schnee (C-Dur, 6/8)
    # Vorlage: Notenbeispiel der deutschsprachigen Wikipedia
    # (G-Dur, 6/8): h4 h8 a h a | g4.~g4 r8 | g4 e8 g fis e |
    # d4.~d4 r8 | a8 gis a c' h a | g4.~g4 r8 |
    # a8. e16 e8 fis e fis | g4.~g4 r8. Hier nach C-Dur
    # transponiert (Tonhoehen wie in 1.1, die stimmten fast);
    # korrigiert sind die Dauern: erste Note Viertel, die
    # Zeilenenden fuenf Achtel (punktierte Viertel plus
    # Viertel im Haltebogen) plus Achtelpause und in der
    # letzten Zeile punktierte Achtel plus Sechzehntel.
    # Aus Gis wird beim Transponieren Cis.
    dict(title="Leise rieselt der Schnee", unit=160, key="C-Dur",
         notes="E5:4 E5:2 D5:2 E5:2 D5:2 C5:6~ C5:4 R:2 "
               "C5:4 A4:2 C5:2 B4:2 A4:2 G4:6~ G4:4 R:2 "
               "D5:2 C#5:2 D5:2 F5:2 E5:2 D5:2 C5:6~ C5:4 R:2 "
               "D5:3 A4:1 A4:2 B4:2 A4:2 B4:2 C5:6~ C5:4 R:2",
         lyrics="Leise rieselt der Schnee,\nstill und starr liegt der See,\n"
                "weihnachtlich glänzet der Wald:\n"
                "Freue dich, 's Christkind kommt bald!\n\n"
                "Text: Eduard Ebel (1895), Melodie überliefert."),
    # 4 O Tannenbaum (G-Dur, 3/4, Achtel-Auftakt)
    # Vorlage: deutschsprachige Wikipedia "O Tannenbaum",
    # LilyPond-Notenbeispiel: d8 | g8. g16 g4 a4 |
    # h8. h16 h4. h8 | a8 h8 c'4 fis4 | a4 g4 r8, Mittelteil
    # d'8 | d'8 h8 e'4. d'8 | d'8 c'8 c'4. c'8 |
    # c'8 a8 d'4. c'8 | c'8 h8 h4 r8, dann Anfangsteil noch
    # einmal mit Schluss a4 g2. Die punktierten Achtel mit
    # Sechzehntel auf G und H sind das Kennzeichen des Lieds;
    # in 1.1 waren sie zu gleichmaessigen Schritten geglaettet.
    dict(title="O Tannenbaum", unit=125, key="G-Dur",
         notes="D4:2 G4:3 G4:1 G4:4 A4:4 B4:3 B4:1 B4:6 B4:2 "
               "A4:2 B4:2 C5:4 F#4:4 A4:4 G4:4 R:2 D5:2 "
               "D5:2 B4:2 E5:6 D5:2 D5:2 C5:2 C5:6 C5:2 "
               "C5:2 A4:2 D5:6 C5:2 C5:2 B4:2 B4:4 R:2 D4:2 "
               "G4:3 G4:1 G4:4 A4:4 B4:3 B4:1 B4:6 B4:2 "
               "A4:2 B4:2 C5:4 F#4:4 A4:4 G4:8",
         lyrics="O Tannenbaum, o Tannenbaum,\nwie grün sind deine Blätter!\n"
                "Du grünst nicht nur zur Sommerzeit,\n"
                "nein, auch im Winter, wenn es schneit.\n"
                "O Tannenbaum, o Tannenbaum,\nwie grün sind deine Blätter!\n\n"
                "Text: Ernst Anschütz (1824), Melodie überliefert."),
    # 5 Es ist ein Ros entsprungen (F-Dur) - Ersatzlied fuer
    # den 23. Dezember, weil Johannes den militaerischen Text
    # des bisherigen Lieds nicht schoen fand. Gewaehlt, weil
    # sich die Melodie Note fuer Note sicher belegen laesst:
    # Vorlage ist der Sopran des Praetorius-Satzes (1609) in
    # der LilyPond-Datei der Choral Public Domain Library
    # (cpdl.org, Praetorius_-_Es_ist_ein_Ros_entsprungen.ly):
    # c'2 | c'4 c' d' c' | c'2 a2 bes2 | a4 g2 f2 e4 |
    # f2 c'2 | (Stollen wiederholt, Ende f2 r4 a4) |
    # g4 e4 f4 d4 | c2 r4 c'4 | c'4 c' d' c' |
    # c'2 a2 bes2 | a4 g2 f2 e4 | f2. Die Tonfolge deckt
    # sich mit der taktweisen Uebersicht bei Sheet2Play
    # (F-Dur, Auftakt c''). Melodie: Koeln/Speyer 1599.
    dict(title="Es ist ein Ros entsprungen", unit=180, key="F-Dur",
         notes="C5:8 C5:4 C5:4 D5:4 C5:4 C5:8 A4:8 Bb4:8 "
               "A4:4 G4:8 F4:8 E4:4 F4:8 C5:8 "
               "C5:4 C5:4 D5:4 C5:4 C5:8 A4:8 Bb4:8 "
               "A4:4 G4:8 F4:8 E4:4 F4:8 R:4 A4:4 "
               "G4:4 E4:4 F4:4 D4:4 C4:8 R:4 C5:4 "
               "C5:4 C5:4 D5:4 C5:4 C5:8 A4:8 Bb4:8 "
               "A4:4 G4:8 F4:8 E4:4 F4:8",
         lyrics="Es ist ein Ros entsprungen\naus einer Wurzel zart,\n"
                "wie uns die Alten sungen:\nvon Jesse kam die Art\n"
                "und hat ein Blümlein bracht\nmitten im kalten Winter,\n"
                "wohl zu der halben Nacht.\n\n"
                "Melodie: Köln/Speyer 1599, Satz: Michael Praetorius (1609)."),
    # 6 Ihr Kinderlein, kommet (C-Dur, 2/4, Achtel-Auftakt)
    # Vorlage: LilyPond-Wiki "Ihr Kinderlein kommet", Sopran:
    # g8 g4 e8 g8 g4 e8 g8 f4 d8 f8 e4 r8 (zweimal),
    # e8 d4 d8 d8 f4 f8 f8 e4 e8 e8 a4 r8
    # a8 g4 g8 g8 c'4 g8 e8 f4 d8 h8 c4. In 1.1 waren alle
    # Toene gleich lang (Viertel) und die Achtelpausen an den
    # Phrasenenden fehlten.
    dict(title="Ihr Kinderlein, kommet", unit=120, key="C-Dur",
         notes="G4:2 G4:4 E4:2 G4:2 G4:4 E4:2 G4:2 F4:4 D4:2 F4:2 E4:4 R:2 "
               "G4:2 G4:4 E4:2 G4:2 G4:4 E4:2 G4:2 F4:4 D4:2 F4:2 E4:4 R:2 "
               "E4:2 D4:4 D4:2 D4:2 F4:4 F4:2 F4:2 E4:4 E4:2 E4:2 A4:4 R:2 "
               "A4:2 G4:4 G4:2 G4:2 C5:4 G4:2 E4:2 F4:4 D4:2 B3:2 C4:6",
         lyrics="Ihr Kinderlein, kommet, o kommet doch all!\n"
                "Zur Krippe her kommet in Bethlehems Stall\n"
                "und seht, was in dieser hochheiligen Nacht\n"
                "der Vater im Himmel für Freude uns macht!\n\n"
                "Text: Christoph von Schmid, Melodie: J. A. P. Schulz (1794)."),
    # 7 Stille Nacht (C-Dur, 6/8)
    # Vorlage: LilyPond-Wiki "Stille Nacht, heilige Nacht"
    # (moderne Fassung in C-Dur): g8. a16 g8 e4. (zweimal) |
    # d'4 d'8 h4. | c'4 c'8 g4. | a4 a8 c'8. h16 a8 |
    # g8. a16 g8 e4. | a4 a8 c'8. h16 a8 | g8. a16 g8 e4. |
    # d'8. d'16 d'8 f'8. d'16 h8 | c'4. e'4. |
    # c'8. g16 e8 g8. f16 d8 | c2. Besonders der Schluss
    # ("schlaf in himmlischer Ruh") ist jetzt exakt: In 1.1
    # standen dort flache Achtel-Dauern, darum holperte es
    # am Schluss, wie Johannes meldete. Auch der Anfang ist
    # punktierte Achtel plus Sechzehntel, nicht 3:1 in Achteln.
    dict(title="Stille Nacht", unit=170, key="C-Dur",
         notes="G4:3 A4:1 G4:2 E4:6 G4:3 A4:1 G4:2 E4:6 "
               "D5:4 D5:2 B4:6 C5:4 C5:2 G4:6 "
               "A4:4 A4:2 C5:3 B4:1 A4:2 G4:3 A4:1 G4:2 E4:6 "
               "A4:4 A4:2 C5:3 B4:1 A4:2 G4:3 A4:1 G4:2 E4:6 "
               "D5:3 D5:1 D5:2 F5:3 D5:1 B4:2 C5:6 E5:6 "
               "C5:3 G4:1 E4:2 G4:3 F4:1 D4:2 C4:12",
         lyrics="Stille Nacht, heilige Nacht!\nAlles schläft, einsam wacht\n"
                "nur das traute, hochheilige Paar.\n"
                "Holder Knabe im lockigen Haar,\n"
                "schlaf in himmlischer Ruh,\nschlaf in himmlischer Ruh!\n\n"
                "Text: Joseph Mohr (1816), Melodie: Franz Xaver Gruber (1818)."),
    # 8 O du froehliche (C-Dur, 4/4)
    # Vorlage: englische Wikipedia "O du fröhliche" mit
    # LilyPond-Melodie (2/2): g2 a2 g4. f8 e4 f4 (zweimal) |
    # g2 g2 a2 h4 c'4 | h2 a2 g1 | d4. e8 d4 e4 |
    # f4. g8 f2 | e4. f8 e4 f4 | g4. a8 g2 |
    # c'4 h4 a4 g4 | c'4 a4 g4 f4 | e2 d2 | c2. r4
    # (Schluss wie in der LilyPond-Datei im
    # oberschwingungen-Git). Johannes meldete: "nur in der
    # Mitte zwei Noten im Rhythmus verkehrt" - das waren bei
    # "gnadenbringende" das A (zu kurz: Viertel statt Halbe)
    # und das hohe C (zu lang: Halbe statt Viertel); jetzt
    # A4:8 B4:4 C5:4 wie in der Vorlage.
    dict(title="O du fröhliche", unit=140, key="C-Dur",
         notes="G4:8 A4:8 G4:6 F4:2 E4:4 F4:4 "
               "G4:8 A4:8 G4:6 F4:2 E4:4 F4:4 "
               "G4:8 G4:8 A4:8 B4:4 C5:4 B4:8 A4:8 G4:16 "
               "D4:6 E4:2 D4:4 E4:4 F4:6 G4:2 F4:8 "
               "E4:6 F4:2 E4:4 F4:4 G4:6 A4:2 G4:8 "
               "C5:4 B4:4 A4:4 G4:4 C5:4 A4:4 G4:4 F4:4 "
               "E4:8 D4:8 C4:12 R:4",
         lyrics="O du fröhliche, o du selige,\ngnadenbringende Weihnachtszeit!\n"
                "Welt ging verloren, Christ ist geboren:\n"
                "Freue, freue dich, o Christenheit!\n\n"
                "Text: Johannes Daniel Falk (1816), Melodie: sizilianisch, "
                "18. Jahrhundert."),
]

# ------------------------------------------------------------------
# Eintraege: (Art, Parameter, Titel, Text/Einleitung)
# Parameter: Liednummer bei KIND_SONG, sonst Schwierigkeit/Thema
# bzw. bei Texten der verknuepfte Sondereintrag oder -1.
# Reihenfolge: 1.-31.12., 1.-6.1., 1.-4. Advent, Lukas, Stille Nacht.
# ------------------------------------------------------------------
T, S, M, C, L, G = "TEXT", "SONG", "MEMORY", "CATCH", "LIGHTS", "GUESS"
ENTRIES = [
 # --- Dezember ---
 (T,-1,"Der erste Stern",
  "Am ersten Dezemberabend stand die kleine Lena am Fenster und "
  "zählte die Lichter in der Straße. Eins, zwei, drei - und dann "
  "blieb sie an einem hellen Punkt über den Dächern hängen.\n\n"
  "'Das ist der erste Stern', sagte Großvater. 'Wer ihn sieht, "
  "darf sich etwas wünschen. Aber nicht für sich allein.'\n\n"
  "Lena dachte lange nach. Dann wünschte sie sich, dass in "
  "diesem Advent jeder Mensch einen warmen Platz und einen "
  "freundlichen Blick bekommen sollte. Großvater nickte. "
  "'Das ist ein guter Wunsch. Den müssen wir nur noch "
  "gemeinsam wahr machen.'\n\n"
  "Und so begann ihr Advent: mit einem Stern, einem Wunsch "
  "und der ersten guten Tat gleich am nächsten Morgen."),
 (T,-1,"Ein Brief ans Christkind",
  "Heute ist ein guter Tag für einen Brief. Nicht nur mit "
  "Wünschen für dich, sondern auch mit einem Dankeschön.\n\n"
  "Schreibe drei Dinge auf, über die du dich in diesem Jahr "
  "gefreut hast. Dann einen Wunsch für einen anderen Menschen. "
  "Und erst zum Schluss, was du dir selbst wünschst.\n\n"
  "Wer mag, legt den Brief in einen Umschlag ans Fenster. "
  "Ob das Christkind ihn abholt, weiß niemand so genau - aber "
  "aufgeschriebene Wünsche gehen erstaunlich oft in Erfüllung, "
  "weil man sie selbst nicht mehr vergisst."),
 (M,6,"Memory: Weihnachtssymbole",
  "Finde die Paare! Hinter den Karten verstecken sich Stern, "
  "Baum, Kerze, Glocke, Kugel und Schneeflocke - jedes Symbol "
  "zweimal. Klicke zwei Karten an oder wähle sie mit den "
  "Pfeiltasten und der Eingabetaste. Mit 'Neu starten' wird "
  "neu gemischt."),
 (T,-1,"Basteln: Papierstern",
  "Du brauchst: ein quadratisches Blatt Papier, eine Schere "
  "und etwas Geduld.\n\n"
  "1. Falte das Blatt zweimal zur Hälfte, so dass ein "
  "kleines Quadrat entsteht.\n"
  "2. Falte es noch einmal diagonal zum Dreieck.\n"
  "3. Schneide an den offenen Kanten kleine Dreiecke und "
  "Halbkreise heraus - aber nicht zu viel!\n"
  "4. Falte vorsichtig auf: fertig ist dein Stern.\n\n"
  "Am Fenster sieht er besonders schön aus, wenn abends das "
  "Licht hindurchscheint. Kein Stern wird wie der andere - "
  "genau wie bei den echten."),
 (S,1,"Lied: Kling, Glöckchen",
  "Ein fröhliches Lied zum Nikolausabend. Mit 'Abspielen' "
  "erklingt die Melodie, die klingende Note leuchtet im "
  "Notenblatt. Sing einfach mit!"),
 (S,2,"Nikolaus: Lasst uns froh und munter sein",
  "Heute ist Nikolaustag! Dieses Lied singt man am "
  "Nikolausabend, wenn die Stiefel vor der Tür stehen. "
  "Notenblatt ansehen, abspielen lassen und mitsingen."),
 (C,0,"Spiel: Schneeflocken fangen",
  "Es schneit! Bewege den Korb mit der Maus oder den "
  "Pfeiltasten links und rechts und fange Sterne und "
  "Schneeflocken, bevor sie den Boden erreichen. Jede "
  "gefangene Flocke gibt Punkte. Nach 45 Sekunden ist "
  "Schluss - wie viele schaffst du?"),
 (T,-1,"Rätsel am Fenster",
  "Drei Rätsel für einen gemütlichen Abend. Die Antworten "
  "stehen weiter unten - erst raten, dann nachsehen!\n\n"
  "1. Ich habe Nadeln und kann doch nicht nähen. Was bin ich?\n"
  "2. Je mehr von mir da ist, desto weniger siehst du. Was bin ich?\n"
  "3. Ich falle, ohne mir weh zu tun, und decke alles weiß zu. "
  "Was bin ich?\n\n"
  "Antworten: 1. Der Tannenbaum. 2. Die Dunkelheit. "
  "3. Der Schnee."),
 (S,3,"Lied: Leise rieselt der Schnee",
  "Ein ruhiges Winterlied für einen stillen Abend. "
  "Abspielen, Noten mitlesen und leise mitsingen."),
 (L,3,"Spiel: Lichterkette merken",
  "Drücke 'Start', dann blinkt dir die Lichterkette eine "
  "Reihenfolge vor. Merke sie dir und klicke die Lichter "
  "danach in derselben "
  "Reihenfolge an (oder drücke die Tasten 1 bis 4). Jede "
  "Runde wird ein Licht länger. Wie weit kommst du?"),
 (T,-1,"Backen: Lebkuchenherzen",
  "Ein einfaches Rezept für duftende Herzen (ca. 20 Stück):\n\n"
  "250 g Honig, 100 g Zucker und 100 g Butter erwärmen, "
  "bis alles flüssig ist. Abkühlen lassen. 500 g Mehl, "
  "1 Teelöffel Natron, 2 Teelöffel Lebkuchengewürz und "
  "1 Ei unterkneten. Teig eine Stunde ruhen lassen.\n\n"
  "Ausrollen, Herzen ausstechen und bei 180 Grad etwa "
  "10 Minuten backen. Mit Zuckerguss verzieren - und "
  "mindestens eines verschenken, das gehört dazu."),
 (S,4,"Lied: O Tannenbaum",
  "Das bekannteste Lied über den Weihnachtsbaum. "
  "Notenblatt ansehen, abspielen lassen und mitsingen."),
 (G,24,"Spiel: Kugelraten",
  "An einem Zweig hängt eine goldene Kugel - aber an welchem "
  "Platz von 1 bis 24? Klicke eine Zahl an oder wähle sie mit "
  "den Pfeiltasten und der Eingabetaste. Nach jedem Versuch "
  "sagt dir GeoWeihnacht, ob die Kugel weiter links oder "
  "rechts hängt. Schaffst du es mit wenigen Versuchen?"),
 (T,-1,"Die kleine Glocke",
  "Im Turm der alten Kirche hing eine kleine Glocke, die "
  "fast nie läuten durfte. Die großen Glocken waren lauter "
  "und wichtiger, sagte der Küster.\n\n"
  "In der Adventszeit aber fror eines Nachts das Seil der "
  "großen Glocke fest. Da stieg der Küster hinauf und zog "
  "am Seil der kleinen. Ihr Ton war hell und klar und trug "
  "über die verschneiten Dächer bis in jedes Fenster.\n\n"
  "Seitdem läutet die kleine Glocke an jedem Adventssonntag "
  "zuerst. Denn manchmal, so sagt der Küster, braucht es "
  "keine laute Stimme - nur eine, die zur rechten Zeit klingt."),
 (T,-1,"Gedicht: Adventsabend",
  "Der Abend legt sein blaues Tuch\n"
  "behutsam auf die Dächer,\n"
  "ein Fenster leuchtet, warm und gut,\n"
  "wie ein geöffneter Fächer.\n\n"
  "Die Kerze flackert, still und klein,\n"
  "der Tee dampft in der Tasse,\n"
  "und draußen tanzt im Lampenschein\n"
  "der Schnee durch jede Gasse.\n\n"
  "So wartet man, so hofft man sacht\n"
  "auf das, was kommen mag:\n"
  "ein Licht in dunkler Winternacht,\n"
  "ein neuer, heller Tag."),
 (M,8,"Memory: Großes Weihnachtsmemory",
  "Jetzt wird es schwieriger: acht Paare statt sechs! "
  "Stern, Baum, Kerze, Glocke, Kugel, Schneeflocke, "
  "Geschenk und Mond warten auf ihre Zwillinge. "
  "Klicke zwei Karten an oder wähle mit Pfeiltasten "
  "und Eingabetaste."),
 (T,-1,"Basteln: Duftorange",
  "Ein Weihnachtsduft fürs ganze Zimmer, ganz ohne "
  "Kaufhaus: Nimm eine Orange und stecke Nelken in die "
  "Schale - als Stern, als Reihe oder als Muster.\n\n"
  "Wer mag, bindet ein rotes Band darum und hängt die "
  "Orange ans Fenster oder an den Baum. Sie duftet "
  "wochenlang nach Weihnachten und trocknet langsam ein.\n\n"
  "Tipp: Mit einem Zahnstocher lassen sich die Löcher "
  "vorstechen, dann geht das Stecken leichter."),
 (T,-1,"Der Schneemann und der Mond",
  "Der Schneemann im Garten hatte eine Möhre als Nase und "
  "einen alten Schal um den Hals. Jede Nacht erzählte er "
  "dem Mond, was er am Tag gesehen hatte: Kinder mit "
  "Schlitten, einen Hund im Schnee, Rauch aus den Kaminen.\n\n"
  "'Und was wünschst du dir?', fragte der Mond eines Nachts.\n\n"
  "'Dass ich nicht schmelze', sagte der Schneemann. 'Aber "
  "wenn der Frühling kommt, dann soll aus mir Wasser werden "
  "für die ersten Blumen. Dann habe ich alles gehabt: "
  "Winter und Frühling.'\n\n"
  "Der Mond lächelte. So einen klugen Schneemann hatte er "
  "lange nicht getroffen."),
 (C,1,"Spiel: Sterne fangen",
  "Sternschnuppen über dem Weihnachtsmarkt! Fange mit dem "
  "Korb so viele Sterne und Flocken wie möglich. Diesmal "
  "fallen sie schneller als am 7. Dezember. Maus oder "
  "Pfeiltasten bewegen den Korb, 45 Sekunden hast du Zeit."),
 (T,-1,"Vier Kerzen im Fenster",
  "In einem Fenster am Ende der Straße brannten vier "
  "Kerzen. Die erste hieß Frieden, die zweite Glaube, die "
  "dritte Liebe und die vierte Hoffnung.\n\n"
  "Ein Windstoß löschte die ersten drei. Nur die Hoffnung "
  "brannte weiter, klein und tapfer.\n\n"
  "Da kam ein Kind vorbei, sah das eine Licht und zündete "
  "mit ihm die anderen drei wieder an. Denn solange die "
  "Hoffnung brennt, lassen sich Frieden, Glaube und Liebe "
  "immer wieder neu entzünden.\n\n"
  "Diese Geschichte erzählt man sich im Advent - vielleicht "
  "magst du sie heute jemandem weitergeben."),
 (L,4,"Spiel: Lichter am Baum",
  "Der Baum blinkt - aber erst, wenn du 'Start' drückst! "
  "Merke dir die Reihenfolge der Lichter und wiederhole "
  "sie per Klick oder mit den Tasten 1 bis 4. "
  "Diesmal beginnt die Folge schon mit vier Lichtern."),
 (T,-1,"Geschichte: Der verlorene Handschuh",
  "Auf dem Weg zur Schule verlor Jonas einen Handschuh. "
  "Er war rot, von Oma gestrickt, und der Winter war kalt.\n\n"
  "Am Nachmittag hing der Handschuh an einem Zaunpfahl, "
  "sauber und trocken. Jemand hatte ihn gefunden und "
  "dorthin gehängt, wo Jonas ihn sehen musste. Daneben "
  "steckte ein Zettel: 'Für den Besitzer. Frohen Advent!'\n\n"
  "Jonas wusste nicht, wer es war. Aber am nächsten Tag "
  "legte er selbst eine Mandarine auf die Bank an der "
  "Haltestelle, mit einem Zettel: 'Für jemanden, der sie "
  "braucht.' So wandert Freundlichkeit weiter."),
 (S,5,"Lied: Es ist ein Ros entsprungen",
  "Morgen ist Heiligabend. Das stille, alte Lied von der "
  "Rose im kalten Winter lädt zum Innehalten ein - mit "
  "Notenblatt zum Mitsingen."),
 (T,42,"Heiligabend: Weihnachtsgeschichte",
  LUKAS_TEXT),
 (S,8,"1. Weihnachtsfeiertag: O du fröhliche",
  "Frohe Weihnachten! Am ersten Feiertag erklingt das "
  "festliche 'O du fröhliche'. Notenblatt ansehen, "
  "abspielen lassen und kräftig mitsingen."),
 (T,-1,"Am zweiten Feiertag",
  "Der zweite Feiertag ist der ruhigste Tag des Jahres. "
  "Die Geschenke sind ausgepackt, der Baum duftet noch, "
  "und draußen ist es still wie selten.\n\n"
  "Heute ist Zeit für einen Spaziergang durch den Schnee, "
  "für ein langes Frühstück und für einen Anruf bei "
  "jemandem, den man lange nicht gehört hat.\n\n"
  "Weihnachten ist nicht nur der große Abend. Es ist auch "
  "dieser stille Tag danach, an dem das Fest langsam "
  "ausklingt - und im Herzen noch lange weiterleuchtet."),
 (M,6,"Memory: Zwischen den Jahren",
  "Zwischen den Jahren ist Zeit zum Spielen. Sechs Paare "
  "warten wieder auf dich - diesmal in anderen Farben. "
  "Finde sie alle mit möglichst wenigen Zügen!"),
 (T,-1,"Drei gute Momente",
  "Zwischen den Jahren schaut man gern zurück. Nimm dir "
  "einen ruhigen Moment und denke an drei gute Momente "
  "dieses Jahres: einen großen, einen kleinen und einen, "
  "den du fast vergessen hättest.\n\n"
  "Schreibe sie auf einen Zettel und lege ihn in ein Buch "
  "oder in die Weihnachtskiste. Nächstes Jahr um diese Zeit "
  "wirst du dich freuen, ihn wiederzufinden.\n\n"
  "Und dann: ein Dankeschön an einen Menschen, der zu "
  "einem dieser Momente gehört."),
 (G,31,"Spiel: Silvesterkugel raten",
  "Die letzte Kugel des Jahres hängt irgendwo zwischen "
  "Platz 1 und 31. Rate ihre Zahl! Nach jedem Versuch "
  "erfährst du, ob du zu hoch oder zu tief liegst. "
  "Klicken oder Pfeiltasten plus Eingabetaste."),
 (T,-1,"Wünsche fürs neue Jahr",
  "Morgen beginnt ein neues Jahr. Statt vieler großer "
  "Vorsätze genügt oft ein einziger kleiner, freundlicher:\n\n"
  "- einmal pro Woche jemandem eine Freude machen,\n"
  "- öfter zu Fuß gehen und den Himmel ansehen,\n"
  "- ein Buch zu Ende lesen, das schon lange wartet,\n"
  "- oder einfach: früher ins Bett, wenn es dunkel wird.\n\n"
  "Schreibe deinen Vorsatz auf und hänge ihn an den "
  "Kühlschrank. Klein und machbar schlägt groß und "
  "vergessen - jedes Jahr wieder."),
 (C,2,"Silvester: Feuerwerk fangen",
  "Silvester! Raketen steigen in den Himmel und Sterne "
  "regnen herab. Fange mit dem Korb so viele Funken, "
  "Sterne und Flocken wie möglich, bevor das neue Jahr "
  "beginnt. 45 Sekunden - dann heißt es: Frohes neues Jahr!"),
 # --- Januar ---
 (T,-1,"Neujahr: Ein guter Anfang",
  "Frohes neues Jahr! Der erste Januar ist wie ein leeres "
  "Blatt: noch nichts darauf, alles möglich.\n\n"
  "Ein alter Brauch sagt: Was man am Neujahrstag tut, "
  "das tut man das ganze Jahr. Also: etwas Gutes essen, "
  "jemandem eine Freude machen, kurz an die frische Luft "
  "und einmal herzlich lachen.\n\n"
  "Und der Vorsatz von gestern? Heute ist der beste Tag, "
  "um klein damit anzufangen. Nicht perfekt - nur "
  "angefangen. Das zählt."),
 (L,3,"Spiel: Neujahrslichter",
  "Drücke 'Start', dann blinken dir die Lichter des neuen "
  "Jahres eine Folge vor. Wiederhole sie per Klick oder "
  "mit den Tasten 1 bis 4. "
  "Jede Runde ein Licht mehr - wie weit trägt dich dein "
  "Gedächtnis ins neue Jahr?"),
 (T,-1,"Der Stern über dem Januar",
  "Auch im Januar steht der helle Stern noch über den "
  "Dächern, wenn es früh dunkel wird. Lena aus der ersten "
  "Geschichte sah ihn wieder und dachte an ihren Wunsch "
  "vom Dezember.\n\n"
  "Ob er in Erfüllung gegangen war? Ein warmer Platz und "
  "ein freundlicher Blick für jeden - ganz geschafft war "
  "das noch nicht. Aber hier und da hatte es geklappt: "
  "bei der Nachbarin, beim neuen Kind in der Klasse, "
  "beim alten Mann an der Haltestelle.\n\n"
  "'Dann machen wir eben weiter', sagte Lena zum Stern. "
  "Und der Stern blinkte, als wäre er einverstanden."),
 (T,-1,"Winterrätsel",
  "Noch drei Rätsel für die dunklen Januartage:\n\n"
  "1. Ich habe Zähne und kann nicht beißen. Was bin ich?\n"
  "2. Was wird nass, während es trocknet?\n"
  "3. Ich laufe, ohne Beine zu haben, und murmele dabei. "
  "Was bin ich?\n\n"
  "Antworten: 1. Der Kamm (oder der Reißverschluss). "
  "2. Das Handtuch. 3. Der Bach - im Winter oft unter Eis, "
  "aber er läuft trotzdem weiter."),
 (M,8,"Memory: Vor den Heiligen Drei Königen",
  "Morgen kommen die Heiligen Drei Könige. Heute noch ein "
  "großes Memory mit acht Paaren zum Üben fürs Gedächtnis - "
  "Stern, Baum, Kerze, Glocke, Kugel, Flocke, Geschenk "
  "und Mond."),
 (T,-1,"Heilige Drei Könige",
  "Am sechsten Januar endet die Weihnachtszeit mit dem "
  "Fest der Heiligen Drei Könige. Die Geschichte erzählt "
  "von Weisen aus dem Morgenland, die einem Stern folgten "
  "bis nach Bethlehem.\n\n"
  "Sie brachten Gold, Weihrauch und Myrrhe - Geschenke "
  "für einen König, der in einer Krippe lag. Und sie "
  "kehrten auf einem anderen Weg nach Hause zurück, "
  "verändert durch das, was sie gesehen hatten.\n\n"
  "In vielen Orten schreiben Sternsinger heute die "
  "Buchstaben C+M+B an die Türen: Christus segne dieses "
  "Haus. Ein guter Wunsch für das ganze neue Jahr.\n\n"
  "Damit endet der GeoWeihnacht-Kalender - bis zum "
  "nächsten Advent!"),
 # --- Adventssonntage ---
 (S,0,"1. Advent: Alle Jahre wieder",
  "Die erste Kerze am Adventskranz brennt. Dazu das Lied "
  "'Alle Jahre wieder' - mit Notenblatt zum Mitsingen. "
  "Der Advent beginnt!"),
 (T,-1,"2. Advent: Die zweite Kerze",
  "Zwei Kerzen brennen am Kranz. Die erste steht für den "
  "Anfang, die zweite für das Warten.\n\n"
  "Warten ist gar nicht so leicht. Man möchte schon alles "
  "haben: den Baum, die Geschenke, den großen Abend. Aber "
  "der Advent sagt: langsam. Jede Woche ein Licht mehr, "
  "jede Woche ein Stück näher.\n\n"
  "Vielleicht ist das die schönste Übung dieser Zeit: "
  "sich auf etwas zu freuen, ohne es schon zu besitzen. "
  "Die zweite Kerze leuchtet dafür."),
 (L,3,"3. Advent: Lichter am Kranz",
  "Drei Kerzen brennen schon! Passend dazu ein "
  "Merkspiel mit Lichtern: Drücke 'Start', die Kette "
  "blinkt eine Folge, du wiederholst sie per Klick oder "
  "Tasten 1 bis 4. "
  "Jede Runde wird es ein Licht länger."),
 (S,6,"4. Advent: Ihr Kinderlein, kommet",
  "Alle vier Kerzen brennen, Weihnachten ist ganz nah. "
  "Das Lied 'Ihr Kinderlein, kommet' lädt zur Krippe ein - "
  "mit Notenblatt zum Mitsingen."),
 # --- Sondereintraege ---
 (T,42,"Weihnachtsgeschichte (Lukas 2)",
  LUKAS_TEXT),
 (S,7,"Stille Nacht",
  "Das bekannteste Weihnachtslied der Welt, entstanden "
  "1818 in Oberndorf. Notenblatt ansehen, abspielen "
  "lassen und mitsingen."),
]

# ------------------------------------------------------------------
# Erzeugung der C-Datei
# ------------------------------------------------------------------
GEOS_ESCAPE = {
    "ä": "\\212", "ö": "\\232", "ü": "\\237", "ß": "\\247",
    "Ä": "\\200", "Ö": "\\205", "Ü": "\\206",
}
LETTER_STEP = {"C": 0, "D": 1, "E": 2, "F": 3, "G": 4, "A": 5, "B": 6}
LETTER_SEMI = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}

def cstr(s):
    out = []
    for ch in s:
        if ch in GEOS_ESCAPE:
            out.append(GEOS_ESCAPE[ch])
        elif ch == '"':
            out.append('\\"')
        elif ch == "\n":
            out.append("\\n")
        elif ord(ch) < 128:
            out.append(ch)
        else:
            raise SystemExit(f"Zeichen nicht im GEOS-Satz: {ch!r}")
    return '"' + "".join(out) + '"'

def parse_notes(spec):
    """'G4:6 Bb4:2 C5:6~ C5:4 R:2' -> Liste (midi, dauer, stufe).

    Dauer in Sechzehnteln, Pause midi=0. "~" hinter der Dauer
    heisst Haltebogen zur naechsten Note; dafuer wird das
    oberste Bit der Tonhoehe gesetzt (midi + 128), die App
    spielt dann ohne neuen Anschlag weiter und zeichnet den
    Bogen ins Notenblatt."""
    notes = []
    for tok in spec.split():
        name, dur = tok.rsplit(":", 1)
        tie = dur.endswith("~")
        dur = int(dur.rstrip("~"))
        if name == "R":
            notes.append((0, dur, 0))
            continue
        letter = name[0]
        rest = name[1:]
        acc = 0
        if rest.startswith("#"):
            acc, rest = 1, rest[1:]
        elif rest.startswith("b"):
            acc, rest = -1, rest[1:]
        octave = int(rest)
        midi = 12 * (octave + 1) + LETTER_SEMI[letter] + acc
        step = octave * 7 + LETTER_STEP[letter]   # C4 = 28
        notes.append((midi + (128 if tie else 0), dur, step))
    # Haltebogen nur zur naechsten Note gleicher Tonhoehe
    for i, (midi, dur, step) in enumerate(notes):
        if midi >= 128:
            assert i + 1 < len(notes) and \
                (notes[i + 1][0] & 127) == (midi & 127), \
                f"Haltebogen ohne gleiche Folgenote: {spec}"
    return notes

def main():
    check_lukas_against_geobibel()
    assert len(ENTRIES) == 43, len(ENTRIES)
    titles = [e[2] for e in ENTRIES[:41]]
    assert len(set(titles)) == 41, "Kalendertitel nicht eindeutig"
    kinds = [e[0] for e in ENTRIES[:41]]
    for k in (T, S, M, C, L, G):
        print(f"  {k}: {kinds.count(k)}")
    lines = []
    lines.append("/* Erzeugt von tools/gen_inhalt.py - nicht von Hand "
                 "aendern! */")
    lines.append("/* Inhalte von GeoWeihnacht: 41 Kalendereintraege,")
    lines.append(" * Weihnachtsgeschichte (Lukas 2, Luther 1912) und")
    lines.append(" * Stille Nacht als Sondereintraege. Umlaute als")
    lines.append(" * Oktalwerte im GEOS-Zeichensatz. */")
    lines.append("")
    lines.append("typedef struct {")
    lines.append("    byte        kind;   /* KIND_... aus wlogic.goh */")
    lines.append("    sword       entryParameter;  /* Liednummer, Schwierigkeit")
    lines.append("                           oder verknuepfter Eintrag */")
    lines.append("    const char *title;")
    lines.append("    const char *text;   /* Lesetext oder Einleitung */")
    lines.append("} CalendarEntry;")
    lines.append("")
    lines.append("static const CalendarEntry calendarEntries[ENTRY_COUNT] = {")
    kind_c = {T: "KIND_TEXT", S: "KIND_SONG", M: "KIND_MEMORY",
              C: "KIND_CATCH", L: "KIND_LIGHTS", G: "KIND_GUESS"}
    for kind, param, title, text in ENTRIES:
        lines.append(f"    {{ {kind_c[kind]}, {param},")
        lines.append(f"      {cstr(title)},")
        lines.append(f"      {cstr(text)} }},")
    lines.append("};")
    lines.append("")
    lines.append("/* Lieder: je Note drei Byte (MIDI-Tonhoehe, Dauer in")
    lines.append(" * Sechzehnteln, Stufe im Notensystem mit C4 = 28).")
    lines.append(" * Tonhoehe 0 ist eine Pause; Tonhoehe + 128 heisst")
    lines.append(" * Haltebogen zur naechsten Note. millisPerSixteenth ist die Dauer")
    lines.append(" * eines Sechzehntels in Millisekunden (Version 1.2:")
    lines.append(" * vorher Achtel, das war zu grob fuer Punktierungen). */")
    lines.append("typedef struct {")
    lines.append("    const char *title;")
    lines.append("    const char *key;    /* Tonart als Text */")
    lines.append("    const char *lyrics; /* Liedtext, erste Strophe */")
    lines.append("    const byte *notes;")
    lines.append("    word        noteCount;  /* Zahl der Noten */")
    lines.append("    word        millisPerSixteenth;   /* ms je Sechzehntel */")
    lines.append("} SongData;")
    lines.append("")
    for i, song in enumerate(SONGS):
        notes = parse_notes(song["notes"])
        flat = []
        for midi, dur, step in notes:
            flat += [midi, dur, step]
        lines.append(f"static const byte wNotes{i}[] = {{")
        for j in range(0, len(flat), 15):
            lines.append("    " + ", ".join(str(v) for v in flat[j:j+15]) + ",")
        lines.append("};")
    lines.append("")
    lines.append(f"#define SONG_COUNT {len(SONGS)}")
    lines.append("static const SongData songDataList[SONG_COUNT] = {")
    for i, song in enumerate(SONGS):
        count = len(parse_notes(song["notes"]))
        lines.append(f"    {{ {cstr(song['title'])}, {cstr(song['key'])},")
        lines.append(f"      {cstr(song['lyrics'])},")
        lines.append(f"      wNotes{i}, {count}, {song['unit']} }},")
    lines.append("};")
    out = os.path.join(root, "GeoWeihnacht", "winhalt.goh")
    with open(out, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"{out} geschrieben ({os.path.getsize(out)} Byte, "
          f"{len(ENTRIES)} Eintraege, {len(SONGS)} Lieder)")

if __name__ == "__main__":
    main()
