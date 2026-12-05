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
save(soften(cover(src('belval-lamp-sky.jpg')), 6, 1.15, 1.0, 0.8), 'lamps')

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
    return ImageChops.add(out, ImageChops.multiply(glow, lights.filter(ImageFilter.GaussianBlur(14)).convert('RGB')).point(lambda v: v // 2))
sq = src('problems-square.jpg'); sq = sq.crop((0, 0, sq.width, round(sq.width * 9 / 16)))
save(soften(cover(night(sq)), 1.6, 1.15, 1.05), 'problems')

# slide 6: the Technoport entrance sign (user photo)
save(soften(cover(src('technoport-sign.jpg')), 0.6, 1.05, 1.0), 'office-sign')
