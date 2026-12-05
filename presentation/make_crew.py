"""Crew cards: each team member cut out of their photo and centred on the same bright Technoport office background.
Masks come from macOS Vision person segmentation (tools/personmask.swift). Build it once:
    swiftc -O tools/personmask.swift -o tools/personmask
Run from presentation/:  .venv/bin/python make_crew.py
"""
import os, subprocess
from PIL import Image, ImageFilter, ImageEnhance, ImageOps, ImageStat, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
TEAM = os.path.join(HERE, 'scenes', 'src', 'team')
TOOL = os.path.join(HERE, 'tools', 'personmask')
FACE = os.path.join(HERE, 'tools', 'facebox')       # swiftc -O tools/facebox.swift -o tools/facebox
W, H = 1032, 1200            # crew card, 2.8 x 3.25 in

# key: (source photo, crop box to drop UI/captions or None, head-top position, max width share)
PEOPLE = {   # key: (source photo, crop box to drop phone UI / captions, or None)
    'ekaterina': ('ekaterina.jpg', None, 0.2),
    'jeanpaul': ('jeanpaul-jpk.jpg', None, 0.32),
    'denis': ('denis.jpg', (0, 60, 1074, 985), 0.36),   # selfie ends at the collar: face lower, so not oversized
    'julia': ('julia.jpg', (0, 0, 1206, 880), 0.2),
}

FACE_W, REACH = 480, 1.0   # face width in px; the photo must reach the card's bottom edge

def mask_for(src_path):
    m = src_path.rsplit('.', 1)[0] + '-mask.png'
    if not os.path.exists(m):
        subprocess.run([TOOL, src_path, m], check=True, capture_output=True)
    return Image.open(m).convert('L')

def background(i):
    """The office, sharp enough to read as a real room: only a hint of lens softness."""
    bg = Image.open(os.path.join(TEAM, 'office-bg.jpg')).convert('RGB')
    bg = ImageOps.fit(bg, (W, H), Image.LANCZOS, centering=(0.5, 0.4))
    if i % 2: bg = ImageOps.mirror(bg)
    return bg.filter(ImageFilter.GaussianBlur(1.2))

def mean(im, m):
    st = ImageStat.Stat(im, m); return st.mean

def card(i, key):
    name, box, TOP = PEOPLE[key]
    path = os.path.join(TEAM, name)
    im = Image.open(path).convert('RGB'); m = mask_for(path).resize(im.size)
    if key == 'denis':   # the phone's status-bar line crosses his hair (rows 126-134): blend it from the rows around it
        up, dn = im.crop((0, 125, im.width, 126)), im.crop((0, 135, im.width, 136))
        for y in range(126, 135):
            im.paste(Image.blend(up, dn, (y - 125) / 10), (0, y))
    fx, fy, fw, fh = map(int, subprocess.run([FACE, path], capture_output=True, text=True).stdout.split())
    if box: im, m = im.crop(box), m.crop(box); fx -= box[0]; fy -= box[1]
    # same face size for everyone, face top at TOP of the card, centred on the face;
    # bigger only if the photo would otherwise stop above the card's bottom edge
    s = max(FACE_W / fw, (H * REACH - H * TOP) / (im.height - fy))
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    m = m.resize(im.size, Image.LANCZOS)
    x, y = round(W / 2 - (fx + fw / 2) * s), round(H * TOP - fy * s)
    out = background(i)
    # match the room: white balance and brightness towards the office, and wash out the old backdrop's
    # coloured spill on the hair edges
    bgm = mean(out.crop((max(x, 0), max(y, 0), min(x + im.width, W), min(y + im.height, H))), None)
    pm = mean(im, m.point(lambda v: 255 if v > 200 else 0))
    gray = sum(bgm) / 3; pg = sum(pm) / 3
    gains = [((bgm[c] / gray) / (pm[c] / pg)) ** 0.35 * (gray / pg) ** 0.12 for c in range(3)]
    im = Image.merge('RGB', [ch.point(lambda v, g=g: min(255, v * g)) for ch, g in zip(im.split(), gains)])
    edge = ImageChops.subtract(m.filter(ImageFilter.MaxFilter(9)), m.filter(ImageFilter.MinFilter(41)))
    im = Image.composite(ImageEnhance.Color(im).enhance(0.3), im, edge.filter(ImageFilter.GaussianBlur(10)))
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.6))
    layer = Image.new('RGB', (W, H)); mask = Image.new('L', (W, H)); layer.paste(im, (x, y)); mask.paste(m, (x, y))
    # light wrap: a little of the bright room bleeds over the outline, as in a real photo
    wrap = ImageChops.multiply(ImageChops.invert(mask.filter(ImageFilter.GaussianBlur(10))), mask)
    layer = Image.composite(Image.blend(layer, out.filter(ImageFilter.GaussianBlur(12)), 0.55), layer,
                            wrap.point(lambda v: min(255, v * 2)))
    out.paste(layer, (0, 0), mask)
    out.save(os.path.join(HERE, 'scenes', f'crew-{key}.jpg'), quality=90)

if __name__ == '__main__':
    for i, k in enumerate(PEOPLE): card(i, k)
    print('crew cards done')
