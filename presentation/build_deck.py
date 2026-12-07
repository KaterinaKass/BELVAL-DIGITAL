"""Builds the BELVAL DIGITAL game-style pitch decks, one per client type, as PPTX and PDF.

Run (from presentation/):
       python build_deck.py                    -> all four decks in out/
       python build_deck.py cafe salon         -> only these
       python build_deck.py --preview DIR      -> also writes one JPG per slide to DIR

Needs python-pptx, Pillow and fontTools (python3 -m venv .venv && .venv/bin/pip install python-pptx pillow fonttools brotli).
Type: Manrope from the website, static files in fonts/. Install them to see the PPTX as designed.
The PDF is drawn by the script itself (deck_kit.py), with no PowerPoint or Keynote.
Scenes live in scenes/ (generated with Figma AI). Edit the texts below.
"""
import os, sys
import embed_fonts
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches
from deck_kit import (Slide, rect, gradient, picture, image, icon, text, W, H, LEFT, CENTER, RIGHT, TOP, MIDDLE,
                      RECT, ROUND, OVAL)

HERE = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(HERE, 'scenes')
OUT = os.path.join(HERE, 'out')
os.makedirs(OUT, exist_ok=True)

# Website type and colours (styles.css)
XB = 'Manrope ExtraBold'   # h1, h2: weight 800, letter-spacing -.035em
BD = 'Manrope'             # bold 700
SB = 'Manrope SemiBold'    # buttons, kicks: 600
MD = 'Manrope Medium'      # body
IVORY, BLEU, NUIT, NUIT2, ACC, MUTE = 'F4F0E8', '243B8A', '05070D', '0B1230', 'E0563A', 'DFE3F2'
WHITE, BLACK = 'FFFFFF', '000000'
GREEN, VIOLET, PINK, ORANGE, BLUE, GOLD = '3DDC97', '7A35FF', 'FF3FA4', 'FFAB4A', '2A8CFF', 'FFD34D'
EMBER = '1C0F0B'   # warm near-black for slides lit by the furnaces at sunset
INK = NUIT
BODY = MD

# ---------------------------------------------------------------- content
CREW = [
    ('ekaterina', 'Ekaterina', 'Product designer', 'Designs your website: clear pages, booking, every screen size.', ORANGE),
    ('jeanpaul', 'Jean-Paul', 'Photographer', 'Portraits, places and products. 30+ years, his own studio in Luxembourg.', VIOLET),
    ('denis', 'Denis', 'Software engineer', 'Registers your domain, sets up hosting and keeps the site fast.', BLUE),
    ('anastasia', 'Anastasia', 'SEO and ads', 'Puts you on page one of Google and runs your Google and Meta ads.', PINK),
]

PERSONAS = {
 'psychotherapist': dict(
    key='therapist', name='Sophie Weber', role='Psychotherapist, Esch-sur-Alzette', color='9BC9A8',
    select_label='Psychotherapist',
    stats=[('Tech skills', 1), ('Free time', 1), ('Client care', 5)],
    facts=[('Budget', '€3,000–5,000'), ('Current website', '8 years old')],
    problems=['The website looks old. Her list of services changed long ago.',
              'Domain, hosting, SEO: she never learned it, and she does not need to.',
              'No time. Her clients come first.',
              'Wants fresh photos of herself and her practice, and a new logo.'],
    quote='“I just want someone who does it well, for a fair price.”',
    package='Business Presence', package_note='SEO and Google Ads',
    loadout=[('🖥', 'Website redesign', 'Ekaterina'), ('🎨', 'Logo, identity, brand book', 'Ekaterina'),
             ('🌐', 'Domain, hosting, data protection', 'Denis'), ('🔎', 'SEO and Google Ads', 'Anastasia'),
             ('📱', 'Instagram page', 'Anastasia'), ('📸', 'Portrait and practice photos', 'Jean-Paul')],
    m1='Ekaterina opens a laptop. A calm, clear site takes shape: services, prices, online booking.',
    m1_list=['Sage-green brand colours', 'A page for every service', 'Online booking'],
    query='psychotherapist esch-sur-alzette', result_title='Sophie Weber – Psychotherapy in Esch-sur-Alzette',
    result_text='Individual and couples therapy in English, French and German. Book online.',
    m3_title='Fill the\ncalendar.',
    m3=[('Website visits a month', 120, 640), ('Booking requests a month', 6, 22)],
    domain='sophieweber-therapy.lu',
    m4_list=['New logo and brand book', 'Google Business Profile', 'Instagram page with her new photos'],
    rewards=['New brand', 'New website', 'Page one on Google', 'Fresh photos', 'New Instagram page',
             'LinkedIn company page', '+300 Google Maps reviews', 'Online booking']),
 'cafe': dict(
    key='cafe', name='Marco Ferreira', role='Owner, Furnace Coffee, Belval', color='E07A2E',
    select_label='Coffee shop',
    stats=[('Tech skills', 2), ('Free time', 1), ('Latte art', 5)],
    facts=[('Budget', '€2,000–4,000'), ('Current website', 'none, only Facebook')],
    problems=['Students and tourists walk past to the big chains.',
              'Not on Google Maps properly. The menu is nowhere online.',
              'Ten hours a day behind the counter. No time for marketing.',
              'Instagram is random phone photos.'],
    quote='“My coffee is the best in Belval. Nobody knows it yet.”',
    package='Digital Growth', package_note='food photoshoot',
    loadout=[('🖥', 'Website with menu and map', 'Ekaterina'), ('🎨', 'Logo, cups and sign design', 'Ekaterina'),
             ('🌐', 'Domain, hosting, data protection', 'Denis'), ('📍', 'Google Maps and local SEO', 'Anastasia'),
             ('📣', 'Instagram and Meta ads', 'Anastasia'), ('📸', 'Food photos and short videos', 'Jean-Paul')],
    m1='Ekaterina opens a laptop. A warm site takes shape: menu, opening hours, map, photos.',
    m1_list=['Menu that is easy to update', 'Map and opening hours', 'Works great on phones'],
    query='coffee belval', result_title='Furnace Coffee – Specialty coffee in Belval',
    result_text='Open 7:30–18:00. Fresh pastries, oat milk, terrace by the blast furnaces.',
    m3_title='Fill every\ntable.',
    m3=[('Website visits a month', 0, 900), ('Catering requests a month', 2, 15)],
    domain='furnace-coffee.lu',
    m4_list=['Logo on cups, sign and delivery bike', 'Google Business Profile with photos', 'Instagram plan'],
    rewards=['New brand', 'New website', 'Page one on Google', 'Fresh photos', 'New Instagram page',
             'Online menu', '+300 Google Maps reviews', 'Full terrace']),
 'conference': dict(
    key='conf', name='Léa Schmit', role='Organizer, Belval Tech Days', color='5B6CFF',
    select_label='Conference',
    stats=[('Tech skills', 3), ('Free time', 0), ('Contacts', 5)],
    facts=[('Budget', '€5,000–8,000'), ('Event', 'in 8 weeks')],
    problems=['No event website. Tickets live in a spreadsheet and an inbox.',
              'Speakers and the schedule change every day.',
              'Sponsors want their own pages. Guests speak EN, FR and DE.',
              'Needs video and photos of the event for next year.'],
    quote='“Eight weeks to fill 600 seats. Help.”',
    package='Complete Brand Experience', package_note='event edition',
    loadout=[('🖥', 'Event website and speakers', 'Ekaterina'), ('🎨', 'Event brand, badges, banners', 'Ekaterina'),
             ('🎟', 'Tickets, domain, hosting', 'Denis'), ('📣', 'LinkedIn ads and press', 'Anastasia'),
             ('🌍', 'Site in English, French, German', 'Ekaterina'), ('🎬', 'Event video and photos', 'Video team')],
    m1='Ekaterina opens a laptop. A bold site takes shape: countdown, speakers, schedule, tickets.',
    m1_list=['Schedule and speaker pages', 'Ticket sales built in', 'Partner pages for sponsors'],
    query='tech conference luxembourg', result_title='Belval Tech Days – Tech conference in Luxembourg',
    result_text='Two days, 40 speakers, 600 guests. Tickets on sale now.',
    m3_title='Fill every\nseat.',
    m3=[('Website visits a month', 0, 4000), ('Tickets sold', 80, 600)],
    domain='belvaltechdays.lu',
    m4_list=['Event identity on banners and badges', 'Press articles in local media', 'Aftermovie and photo gallery'],
    rewards=['New brand', 'New website', 'Page one on Google', 'Aftermovie', 'New Instagram page',
             'LinkedIn company page', 'Press in local media', 'Sold out']),
 'salon': dict(
    key='salon', name='Nadia Hoffmann', role='Owner, Glow Studio, Esch-sur-Alzette', color='F2A7C3',
    select_label='Beauty salon',
    stats=[('Tech skills', 2), ('Free time', 1), ('Style', 5)],
    facts=[('Budget', '€3,000–5,000'), ('Current website', 'a 2016 template')],
    problems=['Bookings by phone and DM. She cannot answer while she works.',
              'Clients forget appointments. Empty chairs cost money.',
              'Instagram is not regular. Competitors look more premium.',
              'No good photos of the team and their work.'],
    quote='“I want clients to book me at 2 a.m., not call me at 2 p.m.”',
    package='Digital Growth', package_note='studio photoshoot',
    loadout=[('🖥', 'Website with online booking', 'Ekaterina'), ('🎨', 'Brand refresh, social templates', 'Ekaterina'),
             ('🗓', 'Booking system, domain, hosting', 'Denis'), ('📣', 'Instagram, Meta and TikTok ads', 'Anastasia'),
             ('📍', 'Google Maps and local SEO', 'Anastasia'), ('📸', 'Team photos and short videos', 'Jean-Paul')],
    m1='Ekaterina opens a laptop. An elegant site takes shape: services, prices, booking in two taps.',
    m1_list=['Online booking with reminders', 'Services and prices', 'Instagram gallery'],
    query='hair salon esch-sur-alzette', result_title='Glow Studio – Hair and beauty in Esch-sur-Alzette',
    result_text='Cuts, colour, styling. See free times and book online in two taps.',
    m3_title='Fill every\nchair.',
    m3=[('Website visits a month', 150, 800), ('Online bookings a month', 0, 180)],
    domain='glowstudio-esch.lu',
    m4_list=['New logo on sign and billboard', 'Google Business Profile', 'Reels every week'],
    rewards=['New brand', 'New website', 'Page one on Google', 'Fresh photos', 'New Instagram page',
             'TikTok page', '+300 Google Maps reviews', 'Online booking']),
}
ORDER = ['psychotherapist', 'cafe', 'conference', 'salon']

# ---------------------------------------------------------------- logo
def make_logo(path, size=768):
    """Draws the site logo (assets/logo.svg) with Pillow: three round strokes with gradients."""
    s = size / 48
    def grad(x1, y1, x2, y2, c1, c2):
        img = Image.new('RGBA', (size, size))
        px = img.load()
        dx, dy = (x2 - x1) * s, (y2 - y1) * s
        L = dx * dx + dy * dy
        a, b = [int(c1[i:i+2], 16) for i in (0, 2, 4)], [int(c2[i:i+2], 16) for i in (0, 2, 4)]
        for y in range(size):
            for x in range(size):
                t = ((x - x1 * s) * dx + (y - y1 * s) * dy) / L
                t = 0 if t < 0 else 1 if t > 1 else t
                px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)
        return img
    def stroke(segs, arcs):
        m = Image.new('L', (size, size), 0)
        d = ImageDraw.Draw(m)
        w = 8 * s
        for (x1, y1, x2, y2) in segs:
            d.line([(x1 * s, y1 * s), (x2 * s, y2 * s)], fill=255, width=int(w))
            for (x, y) in ((x1, y1), (x2, y2)):
                d.ellipse([x * s - w / 2, y * s - w / 2, x * s + w / 2, y * s + w / 2], fill=255)
        for (cx, cy, r) in arcs:
            R = r * s + w / 2
            d.arc([cx * s - R, cy * s - R, cx * s + R, cy * s + R], -90, 90, fill=255, width=int(w))
        return m
    out = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    out.paste(grad(12, 40, 42, 26, 'ff2a6d', 'ffab4a'), (0, 0), stroke([(14, 40, 28.5, 40), (28.5, 23, 20, 23)], [(28.5, 31.5, 8.5)]))
    out.paste(grad(12, 8, 40, 22, '7a35ff', 'ff3fa4'), (0, 0), stroke([(12, 8, 26, 8), (26, 23, 20, 23)], [(26, 15.5, 7.5)]))
    out.paste(grad(8, 6, 14, 42, '2a8cff', '7a35ff'), (0, 0), stroke([(11, 8, 11, 40)], []))
    out.save(path)

LOGO = os.path.join(OUT, '.logo.png')
GLOBE = os.path.join(OUT, '.globe.png')

def make_globe(path, size=360, color=(244, 240, 232)):
    """Flat line icon of a globe (web address), drawn 4x and scaled down for smooth edges."""
    k = 4; S = size * k; w = 20 * k; m = Image.new('L', (S, S), 0); d = ImageDraw.Draw(m)
    p = w // 2 + k
    d.ellipse([p, p, S - p, S - p], outline=255, width=w)                       # outline
    d.ellipse([S * 0.3, p, S * 0.7, S - p], outline=255, width=w)               # meridian
    d.line([p, S / 2, S - p, S / 2], fill=255, width=w)                         # equator
    for f in (0.27, 0.73):                                                      # two parallels
        y = S * f; half = ((S / 2 - p) ** 2 - (y - S / 2) ** 2) ** 0.5
        d.line([S / 2 - half, y, S / 2 + half, y], fill=255, width=w)
    m = m.resize((size, size), Image.LANCZOS)
    out = Image.new('RGBA', (size, size), color + (0,)); out.putalpha(m); out.save(path)

# ---------------------------------------------------------------- helpers (website blocks)
def scene(sl, name): return picture(sl, os.path.join(SC, name + '.jpg'), 0, 0, W, H)

def shade_left(sl, strength=88, reach=62, color=None):
    c = color or NUIT
    gradient(sl, 0, 0, W, H, [(0, c, strength), (reach * 0.55, c, strength * 0.75), (reach, c, 0), (100, c, 0)])

def shade_bottom(sl, strength=85):
    gradient(sl, 0, H * 0.4, W, H * 0.6, [(0, NUIT, 0), (100, NUIT, strength)], angle=90)

def h(sl, x, y, w, t, size=54, color=IVORY, align=LEFT, track=-0.035):
    """Website h2: Manrope 800, tight letter spacing, line height ~1.06. No full stop at the end."""
    if t.endswith('.') and not t.endswith('..'): t = t[:-1]
    lines = t.split('\n')
    return text(sl, x, y, w, size / 72 * 1.08 * len(lines), lines, size=size, font=XB, color=color, line=0.88,
                track=track, align=align)

def kick(sl, x, y, num, label, color=IVORY, align=LEFT, w=8, brand=True):
    """Website .kick: '01  BELVAL DIGITAL / LABEL', caps, letter-spacing .16em. brand=False: '01  LABEL'."""
    runs = [(f'{num:02d}', {'font': BD})]
    runs += [('   BELVAL DIGITAL ', {}), ('/', {'color': '8A8F9C'}), ('  ' + label.upper(), {})] if brand else [('   ' + label.upper(), {})]
    text(sl, x, y, w, 0.3, [runs], size=11, font=SB, color=color, track=0.16, align=align)

def line_mark(sl, x, y1, y2):
    """Website .ln: thin accent line with a dot on top, left of a heading block."""
    rect(sl, x, y1, 0.014, y2 - y1, ACC)
    rect(sl, x - 0.033, y1 - 0.02, 0.08, 0.08, ACC, shape=OVAL)

def lead(sl, x, y, w, t, size=17, color=MUTE):
    return text(sl, x, y, w, 1.2, t, size=size, font=MD, color=color, line=1.25)

def btn(sl, x, y, label, kind='iv', w=None, size=14):
    """Website .btn: pill, 600 weight, the website's thin arrow after the label (same as the last slide's buttons)."""
    a, gap = size * 1.25 / 72, size * 0.85 / 72
    w = w or _tw(label, size, 'Manrope-SemiBold.ttf') + gap + a + 0.7
    big_btn(sl, x, y, label, kind, w=w, size=size, hh=0.56)
    return w

def chip_w(label, size=11):
    lab = label.upper(); return _tw(lab, size, 'Manrope-SemiBold.ttf') + len(lab) * 0.12 * size / 72 + 0.4

def chip(sl, x, y, label, color=IVORY, size=11, fill=None):
    """Website .chips li: outlined pill."""
    lab, tr = label.upper(), 0.12 * size / 72              # letter spacing also trails the last letter
    w = chip_w(label, size)
    if fill: rect(sl, x, y, w, 0.32, fill, r=0.16)
    else: rect(sl, x, y, w, 0.32, color, 6, line=color, line_alpha=75, lw=0.9, r=0.16)
    text(sl, x + tr / 2, y, w, 0.32, lab, size=size, font=SB, color=NUIT if fill else color, align=CENTER,   # +tr/2: optically centred
         anchor=MIDDLE, shadow=False, track=0.12)
    return w

def glass(sl, x, y, w, hh, r=0.28, alpha=12):
    """Website .num card: ivory glass, thin ivory border, 28px radius."""
    rect(sl, x, y, w, hh, IVORY, alpha, line=IVORY, line_alpha=24, lw=0.9, r=r)

def dark(sl, x, y, w, hh, r=0.28):
    """Website .cat card: night-blue."""
    rect(sl, x, y, w, hh, NUIT2, 88, line=IVORY, line_alpha=14, lw=0.75, r=r)

_marks = {}

def mark_png(color, mark):
    """Filled circle with a white check or cross, drawn 8x and scaled down so the edges stay clean."""
    key = (color, mark)
    if key not in _marks:
        n, k = 96, 8; N = n * k
        im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse([0, 0, N - 1, N - 1], fill='#' + color)
        ink = '#' + NUIT if color == GOLD else 'white'   # a dark tick reads better on gold
        w = int(N * 0.105)
        if mark == '✓':
            pts = [(N * .29, N * .52), (N * .44, N * .66), (N * .72, N * .36)]
        else:
            pts = None
            for a, b in [((.34, .34), (.66, .66)), ((.66, .34), (.34, .66))]:
                d.line([(N * a[0], N * a[1]), (N * b[0], N * b[1])], fill=ink, width=w)
                for px_, py_ in (a, b): d.ellipse([N * px_ - w / 2, N * py_ - w / 2, N * px_ + w / 2, N * py_ + w / 2], fill=ink)
        if pts:
            d.line(pts, fill=ink, width=w, joint='curve')
            for px_, py_ in (pts[0], pts[-1]): d.ellipse([px_ - w / 2, py_ - w / 2, px_ + w / 2, py_ + w / 2], fill=ink)
        path = os.path.join(OUT, f'.mark-{color}-{"ok" if mark == "✓" else "no"}.png')
        im.resize((n * 2, n * 2), Image.LANCZOS).save(path); _marks[key] = path
    return _marks[key]

def arrow_png(color):
    """The website's arrow (svg path M3 10h13 M11 5l5 5-5 5, stroke 1.8 of 20, round ends), drawn 16x and scaled down."""
    key = ('arrow', color)
    if key not in _marks:
        n, k = 80, 16; N = n * k; u = N / 20
        im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        w = round(1.8 * u); c = '#' + color
        for seg in [((3, 10), (16, 10)), ((11, 5), (16, 10)), ((16, 10), (11, 15))]:
            pts = [(x * u, y * u) for x, y in seg]
            d.line(pts, fill=c, width=w)
            for px_, py_ in pts: d.ellipse([px_ - w / 2, py_ - w / 2, px_ + w / 2, py_ + w / 2], fill=c)
        path = os.path.join(OUT, f'.arrow-{color}.png')
        im.resize((n * 2, n * 2), Image.LANCZOS).save(path); _marks[key] = path
    return _marks[key]

def big_btn(sl, x, y, label, kind='iv', w=3.6, size=15, hh=0.66):
    """Button as on the website: pill, label and thin arrow side by side, the pair centred in the pill."""
    if kind == 'iv': rect(sl, x, y, w, hh, IVORY, r=hh / 2)
    else: rect(sl, x, y, w, hh, IVORY, 8, line=IVORY, line_alpha=45, lw=1, r=hh / 2)
    col = BLEU if kind == 'iv' else IVORY
    tw = _tw(label, size, 'Manrope-SemiBold.ttf'); a = size * 1.25 / 72; gap = size * 0.85 / 72   # website: 18px arrow, 12px gap at 16px text
    x0 = x + (w - tw - gap - a) / 2
    text(sl, x0 - 0.05, y, tw + 0.1, hh, label, size=size, font=SB, color=col, align=CENTER, anchor=MIDDLE, shadow=False)
    image(sl, arrow_png(col), x0 + tw + gap, y + (hh - a) / 2, a, a)

def ck(sl, x, y, color=ACC, size=0.24, mark='✓'):
    """Website CK icon: filled circle with a check (or a cross)."""
    image(sl, mark_png(color, mark), x, y, size, size)

def checks(sl, x, y, w, items, color=ACC, size=16, mark='✓', gap=0.42):
    for i, t in enumerate(items):
        ck(sl, x, y + i * gap + 0.03, color, mark=mark)
        text(sl, x + 0.38, y + i * gap, w - 0.38, gap, t, size=size, font=SB, color=IVORY)

def brand(sl):
    image(sl, LOGO, 0.5, 0.38, 0.38, 0.38)
    text(sl, 0.98, 0.4, 3, 0.36, 'BELVAL DIGITAL', size=13, font=BD, color=IVORY, anchor=MIDDLE, track=0.04)

def counter(sl, i, n):
    text(sl, W - 1.7, H - 0.55, 1.2, 0.3, f'{i:02d} / {n:02d}', size=10, font=SB, color='BBBBBB', align=RIGHT, track=0.16)

def bar(sl, x, y, w, value, total=5, color=ACC, seg_h=0.16):
    gap = 0.06; sw = (w - gap * (total - 1)) / total
    for i in range(total):
        rect(sl, x + i * (sw + gap), y, sw, seg_h, color if i < value else IVORY, None if i < value else 18, r=seg_h / 2)

def notes(sl, t): sl.pp.notes_slide.notes_text_frame.text = t

# ---------------------------------------------------------------- slides
def s_title(prs, p):
    sl = Slide(prs); scene(sl, 'title')
    gradient(sl, 0, 0, W, H, [(0, '2A1206', 62), (40, '2A1206', 30), (64, '2A1206', 0), (100, '2A1206', 0)])
    gradient(sl, 0, H * 0.55, W, H * 0.45, [(0, '2A1206', 0), (100, '2A1206', 55)], angle=90)
    image(sl, LOGO, 0.85, 0.75, 0.85, 0.85)
    kick(sl, 0.88, 1.95, 1, 'Pitch deck 2027')
    h(sl, 0.82, 2.3, 9, 'Belval\nDigital.', size=96)
    lead(sl, 0.88, 5.35, 6.5, 'Your business online. A digital agency in Technoport, Belval, Luxembourg.', 19, IVORY)
    x = 0.88 + btn(sl, 0.88, 6.3, 'Press start') + 0.15
    btn(sl, x, 6.3, 'Four missions', 'out')
    notes(sl, 'Welcome to Belval. This is not a normal agency deck. It is a game, and your business is the main character.')
    return sl

def s_problem(prs, p, n=2):
    sl = Slide(prs); scene(sl, 'problems'); shade_left(sl, 93, 80); brand(sl)
    line_mark(sl, 0.62, 1.32, 3.45)
    kick(sl, 0.88, 1.25, n, 'The problem')
    h(sl, 0.85, 1.7, 8, 'The city has\na problem.', size=58)
    cards = [('17%', 'still without', 'of small businesses have no website.', 'Clutch, 2025'),
             ('80%', 'every week', 'of people search online for local businesses.', 'SOCi, 2024'),
             ('€10k+', 'agency quote', 'Agency websites start from €10,000.', 'What we hear in Belval'),
             ('98%', 'read reviews', 'of customers read reviews before they choose.', 'BrightLocal, 2023'),
             ('53%', 'gone in 3 s', 'of phone visitors leave a site that loads slowly.', 'Google, 2016'),
             ('4', 'languages', 'Four languages here. Most sites speak one.', 'Life in Luxembourg')]
    cw, ch, gx, gy = 2.35, 1.66, 0.15, 0.14
    cols = [PINK, ORANGE, BLUE]
    for i, (num, unit, t, src) in enumerate(cards):
        x = 0.88 + (i % 3) * (cw + gx); y = 3.62 + (i // 3) * (ch + gy)
        glass(sl, x, y, cw, ch)
        text(sl, x + 0.24, y + 0.12, 2.0, 0.6, num, size=32, font=XB, color=IVORY, track=-0.035)
        text(sl, x + 0.24, y + 0.72, 2.0, 0.25, unit.upper(), size=8.5, font=SB, color=cols[i % 3], track=0.16)
        text(sl, x + 0.24, y + 0.95, cw - 0.42, 0.5, t, size=11, font=MD, color=IVORY, line=1.15)
        text(sl, x + 0.24, y + ch - 0.27, 2.0, 0.2, src.upper(), size=7, font=SB, color='9AA0AE', shadow=False, track=0.12)
    notes(sl, 'Old websites or no website at all. No reviews on Google Maps, slow pages on phones, one language in a four-language country. No time and no tech skills, and agencies start at 10,000 euros. Small businesses get lost.')
    return sl

def select_card(key, sel):
    """Slide 3 card photo with the dimming and the dark band under the name baked in, so the round corners stay clean."""
    from PIL import Image, ImageOps
    out = os.path.join(SC, 'cards', f"{key}-{'on' if sel else 'off'}.jpg")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im = ImageOps.fit(Image.open(os.path.join(SC, key + '-portrait.jpg')).convert('RGB'), (810, 1200), Image.LANCZOS, centering=(0.5, 0.2))
    hexrgb = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    if not sel: im = Image.blend(im, Image.new('RGB', im.size, hexrgb(NUIT)), 0.62)
    band = Image.linear_gradient('L').resize(im.size).point(lambda v: 0 if v < 140 else min(255, round((v - 140) / 115 * 0.92 * 255)))
    im = Image.composite(Image.new('RGB', im.size, hexrgb(NUIT2)), im, band)
    im.save(out, quality=92)
    return out

def s_select(prs, p, n=3):
    sl = Slide(prs); picture(sl, os.path.join(SC, 'title.jpg'), 0, 0, W, H)
    rect(sl, 0, 0, W, H, NUIT, 78); brand(sl)
    kick(sl, 0, 0.98, n, 'Your client', align=CENTER, w=W)
    h(sl, 0, 1.35, W, 'Choose your character.', size=48, align=CENTER)
    cw, chh, gap = 2.7, 4.0, 0.3
    x0 = (W - 4 * cw - 3 * gap) / 2
    for i, k in enumerate(ORDER):
        q = PERSONAS[k]; x = x0 + i * (cw + gap); y = 2.45; sel = q is p
        picture(sl, select_card(q['key'], sel), x, y, cw, chh, radius=0.28)
        rect(sl, x, y, cw, chh, None, line=IVORY, line_alpha=100 if sel else 20, lw=2 if sel else 0.75, r=0.28)
        text(sl, x + 0.25, y + chh - 0.88, cw - 0.4, 0.4, q['select_label'], size=19, font=XB,
             color=IVORY if sel else '9AA0AE', track=-0.02)
        text(sl, x + 0.25, y + chh - 0.46, cw - 0.4, 0.3, q['name'], size=12, font=MD, color=MUTE if sel else '7A7F8C')
        if sel:   # the selection marker sits under the chosen card, like a game's 'player 1' cursor; the cards stay alike
            pw = chip_w('Player 1')
            chip(sl, x + (cw - pw) / 2, y + chh + 0.2, 'Player 1', fill=GOLD)
    notes(sl, 'Every business is different. Today we play as ' + p['name'] + '.')
    return sl

def s_profile(prs, p, n=4):
    sl = Slide(prs); scene(sl, p['key'] + '-before'); shade_left(sl, 94, 72)
    brand(sl)
    line_mark(sl, 0.62, 1.32, 2.95)
    kick(sl, 0.88, 1.25, n, 'Character profile')
    h(sl, 0.85, 1.65, 7.5, p['name'], size=54)
    text(sl, 0.88, 2.5, 7, 0.4, p['role'], size=17, font=SB, color=p['color'])
    # character stats: one clean progress bar per stat, value in words on the right; facts in their own column
    rect(sl, 0.88, 3.12, 6.55, 1.32, NUIT2, 70, line=IVORY, line_alpha=16, lw=0.75, r=0.22)
    WORD = {0: 'None', 1: 'Low', 2: 'Low', 3: 'Okay', 4: 'High', 5: 'Max'}
    y = 3.3
    for lab, v in p['stats']:
        col = GREEN if v >= 4 else ORANGE if v >= 2 else PINK
        text(sl, 1.12, y, 1.3, 0.24, lab.upper(), size=9, font=SB, color=MUTE, track=0.14, shadow=False)
        rect(sl, 2.42, y + 0.07, 1.55, 0.09, IVORY, 14, r=0.045)
        if v: rect(sl, 2.42, y + 0.07, 1.55 * v / 5, 0.09, col, r=0.045)
        text(sl, 4.05, y - 0.02, 0.6, 0.24, WORD[v], size=10.5, font=BD, color=col, shadow=False)
        y += 0.36
    rect(sl, 4.78, 3.3, 0.01, 0.98, IVORY, 18)
    for i, (lab, v) in enumerate(p['facts']):
        yy = 3.28 + i * 0.52
        text(sl, 5.0, yy, 2.4, 0.22, lab.upper(), size=9, font=SB, color=MUTE, track=0.14, shadow=False)
        text(sl, 5.0, yy + 0.19, 2.4, 0.3, v, size=14, font=BD, color=IVORY, shadow=False)
    text(sl, 0.88, 4.62, 6.6, 0.3, 'PROBLEMS', size=10, font=SB, color=PINK, track=0.16)
    checks(sl, 0.88, 4.92, 6.6, p['problems'], PINK, 13.5, '✕', 0.4)
    text(sl, 0.88, 6.62, 6.8, 0.4, p['quote'], size=15, font=BD, color=GOLD)
    notes(sl, 'Meet ' + p['name'] + '. ' + ' '.join(p['problems']))
    return sl

def _tw(t, size, font='Manrope-Bold.ttf'):
    """Width of a line of text in inches."""
    from PIL import ImageFont
    return ImageFont.truetype(os.path.join(HERE, 'fonts', font), 400).getlength(t) * size / 400 / 72

def s_loadout(prs, p, n=5):
    sl = Slide(prs); picture(sl, os.path.join(SC, 'office.jpg'), 0, 0, W, H); rect(sl, 0, 0, W, H, NUIT, 86)
    picture(sl, os.path.join(SC, p['key'] + '-portrait.jpg'), W - 4.6, 0, 4.6, H)
    gradient(sl, W - 4.6, 0, 1.8, H, [(0, NUIT, 100), (100, NUIT, 0)])
    brand(sl)
    line_mark(sl, 0.62, 1.32, 2.4)
    kick(sl, 0.88, 1.25, n, 'The loadout')
    h(sl, 0.85, 1.62, 8, 'Ready to play.', size=50)
    x = 0.88
    text(sl, x, 2.55, 1.35, 0.28, 'READY PACKAGE', size=9, font=SB, color=MUTE, track=0.16, anchor=MIDDLE)
    x += 1.35; x += chip(sl, x, 2.53, p['package'], fill=IVORY, size=9.5) + 0.1
    chip(sl, x, 2.53, p['package_note'], size=9.5)
    ck(sl, 0.88, 2.98, GREEN, size=0.21); text(sl, 1.17, 2.945, 3.6, 0.28, 'Fits the budget: ' + p['facts'][0][1], size=12, font=SB, anchor=MIDDLE)
    ck(sl, 4.45, 2.98, GREEN, size=0.21); text(sl, 4.74, 2.945, 3.6, 0.28, 'Website live in about one week', size=12, font=SB, anchor=MIDDLE)
    # service cards: big photo, one-line title (shrunk to fit), credit underneath
    cw, ch, gap, gy = 2.62, 1.72, 0.12, 0.14
    for i, (ic, t, who) in enumerate(p['loadout']):
        x = 0.88 + (i % 3) * (cw + gap); y = 3.42 + (i // 3) * (ch + gy)
        glass(sl, x, y, cw, ch, r=0.2, alpha=9)
        picture(sl, os.path.join(SC, 'services', f"{p['key']}-{i}.jpg"), x + 0.07, y + 0.07, cw - 0.14, 1.12, radius=0.14)
        fs = 11.5
        while fs > 9 and _tw(t, fs) > cw - 0.3: fs -= 0.5
        text(sl, x + 0.16, y + 1.25, cw - 0.3, 0.24, t, size=fs, font=BD, color=IVORY, shadow=False)
        text(sl, x + 0.16, y + 1.46, cw - 0.3, 0.2, 'by ' + who, size=9.5, font=MD, color=MUTE, shadow=False)
    notes(sl, 'Here is what ' + p['name'] + ' gets. One package, one team, one contact. Photos by our photographer Jean-Paul, 30+ years of experience.')
    return sl

def s_office(prs, p, n=6):
    sl = Slide(prs); scene(sl, 'office-sign'); shade_bottom(sl, 97); brand(sl)
    line_mark(sl, 0.62, 5.67, 6.75)
    kick(sl, 0.88, 5.6, n, 'Technoport, Belval', brand=False)   # below the sign's 'business incubator' line
    h(sl, 0.85, 5.9, 11, 'Meet your crew.', size=46)
    lead(sl, 0.88, 6.72, 11, 'Four people, one team, one contact for you.', 17, IVORY)
    notes(sl, 'Our office is in Technoport, right next to the blast furnaces. This is the crew that will do the job.')
    return sl

def crew_card(key):
    """Slide 7 card photo with the dark band under the name baked in, so the round corners stay clean."""
    from PIL import Image
    out = os.path.join(SC, 'cards', f'crew-{key}.jpg')
    im = Image.open(os.path.join(SC, f'crew-{key}.jpg')).convert('RGB')
    band = Image.linear_gradient('L').resize(im.size).point(lambda v: 0 if v < 153 else min(255, round((v - 153) / 102 * 0.88 * 255)))
    Image.composite(Image.new('RGB', im.size, tuple(int(NUIT2[i:i + 2], 16) for i in (0, 2, 4))), im, band).save(out, quality=92)
    return out

def s_crew(prs, p, n=7):
    sl = Slide(prs); picture(sl, os.path.join(SC, 'crew-bg.jpg'), 0, 0, W, H); rect(sl, 0, 0, W, H, NUIT, 55)
    gradient(sl, 0, 0, W, H * 0.45, [(0, NUIT, 60), (100, NUIT, 0)], angle=90)
    gradient(sl, 0, H * 0.68, W, H * 0.32, [(0, NUIT, 0), (40, NUIT, 70), (100, NUIT, 85)], angle=90); brand(sl)   # calm under the roles
    kick(sl, 0.88, 1.0, n, 'The crew')
    h(sl, 0.85, 1.35, 11, 'Who does what.', size=44)
    cw, chh, gap = 2.8, 3.25, 0.22
    for i, (k, nm, role, ab, col) in enumerate(CREW):
        x = 0.88 + i * (cw + gap); y = 2.3
        picture(sl, crew_card(k), x, y, cw, chh, radius=0.28)
        rect(sl, x, y, cw, chh, None, line=IVORY, line_alpha=22, lw=0.75, r=0.28)
        text(sl, x + 0.25, y + chh - 0.62, cw - 0.4, 0.45, nm, size=24, font=XB, color=IVORY, track=-0.03)
        rect(sl, x, y + chh + 0.18, cw, 0.42, col, 6, line=col, line_alpha=75, lw=0.9, r=0.21)   # as wide as the photo
        text(sl, x, y + chh + 0.18, cw, 0.42, role.upper(), size=11, font=SB, color=col, align=CENTER, anchor=MIDDLE,
             shadow=False, track=0.12)
        text(sl, x + 0.05, y + chh + 0.74, cw - 0.1, 1.0, ab, size=12.5, font=MD, color=IVORY, shadow=False, line=1.2, align=CENTER)
    notes(sl, 'Ekaterina designs the website. Jean-Paul shoots the photos. Denis, our software engineer, sets up domain and hosting. Anastasia brings people through Google and ads.')
    return sl

def s_mission(prs, p, n, m, name, bg, body):
    sl = Slide(prs); scene(sl, bg); shade_left(sl, 94, 72)
    brand(sl)
    one = '\n' not in name   # a one-line title: everything below moves up
    line_mark(sl, 0.62, 1.32, 2.35 if one else 3.0)
    kick(sl, 0.88, 1.25, n, f'Mission {m} of 4')
    h(sl, 0.85, 1.65, 7.5, name, size=52)
    lead(sl, 0.88, 2.7 if one else 3.35, 5.8, body, 16, IVORY)
    return sl

def s_m1(prs, p, n=8):
    sl = s_mission(prs, p, n, 1, 'Build the\nwebsite.', p['key'] + '-laptop', p['m1'])
    checks(sl, 0.88, 4.55, 5.8, p['m1_list'])
    chip(sl, 0.88, 6.2, 'Target: about one week', GOLD)
    notes(sl, 'Zoom into the laptop: this is the first sketch of the new website.')
    return sl

RIVALS = {   # other (made-up) results under the client in the Google mockup
    'therapist': [('therapie-sud.lu', 'Cabinet Thérapie Sud – Psychologues à Esch-sur-Alzette'),
                  ('psy-annuaire.lu', 'Find a psychotherapist in Luxembourg – Directory')],
    'cafe': [('cafe-alzette.lu', "Café de l'Alzette – Breakfast and coffee in Esch"),
             ('eat-esch.lu', 'The best coffee in Esch-sur-Alzette – 2027 list')],
    'conf': [('lux-events.lu', 'Tech events in Luxembourg – 2027 calendar'),
             ('meetup-sud.lu', 'Meetups in the south of Luxembourg')],
    'salon': [('salon-lumiere.lu', 'Salon Lumière – Coiffure et beauté, Esch'),
              ('beauty-guide.lu', 'Best beauty salons in the south of Luxembourg')],
}
GOOGLE = [('G', '4285F4'), ('o', 'EA4335'), ('o', 'FBBC05'), ('g', '4285F4'), ('l', '34A853'), ('e', 'EA4335')]

def laptop_google(sl, p, x, y, w):
    """Part of a laptop (cut by the slide edge) with a browser on a Google results page; the client is #1."""
    A = 'Arial'; G1, G2, LINK, GREY = '202124', '4D5156', '1A0DAB', '70757A'
    rect(sl, x, y, w, H - y + 0.4, '1D1D1F', line='6E6E73', lw=1.2, r=0.26)          # aluminium/black bezel
    sx, sy, sw = x + 0.16, y + 0.16, w - 0.32
    rect(sl, sx, sy, sw, H - sy + 0.3, WHITE, r=0.1)                                 # screen
    # browser chrome: tab strip and address bar
    rect(sl, sx, sy, sw, 0.36, 'DEE1E6', r=0.1); rect(sl, sx, sy + 0.2, sw, 0.16, 'DEE1E6')
    for k, c in enumerate(['FF5F57', 'FEBC2E', '28C840']):
        rect(sl, sx + 0.16 + k * 0.17, sy + 0.12, 0.11, 0.11, c, shape=OVAL)
    rect(sl, sx + 0.72, sy + 0.07, 2.9, 0.29, WHITE, r=0.08)
    text(sl, sx + 0.86, sy + 0.07, 2.7, 0.29, p['query'] + ' - Google Search', size=8.5, font=A, color=G1,
         anchor=MIDDLE, shadow=False)
    rect(sl, sx, sy + 0.36, sw, 0.36, WHITE); rect(sl, sx, sy + 0.72, sw, 0.012, 'DADCE0')
    rect(sl, sx + 0.7, sy + 0.42, sw - 0.9, 0.25, 'F1F3F4', r=0.125)
    text(sl, sx + 0.86, sy + 0.42, sw - 1.1, 0.25, 'google.com/search?q=' + p['query'].replace(' ', '+'), size=8.5,
         font=A, color=G2, anchor=MIDDLE, shadow=False)
    text(sl, sx + 0.15, sy + 0.42, 0.5, 0.25, '‹  ›', size=11, font=A, color=GREY, anchor=MIDDLE, shadow=False)
    # Google logo and search box
    cy = sy + 0.88
    text(sl, sx + 0.25, cy, 1.2, 0.42, [[(ch, {'color': c}) for ch, c in GOOGLE]], size=21, font=A, bold=True,
         anchor=MIDDLE, shadow=False)
    rect(sl, sx + 1.45, cy + 0.02, sw - 1.75, 0.38, WHITE, line='DFE1E5', lw=1, r=0.19)
    text(sl, sx + 1.65, cy + 0.02, sw - 2.4, 0.38, p['query'], size=11, font=A, color=G1, anchor=MIDDLE, shadow=False)
    icon(sl, '🔍', sx + sw - 0.62, cy + 0.1, 0.2)
    for k, t in enumerate(['All', 'Maps', 'Images', 'News']):
        text(sl, sx + 1.65 + k * 0.62, cy + 0.47, 0.6, 0.22, t, size=8.5, font=A, color=LINK if k == 0 else GREY,
             shadow=False)
    rect(sl, sx + 1.65, cy + 0.69, 0.2, 0.025, LINK)
    rect(sl, sx, cy + 0.72, sw, 0.01, 'EBEBEB')
    # result 1: the client, highlighted
    ry = cy + 0.86; lx = sx + 1.65
    rect(sl, lx - 0.16, ry - 0.08, sw - 1.75, 0.98, 'E8F5EC', line='34A853', lw=1.2, r=0.14)
    rect(sl, lx - 0.62, ry + 0.2, 0.36, 0.36, '34A853', shape=OVAL)
    text(sl, lx - 0.62, ry + 0.2, 0.36, 0.36, '#1', size=10, font=A, bold=True, color=WHITE, align=CENTER,
         anchor=MIDDLE, shadow=False)
    rect(sl, lx, ry + 0.02, 0.2, 0.2, p['color'], shape=OVAL)
    text(sl, lx + 0.28, ry, 4, 0.24, p['domain'], size=8.5, font=A, color=G1, anchor=MIDDLE, shadow=False)
    text(sl, lx, ry + 0.26, sw - 2.0, 0.3, p['result_title'], size=12.5, font=A, color=LINK, shadow=False)
    text(sl, lx, ry + 0.56, sw - 2.0, 0.3, p['result_text'], size=8.5, font=A, color=G2, shadow=False)
    # results 2 and 3: others, below
    for k, (dom, ttl) in enumerate(RIVALS[p['key']]):
        yy = ry + 1.08 + k * 0.62
        rect(sl, lx, yy + 0.02, 0.2, 0.2, 'BDC1C6', shape=OVAL)
        text(sl, lx + 0.28, yy, 4, 0.24, dom, size=8.5, font=A, color=G1, anchor=MIDDLE, shadow=False)
        text(sl, lx, yy + 0.25, sw - 2.0, 0.3, ttl, size=12.5, font=A, color=LINK, shadow=False)

def s_m2(prs, p, n=9):
    sl = s_mission(prs, p, n, 2, 'Get found\non Google.', p['key'] + '-google',
                   'Anastasia sets up SEO, Google Business Profile and Google Ads. People search, and find you first.')
    laptop_google(sl, p, 0.62, 4.12, 6.7)
    notes(sl, 'Someone searches "' + p['query'] + '" on Google. ' + p['name'] + ' is the first result.')
    return sl

def s_m3(prs, p, n=10):
    sl = s_mission(prs, p, n, 3, p['m3_title'], p['key'] + '-growth',   # the goal in the client's own words
                   'New photos, a clear site and ads bring new people every week.')
    glass(sl, 0.88, 4.3, 6.4, 2.45, r=0.28)
    y = 4.5
    for lab, a, b in p['m3']:
        text(sl, 1.15, y, 5, 0.3, lab.upper(), size=9.5, font=SB, color=MUTE, track=0.14)
        mx = max(a, b) or 1
        for j, (v, c, tc) in enumerate([(a, '9AA0AE', 'BBBBBB'), (b, GREEN, GREEN)]):
            yy = y + 0.32 + j * 0.3
            rect(sl, 1.15, yy, 4.9, 0.2, IVORY, 14, r=0.1)
            rect(sl, 1.15, yy, max(0.2, 4.9 * v / mx), 0.2, c, r=0.1)
            text(sl, 6.2, yy - 0.06, 0.95, 0.3, f'{v:,}', size=13, font=BD, color=tc)
        y += 1.0
    text(sl, 1.15, 6.43, 6, 0.25, 'Grey: before.  Green: example goal after six months.', size=9.5, font=MD, color='BBBBBB', shadow=False)
    notes(sl, 'These are example goals we plan together, not promises. We track them with analytics.')
    return sl

def s_m4(prs, p, n=11):
    sl = s_mission(prs, p, n, 4, 'Own the city.', p['key'] + '-brand',
                   'Ekaterina gives the brand one look everywhere. Our engineer Denis connects a short, clear domain.')
    rect(sl, 0.88, 3.95, 6.0, 0.8, IVORY, 10, line=IVORY, line_alpha=50, lw=1, r=0.4)
    image(sl, GLOBE, 1.13, 4.13, 0.44, 0.44)
    text(sl, 1.75, 3.95, 5.0, 0.8, p['domain'], size=24, font=XB, color=IVORY, anchor=MIDDLE, track=-0.02)
    checks(sl, 0.88, 5.05, 6, p['m4_list'], color='1FA971')
    notes(sl, 'Now the brand is on the street, on the phone and in Google. And the domain is easy to remember.')
    return sl

def s_complete(prs, p, n=12):
    sl = Slide(prs); scene(sl, p['key'] + '-happy'); shade_left(sl, 90, 64)
    brand(sl)
    line_mark(sl, 0.62, 1.32, 3.6)
    kick(sl, 0.88, 1.25, n, 'Mission complete', GOLD)
    h(sl, 0.85, 1.65, 7, 'Mission\ncomplete', size=70, color=GOLD)
    lead(sl, 0.88, 3.85, 6, p['name'] + ' is online. And happy.', 19, IVORY)
    # rewards: a 2-column grid of equal pills, text left-aligned and vertically centred, no plus signs
    pw, ph, gx, gy = 2.7, 0.46, 0.14, 0.13
    fs = 11.5   # one size for all labels: the largest at which the longest still fits on one line (letter-spacing incl.)
    while fs > 9 and max(_tw(r.upper(), fs, 'Manrope-SemiBold.ttf') + len(r) * fs * 0.1 / 72 for r in p['rewards']) > pw - 0.7:
        fs -= 0.5
    for i, r in enumerate(p['rewards']):
        x = 0.88 + (i % 2) * (pw + gx); y = 4.5 + (i // 2) * (ph + gy)
        rect(sl, x, y, pw, ph, IVORY, 8, line=IVORY, line_alpha=60, lw=1, r=ph / 2)
        ck(sl, x + 0.12, y + (ph - 0.26) / 2, GOLD, size=0.26)   # done: a gold tick before each reward
        text(sl, x + 0.48, y, pw - 0.54, ph, r.upper(), size=fs, font=SB, color=IVORY, anchor=MIDDLE,
             track=0.1, shadow=False)
    notes(sl, 'Ready-made package, one team, one week for the website. ' + p['name'] + ' now gets clients online.')
    return sl

def s_why(prs, p, n=13):
    sl = Slide(prs); scene(sl, 'strengths'); shade_left(sl, 93, 78, EMBER); brand(sl)   # a warm dark, so the orange furnace light doesn't turn olive
    line_mark(sl, 0.62, 1.32, 2.4)
    kick(sl, 0.88, 1.25, n, 'Why Belval Digital')
    h(sl, 0.85, 1.65, 8, 'Our power-ups.', size=54)
    items = [('Fast', 'A standard website in about one week.', GREEN),
             ('Creative', 'Brand, photo and video by one team, in our own studio.', VIOLET),
             ('Visible', 'Google, Maps, AI search, social ads and local press.', PINK),
             ('Ready', 'Four ready packages. Clear price and date before we start.', ORANGE)]
    for i, (t, d, c) in enumerate(items):
        x = 0.88 + (i % 2) * 3.3; y = 2.85 + (i // 2) * 2.0
        rect(sl, x, y, 3.15, 1.85, EMBER, 70, line=IVORY, line_alpha=18, lw=0.9, r=0.28)   # warm smoked glass, in the evening light
        gradient(sl, x + 0.3, y + 0.34, 0.9, 0.05, [(0, c, 100), (100, c, 0)])            # a short glowing stroke in the card's colour
        text(sl, x + 0.3, y + 0.5, 2.7, 0.6, t, size=32, font=XB, color=IVORY, track=-0.035)
        text(sl, x + 0.3, y + 1.12, 2.6, 0.7, d, size=12.5, font=MD, color=MUTE, line=1.2)
    notes(sl, 'Fast, creative, visible. And ready-made packages, so you know the price and the date up front.')
    return sl

def s_end(prs, p, n=14):
    sl = Slide(prs); scene(sl, 'lamps')
    rect(sl, 0, 0, W, H, '05070F', 52)   # darkened, not blurred: the building stays visible
    gradient(sl, 0, 0, W, H, [(0, '05070F', 0), (30, '05070F', 30), (70, '05070F', 30), (100, '05070F', 0)])   # a little darker behind the text column
    gradient(sl, 0, H * 0.55, W, H * 0.45, [(0, '05070F', 0), (100, '05070F', 55)], angle=90)   # calm under the address
    image(sl, LOGO, W / 2 - 0.5, 0.85, 1.0, 1.0)
    kick(sl, 0, 2.15, n, 'Start', align=CENTER, w=W)
    h(sl, 0, 2.55, W, 'Your mission\nstarts now.', size=70, align=CENTER, track=-0.012)   # looser: 'rt' touched
    bw = ow = 3.8; gap = 0.24   # two equal buttons
    x = (W - bw - gap - ow) / 2
    big_btn(sl, x, 4.9, 'Book a Discovery Call', w=bw)
    big_btn(sl, x + bw + gap, 4.9, 'www.belval-digital.lu', 'out', w=ow)
    text(sl, 0, 5.95, W, 0.3, 'TECHNOPORT  /  9 AVENUE DES HAUTS-FOURNEAUX  /  L-4362 ESCH-SUR-ALZETTE', size=10.5,
         font=SB, color=MUTE, align=CENTER, track=0.16)
    text(sl, 0, 6.35, W, 0.3, 'OUR BASE: TECHNOPORT BELVAL', size=10, font=SB, color=MUTE, align=CENTER, track=0.16)
    notes(sl, 'Tell us what you need. We send a clear scope, price and date.')
    return sl

SLIDES = [s_title, s_problem, s_select, s_profile, s_loadout, s_office, s_crew, s_m1, s_m2, s_m3, s_m4, s_complete, s_why, s_end]

def build(k, preview=None):
    p = PERSONAS[k]
    prs = Presentation(); prs.slide_width = Inches(W); prs.slide_height = Inches(H)
    slides = [f(prs, p) for f in SLIDES]
    # no page counter in the corner: the kicker already numbers the slide, and viewers show their own "Page 4 / 14"
    base = os.path.join(OUT, f'belval-digital-{k}')
    prs.save(base + '.pptx'); embed_fonts.embed(base + '.pptx')   # Manrope inside the file: same look without it installed
    pages = [sl.im.convert('RGB') for sl in slides]
    pages[0].save(base + '.pdf', save_all=True, append_images=pages[1:], resolution=150, quality=88)
    if preview:
        os.makedirs(preview, exist_ok=True)
        for i, im in enumerate(pages, 1): im.save(os.path.join(preview, f'{k}-{i:02d}.jpg'), quality=80)
    return base

if __name__ == '__main__':
    args = sys.argv[1:]
    preview = args[args.index('--preview') + 1] if '--preview' in args else None
    which = [a for a in args if a in PERSONAS] or ORDER
    make_logo(LOGO); make_globe(GLOBE)
    for k in which:
        print('built', os.path.relpath(build(k, preview), HERE) + '.pptx / .pdf')
