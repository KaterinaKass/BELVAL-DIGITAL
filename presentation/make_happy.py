"""Slide 12 (psychotherapist): the same woman with her laptop, unchanged, in front of the real Technoport photo,
with floating app icons in the sage greens of her new website, placed in mirrored pairs.
Mask from macOS Vision (tools/personmask). Run from presentation/ after make_backgrounds.py:
    .venv/bin/python make_happy.py
"""
import os, math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'scenes', 'src')
S = 2                                                     # work at 2x the source for crisp icons
fg = Image.open(os.path.join(SRC, 'therapist-happy-orig.jpg')).convert('RGB')
fg = fg.resize((fg.width * S, fg.height * S), Image.LANCZOS)
m = Image.open(os.path.join(SRC, 'therapist-happy-orig-mask.png')).convert('L').resize(fg.size, Image.LANCZOS)
Wd, Hd = fg.size

# --- background: Technoport in the same low, warm evening light that lights her hair from behind
bg = Image.open(os.path.join(HERE, 'scenes', 'technoport.jpg')).convert('RGB').resize(fg.size, Image.LANCZOS)
bg = bg.filter(ImageFilter.GaussianBlur(1.6 * S))          # only a touch of depth: she stands in this place
bg = ImageEnhance.Brightness(bg).enhance(0.78)
bg = Image.blend(bg, Image.new('RGB', bg.size, (255, 150, 70)), 0.22)
glow = Image.new('L', bg.size, 0)                        # the low sun, behind her right shoulder
ImageDraw.Draw(glow).ellipse([Wd * 0.62, -Hd * 0.25, Wd * 1.25, Hd * 0.55], fill=255)
glow = glow.filter(ImageFilter.GaussianBlur(160 * S))
bg = Image.composite(Image.blend(bg, Image.new('RGB', bg.size, (255, 196, 120)), 0.55), bg, glow)

# --- her: tone the bright rim on the hair down, so it reads as backlight, not as a cut-out
edge = ImageChops.subtract(m.filter(ImageFilter.MaxFilter(5)), m.filter(ImageFilter.MinFilter(41)))
edge = edge.filter(ImageFilter.GaussianBlur(8 * S))
soft = ImageEnhance.Brightness(ImageEnhance.Color(fg).enhance(0.75)).enhance(0.8)
fg = Image.composite(soft, fg, edge)
mm = m.point(lambda v: max(0, min(255, (v - 60) * 255 // 150))).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5 * S))   # drop the faint halo pixels
wrap = ImageChops.multiply(ImageChops.invert(mm.filter(ImageFilter.GaussianBlur(12 * S))), mm)
fg = Image.composite(Image.blend(fg, bg.filter(ImageFilter.GaussianBlur(14 * S)), 0.5), fg,
                     wrap.point(lambda v: min(255, v * 2)))
out = bg.copy(); out.paste(fg, (0, 0), mm)

# --- icons: rounded tiles in the logo gradients, white flat glyphs
GRADS = [('a9bb95', '6d8460'), ('9cb08a', '5f7553'), ('b5c4a3', '7b9169')]   # sage greens of her website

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
    elif kind == 'chat':
        d.rounded_rectangle([n * .22, n * .26, n * .78, n * .64], radius=n * .12, fill=255)
        d.polygon([(n * .34, n * .6), (n * .3, n * .78), (n * .5, n * .62)], fill=255)
    elif kind == 'check':
        d.line([(n * .28, n * .52), (n * .44, n * .67), (n * .73, n * .35)], fill=255, width=int(w * 1.5), joint='curve')
    elif kind == 'pin':
        d.ellipse([n * .3, n * .2, n * .7, n * .6], fill=255)
        d.polygon([(n * .33, n * .48), (n * .67, n * .48), (c, n * .82)], fill=255)
        d.ellipse([n * .43, n * .33, n * .57, n * .47], fill=0)
    return g

def tile(kind, n, grad, angle):
    k = 4; N = n * k
    a, b = hexc(grad[0]), hexc(grad[1])
    v = Image.linear_gradient('L').resize((N, N))                    # diagonal: (x + y) / 2
    g = ImageChops.add(v.point(lambda p: p // 2), v.transpose(Image.ROTATE_90).transpose(Image.FLIP_TOP_BOTTOM).point(lambda p: p // 2))
    fill = Image.composite(Image.new('RGB', (N, N), b), Image.new('RGB', (N, N), a), g)
    shape = Image.new('L', (N, N), 0); ImageDraw.Draw(shape).rounded_rectangle([0, 0, N - 1, N - 1], radius=N * .27, fill=255)
    t = Image.new('RGBA', (N, N)); t.paste(fill, (0, 0)); t.putalpha(shape)
    gl = glyph(kind, N); white = Image.new('RGBA', (N, N), (255, 255, 255, 255)); white.putalpha(gl)
    t = Image.alpha_composite(t, white).resize((n, n), Image.LANCZOS)
    return t.rotate(angle, resample=Image.BICUBIC, expand=True)

def place(img, kind, cx, cy, n, grad, angle):
    t = tile(kind, int(n * S), grad, angle); p = 30 * S
    a = Image.new('L', (t.width + 2 * p, t.height + 2 * p), 0); a.paste(t.getchannel('A'), (p, p))
    sh = Image.new('RGBA', a.size, (60, 20, 40, 0)); sh.putalpha(a.point(lambda v: v * .3).filter(ImageFilter.GaussianBlur(9 * S)))
    x, y = int(cx * S - t.width / 2), int(cy * S - t.height / 2)
    img.alpha_composite(sh, (x - p, y - p + 7 * S)); img.alpha_composite(t, (x, y))

img = out.convert('RGBA')
HX = 1075                                                # her face's centre line; icons mirror around it
# one even arc around her head, well clear of the top edge: small at the top, larger at the sides
for kind, dx, cy, n, gi, ang in [('check', -215, 120, 64, 2, 5), ('pin', 215, 120, 64, 2, -5),
                                 ('heart', -295, 250, 74, 0, 7), ('calendar', 295, 250, 74, 0, -7),
                                 ('chat', -270, 385, 70, 1, -6), ('star', 270, 385, 70, 1, 6)]:
    place(img, kind, HX + dx, cy, n, GRADS[gi], ang)
img.convert('RGB').save(os.path.join(HERE, 'scenes', 'therapist-happy.jpg'), quality=90)
print('therapist-happy done')
