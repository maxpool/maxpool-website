#!/usr/bin/env bash
# Generates Maxpool logo options, the 2026 film cover and the homepage hero with Codex (gpt-6.2-sol).
# Run from anywhere:  bash ~/Documents/github/maxpool-website/design/generate-images.sh
# Output: design/generated/*.png  (each image is its own Codex run, so one failure doesn't stop the rest)
set -u
OUT="$(cd "$(dirname "$0")" && pwd)/generated"
mkdir -p "$OUT"
MODEL="${MODEL:-gpt-6.2-sol}"

BRAND="Maxpool is a community of 1,000+ AI engineers who ship production AI (agents, evals, RAG, models). \
The name comes from max pooling: keep the strongest signal in each window. \
Brand palette: warm graphite #161412, cream #F5EDE3, one heat-orange accent #FF7A4D. \
Style: professional, precise, quiet confidence, like a serious engineering tool or a research lab, not a startup cliche."

gen () {  # gen <filename> <size> <prompt>
  local file="$1" size="$2" prompt="$3"
  if [ -s "$OUT/$file" ]; then echo "skip  $file (exists)"; return; fi
  echo "make  $file ..."
  codex exec --skip-git-repo-check -m "$MODEL" -s workspace-write -C "$OUT" \
    "Use your image generation tool to create exactly one image at $size, then save it in this directory as $file. Do not write code or any other file. $prompt" \
    > "$OUT/${file%.png}.log" 2>&1 && [ -s "$OUT/$file" ] && echo "done  $file" || echo "FAIL  $file (see ${file%.png}.log)"
}

LOGO="$BRAND Design a professional logo: a symbol plus the lowercase wordmark 'maxpool' to its right, set in a clean geometric sans. \
Flat vector look, solid fills, no gradients, no 3D, no glow, no mockup, no shadows, no extra text. \
Cream symbol and wordmark with at most one heat-orange detail, centred on a plain warm graphite #161412 background with generous margin. \
The symbol must stay legible as a 16px favicon and work in one colour."

gen logo-a-converge.png 1024x1024 "$LOGO Symbol idea: a bold geometric M whose two inner strokes converge to a single point, suggesting many inputs pooled into one strongest output."
gen logo-b-window.png   1024x1024 "$LOGO Symbol idea: a square window frame (like a pooling window) with one solid square cell inside it in heat orange, reduced to a confident, minimal mark."
gen logo-c-signal.png   1024x1024 "$LOGO Symbol idea: a circle of small nodes (a community) with lines running inward to one brighter node, simplified into a crisp, balanced emblem."
gen logo-d-wordmark.png 1024x1024 "$LOGO Make this one a wordmark-led logo: a custom lowercase 'maxpool' where the x is drawn as a distinctive, engineered ligature in heat orange; the symbol is just a compact 'mp' monogram on the left."

COVER="$BRAND Cinematic poster-style cover still for 'Maxpool 2026', a two-minute film about a year of an AI engineering community's chats. \
Photoreal 3D render, dark warm graphite set, low-key studio light. Subject: thousands of tiny cream glass tiles (each one a chat message) streaming in from the edges \
and condensing into one glowing heat-orange cube at the centre: the year, max-pooled. Shallow depth of field, fine detail, premium. \
No text, no logos, no people, no UI. Keep the centre clear of clutter so a play button can sit on top."

gen film-cover-portrait.png  1024x1536 "$COVER"
gen film-cover-landscape.png 1536x1024 "$COVER"

gen home-hero.png 1536x1024 "$BRAND Photoreal studio product render for a homepage hero. Near-black warm graphite background, dramatic low-key light. \
A precise hardware-like module: a 4x4 grid of machined matte-black anodised aluminium tiles from a three-quarter view above; fifteen sit flush and one near the centre \
rises, made of translucent heat-orange acrylic glowing softly from inside and lighting its neighbours. Chamfered edges, tiny hex screws, brushed metal. \
No text, no logos. Object on the right half, dark negative space on the left half for a headline."

echo; echo "Images are in $OUT"; ls -1 "$OUT"/*.png 2>/dev/null
