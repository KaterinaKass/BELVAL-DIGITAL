"""Crew cards (slide 7): studio portraits on one-colour backdrops, game-character style, every head the same size.
- Ekaterina: her own photo as it is (violet-to-red studio backdrop).
- Jean-Paul: cut out, on a backdrop in his own photo's grey studio tone.
- Denis: cut out, on a blue backdrop.  Julia: cut out, on a pink backdrop.
Cut-outs get a thin rim of the backdrop colour, as studio light does, and fade out at the bottom into the dark.
Masks: macOS Vision (tools/personmask.swift), faces: tools/facebox.swift. Build them once:
    swiftc -O tools/personmask.swift -o tools/personmask
    swiftc -O tools/facebox.swift -o tools/facebox
Run from presentation/:  .venv/bin/python make_crew.py
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageStat, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
TEAM = os.path.join(HERE, 'scenes', 'src', 'team')
TOOL = os.path.join(HERE, 'tools', 'personmask')
FACE = os.path.join(HERE, 'tools', 'facebox')
W, H = 1032, 1200            # crew card, 2.8 x 3.25 in
FACE_W, TOP = 430, 0.2       # every face this wide (px), face top at this share of the card height

# key: (photo, crop box or None, backdrop: 'photo' = keep the photo's own, 'own' = its own tone, or (centre, edge) RGB)
PEOPLE = {
    'ekaterina': ('ekaterina.jpg', None, 'photo'),
    'jeanpaul': ('jeanpaul-jpk.jpg', None, 'own'),
    'denis': ('denis.jpg', (0, 60, 1074, 985), ((70, 140, 255), (6, 18, 70))),
    'julia': ('julia.jpg', (0, 0, 1206, 880), ((255, 90, 175), (70, 6, 42))),
}

def mask_for(src_path):
    m = src_path.rsplit('.', 1)[0] + '-mask.png'
    if not os.path.exists(m):
        subprocess.run([TOOL, src_path, m], check=True, capture_output=True)
    return Image.open(m).convert('L')

def backdrop(centre, edge):
    """Studio paper: light in the middle behind the head, darker towards the edges, with soft smoke."""
    g = Image.radial_gradient('L').resize((W * 2, H * 2)).crop((W // 2, H // 3, W // 2 + W, H // 3 + H))
    g = g.point(lambda v: min(255, int(v * 1.15)))
    smoke = Image.effect_noise((W // 16, H // 16), 60).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
    g = ImageChops.add(g, smoke.point(lambda v: (v - 128) // 3 + 128), 1, -128)
    return Image.composite(Image.new('RGB', (W, H), edge), Image.new('RGB', (W, H), centre), g)

def card(key):
    name, box, bd = PEOPLE[key]
    path = os.path.join(TEAM, name)
    im = Image.open(path).convert('RGB')
    if key == 'denis':   # the phone's status-bar line crosses his hair (rows 126-134): blend it from the rows around it
        up, dn = im.crop((0, 125, im.width, 126)), im.crop((0, 135, im.width, 136))
        for y in range(126, 135):
            im.paste(Image.blend(up, dn, (y - 125) / 10), (0, y))
    fx, fy, fw, fh = map(int, subprocess.run([FACE, path], capture_output=True, text=True).stdout.split())
    s = FACE_W / fw

    if bd == 'photo':    # the photo itself, scaled so the face matches the others (at least as large as the card)
        s = max(s, W / im.width, H / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        x = min(0, max(W - im.width, round(W / 2 - (fx + fw / 2) * s)))
        y = min(0, max(H - im.height, round(H * TOP - fy * s)))
        out = Image.new('RGB', (W, H)); out.paste(im, (x, y))
        out.save(os.path.join(HERE, 'scenes', f'crew-{key}.jpg'), quality=90)
        return

    m = mask_for(path).resize(im.size)
    if bd == 'own':      # a backdrop in the photo's own background tone
        st = ImageStat.Stat(im, m.point(lambda v: 255 if v < 30 else 0)).mean
        c = tuple(int(v) for v in st)
        bd = (tuple(min(255, int(v * 1.15)) for v in c), tuple(int(v * 0.3) for v in c))
    if box: im, m = im.crop(box), m.crop(box); fx -= box[0]; fy -= box[1]
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    m = m.resize(im.size, Image.LANCZOS)
    x, y = round(W / 2 - (fx + fw / 2) * s), round(H * TOP - fy * s)
    out = backdrop(*bd)
    # rim light in the backdrop colour on the outline, the old background's colour washed out
    edge = ImageChops.subtract(m.filter(ImageFilter.MaxFilter(7)), m.filter(ImageFilter.MinFilter(21))).filter(ImageFilter.GaussianBlur(5))
    im = Image.composite(Image.blend(im, Image.new('RGB', im.size, bd[0]), 0.45), im, edge.point(lambda v: v * 0.8))
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.4))
    # fade the bottom edge of the photo out, so a bust ends softly in the dark
    fade_h = min(260, im.height // 3)
    fade = Image.linear_gradient('L').resize((im.width, fade_h)).transpose(Image.FLIP_TOP_BOTTOM)
    m.paste(ImageChops.multiply(m.crop((0, im.height - fade_h, im.width, im.height)), fade), (0, im.height - fade_h))
    out.paste(im, (x, y), m)
    # the backdrop darkens to the bottom, under the name
    shade = Image.linear_gradient('L').resize((W, H)).point(lambda v: max(0, v - 110) * 255 // 145)
    out = Image.composite(Image.new('RGB', (W, H), tuple(int(v * 0.5) for v in bd[1])), out, shade)
    out.save(os.path.join(HERE, 'scenes', f'crew-{key}.jpg'), quality=90)

if __name__ == '__main__':
    for k in PEOPLE: card(k)
    print('crew cards done')
