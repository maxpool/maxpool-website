"""Render favicon PNGs and favicon.ico from the geometry in images/maxpool-mark.svg.

Run from the repo root: python3 design/make-favicons.py
"""
from PIL import Image, ImageDraw

BG, CREAM, HEAT = "#161412", "#F5EDE3", "#FF7A4D"
# The M path from maxpool-mark.svg, as absolute points in the 64x64 viewBox.
M = [(14.6, 48.24), (14.6, 15.76), (23.18, 15.76), (32, 35.02), (40.82, 15.76),
     (49.4, 15.76), (49.4, 48.24), (41.05, 48.24), (41.05, 31.07), (34.78, 48.24),
     (29.22, 48.24), (22.95, 31.07), (22.95, 48.24)]


def render(size, ss=16):
    s = size * ss / 64
    img = Image.new("RGB", (size * ss, size * ss), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([1 * s, 1 * s, 63 * s - 1, 63 * s - 1], outline=CREAM, width=round(7 * s))
    d.polygon([(x * s, y * s) for x, y in M], fill=HEAT)
    return img.resize((size, size), Image.LANCZOS)


render(32).save("images/favicon-32.png")
render(180).save("images/apple-touch-icon.png")
render(512).save("images/favicon-512.png")
render(64).save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
