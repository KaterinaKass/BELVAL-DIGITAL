"""Turns the photos in scenes/src/ into the soft, colourful backgrounds of slide 1 (title), slide 13 (power-ups) and slide 14 (Technoport).
Run from presentation/:  .venv/bin/python make_backgrounds.py
"""
import os
from PIL import Image, ImageFilter, ImageEnhance, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = os.path.join(HERE, 'scenes', 'src'), os.path.join(HERE, 'scenes')
W, H = 2400, 1350

def soften(im, blur, sat, contrast=1.0, bright=1.0):
    im = im.filter(ImageFilter.GaussianBlur(blur))
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    return ImageEnhance.Brightness(im).enhance(bright)

def cover(im):
    return ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(0.5, 0.5))

def _pad(im, nh):
    c = Image.new('RGB', (im.size[0], nh)); c.paste(im, (0, 0)); return c

def extend_bottom(im):
    """Wide reference (2.24:1) -> 16:9: keep it whole on top, grow the street below from its own blurred, mirrored edge."""
    w, h = im.size; nh = round(w * 9 / 16)
    ext = Image.new('RGB', (w, nh))
    ext.paste(ImageOps.flip(im.crop((0, h - (nh - h) - 60, w, h))).filter(ImageFilter.GaussianBlur(18)), (0, h - 60))
    ext.paste(im.crop((0, 0, w, h - 60)), (0, 0))
    # soft 120px fade from the photo into the mirrored street
    mask = Image.new('L', (w, nh), 0)
    mask.paste(255, (0, 0, w, h - 120))
    for i in range(120): mask.paste(round(255 * (1 - i / 120)), (0, h - 120 + i, w, h - 119 + i))
    canvas = Image.composite(_pad(im, nh), ext, mask)
    return canvas.resize((W, H), Image.LANCZOS)

def save(im, name): im.convert('RGB').save(os.path.join(OUT, name + '.jpg'), quality=88)

def src(name): return Image.open(os.path.join(SRC, name)).convert('RGB')

save(soften(extend_bottom(src('title-ref.jpg')), 0.8, 1.2, 1.05), 'title')
save(soften(cover(src('technoport.jpg')), 3.0, 1.35, 1.05), 'technoport')
save(soften(cover(src('powerups.jpg')), 2.8, 1.2, 1.05), 'strengths')
print('backgrounds done')
# last slide: a three-legged Belval lamp against the Maison du Savoir (user photo), blurred for the centred text
_l = soften(cover(src('belval-lamp-sky.jpg')), 6, 1.0, 1.1, 1.0)
_tone = ImageOps.colorize(_l.convert('L'), black='#0A0E2E', mid='#5A3496', white='#FFB58A')   # brand night blue, violet, peach
save(ImageEnhance.Color(Image.blend(_l, _tone, 0.72)).enhance(1.15), 'lamps')

# slide 2: Place des Hauts-Fourneaux at dusk (user photo), cropped to the buildings at the back, turned to night
def night(im):
    from PIL import ImageChops
    L = im.convert('L')   # only small bright spots (windows, lamps), not the smooth bright sky
    lights = ImageChops.subtract(L, L.filter(ImageFilter.GaussianBlur(20))).point(lambda v: 255 if v > 35 else 0)
    lights = ImageChops.multiply(lights, L.point(lambda v: 255 if v > 150 else 0)).filter(ImageFilter.GaussianBlur(2))
    dark = ImageEnhance.Brightness(im).enhance(0.42)
    dark = Image.blend(dark, Image.new('RGB', im.size, (12, 22, 60)), 0.28)          # blue night tint
    out = Image.composite(ImageEnhance.Brightness(im).enhance(0.95), dark, lights)     # windows and lamps stay lit
    glow = ImageEnhance.Brightness(im).enhance(1.1).filter(ImageFilter.GaussianBlur(12))
    out = ImageChops.add(out, ImageChops.multiply(glow, lights.filter(ImageFilter.GaussianBlur(14)).convert('RGB')).point(lambda v: v // 2))
    # the sky: found column by column (smooth and bright down to the first roof), painted as a clean sunset
    w, h = im.size
    tex = ImageChops.subtract(L.filter(ImageFilter.MaxFilter(3)), L.filter(ImageFilter.MinFilter(3)))
    lp, tp = L.load(), tex.load()
    is_sky = lambda x, y: lp[x, y] > 125 and tp[x, y] < 18
    sky = Image.new('L', (w, h), 0); sp = sky.load()
    line = []
    for x in range(w):
        y = 0
        while y < h - 20 and (is_sky(x, y) or sum(not is_sky(x, yy) for yy in range(y, y + 20)) < 17): y += 1
        line.append(y)
    line = [sorted(line[max(0, x - 3):x + 4])[len(line[max(0, x - 3):x + 4]) // 2] for x in range(w)]   # no thin spikes into facades
    for x in range(w):   # the pale far-off blocks behind the long building on the right go into the sky
        if round(w * 0.745) <= x < round(w * 0.955): line[x] = max(line[x], round(h * 0.315))
        if x >= round(w * 0.955): line[x] = max(line[x], round(h * 0.375))
        for yy in range(line[x]): sp[x, yy] = 255
        if x < w * 0.42:   # sky seen through the blast furnace's frame
            for yy in range(line[x], round(h * 0.5)):
                if is_sky(x, yy): sp[x, yy] = 255
    # the phone's HDR left a light rim on the roofs: give the building edge the colour of its darker inside
    rim = ImageChops.subtract(sky.filter(ImageFilter.MaxFilter(7)), sky)
    out = Image.composite(out.filter(ImageFilter.MinFilter(5)), out, rim.filter(ImageFilter.GaussianBlur(1)))
    # sunset: deep violet-blue at the top, pink, then orange at the horizon, with the photo's own clouds as texture
    top, mid, low = (38, 40, 98), (196, 86, 128), (255, 140, 84)
    hor = max(1, max(y for y in range(h) if any(sp[x, y] for x in range(0, w, 4))))
    grad = Image.new('RGB', (1, h))
    for y in range(h):
        t = min(1, y / hor)
        c = [a + (b - a) * (t / 0.55) for a, b in zip(top, mid)] if t < 0.55 else [a + (b - a) * ((t - 0.55) / 0.45) for a, b in zip(mid, low)]
        grad.putpixel((0, y), tuple(int(v) for v in c))
    paint = grad.resize((w, h))
    clouds = ImageChops.subtract(L.filter(ImageFilter.GaussianBlur(1.2)), L.filter(ImageFilter.GaussianBlur(14)), 1, 128)
    calm = ImageChops.invert(rim.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(6)))   # no texture right at the roofs
    clouds = Image.composite(clouds, Image.new('L', (w, h), 128), calm)
    paint = ImageChops.add(paint, Image.merge('RGB', [clouds] * 3), 1, -128)
    paint = ImageChops.add(paint, Image.merge('RGB', [clouds] * 3), 1, -128)   # twice: the clouds read clearly
    return Image.composite(paint, out, sky.filter(ImageFilter.GaussianBlur(0.6)))
sq = src('problems-square.jpg'); sq = sq.crop((0, 0, sq.width, round(sq.width * 9 / 16)))
save(soften(cover(night(sq)), 1.6, 1.15, 1.05), 'problems')

# slide 6: the Technoport entrance sign with BELVAL DIGITAL in the company list (user photo)
save(soften(cover(src('technoport-glass-belval-digital.jpg')), 0.4, 1.05, 1.0), 'office-sign')

# slide 7 (crew): a modern, cosy design-studio office, well blurred behind the cards
save(soften(cover(src('studio-office.jpg')), 7, 1.05, 1.0, 0.85), 'crew-bg')
