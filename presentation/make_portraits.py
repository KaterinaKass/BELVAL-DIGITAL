"""Slide 3 character cards (café, conference, salon): each person, unchanged, in their own place: coffee shop, conference hall, hair salon.
The psychotherapist's card stays as it is. Masks from macOS Vision (tools/personmask).
Run from presentation/:  .venv/bin/python make_portraits.py
"""
import os, subprocess, random
from PIL import Image, ImageOps, ImageFilter, ImageEnhance, ImageChops, ImageStat

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'scenes', 'src')
FACE = os.path.join(HERE, 'tools', 'facebox')
REF = (564, 454, 207)        # the psychotherapist's card: face centre x, face top y, face width. Everyone matches her.

# key: (real Belval photo, crop centring, colour of the evening light, strength)
CARDS = {
    'cafe': ('cafe-interior.jpg', (0.5, 0.5), (255, 170, 100), 0.06),               # inside a coffee shop: counter, espresso machine, warm lamps
    'conf': ('conference-hall.jpg', (0.5, 0.5), (90, 110, 200), 0.05),               # a conference hall: stage, screen, rows of chairs
    'salon': ('salon-interior.jpg', (0.5, 0.5), (255, 170, 120), 0.06),             # inside a hair salon: round lit mirrors, styling chairs
}

for key, (photo, centre, tint, amount) in CARDS.items():
    path = os.path.join(SRC, f'{key}-portrait-orig.jpg')
    fg0 = Image.open(path).convert('RGB')
    m0 = Image.open(os.path.join(SRC, f'{key}-portrait-orig-mask.png')).convert('L').resize(fg0.size, Image.LANCZOS)
    if fg0.height < 1536:   # a waist-up shot: carry the clothes on down to the card's bottom (it sits under the dark name band)
        ext = 1536 - fg0.height
        strip = fg0.crop((0, fg0.height - 6, fg0.width, fg0.height)).resize((fg0.width, ext), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3))
        mstrip = m0.crop((0, fg0.height - 6, fg0.width, fg0.height)).resize((fg0.width, ext), Image.BICUBIC)
        f2 = Image.new('RGB', (fg0.width, 1536)); f2.paste(fg0, (0, 0)); f2.paste(strip, (0, fg0.height)); fg0 = f2
        m2 = Image.new('L', (fg0.width, 1536)); m2.paste(m0, (0, 0)); m2.paste(mstrip, (0, 1536 - ext)); m0 = m2
    fx, fy, fw, _ = map(int, subprocess.run([FACE, path], capture_output=True, text=True).stdout.split())
    s = REF[2] / fw                                     # same face size as hers
    big = fg0.resize((round(fg0.width * s), round(fg0.height * s)), Image.LANCZOS)
    bm = m0.resize(big.size, Image.LANCZOS)
    ox, oy = round(REF[0] - (fx + fw / 2) * s), round(REF[1] - fy * s)   # same place as hers
    CW = (1024, 1536)                                   # card canvas, same as hers
    fg = Image.new('RGB', CW); m = Image.new('L', CW, 0)
    fg.paste(big, (ox, oy)); m.paste(bm, (ox, oy))
    if oy > 0: m.paste(0, (0, 0, CW[0], oy))
    bg = ImageOps.fit(Image.open(os.path.join(SRC, photo)).convert('RGB'), fg.size, Image.LANCZOS, centering=centre)
    bg = bg.filter(ImageFilter.GaussianBlur(6))                       # depth of field: person sharp, city soft
    bg = ImageEnhance.Brightness(bg).enhance(0.85)
    bg = Image.blend(bg, Image.new('RGB', bg.size, tint), amount)
    # let the background light bleed over the outline, as in a real photo
    # pull the person's colour and brightness a third of the way to the scene's, so the light matches
    hard = m.point(lambda v: 255 if v > 200 else 0)
    pm, bgm = ImageStat.Stat(fg, hard).mean, ImageStat.Stat(bg).mean
    pl, bl = sum(pm) / 3, sum(bgm) / 3
    gains = [((bgm[c] / bl) / (pm[c] / pl)) ** 0.25 * (bl / pl) ** 0.06 for c in range(3)]
    fg = Image.merge('RGB', [ch.point(lambda v, g=g: min(255, round(v * g))) for ch, g in zip(fg.split(), gains)])
    mm = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
    wrap = ImageChops.multiply(ImageChops.invert(mm.filter(ImageFilter.GaussianBlur(10))), mm)
    fg = Image.composite(Image.blend(fg, bg.filter(ImageFilter.GaussianBlur(12)), 0.45), fg, wrap.point(lambda v: min(255, v * 2)))
    bg.paste(fg, (0, 0), mm)
    random.seed(1)   # the same fine grain over everything, so person and photo share one texture
    noise = Image.effect_noise(bg.size, 9).convert('RGB')
    bg = ImageChops.add(bg, ImageChops.subtract(noise, Image.new('RGB', bg.size, (128,) * 3)).point(lambda v: v // 6), 1, 0)
    bg.save(os.path.join(HERE, 'scenes', f'{key}-portrait.jpg'), quality=90)
print('portraits done')
