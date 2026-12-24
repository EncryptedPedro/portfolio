#!/usr/bin/env bash
# Usage: CV_EMAIL=me@example.com ./cv/make.sh
# Builds the one-page CV in each language and puts the PDFs in site/.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 cv/build.py
chrome=$(command -v google-chrome || command -v chromium)
for item in "pt Pedro-Oliveira-CV" "en Pedro-Oliveira-CV-EN"; do
  read -r lang name <<< "$item"
  "$chrome" --headless --no-sandbox --disable-gpu --no-pdf-header-footer --virtual-time-budget=15000 \
    --print-to-pdf="$PWD/site/$name.pdf" "file://$PWD/cv/cv.html?lang=$lang" 2>/dev/null
done
rm cv/cv.html
