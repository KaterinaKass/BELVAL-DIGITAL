"""Loadout card 'Domain, hosting and data protection' (psychotherapist): write her real domain into the photo's
browser: a padlock and the address in the address bar, and the same domain in the search field.
Run from presentation/:  .venv/bin/python make_domain_card.py
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
F = lambda w, s: ImageFont.truetype(os.path.join(HERE, 'fonts', f'Manrope-{w}.ttf'), s)
DOMAIN = 'sophieweber-therapy.lu'
K = 4                                                   # draw 4x, scale down: smooth text
im = Image.open(os.path.join(HERE, 'scenes', 'src', 'therapist-2-orig.jpg')).convert('RGB')

def stamp(img, box, angle, draw_fn, patch=None):
    """Draw on a transparent layer the size of box (x0, y0, x1, y1), tilt it like the screen, paste it."""
    x0, y0, x1, y1 = box; w, h = (x1 - x0) * K, (y1 - y0) * K
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if patch: d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=patch)
    draw_fn(d, w, h)
    lay = lay.rotate(angle, resample=Image.BICUBIC, expand=True)
    lay = lay.resize((lay.width // K, lay.height // K), Image.LANCZOS)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    img.paste(lay, (round(cx - lay.width / 2), round(cy - lay.height / 2)), lay)

def address(d, w, h):   # padlock + domain, grey browser chrome text
    s = h / 18
    d.rounded_rectangle([8 * s, 6 * s, 16 * s, 14 * s], radius=1.5 * s, fill=(70, 120, 80))
    d.arc([9.5 * s, 2 * s, 14.5 * s, 9 * s], 180, 360, fill=(70, 120, 80), width=round(1.6 * s))
    d.text((21 * s, h / 2), 'https://' + DOMAIN, font=F('SemiBold', round(10.5 * s)), fill=(60, 64, 72), anchor='lm')

def search(d, w, h):
    d.text((0, h / 2), DOMAIN, font=F('Medium', round(h * 0.68)), fill=(40, 44, 52), anchor='lm')

stamp(im, (64, 184, 288, 202), 2.6, address, patch=(190, 193, 199, 255))          # address bar (was empty)
stamp(im, (82, 301, 266, 331), 3.0, lambda d, w, h: None, patch=(216, 220, 226, 255))  # hide the made-up domain
stamp(im, (90, 305, 266, 326), 3.0, search)
im = im.crop((0, 172, 496, 356))   # card shape (2.7:1): address bar and search field both in view
im.save(os.path.join(HERE, 'scenes', 'services', 'therapist-2.jpg'), quality=92)
print('domain card done')
