"""Slide 12 (psychotherapist): Sophie (the reference character) in one frame at Belval at sunset, her new website on
the laptop, so light and colour on her and the place match. The source is the original generated frame with its
painted-in tiles and confetti removed (Poisson-blended sky/tower, OpenCV inpaint). Around her head float a few frosted-glass bubbles with icons in
the sage green of her website. Run from presentation/:  .venv/bin/python make_happy.py
"""
import os, math
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'scenes', 'src')
S = 2                                                     # work at 2x the source for crisp icons
# one template for all four: the client at Belval holding the new website, four frosted bubbles mirrored around the
# head (a like and a message on the left, a 5-star review and "found on the map" on the right), glyphs in the colour
# of the client's own website. key: (glyph colour, face centre x, face y, half the head's width incl. hair)
CLIENTS = {'therapist': ('5f7553', 1075, 215, 215), 'cafe': ('7a4a2a', 1045, 200, 180),
           'conf': ('4b3fc4', 1175, 240, 190), 'salon': ('b5577a', 1150, 230, 205)}
# the laptop must clear the rewards grid like Sophie's does: move these frames right (the dark left side is carried on)
SHIFT = {'cafe': 90, 'conf': 60, 'salon': 60}

def shift(im, dx):
    if not dx: return im
    out = Image.new('RGB', im.size); out.paste(im.crop((0, 0, im.width - dx, im.height)), (dx, 0))
    out.paste(ImageOps.mirror(im.crop((0, 0, dx, im.height))).filter(ImageFilter.GaussianBlur(3)), (0, 0))
    return out

def hexc(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def glyph(kind, n):
    g = Image.new('L', (n, n), 0); d = ImageDraw.Draw(g); w = max(2, n // 11); c = n / 2
    if kind == 'heart':
        pts = []
        for k in range(200):                       # classic heart curve
            t = 2 * math.pi * k / 200
            hx = 16 * math.sin(t) ** 3; hy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            pts.append((c + hx * n * .0175, n * .5 - hy * n * .0175))
        d.polygon(pts, fill=255)
    elif kind == 'calendar':
        d.rounded_rectangle([n * .24, n * .28, n * .76, n * .76], radius=n * .07, outline=255, width=w)
        d.rectangle([n * .24, n * .28, n * .76, n * .4], fill=255)
        for i in range(3):
            for j in range(2):
                r = n * .035
                d.ellipse([n * (.37 + i * .13) - r, n * (.52 + j * .12) - r,
                           n * (.37 + i * .13) + r, n * (.52 + j * .12) + r], fill=255)
        for xx in (.36, .64): d.line([n * xx, n * .2, n * xx, n * .32], fill=255, width=w)
    elif kind == 'star':
        pts = [(c + (n * (.3 if k % 2 == 0 else .13)) * math.sin(k * math.pi / 5),
                n * .53 - (n * (.3 if k % 2 == 0 else .13)) * math.cos(k * math.pi / 5)) for k in range(10)]
        d.polygon(pts, fill=255)
    elif kind == 'chat':                       # a speech bubble with three dots: "a new message"
        d.rounded_rectangle([n * .2, n * .25, n * .8, n * .66], radius=n * .14, fill=255)
        d.polygon([(n * .32, n * .62), (n * .27, n * .8), (n * .48, n * .64)], fill=255)
        for i in range(3):
            r = n * .045; xx = n * (.36 + i * .14); yy = n * .455
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=0)
    elif kind == 'check':
        d.line([(n * .28, n * .52), (n * .44, n * .67), (n * .73, n * .35)], fill=255, width=int(w * 1.5), joint='curve')
    elif kind == 'pin':
        d.ellipse([n * .3, n * .2, n * .7, n * .6], fill=255)
        d.polygon([(n * .33, n * .48), (n * .67, n * .48), (c, n * .82)], fill=255)
        d.ellipse([n * .43, n * .33, n * .57, n * .47], fill=0)
    return g

def bubble(img, kind, cx, cy, n):
    """Frosted glass: the photo behind it blurred and lifted, a thin bright rim, a soft shadow, a sage glyph."""
    n, k = int(n * S), 4
    x, y = int(cx * S - n / 2), int(cy * S - n / 2)
    under = img.crop((x - n, y - n, x + 2 * n, y + 2 * n)).convert('RGB').filter(ImageFilter.GaussianBlur(10 * S)).crop((n, n, 2 * n, 2 * n))
    glass = Image.blend(under, Image.new('RGB', (n, n), (250, 247, 240)), 0.62)
    disc = Image.new('L', (n * k, n * k), 0); ImageDraw.Draw(disc).ellipse([0, 0, n * k - 1, n * k - 1], fill=255)
    disc = disc.resize((n, n), Image.LANCZOS)
    rim = Image.new('L', (n * k, n * k), 0); ImageDraw.Draw(rim).ellipse([0, 0, n * k - 1, n * k - 1], outline=255, width=int(n * k * .03))
    rim = rim.resize((n, n), Image.LANCZOS)
    p = 24 * S   # shadow
    sh = Image.new('L', (n + 2 * p, n + 2 * p), 0); sh.paste(disc.point(lambda v: v * .28), (p, p))
    shadow = Image.new('RGBA', sh.size, (40, 20, 10, 0)); shadow.putalpha(sh.filter(ImageFilter.GaussianBlur(8 * S)))
    img.alpha_composite(shadow, (x - p, y - p + 6 * S))
    t = Image.new('RGBA', (n, n)); t.paste(glass, (0, 0)); t.putalpha(disc)
    white = Image.new('RGBA', (n, n), (255, 255, 255, 0)); white.putalpha(rim.point(lambda v: v * .8))
    t = Image.alpha_composite(t, white)
    g = glyph(kind, n * k).resize((n, n), Image.LANCZOS).resize((int(n * .92),) * 2, Image.LANCZOS)
    ink = Image.new('RGBA', g.size, tuple(int(INK[i:i + 2], 16) for i in (0, 2, 4)) + (255,)); ink.putalpha(g)
    t.alpha_composite(ink, ((n - g.width) // 2, (n - g.height) // 2))
    img.alpha_composite(t, (x, y))

for key, (INK, fx, fy, half) in CLIENTS.items():
    dx = SHIFT.get(key, 0); fx += dx
    base = shift(Image.open(os.path.join(SRC, f'{key}-happy-scene.jpg')).convert('RGB'), dx)
    img = base.resize((base.width * S, base.height * S), Image.LANCZOS).convert('RGBA')
    for kind, side, dy, out in [('heart', -1, -50, 0), ('chat', -1, 120, 30), ('star', 1, -50, 0), ('pin', 1, 120, 30)]:
        bubble(img, kind, fx + side * (half + out), fy + dy, 82)
    img.convert('RGB').save(os.path.join(HERE, 'scenes', f'{key}-happy.jpg'), quality=90)
    print(key, 'happy done')
