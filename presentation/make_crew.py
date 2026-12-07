"""Crew cards (slide 7): the team's own studio portraits (one shoot, red-to-violet light). Everyone is framed like
Ekaterina: the same face width (Vision face box), eyes on one line, face centred. Where that needs a wider frame than
the photo has, the smooth studio backdrop is carried on from its own edges (and the clothes under the name band).
Faces: tools/facebox.swift and tools/facemarks.swift (eyes). Build them once:
    swiftc -O tools/facebox.swift -o tools/facebox && swiftc -O tools/facemarks.swift -o tools/facemarks
Run from presentation/:  .venv/bin/python make_crew.py
"""
import os, subprocess
from PIL import Image, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
TEAM = os.path.join(HERE, 'scenes', 'src', 'team')
FACE, MARKS = (os.path.join(HERE, 'tools', t) for t in ('facebox', 'facemarks'))
W, H = 1032, 1200            # crew card, 2.8 x 3.25 in
FACE_W, EYE_Y = 425, 420     # face box this wide (Ekaterina's, as she was), eyes at this height on the card
# a touch of hand-tuning where a pose fools the face box (hand on the cheek, head tilted), so heads read the same
TUNE = {'ekaterina': 1.0, 'anastasia': 0.9}
# kept exactly as the photo is, only scaled to fill the card (no growing, no zoom): key -> top of the photo on the card (px)
AS_IS = {'jeanpaul': -20, 'denis': 0}
GROW_RIGHT = {'jeanpaul'}
PEOPLE = {'ekaterina': 'ekaterina.jpg', 'jeanpaul': 'jeanpaul.jpg', 'denis': 'denis.jpg', 'anastasia': 'anastasia.jpg'}

def run(tool, path): return list(map(int, subprocess.run([tool, path], capture_output=True, text=True).stdout.split()))

def grow(im, l, t, r, b):
    """Carry the photo on past its edges from its own outer rows/columns, blurred: the studio paper continues."""
    out = Image.new('RGB', (im.width + l + r, im.height + t + b)); out.paste(im, (l, t))
    # sides: mirrored, so a shirt's pattern or the backdrop's light simply carries on
    if l: out.paste(ImageOps.mirror(im.crop((0, 0, l, im.height))).filter(ImageFilter.GaussianBlur(1.5)), (0, t))
    if r: out.paste(ImageOps.mirror(im.crop((im.width - r, 0, im.width, im.height))).filter(ImageFilter.GaussianBlur(1.5)), (l + im.width, t))
    if t: out.paste(out.crop((0, t, out.width, t + 3)).resize((out.width, t)).filter(ImageFilter.GaussianBlur(10)), (0, 0))
    if b: out.paste(out.crop((0, t + im.height - 3, out.width, t + im.height)).resize((out.width, b)).filter(ImageFilter.GaussianBlur(10)), (0, t + im.height))
    return out

def card(key):
    path = os.path.join(TEAM, PEOPLE[key])
    im = Image.open(path).convert('RGB')
    fx, fy, fw, fh = run(FACE, path); ex, ey, chin = run(MARKS, path)
    if key in AS_IS:   # the photo untouched: fill the card, centre the face, set only how high it sits
        s = max(W / im.width, H / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        x = min(0, max(W - im.width, round(W / 2 - (fx + fw / 2) * s)))
        out = Image.new('RGB', (W, H)); out.paste(im, (x, max(H - im.height, AS_IS[key])))
        out.save(os.path.join(HERE, 'scenes', f'crew-{key}.jpg'), quality=90)
        print(key, 'as is, scale %.3f' % s); return
    s = FACE_W / fw * TUNE[key]
    # the crop box in the photo's own pixels, eyes at EYE_Y and the face centred
    w, h = W / s, H / s
    left, top = fx + fw / 2 - w / 2, ey - EYE_Y / s
    if key in GROW_RIGHT and left < 0: left = 0       # his left shoulder runs up the edge: grow on the other side only
    l, t = max(0, round(-left)), max(0, round(-top))
    r, b = max(0, round(left + w - im.width)), max(0, round(top + h - im.height))
    if l or t or r or b: im = grow(im, l, t, r, b); left += l; top += t
    im.crop((round(left), round(top), round(left + w), round(top + h))).resize((W, H), Image.LANCZOS) \
      .save(os.path.join(HERE, 'scenes', f'crew-{key}.jpg'), quality=90)
    print(key, 'scale %.3f' % s, 'grown', l, t, r, b)

if __name__ == '__main__':
    for k in PEOPLE: card(k)
