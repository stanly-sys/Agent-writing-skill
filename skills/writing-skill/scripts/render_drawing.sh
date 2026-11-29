#!/usr/bin/env bash
# Render a drawing source to a 300-dpi PNG in plain black line-art, then check it.
#
# Usage: render_drawing.sh <input.dot|input.gv|input.mmd|input.svg> <output.png>
#   .dot/.gv  Graphviz  -> SVG -> PNG (SVG route keeps the serif font)
#   .mmd      Mermaid   -> PNG with the plain black theme (needs: npm i -g @mermaid-js/mermaid-cli)
#   .svg      any SVG   -> PNG
# Needs: graphviz (dot), librsvg (rsvg-convert), python3 + Pillow for the check.
set -euo pipefail
in="${1:?input file}"; out="${2:?output.png}"
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
assets="$here/../assets"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT

case "${in##*.}" in
  dot|gv)
    dot -Tsvg "$in" -o "$tmp/d.svg"
    rsvg-convert -d 300 -p 300 -b white "$tmp/d.svg" -o "$out" ;;
  mmd)
    mmdc -i "$in" -o "$out" -c "$assets/mermaid-plain.json" -b white -s 3 >/dev/null ;;
  svg)
    rsvg-convert -d 300 -p 300 -b white "$in" -o "$out" ;;
  *)
    echo "Unsupported input: $in (use .dot, .gv, .mmd or .svg)" >&2; exit 2 ;;
esac

python3 "$here/check_drawing.py" "$out"
