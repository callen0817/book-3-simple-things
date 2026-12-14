#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

mkdir -p exports

# 1. Recompile full manuscript
python3 scripts/build_manuscript.py

# 2. Export DOCX
pandoc 3-Simple-Things-Full-Manuscript.md \
  -o exports/3-Simple-Things.docx \
  --metadata title="3 Simple Things: Peace, Healing, and Discernment" \
  --metadata author="Christopher M. Allen"

# 3. Export EPUB (with cover)
pandoc 3-Simple-Things-Full-Manuscript.md \
  -o exports/3-Simple-Things.epub \
  --metadata title="3 Simple Things" \
  --metadata subtitle="Peace, Healing, and Discernment: The Three Greatest Prayers" \
  --metadata author="Christopher M. Allen" \
  --epub-cover-image=assets/cover-draft.jpg

# 4. Export Print-Ready 5.5x8.5 PDF via Pandoc -> HTML -> WeasyPrint
pandoc 3-Simple-Things-Full-Manuscript.md \
  -o exports/3-Simple-Things.html \
  --standalone \
  --metadata title="3 Simple Things"

weasyprint exports/3-Simple-Things.html exports/3-Simple-Things-5.5x8.5.pdf -s scripts/print-book.css
rm -f exports/3-Simple-Things.html

ls -lh exports/
