#!/usr/bin/env bash
# Round two of Maxpool logos: variations on the two picks from round one
# (B: square window with one orange cell; D: wordmark with an orange x).
# Run:  MODEL=gpt-5.6-sol bash ~/Documents/github/maxpool-website/design/generate-logos-round2.sh
set -u
OUT="$(cd "$(dirname "$0")" && pwd)/generated/round2"
mkdir -p "$OUT"
MODEL="${MODEL:-gpt-5.6-sol}"

gen () {  # gen <filename> <prompt>
  local file="$1" prompt="$2"
  if [ -s "$OUT/$file" ]; then echo "skip  $file (exists)"; return; fi
  echo "make  $file ..."
  codex exec --skip-git-repo-check -m "$MODEL" -s workspace-write -C "$OUT" \
    "Use your image generation tool to create exactly one image at 1024x1024, then save it in this directory as $file. Do not write code or any other file. $prompt" \
    > "$OUT/${file%.png}.log" 2>&1 && [ -s "$OUT/$file" ] && echo "done  $file" || echo "FAIL  $file (see ${file%.png}.log)"
}

BASE="Logo for Maxpool, a community of AI engineers who ship production AI; the name comes from max pooling (keep the strongest value in each window). \
Professional, precise, quiet confidence, like a serious engineering tool. Flat vector logo: solid fills only, perfectly flat background, no gradients, no glow, no halo, no texture, no noise, no 3D, no shadow, no mockup, no extra text. \
Colours: perfectly flat warm graphite #161412 background, cream #F5EDE3, one heat-orange accent #FF7A4D. Centred with generous margin. \
Wordmark: lowercase 'maxpool' in a bold, clean geometric sans with rounded bowls, tight even spacing."

gen v1-window-x.png  "$BASE Symbol on the left: a thick cream square outline (a pooling window) with one small solid cream square in its top-right corner. Wordmark to its right with only the letter x in heat orange. Nothing else orange."
gen v2-grid-cell.png "$BASE Symbol on the left: a square divided into a 2x2 grid by thin graphite gaps; three cells are cream outlines and the top-right cell is solid heat orange. Wordmark to its right in cream."
gen v3-x-window.png  "$BASE Symbol on the left: a thick cream square outline containing a bold geometric heat-orange x, like a monogram app icon. Wordmark to its right in cream."
gen v4-wordmark.png  "$BASE Wordmark only, no symbol: custom lowercase 'maxpool' where the x is drawn as two crossing strokes with one stroke heavier, in heat orange; all other letters cream. The o's are perfect circles."
gen v5-corners.png   "$BASE Symbol on the left: four cream corner brackets, like a camera viewfinder framing a square, with one solid heat-orange square in the top-right inside. Wordmark to its right in cream."
gen v6-stacked.png   "$BASE Stacked lockup: the symbol centred above the wordmark. Symbol: a thick cream square outline with one solid heat-orange square in its top-right corner. Wordmark below in cream."

echo; echo "Images are in $OUT"; ls -1 "$OUT"/*.png 2>/dev/null
