#!/usr/bin/env python3
"""MIDI-Referenzdateien und lesbare Notenliste aus den Lieddaten.

Erzeugt aus tools/gen_inhalt.py (SONGS) je Lied eine
Standard-MIDI-Datei unter test/midi/ und eine lesbare
Uebersicht test/melodien.txt. Damit lassen sich die Melodien
auf dem Wirtsrechner anhoeren und Note fuer Note nachlesen,
ohne GeoWeihnacht zu starten - die Kontrolle, die in
Version 1.0/1.1 gefehlt hat (Johannes meldete holpernde
Melodien). Halteboegen werden zu einem langen Ton verbunden,
Pausen bleiben Pausen.

Aufruf:  python3 tools/make_midi.py
"""
import os, struct, sys

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
sys.path.insert(0, here)
from gen_inhalt import SONGS, parse_notes

# Dateinamen ohne Umlaute, in der Reihenfolge der Lieder
SLUGS = ["alle-jahre-wieder", "kling-gloeckchen",
         "lasst-uns-froh-und-munter-sein", "leise-rieselt-der-schnee",
         "o-tannenbaum", "es-ist-ein-ros-entsprungen",
         "ihr-kinderlein-kommet", "stille-nacht", "o-du-froehliche"]

NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A",
         "Bb", "B"]


def note_name(midi):
    return f"{NAMES[midi % 12]}{midi // 12 - 1}"


def vlq(n):
    """MIDI-Zahl mit variabler Laenge."""
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append(0x80 | (n & 0x7F))
        n >>= 7
    return bytes(reversed(out))


def midi_bytes(song):
    """Ein Lied als MIDI-Datei (Format 0, 480 Ticks je Viertel,
    also 120 Ticks je Sechzehntel)."""
    ticks16 = 120
    events = bytearray()
    # Tempo: unit ist ms je Sechzehntel, Viertel = 4 Sechzehntel
    tempo_us = song["unit"] * 4 * 1000
    events += vlq(0) + b"\xFF\x51\x03" + struct.pack(">I", tempo_us)[1:]
    # Name als Meta-Ereignis (nur ASCII, sonst Ersatzzeichen)
    name = song["title"].encode("ascii", "replace")
    events += vlq(0) + b"\xFF\x03" + vlq(len(name)) + name
    notes = parse_notes(song["notes"])
    i = 0
    while i < len(notes):
        midi, dur, _step = notes[i]
        # Haltebogen: Dauern der verbundenen Noten zusammenzaehlen
        total = dur
        while midi >= 128 and i + 1 < len(notes):
            i += 1
            midi, dur, _step = notes[i]
            total += dur
        if midi == 0:
            # Pause: einfach die Zeit weiterzaehlen (Delta beim
            # naechsten Ereignis), hier als leeres Meta-Ereignis
            events += vlq(total * ticks16) + b"\xFF\x01\x00"
        else:
            events += vlq(0) + bytes([0x90, midi & 127, 96])
            events += vlq(total * ticks16) + bytes([0x80, midi & 127, 0])
        i += 1
    events += vlq(0) + b"\xFF\x2F\x00"          # Ende der Spur
    track = b"MTrk" + struct.pack(">I", len(events)) + bytes(events)
    header = b"MThd" + struct.pack(">IHHH", 6, 0, 1, 480)
    return header + track


def main():
    outdir = os.path.join(root, "test", "midi")
    os.makedirs(outdir, exist_ok=True)
    lines = ["GeoWeihnacht 1.2 - Melodien als lesbare Notenliste",
             "Dauer in Sechzehnteln (4 = Viertel, 2 = Achtel,",
             "1 = Sechzehntel, 6 = punktierte Viertel,",
             "8 = halbe Note, 12 = punktierte Halbe),",
             "~ = Haltebogen, R = Pause. Erzeugt von",
             "tools/make_midi.py aus tools/gen_inhalt.py.", ""]
    for song, slug in zip(SONGS, SLUGS):
        path = os.path.join(outdir, slug + ".mid")
        with open(path, "wb") as f:
            f.write(midi_bytes(song))
        notes = parse_notes(song["notes"])
        total = sum(d for _m, d, _s in notes)
        secs = total * song["unit"] / 1000.0
        lines.append(f"{song['title']} ({song['key']}, "
                     f"Viertel = {song['unit'] * 4} ms, "
                     f"{len(notes)} Noten, ca. {secs:.0f} s)")
        readable = []
        for midi, dur, _step in notes:
            if midi == 0:
                readable.append(f"R:{dur}")
            else:
                readable.append(f"{note_name(midi & 127)}:{dur}"
                                + ("~" if midi >= 128 else ""))
        for j in range(0, len(readable), 8):
            lines.append("  " + " ".join(readable[j:j + 8]))
        lines.append("")
        print(f"{path} ({os.path.getsize(path)} Byte)")
    txt = os.path.join(root, "test", "melodien.txt")
    with open(txt, "w") as f:
        f.write("\n".join(lines))
    print(f"{txt} geschrieben")


if __name__ == "__main__":
    main()
