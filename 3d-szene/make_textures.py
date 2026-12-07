#!/usr/bin/env python3
"""Texturen für den 3D-Raum: Akzentwand, Designtapete, Vinylboden. Schreibt PNGs + lines.json."""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# ---------------------------------------------------------------- Akzentwand
WALL_W, WALL_H, PPM = 6.0, 2.8, 500          # Meter, Pixel pro Meter
W, H = int(WALL_W * PPM), int(WALL_H * PPM)
LINES = [  # (u0, z0) -> (u1, z1) in Metern, u von links, z von unten
    ((0.00, 1.80), (2.30, 2.80)),
    ((0.95, 0.00), (4.25, 2.80)),
    ((3.35, 0.00), (6.00, 1.62)),
    ((3.60, 2.80), (5.05, 0.40)),
]
PALETTE = ["#CF0162", "#E9DDC8", "#029961", "#F4B9CF", "#2B2F36", "#E0457F"]
PRIMER = "#EEEAE3"
TAPE_W = 0.025

uu, zz = np.meshgrid((np.arange(W) + .5) / PPM, WALL_H - (np.arange(H) + .5) / PPM)
signs = []
for (u0, z0), (u1, z1) in LINES:
    signs.append(((u1 - u0) * (zz - z0) - (z1 - z0) * (uu - u0)) > 0)
code = np.zeros((H, W), dtype=np.int32)
for k, s in enumerate(signs):
    code |= (s.astype(np.int32) << k)
ids = np.unique(code)
# Nachbarschaft: Regionen, die sich an einer Linie berühren
adj = {i: set() for i in ids}
for k in range(len(LINES)):
    flipped = code ^ (1 << k)
    for i in ids:
        if np.any(flipped == i) and (i ^ (1 << k)) in adj:
            adj[i].add(i ^ (1 << k))
# Gieriges Färben, große Flächen zuerst
area = {i: int(np.sum(code == i)) for i in ids}
order = sorted(ids, key=lambda i: -area[i])
color = {}
for i in order:
    used = {color[n] for n in adj[i] if n in color}
    for c in PALETTE:
        if c not in used and (list(color.values()).count(c) < 2):
            color[i] = c
            break
    else:
        color[i] = next(c for c in PALETTE if c not in used)
FIXED = {6: "#F2C4D4", 4: "#E8DCC6", 12: "#CF0162", 7: "#029961", 14: "#2B2F36", 0: "#2B2F36", 8: "#029961"}
color.update({k: v for k, v in FIXED.items() if k in color})
img = np.zeros((H, W, 3), dtype=np.float32)
for i in ids:
    img[code == i] = hex2rgb(color[i])
# feine Rollstruktur
noise = rng.normal(0, 1.2, (H, W, 1)).astype(np.float32)
img = np.clip(img + noise, 0, 255)
painted = Image.fromarray(img.astype(np.uint8))
# Kanten in Grundierfarbe dort, wo das Klebeband lag
d = ImageDraw.Draw(painted)
for (u0, z0), (u1, z1) in LINES:
    d.line([(u0 * PPM, (WALL_H - z0) * PPM), (u1 * PPM, (WALL_H - z1) * PPM)], fill=hex2rgb(PRIMER), width=int(TAPE_W * PPM))
painted.save(os.path.join(OUT, "mural.png"))
json.dump({"lines": LINES, "wall_w": WALL_W, "wall_h": WALL_H, "tape_w": TAPE_W}, open(os.path.join(OUT, "lines.json"), "w"))

# ---------------------------------------------------------------- Designtapete
T = 640                      # Pixel pro Kachel
tile_m = 0.32                # Kachel in Metern
bg, brass = hex2rgb("#0F5A40"), hex2rgb("#CDB27A")
S = 3                        # Supersampling
big = Image.new("RGB", (T * S, T * S), bg)
dd = ImageDraw.Draw(big)
R = T * S / 2
lw = int(2.2 * S)
for row in range(-1, 4):
    for col in range(-1, 3):
        cx = col * T * S + (T * S / 2 if row % 2 else 0)
        cy = row * T * S / 2
        for r in (R, R * .72, R * .44, R * .16):
            dd.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=brass, width=lw)
wp = big.resize((T, T), Image.LANCZOS)
wp.save(os.path.join(OUT, "wallpaper.png"))

# ---------------------------------------------------------------- Vinylboden
PPM_F = 900
PL, PW = 1.22, 0.18
FW, FH = PL * 2, PW * 13
fw, fh = int(FW * PPM_F), int(FH * PPM_F)
oak = [hex2rgb(h) for h in ("#C9A57A", "#BE996B", "#D3B189", "#C49E72", "#CDAA7F", "#B89266")]
xx = np.arange(fw)[None, :].repeat(fh, 0).astype(np.float32) / PPM_F
yy = np.arange(fh)[:, None].repeat(fw, 1).astype(np.float32) / PPM_F
floor = np.zeros((fh, fw, 3), dtype=np.float32)
rowi = (yy // PW).astype(int)
offset = (rowi * 0.37) % PL
xs = (xx + offset) % FW
planki = (xs // PL).astype(int)
pid = rowi * 7 + planki * 3
base = np.array(oak, dtype=np.float32)[pid % len(oak)]
# Maserung entlang der Diele
ph = (pid * 1.37) % 6.28
v = (yy % PW) / PW
grain = (np.sin((v * 34 + np.sin(xs * 3.1 + ph) * 1.6) * math.pi) * 0.5 + 0.5) ** 3
fine = np.sin(xs * 220 + v * 40 + ph * 9) * 0.5 + 0.5
shade = 1 - 0.10 * grain[..., None] - 0.03 * fine[..., None]
floor = base * shade
# Fugen
edge_y = ((yy % PW) < 0.0018) | ((yy % PW) > PW - 0.0018)
edge_x = ((xs % PL) < 0.0018) | ((xs % PL) > PL - 0.0018)
floor[edge_y | edge_x] *= 0.62
floor = np.clip(floor + rng.normal(0, 1.5, floor.shape), 0, 255)
Image.fromarray(floor.astype(np.uint8)).save(os.path.join(OUT, "vinyl.png"))

# ---------------------------------------------------------------- Teppich
rug = Image.new("RGB", (1200, 800), hex2rgb("#E7DCCB"))
rd = ImageDraw.Draw(rug)
rd.rectangle([40, 40, 1160, 760], outline=hex2rgb("#CF0162"), width=10)
rd.rectangle([70, 70, 1130, 730], outline=hex2rgb("#D6C7AE"), width=4)
rarr = np.array(rug).astype(np.float32) + rng.normal(0, 4, (800, 1200, 3))
Image.fromarray(np.clip(rarr, 0, 255).astype(np.uint8)).save(os.path.join(OUT, "rug.png"))

print("regions", {int(i): color[i] for i in ids})
print("ok", W, H, T, fw, fh, "tile_m", tile_m, "floor_m", FW, FH)
