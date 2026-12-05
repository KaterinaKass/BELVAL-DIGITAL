"""Slide 3 character cards (café, conference, salon): each person, unchanged, in front of a real photo of Belval.
The psychotherapist's card stays as it is. Masks from macOS Vision (tools/personmask).
Run from presentation/:  .venv/bin/python make_portraits.py
"""
import os
from PIL import Image, ImageOps, ImageFilter, ImageEnhance, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'scenes', 'src')

# key: (real Belval photo, crop centring, colour of the evening light, strength)
CARDS = {
    'cafe': ('belval-campus-square.jpg', (0.42, 0.5), (255, 170, 100), 0.12),        # university square, three-legged lamps
    'conf': ('belval-maison-du-savoir-dusk.jpg', (0.5, 0.5), (90, 110, 200), 0.10),  # Maison du Savoir at blue hour
    'salon': ('belval-red-street.jpg', (0.3, 0.5), (255, 160, 110), 0.12),           # red buildings, Avenue des Hauts-Fourneaux
}

for key, (photo, centre, tint, amount) in CARDS.items():
    fg = Image.open(os.path.join(SRC, f'{key}-portrait-orig.jpg')).convert('RGB')
    m = Image.open(os.path.join(SRC, f'{key}-portrait-orig-mask.png')).convert('L').resize(fg.size, Image.LANCZOS)
    bg = ImageOps.fit(Image.open(os.path.join(SRC, photo)).convert('RGB'), fg.size, Image.LANCZOS, centering=centre)
    bg = bg.filter(ImageFilter.GaussianBlur(6))                       # depth of field: person sharp, city soft
    bg = ImageEnhance.Brightness(bg).enhance(0.72)
    bg = Image.blend(bg, Image.new('RGB', bg.size, tint), amount)
    # let the background light bleed over the outline, as in a real photo
    mm = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
    wrap = ImageChops.multiply(ImageChops.invert(mm.filter(ImageFilter.GaussianBlur(10))), mm)
    fg = Image.composite(Image.blend(fg, bg.filter(ImageFilter.GaussianBlur(12)), 0.45), fg, wrap.point(lambda v: min(255, v * 2)))
    bg.paste(fg, (0, 0), mm)
    bg.save(os.path.join(HERE, 'scenes', f'{key}-portrait.jpg'), quality=90)
print('portraits done')
