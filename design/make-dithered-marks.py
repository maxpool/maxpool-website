"""Dithered variants of the Maxpool mark (cream pooling window holding a heat-orange M).

The clean vector mark (images/maxpool-mark.svg) stays the favicon and header logo; these
pixel versions are for social avatars, covers and other large uses. Each is drawn on a
64x64 grid (the same geometry as the SVG), shaded along short palette ramps, ordered-
dithered with a Bayer matrix, then scaled up nearest-neighbour so every pixel stays crisp.

Run (needs Pillow):  python3 design/make-dithered-marks.py
Output: design/generated/dithered/*.png
"""
import os
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "generated", "dithered")
os.makedirs(OUT, exist_ok=True)

HEX = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
GRAPHITE, NIGHT2 = HEX("#161412"), HEX("#29251F")
EMBER, RUST, HEAT, PEACH = HEX("#7E3420"), HEX("#C4532E"), HEX("#FF7A4D"), HEX("#FFC2A3")
STONE, CREAM = HEX("#C9B8A6"), HEX("#F5EDE3")

BAYER4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
N = 80  # canvas grid: the 64-unit mark sits inside with an 8-cell margin
OFF = 8

# Geometry from images/maxpool-mark.svg
M_POLY = [(14.6, 48.24), (14.6, 15.76), (23.18, 15.76), (32, 35.02), (40.82, 15.76), (49.4, 15.76),
          (49.4, 48.24), (41.05, 48.24), (41.05, 31.07), (34.78, 48.24), (29.22, 48.24),
          (22.95, 31.07), (22.95, 48.24)]


def mask(draw_fn, ss=8):
    """Draw at ss-times resolution and downsample, giving 0..1 coverage per grid cell."""
    im = Image.new("L", (N * ss, N * ss), 0)
    draw_fn(ImageDraw.Draw(im), ss)
    im = im.resize((N, N), Image.BOX)
    return [[im.getpixel((x, y)) / 255 for x in range(N)] for y in range(N)]


def m_shape(d, s):
    d.polygon([((x + OFF) * s, (y + OFF) * s) for x, y in M_POLY], fill=255)


def frame_shape(d, s, a=OFF + 1, b=OFF + 63, w=7):
    d.rectangle([a * s, a * s, b * s - 1, b * s - 1], fill=255)
    d.rectangle([(a + w) * s, (a + w) * s, (b - w) * s - 1, (b - w) * s - 1], fill=0)


M = mask(m_shape)
FRAME = mask(frame_shape)
INNER = mask(lambda d, s: d.rectangle([(OFF + 8) * s, (OFF + 8) * s, (OFF + 56) * s - 1, (OFF + 56) * s - 1], fill=255))


def glow_field(radius):
    im = Image.new("L", (N, N), 0)
    for y in range(N):
        for x in range(N):
            im.putpixel((x, y), int(255 * M[y][x]))
    im = im.filter(ImageFilter.GaussianBlur(radius))
    peak = max(im.getdata()) or 1
    return [[im.getpixel((x, y)) / peak for x in range(N)] for y in range(N)]


def ramp(colors, t, x, y):
    """Ordered-dither a value t in [0,1] onto a list of colours."""
    t = max(0.0, min(1.0, t)) * (len(colors) - 1)
    i = int(t)
    if i >= len(colors) - 1:
        return colors[-1]
    frac = t - i
    return colors[i + 1] if frac * 16 > BAYER4[y % 4][x % 4] + 0.5 else colors[i]


def render(pixel_fn, name, size=1024):
    im = Image.new("RGB", (N, N))
    for y in range(N):
        for x in range(N):
            im.putpixel((x, y), pixel_fn(x, y))
    im.resize((size, size), Image.NEAREST).save(os.path.join(OUT, name))
    return im


# A · Glow: solid cream window and heat M; an ember glow dithers out from the M inside the window.
G = glow_field(4.5)
def a(x, y):
    if FRAME[y][x] > .5: return CREAM
    if M[y][x] > .5: return HEAT
    if INNER[y][x] > .5: return ramp([GRAPHITE, EMBER], G[y][x] * 1.3, x, y)
    return GRAPHITE

# B · Heat fill: the M is shaded top-to-bottom from peach to rust like a heat map; the window shades cream to stone.
def b(x, y):
    if FRAME[y][x] > .5: return CREAM
    if M[y][x] > .5: return ramp([PEACH, HEAT, RUST], (y - OFF - 15) / 34, x, y)
    return GRAPHITE

# C · Halo: like the Pakodas popcorn avatar; a dithered ember halo spreads outside the window too.
G2 = glow_field(14)
def c(x, y):
    if FRAME[y][x] > .5: return CREAM
    if M[y][x] > .5: return HEAT
    if INNER[y][x] > .5: return GRAPHITE
    return ramp([GRAPHITE, EMBER, RUST], G2[y][x] * 1.6, x, y)

# D · Chunky heat: B at half resolution, for a bolder pixel-art read.
def d(x, y):
    return b((x // 2) * 2, (y // 2) * 2)

for fn, name in [(a, "mark-A-glow.png"), (b, "mark-B-heat-fill.png"), (c, "mark-C-halo.png"), (d, "mark-D-chunky-heat.png")]:
    render(fn, name)

# Comparison sheet: clean mark slot left for reference by the caller; dithered variants at 256 and 48 px.
tiles = [Image.open(os.path.join(OUT, n)) for n in
         ["mark-A-glow.png", "mark-B-heat-fill.png", "mark-C-halo.png", "mark-D-chunky-heat.png"]]
sheet = Image.new("RGB", (4 * 300 + 20, 360), HEX("#0F0D0B"))
for i, t in enumerate(tiles):
    sheet.paste(t.resize((256, 256), Image.NEAREST), (20 + i * 300, 20))
    sheet.paste(t.resize((48, 48), Image.LANCZOS), (20 + i * 300, 292))
    sheet.paste(t.resize((32, 32), Image.LANCZOS), (80 + i * 300, 308))
sheet.save(os.path.join(OUT, "comparison.png"))
print("wrote", OUT)


# ---- Exports for the chosen variant (B, heat fill) -------------------------------------
from PIL import ImageFont

IMAGES = os.path.join(os.path.dirname(HERE), "images")
grid_b = Image.new("RGB", (N, N))
for y in range(N):
    for x in range(N):
        grid_b.putpixel((x, y), b(x, y))

# Square avatar (social profiles); 1024 for upload, smaller copies for places that want them.
for size in (1024, 512, 256):
    name = "maxpool-avatar.png" if size == 1024 else f"maxpool-avatar-{size}.png"
    grid_b.resize((size, size), Image.NEAREST).save(os.path.join(IMAGES if size == 1024 else OUT, name))

# Lockup: the dithered mark (cropped to the window, 4 px per cell) beside the lowercase wordmark.
CELL = 4
crop = grid_b.crop((OFF + 1, OFF + 1, OFF + 63, OFF + 63)).resize((62 * CELL, 62 * CELL), Image.NEAREST)
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Futura.ttc", 176, index=2)  # Futura Bold
W, H, pad, gap = 1500, 400, 76, 56
lock = Image.new("RGB", (W, H), GRAPHITE)
my = (H - crop.height) // 2
lock.paste(crop, (pad, my))
dr = ImageDraw.Draw(lock)
text = "maxpool"
l, t, r, btm = dr.textbbox((0, 0), text, font=font)
x_h = dr.textbbox((0, 0), "x", font=font)  # centre the x-height on the mark
tx = pad + crop.width + gap - l
ty = my + crop.height // 2 - (x_h[1] + x_h[3]) // 2
dr.text((tx, ty), text, font=font, fill=CREAM)
right = tx + r
lock = lock.crop((0, 0, min(W, right + pad), H))
lock.save(os.path.join(IMAGES, "maxpool-logo-dithered.png"))
print("exported avatar and lockup to", IMAGES)
