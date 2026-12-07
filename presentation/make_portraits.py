"""Slide 3 character cards: the psychotherapist, and the café, conference and salon owners, each photographed in one
frame inside their own place. All four are framed alike: the same face size, the head at the same height, the face
centred, so the four people stand at one height side by side.
Run from presentation/:  .venv/bin/python make_portraits.py
"""
import os, subprocess
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'scenes', 'src')
FACE = os.path.join(HERE, 'tools', 'facebox')
CW, CH = 1024, 1536
F, TOP = 225, 210            # every face this wide (px), its top this far down the card

def extend(im, top, bottom):
    """Grow the photo up/down from its own edge rows, softened; only ever a little, at the top or under the name band."""
    out = Image.new('RGB', (im.width, im.height + top + bottom)); out.paste(im, (0, top))
    if top: out.paste(im.crop((0, 0, im.width, 4)).resize((im.width, top)).filter(ImageFilter.GaussianBlur(6)), (0, 0))
    if bottom: out.paste(im.crop((0, im.height - 4, im.width, im.height)).resize((im.width, bottom)).filter(ImageFilter.GaussianBlur(6)), (0, top + im.height))
    return out

for key in ('therapist', 'cafe', 'conf', 'salon'):
    path = os.path.join(SRC, f'{key}-portrait-orig.jpg')
    im = Image.open(path).convert('RGB')
    fx, fy, fw, fh = map(int, subprocess.run([FACE, path], capture_output=True, text=True).stdout.split())
    s = F / fw
    left, top = fx + fw / 2 - CW / 2 / s, fy - TOP / s
    w, h = CW / s, CH / s
    pad_t, pad_b = max(0, round(-top)), max(0, round(top + h - im.height))
    if pad_t or pad_b: im = extend(im, pad_t, pad_b); top += pad_t
    left = min(max(0, left), im.width - w)
    im.crop((round(left), round(top), round(left + w), round(top + h))).resize((CW, CH), Image.LANCZOS) \
      .save(os.path.join(HERE, 'scenes', f'{key}-portrait.jpg'), quality=90)
    print(key, 'scale %.2f' % s, 'pad', pad_t, pad_b)
