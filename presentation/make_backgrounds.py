"""Turns the Belval photos in scenes/src/ into soft, colourful slide backgrounds in scenes/.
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

save(soften(extend_bottom(src('title-ref.jpg')), 3.2, 1.25, 1.05), 'title')
save(soften(cover(src('problems-night.jpg')), 3.0, 1.3, 1.05), 'problems')
save(soften(cover(src('technoport.jpg')), 3.0, 1.35, 1.05), 'technoport')
save(soften(cover(src('strengths.jpg')), 2.6, 1.2), 'strengths')
save(soften(cover(src('office.jpg')), 1.2, 1.15), 'office')
print('backgrounds done')
