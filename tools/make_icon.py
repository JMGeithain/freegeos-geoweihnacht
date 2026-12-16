#!/usr/bin/env python3
"""Programmsymbol von GeoWeihnacht: gruener Tannenbaum mit
goldenem Stern, roten Kugeln und einem roten Adventstuerchen
mit der Zahl 24 auf durchsichtigem Grund. Gezeichnet Punkt
fuer Punkt in den 16 GEOS-Farben.

Erzeugt GeoWeihnacht/gicon.goh (gross 64x40, normal 48x30,
klein 32x20, Werkzeug/Mini 15x15 - alle 4 Bit mit Maske),
icon/geoweihnacht-64x40.pcx zum Nachbearbeiten im Icon-Editor
und icon/vorschau.png.
Aufruf:  python3 make_icon.py"""
import os
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = -1
BLACK, GREEN, RED, BROWN, YELLOW, WHITE, LGREEN = 0, 2, 4, 6, 14, 15, 10

def rect(img, x0, y0, x1, y1, c):
    H, W = len(img), len(img[0])
    for y in range(int(y0), int(y1) + 1):
        for x in range(int(x0), int(x1) + 1):
            if 0 <= x < W and 0 <= y < H:
                img[y][x] = c

def ellipse(img, cx, cy, rx, ry, c):
    H, W = len(img), len(img[0])
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if 0 <= x < W and 0 <= y < H and rx > 0 and ry > 0:
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                    img[y][x] = c

def tri(img, cx, top, halfw, bot, c):
    H, W = len(img), len(img[0])
    for y in range(int(top), int(bot) + 1):
        if bot == top:
            continue
        hw = halfw * (y - top) / (bot - top)
        for x in range(int(cx - hw), int(cx + hw) + 1):
            if 0 <= x < W and 0 <= y < H:
                img[y][x] = c

def star(img, cx, cy, r, c):
    H, W = len(img), len(img[0])
    for y in range(int(cy - r), int(cy + r) + 1):
        for x in range(int(cx - r), int(cx + r) + 1):
            if not (0 <= x < W and 0 <= y < H):
                continue
            dx, dy = abs(x - cx), abs(y - cy)
            if dx + dy <= r * 0.55 or (dx <= r * 0.22 and dy <= r) \
               or (dy <= r * 0.22 and dx <= r):
                img[y][x] = c

# Ziffern 2 und 4 als kleine Punktmuster (3x5)
DIGITS = {
    '2': ["111","001","111","100","111"],
    '4': ["101","101","111","001","001"],
}
def digits(img, x0, y0, text, c, scale=1):
    for i, ch in enumerate(text):
        for row, line in enumerate(DIGITS[ch]):
            for col, px in enumerate(line):
                if px == '1':
                    rect(img, x0 + (i * 4 + col) * scale,
                         y0 + row * scale,
                         x0 + (i * 4 + col + 1) * scale - 1,
                         y0 + (row + 1) * scale - 1, c)

def icon(W, H):
    img = [[T] * W for _ in range(H)]
    def X(f): return f * (W - 1)
    def Y(f): return f * (H - 1)
    if W < 20:
        # Mini-Symbol fuer die Listenansicht: nur Baum und Stern
        star(img, X(0.5), Y(0.14), W * 0.16, YELLOW)
        tri(img, X(0.5), Y(0.22), W * 0.20, Y(0.52), GREEN)
        tri(img, X(0.5), Y(0.42), W * 0.30, Y(0.76), GREEN)
        tri(img, X(0.5), Y(0.62), W * 0.40, Y(0.92), GREEN)
        rect(img, X(0.44), Y(0.90), X(0.56), Y(0.99), BROWN)
        ellipse(img, X(0.38), Y(0.66), 1, 1, RED)
        ellipse(img, X(0.62), Y(0.80), 1, 1, YELLOW)
        return img
    # Tannenbaum links, drei Etagen
    cx = X(0.34)
    star(img, cx, Y(0.10), W * 0.075, YELLOW)
    tri(img, cx, Y(0.16), W * 0.13, Y(0.46), GREEN)
    tri(img, cx, Y(0.36), W * 0.20, Y(0.68), GREEN)
    tri(img, cx, Y(0.56), W * 0.27, Y(0.90), GREEN)
    rect(img, cx - W * 0.035, Y(0.88), cx + W * 0.035, Y(0.98), BROWN)
    # Kugeln und Lichter am Baum
    for fx, fy, c in [(0.30,0.38,RED),(0.39,0.50,YELLOW),(0.24,0.62,RED),
                      (0.42,0.70,RED),(0.30,0.80,YELLOW),(0.48,0.84,YELLOW),
                      (0.16,0.82,RED)]:
        r = max(1.2, W * 0.028)
        ellipse(img, X(fx), Y(fy), r, r, c)
    # Adventstuerchen rechts: roter Rahmen, cremefarbene Tuer, 24
    x0, x1, y0, y1 = X(0.66), X(0.96), Y(0.18), Y(0.92)
    rect(img, x0, y0, x1, y1, RED)
    inset = max(2, W // 24)
    rect(img, x0 + inset, y0 + inset, x1 - inset, y1 - inset, WHITE)
    # Tuerspalt und Knauf
    rect(img, x0 + inset, (y0 + y1) / 2, x1 - inset, (y0 + y1) / 2, RED)
    ellipse(img, x1 - inset * 2, (y0 + y1) / 2 + H * 0.08,
            max(1, W * 0.02), max(1, W * 0.02), BROWN)
    # Zahl 24 auf der Tuer (nur wenn gross genug)
    if W >= 40:
        scale = 2 if W >= 56 else 1
        dw = 7 * scale
        digits(img, (x0 + x1) / 2 - dw / 2, y0 + H * 0.16, "24",
               RED, scale)
    else:
        star(img, (x0 + x1) / 2, y0 + H * 0.24, W * 0.06, RED)
    return img

SIZES = [
    ('GLargeIconMoniker', 'large', 'icon', 64, 40),
    ('GSmallIconMoniker', 'standard', 'icon', 48, 30),
    ('GTinyIconMoniker', 'tiny', 'icon', 32, 20),
    ('GMiniIconMoniker', 'tiny', 'tool', 15, 15),
]

def bitmap(img):
    W = len(img[0])
    out = []
    for row in img:
        for x in range(0, W, 8):
            b = 0
            for k in range(8):
                if x + k < W and row[x + k] != T:
                    b |= 0x80 >> k
            out.append(b)
        for x in range(0, W, 2):
            a = max(row[x], 0)
            b = max(row[x + 1], 0) if x + 1 < W else 0
            out.append((a << 4) | b)
    return out

def fmt(d):
    return ',\n'.join('\t\t' + ', '.join('0x%02x' % v for v in d[i:i + 16])
                      for i in range(0, len(d), 16))

def to_image(img, bg):
    W, H = len(img[0]), len(img)
    im = Image.new('RGB', (W, H), bg)
    for y in range(H):
        for x in range(W):
            if img[y][x] != T:
                im.putpixel((x, y), GEOS[img[y][x]])
    return im

parts = ['/* Erzeugt von tools/make_icon.py - GeoWeihnacht-Symbol '
         '(Baum und Tuerchen, durchsichtig) */\n\n']
imgs = []
for name, size, style, W, H in SIZES:
    img = icon(W, H)
    imgs.append(img)
    d = bitmap(img)
    parts.append('@visMoniker %s = {\n    size = %s;\n    style = %s;\n'
                 '    aspectRatio = normal;\n'
                 '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
                 '\tGSDrawBitmapAtCP(%d),\n'
                 '\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
                 '%s,\n\tGSEndString()\n    }\n}\n\n'
                 % (name, size, style, W, H, len(d) + 6, W, H, fmt(d)))
with open(os.path.join(here, '..', 'GeoWeihnacht', 'gicon.goh'), 'w') as f:
    f.write(''.join(parts))

pal = Image.new('P', (64, 40))
flat = []
for c in GEOS:
    flat += list(c)
pal.putpalette(flat + [0] * (768 - len(flat)))
pal.putdata([15 if v == T else v for row in imgs[0] for v in row])
pal.save(os.path.join(here, '..', 'icon', 'geoweihnacht-64x40.pcx'))

row = []
for bg in ((255, 255, 255), (170, 170, 170)):
    ims = [to_image(i, bg).resize((len(i[0]) * 4, len(i) * 4), Image.NEAREST)
           for i in imgs]
    w = sum(i.width for i in ims) + 20 * len(ims)
    canvas = Image.new('RGB', (w, 170), bg)
    x = 10
    for i in ims:
        canvas.paste(i, (x, 5))
        x += i.width + 20
    row.append(canvas)
prev = Image.new('RGB', (row[0].width, 340))
prev.paste(row[0], (0, 0))
prev.paste(row[1], (0, 170))
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))
print('gicon.goh, geoweihnacht-64x40.pcx und vorschau.png geschrieben')
