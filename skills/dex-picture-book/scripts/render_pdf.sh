#!/bin/bash
# Render interior + cover PDFs for Dex book N with Chrome headless, then verify page count and sizes.
# Usage: render_pdf.sh <3|4>     (run `python3 _src/dex_series_gen.py N` first)
set -euo pipefail
N="$1"; ROOT=/Users/jupil.hwang/works/KDP_Books
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SLUG=$(python3 -c "import json;print(json.load(open('$ROOT/_src/dex${N}_story.json'))['slug'])")
for kind in interior cover; do
  if [ "$kind" = interior ]; then OUT="$ROOT/${SLUG}_8.5x11_32p.pdf"; else OUT="$ROOT/${SLUG}_COVER_8.5x11_32p.pdf"; fi
  "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files \
    --virtual-time-budget=20000 --print-to-pdf="$OUT" "file://$ROOT/_build/dex${N}_${kind}.html" 2>/dev/null
done
python3 - "$ROOT" "$SLUG" <<'PY'
import re, sys
root, slug = sys.argv[1:3]
for f, want in ((f"{slug}_8.5x11_32p.pdf", 32), (f"{slug}_COVER_8.5x11_32p.pdf", 1)):
    b = open(f"{root}/{f}", "rb").read()
    pages = len(re.findall(rb"/Type\s*/Page[^s]", b))
    boxes = set(re.findall(rb"/MediaBox\s*\[([^\]]+)\]", b))
    print(f, "pages", pages, "want", want, "OK" if pages == want else "MISMATCH", [x.decode() for x in boxes])
PY
