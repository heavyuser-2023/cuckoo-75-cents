#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
pandoc "$ROOT/manuscript/cuckoo_75_cents.md" \
  -o "$ROOT/dist/cuckoo-75-cents-v1.0.epub" \
  --from=markdown+yaml_metadata_block+fenced_code_blocks \
  --to=epub3 \
  --css="$ROOT/manuscript/epub.css" \
  --epub-cover-image="$ROOT/assets/cover.png" \
  --toc \
  --toc-depth=2 \
  --split-level=1
echo "EPUB 빌드 완료: $ROOT/dist/cuckoo-75-cents-v1.0.epub"
