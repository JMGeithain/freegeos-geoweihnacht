/* Pruefstand fuer GeoWeihnacht: uebersetzt die reine Logik
 * (GeoWeihnacht/wlogic.goh) und die Inhalte
 * (GeoWeihnacht/winhalt.goh) mit gcc und prueft Kalender-
 * rechnung (Adventssonntage mehrerer Jahre, Saison-Phasen,
 * Tuerchen-Logik), Geometrie aller Tuerchen und Knoepfe,
 * Vollstaendigkeit der 41 Eintraege samt Lukas 2, die
 * Spielregeln, seit Version 1.1 die Systemschrift-
 * Groessen und die Echtzeit-Rechnung (Spielschritte aus
 * verstrichener Zeit, klingende Note zum Zeitpunkt) und
 * seit Version 1.2 jede Melodie Note fuer Note (erwartete
 * Ton- und Dauerfolge ausdruecklich unten) sowie die
 * Zustandsmaschine des Lichter-Spiels (kein Aufleuchten
 * vor dem Start) und seit Version 1.3 die Schutzpruefungen
 * gegen veraltete Wiedergabe-Meldungen, ungueltige Noten-/
 * Eintragsnummern und verdrehte Teilbild-Rechtecke
 * (KR-09-Absturz bei "O du froehliche").
 *
 * Bauen und laufen lassen:
 *   gcc -Wall -Wextra -o harness main.c && ./harness
 * Rueckgabe 0 = alles gut, sonst Zahl der Fehler. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

/* GEOS-Typen, wie sie wlogic.goh erwartet */
typedef unsigned short word;
typedef unsigned char byte;
typedef short sword;
typedef long sdword;
typedef unsigned long dword;
typedef int Boolean;
#define TRUE 1
#define FALSE 0

#include "../GeoWeihnacht/wlogic.goh"
#include "../GeoWeihnacht/winhalt.goh"

static int fails, checks;

#define CHECK(cond, msg) do { \
    checks++; \
    if (!(cond)) { printf("FEHLER: %s (Zeile %d)\n", msg, __LINE__); fails++; } \
} while (0)

/* Adventssonntage eines Jahres gegen bekannte Werte pruefen.
 * Erwartete Daten (1. bis 4. Advent):
 *   2023: 3.12., 10.12., 17.12., 24.12. (4. Advent = Heiligabend)
 *   2024: 1.12., 8.12., 15.12., 22.12.
 *   2025: 30.11., 7.12., 14.12., 21.12. (1. Advent Ende November)
 *   2026: 29.11., 6.12., 13.12., 20.12.
 *   2027: 28.11., 5.12., 12.12., 19.12.
 *   2028: 3.12., 10.12., 17.12., 24.12. */
static void
CheckAdvent(word y, word m1, word d1, word m4, word d4)
{
    word m, d, n;
    AdventDate(y, 1, &m, &d);
    CHECK(m == m1 && d == d1, "1. Advent falsch");
    AdventDate(y, 4, &m, &d);
    CHECK(m == m4 && d == d4, "4. Advent falsch");
    for (n = 1; n <= 4; n++) {
        AdventDate(y, n, &m, &d);
        CHECK(Weekday(y, m, d) == 0, "Advent ist kein Sonntag");
        if (n > 1) {
            word pm, pd;
            AdventDate(y, (word) (n - 1), &pm, &pd);
            CHECK(DayNumber(y, m, d) - DayNumber(y, pm, pd) == 7,
                  "Adventssonntage nicht 7 Tage auseinander");
        }
    }
}

int main(void)
{
    word season, phase, i, j;
    sword l, t, r, b;
    /* Fensterflaechen: klein (Minimum), Start, maximiert */
    static const sword sizes[3][2] = { { 520, 400 }, { 660, 500 },
                                       { 800, 560 } };
    int si;

    /* --- Wochentage und Tagesnummern --- */
    CHECK(Weekday(2026, 12, 16) == 3, "16.12.2026 ist Mittwoch");
    CHECK(Weekday(2026, 12, 24) == 4, "24.12.2026 ist Donnerstag");
    CHECK(Weekday(2027, 1, 1) == 5, "1.1.2027 ist Freitag");
    CHECK(DayNumber(2027, 1, 6) - DayNumber(2026, 12, 1) == 36,
          "1.12. bis 6.1. sind 36 Tage Abstand");
    CHECK(IsLeapYear(2028) && !IsLeapYear(2026) && !IsLeapYear(2100) && IsLeapYear(2000),
          "Schaltjahr-Regel");

    /* --- Adventssonntage mehrerer Jahre --- */
    CheckAdvent(2023, 12, 3, 12, 24);
    CheckAdvent(2024, 12, 1, 12, 22);
    CheckAdvent(2025, 11, 30, 12, 21);
    CheckAdvent(2026, 11, 29, 12, 20);
    CheckAdvent(2027, 11, 28, 12, 19);
    CheckAdvent(2028, 12, 3, 12, 24);
    /* In jedem Jahr 2020-2040: 4. Advent zwischen 18. und 24.12. */
    for (i = 2020; i <= 2040; i++) {
        word m, d;
        AdventDate(i, 4, &m, &d);
        CHECK(m == 12 && d >= 18 && d <= 24, "4. Advent ausser Bereich");
        AdventDate(i, 1, &m, &d);
        CHECK((m == 11 && d >= 27) || (m == 12 && d <= 3),
              "1. Advent ausser Bereich");
    }

    /* --- Saison-Phasen --- */
    phase = SeasonPhase(2026, 12, 16, &season);
    CHECK(phase == PHASE_SEASON && season == 2026, "16.12. Saison");
    phase = SeasonPhase(2026, 11, 29, &season);
    CHECK(phase == PHASE_SEASON && season == 2026, "1. Advent Saison");
    phase = SeasonPhase(2026, 11, 28, &season);
    CHECK(phase == PHASE_WAIT && season == 2026, "vor 1. Advent Warten");
    phase = SeasonPhase(2027, 1, 6, &season);
    CHECK(phase == PHASE_SEASON && season == 2026, "6.1. Saison Vorjahr");
    phase = SeasonPhase(2027, 1, 7, &season);
    CHECK(phase == PHASE_REVIEW && season == 2026, "7.1. Rueckblick");
    phase = SeasonPhase(2027, 7, 15, &season);
    CHECK(phase == PHASE_REVIEW && season == 2026, "Sommer Rueckblick");
    phase = SeasonPhase(2027, 10, 1, &season);
    CHECK(phase == PHASE_WAIT && season == 2027, "Oktober Vorfreude");
    CHECK(DaysToAdvent(2026, 11, 28) == 1, "Countdown 1 Tag");
    CHECK(DaysToAdvent(2026, 12, 16) > 300, "Countdown naechstes Jahr");

    /* --- Tuerchen-Logik am 16.12.2026 --- */
    phase = SeasonPhase(2026, 12, 16, &season);
    for (i = 0; i < 24; i++) {
        Boolean want = (i + 1 <= 16);
        CHECK(EntryUnlocked(season, phase, i, 2026, 12, 16, FALSE) == want,
              "Dezember-Tuerchen falsch offen/zu");
    }
    CHECK(!EntryUnlocked(season, phase, 23, 2026, 12, 16, FALSE),
          "Heiligabend am 16.12. zu");
    CHECK(EntryWaitDays(season, phase, 23, 2026, 12, 16) == 8,
          "Wartezeit Heiligabend 8 Tage");
    CHECK(EntryUnlocked(season, phase, 23, 2026, 12, 16, TRUE),
          "Test-Schalter oeffnet alles");
    CHECK(EntryUnlocked(season, phase, ENTRY_LUKAS, 2026, 12, 16, FALSE),
          "Lukas immer offen");
    CHECK(EntryUnlocked(season, PHASE_WAIT, ENTRY_LUKAS, 2026, 10, 1, FALSE),
          "Lukas auch in der Vorfreude offen");
    /* Advent 2026: 1.-3. Advent vorbei, 4. Advent (20.12.) zu */
    CHECK(EntryUnlocked(season, phase, 37, 2026, 12, 16, FALSE), "1. Advent offen");
    CHECK(EntryUnlocked(season, phase, 39, 2026, 12, 16, FALSE), "3. Advent offen");
    CHECK(!EntryUnlocked(season, phase, 40, 2026, 12, 16, FALSE), "4. Advent zu");
    /* Rueckblick: alles offen; Vorfreude: nur Lukas */
    for (i = 0; i < CALENDAR_ENTRY_COUNT; i++)
        CHECK(EntryUnlocked(2026, PHASE_REVIEW, i, 2027, 7, 15, FALSE),
              "Rueckblick nicht alles offen");
    for (i = 0; i < CALENDAR_ENTRY_COUNT; i++)
        CHECK(!EntryUnlocked(2027, PHASE_WAIT, i, 2027, 10, 1, FALSE),
              "Vorfreude nicht alles zu");
    /* Jeder Tag 1.12.-6.1. hat genau einen Eintrag */
    {
        int seen[64];
        memset(seen, 0, sizeof(seen));
        for (i = 0; i < 37; i++) {
            word entryYear, entryMonth, entryDay;
            EntryDate(2026, i, &entryYear, &entryMonth, &entryDay);
            seen[DayNumber(entryYear, entryMonth, entryDay) - DayNumber(2026, 12, 1)]++;
        }
        for (i = 0; i < 37; i++)
            CHECK(seen[i] == 1, "Tag ohne oder mit doppeltem Eintrag");
    }

    /* --- Geometrie bei drei Fenstergrössen --- */
    for (si = 0; si < 3; si++) {
        sword canvasWidth = sizes[si][0], canvasHeight = sizes[si][1];
        for (i = 0; i < 24; i++) {
            DoorRect(i, canvasWidth, canvasHeight, &l, &t, &r, &b);
            CHECK(r > l + 20 && b > t + 20, "Tuerchen zu klein");
            CHECK(CalendarHit((l + r) / 2, (t + b) / 2, canvasWidth, canvasHeight) == (sword) i,
                  "Tuerchen-Mitte trifft nicht");
        }
        for (i = 0; i < 8; i++) {
            ExtraRect(i, canvasWidth, canvasHeight, &l, &t, &r, &b);
            CHECK(r > l + 16 && b > t + 16, "Zusatz-Tuerchen zu klein");
            CHECK(CalendarHit((l + r) / 2, (t + b) / 2, canvasWidth, canvasHeight) ==
                  (sword) extraDoorEntries[i], "Zusatz-Mitte trifft nicht");
        }
        for (i = 0; i < 10; i++) {
            SpecialRect(i, canvasWidth, canvasHeight, &l, &t, &r, &b);
            CHECK(r > l + 40 && b > t + 20, "Sonderknopf zu klein");
            CHECK(CalendarHit((l + r) / 2, (t + b) / 2, canvasWidth, canvasHeight) ==
                  (sword) specialButtonEntries[i], "Sonderknopf-Mitte trifft nicht");
        }
        LukasRect(canvasWidth, canvasHeight, &l, &t, &r, &b);
        CHECK(CalendarHit((l + r) / 2, (t + b) / 2, canvasWidth, canvasHeight) == ENTRY_LUKAS,
              "Lukas-Knopf trifft nicht");
        /* Bereiche ueberlappen nicht in der Hoehe */
        CHECK(DoorsTop(canvasHeight) < ExtraTop(canvasHeight) && ExtraTop(canvasHeight) < SpecialTop(canvasHeight) &&
              SpecialTop(canvasHeight) + SpecialButtonsHeight(canvasHeight) <= canvasHeight, "Bereiche falsch gestapelt");
    }
    /* Fokus-Reihenfolge deckt alle Ziele ab */
    {
        int seen[ENTRY_COUNT];
        memset(seen, 0, sizeof(seen));
        for (i = 0; i < FOCUS_COUNT; i++) seen[FocusEntry(i)]++;
        /* Heiligabend (23) steht als Tuerchen und als Sonder-
         * knopf im Fokus, alle anderen genau einmal. */
        for (i = 0; i < 24; i++)
            CHECK(seen[i] == (i == 23 ? 2 : 1), "Fokus Tuerchen");
        for (i = 0; i < 8; i++) CHECK(seen[extraDoorEntries[i]] == 1, "Fokus Zusatz");
        for (i = 0; i < 10; i++)
            CHECK(seen[specialButtonEntries[i]] == (specialButtonEntries[i] == 23 ? 2 : 1),
                  "Fokus Sonder");
        CHECK(seen[ENTRY_LUKAS] == 1, "Fokus Lukas");
    }

    /* --- Inhalte: 41 Eintraege, eigene Titel, Rotation --- */
    {
        int kinds[6] = { 0, 0, 0, 0, 0, 0 };
        for (i = 0; i < CALENDAR_ENTRY_COUNT; i++) {
            CHECK(calendarEntries[i].title && strlen(calendarEntries[i].title) > 3,
                  "Titel fehlt");
            CHECK(calendarEntries[i].text && strlen(calendarEntries[i].text) > 60,
                  "Text zu kurz");
            kinds[calendarEntries[i].kind]++;
            for (j = i + 1; j < CALENDAR_ENTRY_COUNT; j++)
                CHECK(strcmp(calendarEntries[i].title, calendarEntries[j].title) != 0,
                      "Titel doppelt");
            if (calendarEntries[i].kind == KIND_SONG)
                CHECK(calendarEntries[i].entryParameter >= 0 && calendarEntries[i].entryParameter < SONG_COUNT,
                      "Liednummer falsch");
        }
        CHECK(kinds[KIND_TEXT] >= 15, "zu wenige Lesetexte");
        CHECK(kinds[KIND_SONG] >= 7, "zu wenige Lieder");
        CHECK(kinds[KIND_MEMORY] >= 3, "Memory zu selten");
        CHECK(kinds[KIND_CATCH] >= 3, "Fangen zu selten");
        CHECK(kinds[KIND_LIGHTS] >= 3, "Lichter zu selten");
        CHECK(kinds[KIND_GUESS] >= 2, "Raten zu selten");
        /* Besondere Tage */
        CHECK(calendarEntries[23].kind == KIND_TEXT &&
              strstr(calendarEntries[23].text, "Lukas") != 0,
              "Heiligabend ist nicht die Weihnachtsgeschichte");
        CHECK(calendarEntries[30].kind == KIND_CATCH, "Silvester kein Feuerwerk-Spiel");
        CHECK(strstr(calendarEntries[36].title, "K") != 0 &&
              calendarEntries[36].kind == KIND_TEXT, "6.1. keine Drei-Koenige");
        /* Lukas-Eintrag: vollstaendig, Versnummern, Quelle */
        CHECK(strstr(calendarEntries[ENTRY_LUKAS].title, "Lukas 2") != 0,
              "Lukas-Titel falsch");
        CHECK(strstr(calendarEntries[ENTRY_LUKAS].text, "Lutherbibel 1912") != 0,
              "Lukas-Quelle fehlt");
        CHECK(strstr(calendarEntries[ENTRY_LUKAS].text, "1  Es begab sich") != 0,
              "Lukas Vers 1 fehlt");
        CHECK(strstr(calendarEntries[ENTRY_LUKAS].text, "20  Und die Hirten") != 0,
              "Lukas Vers 20 fehlt");
        CHECK(strlen(calendarEntries[ENTRY_LUKAS].text) > 2400,
              "Lukas-Text zu kurz fuer 20 Verse");
        CHECK(strcmp(calendarEntries[23].text, calendarEntries[ENTRY_LUKAS].text) == 0,
              "Heiligabend und Lukas-Knopf zeigen nicht denselben Text");
        CHECK(calendarEntries[ENTRY_STILLE].kind == KIND_SONG,
              "Stille Nacht ist kein Lied");
    }

    /* --- Lieder: Noten plausibel (Dauern in Sechzehnteln) --- */
    for (i = 0; i < SONG_COUNT; i++) {
        word n;
        CHECK(songDataList[i].noteCount >= 20, "Lied zu kurz");
        /* unit = durationMs je Sechzehntel; Viertel = 4*unit, also
         * 400 bis 800 durationMs je Viertel (ruhig bis flott). */
        CHECK(songDataList[i].millisPerSixteenth >= 100 && songDataList[i].millisPerSixteenth <= 200,
              "Lied-Tempo ausser Bereich");
        CHECK(strlen(songDataList[i].lyrics) > 40, "Liedtext fehlt");
        for (n = 0; n < songDataList[i].noteCount; n++) {
            byte midi = songDataList[i].notes[n * 3];
            byte noteDuration = songDataList[i].notes[n * 3 + 1];
            byte step = songDataList[i].notes[n * 3 + 2];
            CHECK(noteDuration >= 1 && noteDuration <= 16, "Notendauer falsch");
            if (midi) {
                /* Tonhoehe +128 = Haltebogen zur naechsten Note */
                CHECK((midi & 127) >= 55 && (midi & 127) <= 86,
                      "Tonhoehe ausser Bereich");
                CHECK(step >= 24 && step <= 42,
                      "Notenstufe ausser Bereich");
                if (midi & 128) {
                    CHECK(n + 1 < songDataList[i].noteCount &&
                          (songDataList[i].notes[(n + 1) * 3] & 127) ==
                              (midi & 127),
                          "Haltebogen ohne gleiche Folgenote");
                }
            }
        }
    }

    /* --- Melodien Note fuer Note (Version 1.2) ---
     * Erwartete Folge je Lied als "MIDI:Dauer" in
     * Sechzehnteln (Pause = 0, Tonhoehe +128 = Haltebogen),
     * geprueft gegen die Vorlagen in tools/gen_inhalt.py.
     * Wer eine Note aendert, muss diese Liste bewusst
     * mit aendern - so faellt eine falsche Note auf, statt
     * erst Johannes beim Anhoeren. Lesbar als Notennamen
     * steht dieselbe Folge in test/melodien.txt, hoerbar
     * als MIDI unter test/midi/. */
    {
        static const char *want[SONG_COUNT] = {
        "67:6 69:2 67:4 65:4 64:8 62:8 60:4 62:2 64:2 65:4 64:4 62:12 0:4 64:4 67:4 69:4 67:4 72:8 71:4 69:4 67:4 65:2 64:2 65:4 67:4 64:12 0:4",
        "72:4 69:2 70:2 72:1 74:1 72:1 74:1 72:4 70:4 67:2 72:2 69:8 67:2 67:2 69:2 65:2 69:4 67:4 70:2 70:2 72:2 67:2 70:4 69:4 67:2 67:2 69:2 71:2 72:4 67:4 69:2 74:2 72:2 71:2 74:4 72:4 72:4 69:2 70:2 72:1 74:1 72:1 74:1 72:4 70:4 67:2 72:2 69:8",
        "67:4 67:4 67:2 69:2 67:2 65:2 64:4 64:4 64:4 0:4 65:4 65:4 65:2 67:2 65:2 64:2 62:4 62:4 62:4 0:4 60:4 62:4 64:4 65:4 67:2 69:2 67:2 69:2 67:8 72:4 67:4 67:2 69:2 67:2 65:2 64:4 62:4 67:8 72:4 67:4 67:2 69:2 67:2 65:2 64:4 62:4 60:8",
        "76:4 76:2 74:2 76:2 74:2 200:6 72:4 0:2 72:4 69:2 72:2 71:2 69:2 195:6 67:4 0:2 74:2 73:2 74:2 77:2 76:2 74:2 200:6 72:4 0:2 74:3 69:1 69:2 71:2 69:2 71:2 200:6 72:4 0:2",
        "62:2 67:3 67:1 67:4 69:4 71:3 71:1 71:6 71:2 69:2 71:2 72:4 66:4 69:4 67:4 0:2 74:2 74:2 71:2 76:6 74:2 74:2 72:2 72:6 72:2 72:2 69:2 74:6 72:2 72:2 71:2 71:4 0:2 62:2 67:3 67:1 67:4 69:4 71:3 71:1 71:6 71:2 69:2 71:2 72:4 66:4 69:4 67:8",
        "72:8 72:4 72:4 74:4 72:4 72:8 69:8 70:8 69:4 67:8 65:8 64:4 65:8 72:8 72:4 72:4 74:4 72:4 72:8 69:8 70:8 69:4 67:8 65:8 64:4 65:8 0:4 69:4 67:4 64:4 65:4 62:4 60:8 0:4 72:4 72:4 72:4 74:4 72:4 72:8 69:8 70:8 69:4 67:8 65:8 64:4 65:8",
        "67:2 67:4 64:2 67:2 67:4 64:2 67:2 65:4 62:2 65:2 64:4 0:2 67:2 67:4 64:2 67:2 67:4 64:2 67:2 65:4 62:2 65:2 64:4 0:2 64:2 62:4 62:2 62:2 65:4 65:2 65:2 64:4 64:2 64:2 69:4 0:2 69:2 67:4 67:2 67:2 72:4 67:2 64:2 65:4 62:2 59:2 60:6",
        "67:3 69:1 67:2 64:6 67:3 69:1 67:2 64:6 74:4 74:2 71:6 72:4 72:2 67:6 69:4 69:2 72:3 71:1 69:2 67:3 69:1 67:2 64:6 69:4 69:2 72:3 71:1 69:2 67:3 69:1 67:2 64:6 74:3 74:1 74:2 77:3 74:1 71:2 72:6 76:6 72:3 67:1 64:2 67:3 65:1 62:2 60:12",
        "67:8 69:8 67:6 65:2 64:4 65:4 67:8 69:8 67:6 65:2 64:4 65:4 67:8 67:8 69:8 71:4 72:4 71:8 69:8 67:16 62:6 64:2 62:4 64:4 65:6 67:2 65:8 64:6 65:2 64:4 65:4 67:6 69:2 67:8 72:4 71:4 69:4 67:4 72:4 69:4 67:4 65:4 64:8 62:8 60:12 0:4",
        };
        for (i = 0; i < SONG_COUNT; i++) {
            const char *p = want[i];
            word n = 0;
            while (*p) {
                long midi = strtol(p, (char **) &p, 10);
                long noteDuration;
                CHECK(*p == ':', "Erwartungsliste falsch");
                p++;
                noteDuration = strtol(p, (char **) &p, 10);
                while (*p == ' ') p++;
                CHECK(n < songDataList[i].noteCount, "Lied kuerzer als erwartet");
                if (n < songDataList[i].noteCount) {
                    if (songDataList[i].notes[n * 3] != midi ||
                        songDataList[i].notes[n * 3 + 1] != noteDuration)
                        printf("  Lied %d Note %d: ist %d:%d, "
                               "erwartet %ld:%ld\n", i, n,
                               songDataList[i].notes[n * 3],
                               songDataList[i].notes[n * 3 + 1], midi, noteDuration);
                    CHECK(songDataList[i].notes[n * 3] == midi,
                          "Melodie: falsche Tonhoehe");
                    CHECK(songDataList[i].notes[n * 3 + 1] == noteDuration,
                          "Melodie: falsche Dauer");
                }
                n++;
            }
            CHECK(n == songDataList[i].noteCount, "Lied laenger als erwartet");
        }
        /* Ersatzlied am 23. Dezember, altes Lied nirgends */
        CHECK(strstr(songDataList[5].title, "Ros") != 0,
              "Ersatzlied ist nicht Es ist ein Ros entsprungen");
        CHECK(strstr(calendarEntries[22].title, "Ros") != 0,
              "23.12. zeigt nicht das Ersatzlied");
        for (i = 0; i < SONG_COUNT; i++)
            CHECK(strstr(songDataList[i].title, "Weihnachtsmann") == 0,
                  "altes Lied noch vorhanden");
        for (i = 0; i < ENTRY_COUNT; i++)
            CHECK(strstr(calendarEntries[i].title, "Weihnachtsmann") == 0,
                  "altes Lied noch in einem Eintrag");
    }

    /* --- Spielregeln --- */
    {
        byte cards[MEMORY_MAX_CARDS];
        int count[8];
        RandomSeed(42);
        MemoryShuffle(cards, 8);
        memset(count, 0, sizeof(count));
        for (i = 0; i < 16; i++) count[cards[i]]++;
        for (i = 0; i < 8; i++) CHECK(count[i] == 2, "Memory-Paar fehlt");
        RandomSeed(42);
        {
            byte again[MEMORY_MAX_CARDS];
            MemoryShuffle(again, 8);
            CHECK(memcmp(cards, again, 16) == 0,
                  "Memory mit gleichem Samen nicht gleich");
        }
    }
    {
        byte lightSequence[LIGHTS_MAX_SEQUENCE];
        RandomSeed(7);
        LightsSequence(lightSequence, LIGHTS_MAX_SEQUENCE);
        for (i = 0; i < LIGHTS_MAX_SEQUENCE; i++)
            CHECK(lightSequence[i] < 4, "Lichterfolge ausser Bereich");
    }
    /* Lichter merken (1.2): Vor dem Start leuchtet nichts,
     * Eingaben sind waehrend der Vorfuehrung gesperrt, nach
     * einer geschafften Runde wartet die naechste wieder auf
     * Start. Das ist der Regressionstest zu Johannes'
     * Meldung, eine Kugel hopse an, bevor es losgehen soll. */
    {
        LightsGame g;
        sword beep;
        word k, shown;
        RandomSeed(1234);
        LightsReset(&g, 3);
        CHECK(g.gameState == LIGHT_WAIT && g.litLight == -1,
              "Lichter: startet nicht im Warte-Zustand");
        /* Lange warten (auch mit Rest-Timer-Schritten):
         * kein Licht geht an, kein Ton, Zustand bleibt. */
        for (k = 0; k < 300; k++) {
            LightsStep(&g, &beep);
            CHECK(g.litLight == -1 && beep == -1 &&
                  g.gameState == LIGHT_WAIT,
                  "Lichter: Kugel leuchtet vor dem Start");
        }
        /* Klicken vor dem Start tut nichts. */
        CHECK(LightsPickGame(&g, 0) == 0 && g.litLight == -1,
              "Lichter: Klick vor Start wirkt");
        /* Start: erst die beschriftete Pause, kein Licht. */
        CHECK(LightsBegin(&g), "Lichter: Start wirkt nicht");
        CHECK(!LightsBegin(&g), "Lichter: Doppel-Start wirkt");
        for (k = 0; k < LIGHTS_LEAD; k++) {
            LightsStep(&g, &beep);
            CHECK(g.litLight == -1 && beep == -1,
                  "Lichter: Licht in der Gut-aufpassen-Pause");
        }
        /* Vorfuehrung: genau len Lichter, Eingabe gesperrt. */
        shown = 0;
        for (k = 0; k < 1000 && g.gameState == LIGHT_SHOW; k++) {
            LightsStep(&g, &beep);
            if (beep >= 0) {
                CHECK(beep == g.sequence[shown],
                      "Lichter: falsches Licht gezeigt");
                shown++;
            }
            if (g.gameState == LIGHT_SHOW)
                CHECK(LightsPickGame(&g, 0) == 0,
                      "Lichter: Eingabe waehrend Vorfuehrung wirkt");
        }
        CHECK(shown == 3 && g.gameState == LIGHT_INPUT &&
              g.litLight == -1, "Lichter: Vorfuehrung falsch");
        /* Richtig nachklicken: Runde geschafft, naechste
         * Runde wartet wieder - nichts leuchtet von selbst. */
        for (k = 0; k < 3; k++) {
            word r = LightsPickGame(&g, g.sequence[k]);
            CHECK(r == (k < 2 ? 1 : 2), "Lichter: richtige Eingabe");
            /* Leuchtzeit des gedrueckten Lichts abwarten */
            {
                word t;
                for (t = 0; t < LIGHTS_HOLD + 2; t++)
                    LightsStep(&g, &beep);
            }
        }
        CHECK(g.gameState == LIGHT_WAIT && g.roundLength == 4 && g.roundWon,
              "Lichter: nach Runde kein Warte-Zustand");
        for (k = 0; k < 300; k++) {
            LightsStep(&g, &beep);
            CHECK(g.litLight == -1 && beep == -1,
                  "Lichter: naechste Runde startet von selbst");
        }
        /* Neustart mitten in der Vorfuehrung: wieder warten. */
        CHECK(LightsBegin(&g), "Lichter: Start Runde 2");
        for (k = 0; k < LIGHTS_LEAD + LIGHTS_ON + 2; k++)
            LightsStep(&g, &beep);
        LightsReset(&g, 3);
        CHECK(g.gameState == LIGHT_WAIT && g.litLight == -1,
              "Lichter: Neustart leuchtet noch");
        for (k = 0; k < 100; k++) {
            LightsStep(&g, &beep);
            CHECK(g.litLight == -1, "Lichter: Rest-Timer leuchtet");
        }
        /* Fehlerfall: falsches Licht beendet das Spiel. */
        CHECK(LightsBegin(&g), "Lichter: Start Fehlerfall");
        for (k = 0; k < 1000 && g.gameState == LIGHT_SHOW; k++)
            LightsStep(&g, &beep);
        CHECK(g.gameState == LIGHT_INPUT, "Lichter: keine Eingabe");
        CHECK(LightsPickGame(&g,
                  (word) ((g.sequence[0] + 1) & 3)) == 3 &&
              g.gameState == LIGHT_OVER, "Lichter: Fehler nicht erkannt");
        for (k = 0; k < 100; k++) {
            LightsStep(&g, &beep);
            CHECK(beep == -1, "Lichter: Ton nach Spielende");
        }
        CHECK(g.litLight == -1, "Lichter: Licht bleibt nach Ende an");
    }
    CHECK(GuessCheck(5, 12) == -1, "Raten zu klein");
    CHECK(GuessCheck(20, 12) == 1, "Raten zu gross");
    CHECK(GuessCheck(12, 12) == 0, "Raten Treffer");
    {
        Faller f;
        RandomSeed(99);
        FallerSpawn(&f, 11);
        CHECK(f.isFalling && f.centerPermille >= 60 && f.centerPermille < 940 && f.heightPermille < 0 && f.kind < 3,
              "Faller-Start falsch");
    }

    /* --- Systemschriften (1.1): nur vorhandene Groessen --- */
    {
        /* Berkeley/Esquire 9,10,12,14,18; Bison 9,12,14;
         * University zusaetzlich 24. */
        static const word want[4][7] = {
            { 9, 9, 10, 12, 14, 18, 18 },
            { 9, 9, 10, 12, 14, 18, 18 },
            { 9, 9, 9, 12, 14, 14, 14 },
            { 9, 9, 10, 12, 14, 18, 24 }
        };
        static const word ask[7] = { 6, 9, 10, 12, 14, 18, 26 };
        word role, k;
        for (role = 0; role < 4; role++)
            for (k = 0; k < 7; k++)
                CHECK(SnapFontSize(role, ask[k]) == want[role][k],
                      "Schriftgroesse nicht auf Bitmap-Groesse gerundet");
        /* Zwischenwerte runden zur naechsten, bei Gleichstand
         * zur groesseren (besser lesbar). */
        CHECK(SnapFontSize(FONTROLE_TEXT, 11) == 12, "11 -> 12");
        CHECK(SnapFontSize(FONTROLE_TEXT, 13) == 14, "13 -> 14");
        CHECK(SnapFontSize(FONTROLE_NUMBER, 10) == 9 ||
              SnapFontSize(FONTROLE_NUMBER, 10) == 12, "Bison 10");
        CHECK(SmallerFontSize(FONTROLE_TEXT, 14) == 12, "kleiner 14->12");
        CHECK(SmallerFontSize(FONTROLE_TEXT, 10) == 9, "kleiner 10->9");
        CHECK(SmallerFontSize(FONTROLE_TEXT, 9) == 0, "kleiner als 9: keine");
        CHECK(SmallerFontSize(FONTROLE_TITLE, 24) == 18, "kleiner 24->18");
    }

    /* --- Echtzeit Spiele (1.1): Schritte aus verstrichener Zeit --- */
    {
        dword remainderTicks = 0;
        /* 60 Ticks = 1 Sekunde = 30 Spielschritte, auch wenn
         * sie in wenigen, langsamen Nachrichten ankommen:
         * 6 Nachrichten zu je 10 Ticks (Zeichnen inklusive)
         * muessen zusammen 30 Schritte ergeben, nicht 6. */
        word total = 0, k;
        for (k = 0; k < 6; k++) total += AnimationSteps(&remainderTicks, 10, 15);
        CHECK(total == 30, "10 Spielsekunden-Logik: 1 s != 30 Schritte");
        /* 10 Sekunden in 2-Tick-Nachrichten: 300 Schritte. */
        remainderTicks = 0; total = 0;
        for (k = 0; k < 300; k++) total += AnimationSteps(&remainderTicks, 2, 15);
        CHECK(total == 300, "10 s != 300 Schritte");
        /* Rest unter einem Schritt geht nicht verloren. */
        remainderTicks = 0;
        CHECK(AnimationSteps(&remainderTicks, 1, 15) == 0, "1 Tick ist kein Schritt");
        CHECK(AnimationSteps(&remainderTicks, 1, 15) == 1, "2 Ticks sind ein Schritt");
        /* Lange Pause: hoechstens 15 Schritte aufholen. */
        remainderTicks = 0;
        CHECK(AnimationSteps(&remainderTicks, 600, 15) == 15, "Aufholen nicht begrenzt");
        CHECK(remainderTicks == 0, "Rest nach Begrenzung nicht verworfen");
    }

    /* --- Echtzeit Lieder (1.1): Note zum Zeitpunkt --- */
    {
        /* Drei Noten: Viertel, Achtel, Halbe in Sechzehnteln
         * (4, 2, 8) bei 125 durationMs/Sechzehntel = 500 + 250 +
         * 1000 durationMs; in Ticks (60/s) 30 + 15 + 60 = 105. */
        static const byte notes[9] = {
            60, 4, 28,  62, 2, 29,  64, 8, 30
        };
        dword nextIn = 0;
        CHECK(NoteDurationTicks(4, 125) == 30, "Viertel-Ticks falsch");
        CHECK(NoteDurationTicks(1, 125) == 8, "Sechzehntel-Ticks falsch");
        CHECK(NoteDurationTicks(3, 170) == 31,
              "punktierte Achtel (Stille Nacht) falsch");
        CHECK(SongTotalTicks(notes, 3, 125) == 105, "Liedlaenge falsch");
        CHECK(SongPositionAt(notes, 3, 125, 0, &nextIn) == 0 &&
              nextIn == 30, "Note 0 am Anfang falsch");
        CHECK(SongPositionAt(notes, 3, 125, 29, &nextIn) == 0 &&
              nextIn == 1, "Note 0 kurz vor Wechsel falsch");
        CHECK(SongPositionAt(notes, 3, 125, 30, &nextIn) == 1 &&
              nextIn == 15, "Note 1 zum Wechsel falsch");
        /* Spaete Meldung (20 Ticks Verzug): trotzdem Note 2,
         * nicht die gemeldete alte Note. */
        CHECK(SongPositionAt(notes, 3, 125, 65, &nextIn) == 2,
              "verspaetete Meldung zeigt alte Note");
        CHECK(SongPositionAt(notes, 3, 125, 104, &nextIn) == 2 &&
              nextIn == 1, "letzte Note falsch");
        CHECK(SongPositionAt(notes, 3, 125, 105, &nextIn) == -1,
              "Liedende nicht erkannt");
        /* Jedes echte Lied: Positionen lueckenlos und die
         * Summe der Wartezeiten ist die Liedlaenge. */
        for (i = 0; i < SONG_COUNT; i++) {
            dword t = 0, guard = 0;
            sword idx;
            while ((idx = SongPositionAt(songDataList[i].notes,
                                    songDataList[i].noteCount,
                                    songDataList[i].millisPerSixteenth, t, &nextIn)) >= 0) {
                CHECK(nextIn >= 1, "Wartezeit 0 im Lied");
                t += nextIn;
                if (++guard > 1000) break;
            }
            CHECK(t == SongTotalTicks(songDataList[i].notes, songDataList[i].noteCount,
                                 songDataList[i].millisPerSixteenth),
                  "Lied-Zeitplan summiert sich nicht zur Laenge");
        }
    }

    /* --- Schutzpruefungen (1.3): KR-09-Absturz ---
     * Johannes' Absturz bei "O du froehliche" (KR-09 =
     * ungueltiges Handle) war in Basebox nicht nachstellbar.
     * Diese Pruefungen sichern die Entscheidungen, mit denen
     * 1.3 veraltete Meldungen und ungueltige Nummern
     * verwirft. Auf dem 1.2-Stand schlaegt der Pruefstand
     * fehl, weil es diese Pruefungen dort nicht gab. */
    {
        /* Wiedergabe-Nummern: nie 0, immer weiter. */
        CHECK(NextSongGeneration(0) == 1, "erste Wiedergabe-Nummer != 1");
        CHECK(NextSongGeneration(1) == 2, "Wiedergabe-Nummer zaehlt nicht");
        CHECK(NextSongGeneration(65535) == 1, "Nummer laeuft auf 0 ueber");
        /* Nur die aktuelle Wiedergabe darf wirken: Die alte
         * Stopp-Meldung (999) eines gestoppten Lieds darf ein
         * neu gestartetes nicht beenden, und eine alte
         * Notenmeldung darf nichts zeichnen. */
        CHECK(SongMessageAccepted(3, 3), "aktuelle Meldung verworfen");
        CHECK(!SongMessageAccepted(2, 3), "alte Stopp-Meldung wirkt noch");
        CHECK(!SongMessageAccepted(4, 3), "fremde Meldung wirkt");
        CHECK(!SongMessageAccepted(0, 0), "Meldung ohne Nummer wirkt");
        CHECK(!SongMessageAccepted(0, 3), "Meldung ohne Nummer wirkt 2");
        /* Ablauf wie beim schnellen Abspielen/Stoppen/
         * Wieder-Abspielen: Start (1), Stopp (2), Start (3);
         * die Stopp-Meldung von Wiedergabe 1 kommt erst nach
         * dem zweiten Start an und muss verworfen werden. */
        {
            word gen = 0;
            gen = NextSongGeneration(gen);         /* Start: 1 */
            CHECK(SongMessageAccepted(1, gen), "Note von Lied 1 verworfen");
            gen = NextSongGeneration(gen);         /* Stopp: 2 */
            CHECK(!SongMessageAccepted(1, gen), "Note nach Stopp wirkt");
            gen = NextSongGeneration(gen);         /* Start: 3 */
            CHECK(!SongMessageAccepted(1, gen),
                  "alte 999 beendet neues Lied");
            CHECK(SongMessageAccepted(3, gen), "Note von Lied 3 verworfen");
        }
        /* Notennummern aller neun Lieder: erste und letzte
         * gueltig, -1 und count nicht. Besonders das Liedende
         * (Absturzstelle lag in der dritten Zeile). */
        for (i = 0; i < SONG_COUNT; i++) {
            word count = songDataList[i].noteCount;
            CHECK(count > 0, "Lied ohne Noten");
            CHECK(NoteIndexValid(count, 0), "erste Note ungueltig");
            CHECK(NoteIndexValid(count, (sword) (count - 1)),
                  "letzte Note ungueltig");
            CHECK(!NoteIndexValid(count, (sword) count),
                  "Note hinter Liedende gueltig");
            CHECK(!NoteIndexValid(count, -1), "Note -1 gueltig");
            CHECK(!NoteIndexValid(count, 999), "999 als Note gueltig");
        }
        /* "O du froehliche" ist Lied 8 mit 46 Noten; die rote
         * Note auf Johannes' Bild war etwa Nr. 38. */
        CHECK(songDataList[8].noteCount == 46, "O du froehliche: Notenzahl");
        CHECK(NoteIndexValid(songDataList[8].noteCount, 38),
              "Note 38 von O du froehliche ungueltig");
        /* Eintragsnummern: Kalenderzustand currentEntry=-1 darf nie
         * in calendarEntries greifen (ActionLabel in 1.2). */
        CHECK(!EntryIndexValid(-1), "Eintrag -1 gueltig");
        CHECK(EntryIndexValid(0), "Eintrag 0 ungueltig");
        CHECK(EntryIndexValid(ENTRY_COUNT - 1), "letzter Eintrag ungueltig");
        CHECK(!EntryIndexValid(ENTRY_COUNT), "Eintrag hinter Liste gueltig");
        /* Teilbild-Rechtecke: klemmen, leere und verdrehte
         * verwerfen statt an die Grafik zu geben. */
        {
            sword l, t, r, b;
            CHECK(RectClip(10, 10, 50, 40, 640, 450, &l, &t, &r, &b) &&
                  l == 10 && t == 10 && r == 50 && b == 40,
                  "normales Rechteck veraendert");
            CHECK(RectClip(-20, -5, 700, 500, 640, 450, &l, &t, &r, &b) &&
                  l == 0 && t == 0 && r == 640 && b == 450,
                  "Rechteck nicht auf Fenster geklemmt");
            CHECK(!RectClip(50, 10, 50, 40, 640, 450, &l, &t, &r, &b),
                  "leeres Rechteck (r==l) akzeptiert");
            CHECK(!RectClip(60, 10, 50, 40, 640, 450, &l, &t, &r, &b),
                  "verdrehtes Rechteck (r<l) akzeptiert");
            CHECK(!RectClip(10, 40, 50, 40, 640, 450, &l, &t, &r, &b),
                  "leeres Rechteck (b==t) akzeptiert");
            CHECK(!RectClip(10, 50, 50, 40, 640, 450, &l, &t, &r, &b),
                  "verdrehtes Rechteck (b<t) akzeptiert");
            /* Memory-Fall aus der Pruefung: zwei fehlende
             * Karten (-1,-1) duerfen kein Rechteck ergeben,
             * das oben groesser als unten ist. */
            CHECK(!RectClip(100, 200, 100, 0, 640, 450, &l, &t, &r, &b),
                  "Rechteck ohne Karten akzeptiert");
            CHECK(!RectClip(700, 10, 800, 40, 640, 450, &l, &t, &r, &b),
                  "Rechteck ausserhalb rechts akzeptiert");
        }
        /* Lieddaten aller neun Lieder: Dauer > 0, Tonhoehe
         * Pause oder im spielbaren Bereich, Haltebogen nur
         * mit gleicher Tonhoehe als Ziel. */
        for (i = 0; i < SONG_COUNT; i++) {
            word k;
            for (k = 0; k < songDataList[i].noteCount; k++) {
                byte midi = songDataList[i].notes[k * 3];
                byte noteDuration = songDataList[i].notes[k * 3 + 1];
                CHECK(noteDuration > 0, "Note ohne Dauer");
                CHECK((midi & 127) == 0 ||
                      ((midi & 127) >= 55 && (midi & 127) <= 84),
                      "Tonhoehe ausser Bereich");
                if (midi & 128) {
                    CHECK(k + 1 < songDataList[i].noteCount,
                          "Haltebogen hinter Liedende");
                    if (k + 1 < songDataList[i].noteCount)
                        CHECK((songDataList[i].notes[(k + 1) * 3] & 127) ==
                              (midi & 127),
                              "Haltebogen auf andere Tonhoehe");
                }
            }
        }
        /* Eintrags-Parameter: Liednummern zeigen auf echte
         * Lieder, Text-Verknuepfung nur auf Stille Nacht. */
        for (i = 0; i < ENTRY_COUNT; i++) {
            if (calendarEntries[i].kind == KIND_SONG)
                CHECK(calendarEntries[i].entryParameter >= 0 &&
                      calendarEntries[i].entryParameter < SONG_COUNT,
                      "Lied-Eintrag zeigt ins Leere");
            if (calendarEntries[i].kind == KIND_TEXT)
                CHECK(calendarEntries[i].entryParameter == -1 ||
                      calendarEntries[i].entryParameter == ENTRY_STILLE,
                      "Text-Eintrag mit fremder Verknuepfung");
        }
    }

    printf("%d Pruefungen, %d Fehler\n", checks, fails);
    return fails ? 1 : 0;
}
