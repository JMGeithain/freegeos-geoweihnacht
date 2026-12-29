##############################################################################
#
#  PROJEKT:   GeoWeihnacht 1.3.4 fuer FreeGEOS
#  DATEI:     gweihn.gp  -  Geode-Parameter fuer den GLUE-Linker
#
#  Der Programmname ist "GeoWeihnacht" (ohne Leerzeichen, mit
#  grossem W). Der Dateiname ist wegen DOS 8.3 kurz: gweihn.geo
#  bzw. gweihnec.geo (Fehlerpruef-/EC-Fassung).
#
##############################################################################

name     gweihn.app
longname "GeoWeihnacht"

# Kennung GWEI mit eigener Hersteller-ID 16506 (Programm und Icon)
# Johannes' andere Apps nutzen u. a. METR, NOTS, GTSF, GDRM.
tokenchars "GWEI"
tokenid    16506

type   appl, process, single
class  GProcessClass
appobj GApp

heapspace 6000
# Stack seit 1.3 grosszuegiger (8000 statt 6000, wie die
# meisten FreeGEOS-Apps): Zeichen-, Sound- und Video-Treiber
# laufen auf demselben Stapel; ein ueberlaufender Stapel
# wuerde Ruecksprungadressen und Handle-Werte zerstoeren.
stack     8000

library geos
library ui
library ansic
library sound

resource AppResource  ui-object
resource Interface    ui-object
# Die Zeichenflaeche laeuft im UI-Thread: Der Prozess-Thread
# spielt die Lieder (Timer und Klang-Hardware), Bild und
# Spiele laufen weiter.
resource Content      ui-object
resource ICONRESOURCE ui-object
resource DrawCode     code read-only shared
# DrawCode2 enthaelt neben Zeichencode alle Inhalte (Texte,
# Eintraege, Lieder mit Zeigern auf die Notenlisten), auf die
# Prozess- und UI-Thread direkt zugreifen. "read-only" allein
# macht eine Ressource beim Glue-Linker verwerfbar
# (discardable); seit 1.3 steht dort ausdruecklich
# no-discard, damit diese Daten nie verworfen und an anderer
# Adresse neu geladen werden, waehrend ein Lied laeuft.
# Das kostet dauerhaft Speicher, beseitigt aber eine ganze
# Klasse ungueltiger Zugriffe (KR-09).
resource DrawCode2    code read-only shared no-discard
resource SoundCode    code read-only shared

export GContentClass
export GCanvasClass
