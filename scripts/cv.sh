#!/usr/bin/env bash
# Prints the site to a PDF CV in each language, so the download always matches the page.
set -euo pipefail
cd "$(dirname "$0")/.."
chrome=$(command -v google-chrome || command -v chromium)

make_cv() {
  "$chrome" --headless --no-sandbox --disable-gpu --no-pdf-header-footer --virtual-time-budget=15000 \
    --print-to-pdf="$PWD/site/$2" "file://$PWD/site/index.html?lang=$1" 2>/dev/null
  pages=$(grep -ac '/Type /Page$' "site/$2" || true)
  font=$(grep -aq 'Geist' "site/$2" && echo Geist || echo 'fallback font')
  echo "$2: $pages pages, $(($(stat -c %s "site/$2") / 1024)) KB, $font"
  [ "$pages" -eq 2 ] || { echo "Expected 2 pages. Nothing was deployed."; exit 1; }
}

make_cv pt Pedro-Oliveira-CV.pdf
make_cv en Pedro-Oliveira-CV-EN.pdf
