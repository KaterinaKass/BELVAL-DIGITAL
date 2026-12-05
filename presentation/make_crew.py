"""Crew cards: each team member cut out of their photo and centred on the same bright Technoport office background.
Masks come from macOS Vision person segmentation (tools/personmask.swift). Build it once:
    swiftc -O tools/personmask.swift -o tools/personmask
Run from presentation/:  .venv/bin/python make_crew.py
"""
import os, subprocess
from PIL import Image, ImageFilter, ImageEnhance, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
TEAM = os.path.join(HERE, 'scenes', 'src', 'team')
TOOL = os.path.join(HERE, 'tools', 'personmask')
FACE = os.path.join(HERE, 'tools', 'facebox')       # swiftc -O tools/facebox.swift -o tools/facebox
W, H = 1032, 1200            # crew card, 2.8 x 3.25 in

# key: (source photo, crop box to drop UI/captions or None, head-top position, max width share)
PEOPLE = {
    'ekaterina': ('ekaterina-gen.jpg', None, 0.16, 0.95),
    'jeanpaul': ('jeanpaul-jpk.jpg', None, 0.20, 0.98),     # whole photo, not cut at the sides
    'denis': ('denis.jpg', (0, 60, 1074, 985), 0.16, 0.95),   # without the name; UI line patched below
    'julia': ('julia.jpg', (0, 0, 1206, 880), 0.16, 0.95),    # without the caption
}

FACE_W, ZOOM = 260, {'ekaterina'}

def mask_for(src_path):
    m = src_path.rsplit('.', 1)[0] + '-mask.png'
    if not os.path.exists(m):
        subprocess.run([TOOL, src_path, m], check=True, capture_output=True)
    return Image.open(m).convert('L')

def background(i):
    bg = Image.open(os.path.join(TEAM, 'office-bg.jpg')).convert('RGB')
    bg = ImageOps.fit(bg, (W, H), Image.LANCZOS, centering=(0.5, 0.45))
    if i % 2: bg = ImageOps.mirror(bg)
    bg = bg.filter(ImageFilter.GaussianBlur(5))
    return ImageEnhance.Brightness(bg).enhance(1.03)

def card(i, key):
    name, box, head, maxw = PEOPLE[key]
    path = os.path.join(TEAM, name)
    im = Image.open(path).convert('RGB'); m = mask_for(path).resize(im.size)
    if key == 'denis':   # the phone's status-bar line crosses his hair (rows 126-134): blend it from the rows around it
        up, dn = im.crop((0, 125, im.width, 126)), im.crop((0, 135, im.width, 136))
        for y in range(126, 135):
            im.paste(Image.blend(up, dn, (y - 125) / 10), (0, y))
    if box: im, m = im.crop(box), m.crop(box)
    face = subprocess.run([FACE, path], capture_output=True, text=True).stdout.split()
    fcx = int(face[0]) + int(face[2]) / 2 - (box[0] if box else 0)
    bb = m.point(lambda v: 255 if v > 128 else 0).getbbox()
    # scale so the head starts at `head` of the card and the photo's bottom meets the card's bottom
    s = (H * (1 - head)) / (im.height - bb[1])
    s = min(s, W * maxw / (bb[2] - bb[0]))
    s = max(s, FACE_W / int(face[2])) if key in ZOOM else s   # full-length photo: zoom to the same face size as the others
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    m = m.resize(im.size, Image.LANCZOS).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(2.0))
    cx = fcx * s          # centre on the face, not on the outline
    out = background(i)
    y = H - im.height if key not in ZOOM else round(H * head - (int(face[1]) - (box[1] if box else 0) - 40) * s)
    out.paste(im, (round(W / 2 - cx), y), m)
    out.save(os.path.join(HERE, 'scenes', f'crew-{key}.jpg'), quality=90)

if __name__ == '__main__':
    for i, k in enumerate(PEOPLE): card(i, k)
    print('crew cards done')
