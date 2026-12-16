#!/bin/bash
# Chemie neu: holt das Buch (Web-Version + PDF) aus dem Projektordner in die Website.
# usage: bash src/chemie_neu/update.sh [--build] [Quellordner]
#   --build      baut das Buch vorher neu (ruft buch/build.sh auf)
#   Quellordner  Standard: /mnt/project-files/chemie
# Ergebnis: pdf/chemie-neu/index.html + Chemie_Buch.pdf + alt/ (Originalfragen; SKIP_ALT=1 überspringt) (nur mit Anmeldung, wie alle Skripte)
set -e
BUILD=0; [ "$1" = "--build" ] && { BUILD=1; shift; }
SRC="${1:-/mnt/project-files/chemie}"
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
OUT="$REPO/pdf/chemie-neu"
[ $BUILD = 1 ] && bash "$SRC/buch/build.sh"
mkdir -p "$OUT"
python3 -I "$REPO/src/chemie_neu/patch.py" "$SRC/buch/web/index.html" "$OUT/index.html"
cp "$SRC/Chemie_Buch.pdf" "$OUT/Chemie_Buch.pdf"
# Originalfragen aus den Altklausuren als Bilder (braucht: pip install pymupdf pillow; apt install tesseract-ocr-deu)
if [ "$SKIP_ALT" != 1 ]; then
  rm -rf "$OUT/alt.new" && python3 -W ignore "$REPO/src/chemie_neu/altshots.py" "$SRC" "$OUT/alt.new" && rm -rf "$OUT/alt" && mv "$OUT/alt.new" "$OUT/alt"
fi
ls -la "$OUT"
