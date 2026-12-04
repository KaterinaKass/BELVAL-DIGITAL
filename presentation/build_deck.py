"""Builds the BELVAL DIGITAL game-style pitch decks, one per client type, as PPTX and PDF.

Run:   python build_deck.py                    -> all four decks in presentation/out/
       python build_deck.py cafe salon         -> only these
       python build_deck.py --preview DIR      -> also writes one PNG per slide to DIR

Needs python-pptx, Pillow and macOS system fonts (Impact, Avenir Next, DIN Condensed).
The PDF is drawn by the script itself (deck_kit.py), with no PowerPoint or Keynote.
Scenes live in presentation/scenes/ (generated with Figma AI). Edit the texts below.
"""
import os, sys
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches
from deck_kit import (Slide, rect, gradient, picture, image, icon, text, W, H, LEFT, CENTER, RIGHT, TOP, MIDDLE,
                      RECT, ROUND, OVAL)

HERE = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(HERE, 'scenes')
OUT = os.path.join(HERE, 'out')
os.makedirs(OUT, exist_ok=True)

HEAD = 'Impact'            # game-poster headlines
BODY = 'Avenir Next'       # close to Manrope on the website
HUD = 'DIN Condensed'      # HUD numbers and labels
WHITE, BLACK = 'FFFFFF', '000000'
GREEN, VIOLET, PINK, ORANGE, BLUE, GOLD = '3DF58A', '8B5CFF', 'FF3FA4', 'FFAB4A', '2A8CFF', 'FFD34D'
INK = '0B0A12'

# ---------------------------------------------------------------- content
CREW = [
    ('ekaterina', 'Ekaterina', 'Product designer', 'Designs your website: clear pages, booking, every screen size.', GREEN),
    ('denis', 'Denis', 'Visual designer', 'Draws your logo and brand identity, with a brand book.', VIOLET),
    ('dan', 'Dan', 'Developer', 'Registers your domain, sets up hosting and keeps the site fast.', BLUE),
    ('ashton', 'Ashton', 'SEO and ads', 'Puts you on page one of Google and runs your Google and Meta ads.', PINK),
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
    package='Business Presence', package_note='+ SEO and Google Ads',
    loadout=[('🖥', 'Website redesign', 'Ekaterina'), ('🎨', 'Logo, identity, brand book', 'Denis'),
             ('🌐', 'Domain and hosting', 'Dan'), ('🔎', 'SEO and Google Ads', 'Ashton'),
             ('📱', 'Instagram page', 'Ashton'), ('📸', 'Portrait and practice photos', 'Jean-Paul Kieffer')],
    m1='Ekaterina opens a laptop. A calm, clear site takes shape: services, prices, online booking.',
    m1_list=['Sage-green brand colours', 'A page for every service', 'Online booking'],
    query='psychotherapist esch-sur-alzette', result_title='Sophie Weber – Psychotherapy in Esch-sur-Alzette',
    result_text='Individual and couples therapy in English, French and German. Book online.',
    m3=[('Website visits a month', 120, 640), ('Booking requests a month', 6, 22)],
    domain='sophieweber-therapy.lu',
    m4_list=['New logo and brand book', 'Google Business Profile', 'Instagram page with her new photos'],
    rewards=['New brand', 'New website', 'Page one on Google', 'Fresh photos']),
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
    package='Digital Growth', package_note='+ food photoshoot',
    loadout=[('🖥', 'Website with menu and map', 'Ekaterina'), ('🎨', 'Logo, cups and sign design', 'Denis'),
             ('🌐', 'Domain and hosting', 'Dan'), ('📍', 'Google Maps and local SEO', 'Ashton'),
             ('📣', 'Instagram and Meta ads', 'Ashton'), ('📸', 'Food photos and short videos', 'Jean-Paul Kieffer')],
    m1='Ekaterina opens a laptop. A warm site takes shape: menu, opening hours, map, photos.',
    m1_list=['Menu that is easy to update', 'Map and opening hours', 'Works great on phones'],
    query='coffee belval', result_title='Furnace Coffee – Specialty coffee in Belval',
    result_text='Open 7:30–18:00. Fresh pastries, oat milk, terrace by the blast furnaces.',
    m3=[('Google Maps views a month', 300, 2400), ('Customers a day', 60, 140)],
    domain='furnace-coffee.lu',
    m4_list=['Logo on cups, sign and delivery bike', 'Google Business Profile with photos', 'Instagram plan'],
    rewards=['New brand', 'New website', 'Top of Google Maps', 'Full terrace']),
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
    loadout=[('🖥', 'Event website and speakers', 'Ekaterina'), ('🎨', 'Event brand, badges, banners', 'Denis'),
             ('🎟', 'Tickets, domain, hosting', 'Dan'), ('📣', 'LinkedIn ads and press', 'Ashton'),
             ('🌍', 'Site in English, French, German', 'Ekaterina'), ('🎬', 'Event video and photos', 'Video team')],
    m1='Ekaterina opens a laptop. A bold site takes shape: countdown, speakers, schedule, tickets.',
    m1_list=['Schedule and speaker pages', 'Ticket sales built in', 'Partner pages for sponsors'],
    query='tech conference luxembourg', result_title='Belval Tech Days – Tech conference in Luxembourg',
    result_text='Two days, 40 speakers, 600 guests. Tickets on sale now.',
    m3=[('Tickets sold', 80, 600), ('Sponsors', 2, 9)],
    domain='belvaltechdays.lu',
    m4_list=['Event identity on banners and badges', 'Press articles in local media', 'Aftermovie and photo gallery'],
    rewards=['Event brand', 'Event website', 'Sold out', 'Aftermovie']),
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
    package='Digital Growth', package_note='+ studio photoshoot',
    loadout=[('🖥', 'Website with online booking', 'Ekaterina'), ('🎨', 'Brand refresh, social templates', 'Denis'),
             ('🗓', 'Booking system, domain, hosting', 'Dan'), ('📣', 'Instagram, Meta and TikTok ads', 'Ashton'),
             ('📍', 'Google Maps and local SEO', 'Ashton'), ('📸', 'Team photos and short videos', 'Jean-Paul Kieffer')],
    m1='Ekaterina opens a laptop. An elegant site takes shape: services, prices, booking in two taps.',
    m1_list=['Online booking with reminders', 'Services and prices', 'Instagram gallery'],
    query='hair salon esch-sur-alzette', result_title='Glow Studio – Hair and beauty in Esch-sur-Alzette',
    result_text='Cuts, colour, styling. See free times and book online in two taps.',
    m3=[('Online bookings a week', 0, 45), ('Hours on the phone a week', 10, 2)],
    domain='glowstudio-esch.lu',
    m4_list=['New logo on sign and billboard', 'Google Business Profile', 'Reels every week'],
    rewards=['New brand', 'Online booking', 'Page one on Google', 'Full chairs']),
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

# ---------------------------------------------------------------- helpers
def scene(sl, name): return picture(sl, os.path.join(SC, name + '.jpg'), 0, 0, W, H)

def shade_left(sl, strength=88, reach=62):
    gradient(sl, 0, 0, W, H, [(0, INK, strength), (reach * 0.55, INK, strength * 0.75), (reach, INK, 0), (100, INK, 0)])

def shade_bottom(sl, strength=85):
    gradient(sl, 0, H * 0.45, W, H * 0.55, [(0, INK, 0), (100, INK, strength)], angle=90)

def tag(sl, x, y, label, color=GREEN, fg=INK, size=13):
    w = 0.3 + len(label) * size * 0.0095
    rect(sl, x, y, w, 0.34, color)
    text(sl, x, y + 0.03, w, 0.34, label, size=size, font=HUD, bold=True, color=fg, align=CENTER,
         anchor=MIDDLE, shadow=False)
    return w

def brand(sl):
    image(sl, LOGO, 0.45, 0.36, 0.42, 0.42)
    text(sl, 0.95, 0.38, 3, 0.4, 'BELVAL DIGITAL', size=15, font=BODY, bold=True, anchor=MIDDLE)

def stars(sl, n, total=5, label='VISIBILITY'):
    x = W - 0.45 - 3.3
    text(sl, x, 0.34, 3.3, 0.3, label, size=12, font=HUD, bold=True, color='DDDDDD', align=RIGHT)
    text(sl, x, 0.56, 3.3, 0.5, [[('★' * n, {'color': GOLD}), ('★' * (total - n), {'color': '555555'})]],
         size=26, font='Arial Unicode MS', align=RIGHT)

def counter(sl, i, n):
    text(sl, W - 1.6, H - 0.55, 1.15, 0.3, f'{i:02d} / {n:02d}', size=12, font=HUD, bold=True, color='BBBBBB',
         align=RIGHT)

def title(sl, x, y, w, t, size=60, color=WHITE, align=LEFT):
    h = size / 72 * 1.12 * (t.count('\n') + 1)
    return text(sl, x, y, w, h, t.split('\n'), size=size, font=HEAD, color=color, line=0.92, align=align)

def bar(sl, x, y, w, value, total=5, color=GREEN, seg_h=0.2):
    gap = 0.06; sw = (w - gap * (total - 1)) / total
    for i in range(total):
        rect(sl, x + i * (sw + gap), y, sw, seg_h, color if i < value else 'FFFFFF', None if i < value else 18)

def checks(sl, x, y, w, items, mark='✓', color=GREEN, size=16):
    text(sl, x, y, w, 0.5 * len(items), [[(mark + '  ', {'color': color, 'bold': True}), (t, {})] for t in items],
         size=size, spacing=6, bold=True)

def notes(sl, t): sl.pp.notes_slide.notes_text_frame.text = t

# ---------------------------------------------------------------- slides
def s_title(prs, p):
    sl = Slide(prs); scene(sl, 'title')
    gradient(sl, 0, 0, W, H, [(0, INK, 70), (45, INK, 25), (70, INK, 0), (100, INK, 0)])
    gradient(sl, 0, H * 0.6, W, H * 0.4, [(0, INK, 0), (100, INK, 70)], angle=90)
    image(sl, LOGO, 0.8, 0.75, 1.15, 1.15)
    title(sl, 0.8, 2.05, 8, 'BELVAL\nDIGITAL', size=100)
    text(sl, 0.85, 5.2, 7, 0.5, 'Your business online.', size=26, bold=True)
    text(sl, 0.85, 5.72, 7, 0.4, 'A digital agency in Technoport, Belval. Luxembourg.', size=16, color='DDDDDD')
    rect(sl, 0.85, 6.4, 3.1, 0.55, WHITE, 92, shape=ROUND, radius=0.5)
    text(sl, 0.85, 6.43, 3.1, 0.55, '▶  PRESS START', size=18, font=HUD, bold=True, color=INK, align=CENTER,
         anchor=MIDDLE, shadow=False)
    notes(sl, 'Welcome to Belval. This is not a normal agency deck. It is a game, and your business is the main character.')
    return sl

def s_problem(prs, p):
    sl = Slide(prs); scene(sl, 'problems'); shade_left(sl, 92, 75); brand(sl)
    tag(sl, 0.8, 1.2, 'CHAPTER 1', PINK, WHITE)
    title(sl, 0.8, 1.7, 8, 'THE CITY HAS\nA PROBLEM', size=64)
    cards = [('17%', 'of small businesses still have no website.', 'Clutch, 2025'),
             ('80%', 'of people search online for local businesses every week.', 'SOCi, 2024'),
             ('€€€', 'Big agencies are made for big budgets. Owners have no time to learn tech.', 'What we hear in Belval')]
    for i, (n, t, src) in enumerate(cards):
        y = 3.75 + i * 1.12; c = [PINK, ORANGE, VIOLET][i]
        rect(sl, 0.8, y, 6.6, 0.98, INK, 55, line='FFFFFF', lw=0.75)
        rect(sl, 0.8, y, 0.09, 0.98, c)
        text(sl, 1.08, y, 1.55, 0.98, n, size=38, font=HEAD, color=c, anchor=MIDDLE)
        text(sl, 2.65, y + 0.14, 4.6, 0.6, t, size=15, bold=True)
        text(sl, 2.65, y + 0.68, 4.6, 0.25, src, size=10, color='AAAAAA', shadow=False)
    notes(sl, 'Old websites, no websites, no time and no tech skills. Agencies quote prices made for big companies. Small businesses get lost.')
    return sl

def s_select(prs, p):
    sl = Slide(prs); picture(sl, os.path.join(SC, 'title.jpg'), 0, 0, W, H)
    rect(sl, 0, 0, W, H, INK, 80); brand(sl)
    title(sl, 0, 0.95, W, 'CHOOSE YOUR CHARACTER', size=48, align=CENTER)
    cw, chh, gap = 2.7, 4.05, 0.32
    x0 = (W - 4 * cw - 3 * gap) / 2
    for i, k in enumerate(ORDER):
        q = PERSONAS[k]; x = x0 + i * (cw + gap); y = 2.05; sel = q is p
        picture(sl, os.path.join(SC, q['key'] + '-portrait.jpg'), x, y, cw, chh)
        if not sel: rect(sl, x, y, cw, chh, INK, 62)
        gradient(sl, x, y + chh * 0.55, cw, chh * 0.45, [(0, INK, 0), (100, INK, 92)], angle=90)
        rect(sl, x, y, cw, chh, None, line=GREEN if sel else '666666', lw=4 if sel else 1)
        text(sl, x + 0.18, y + chh - 0.85, cw - 0.3, 0.4, q['select_label'].upper(), size=20, font=HEAD,
             color=WHITE if sel else 'AAAAAA')
        text(sl, x + 0.18, y + chh - 0.45, cw - 0.3, 0.3, q['name'], size=13, color='DDDDDD' if sel else '888888')
        if sel:
            tag(sl, x + 0.18, y + 0.18, 'PLAYER 1', GREEN, INK, 12)
            text(sl, x, y + chh + 0.14, cw, 0.4, '▲ SELECTED', size=16, font=HUD, bold=True, color=GREEN, align=CENTER)
    notes(sl, 'Every business is different. Today we play as ' + p['name'] + '.')
    return sl

def s_profile(prs, p):
    sl = Slide(prs); scene(sl, p['key'] + '-before'); shade_left(sl, 94, 70)
    brand(sl); stars(sl, 1)
    tag(sl, 0.8, 1.15, 'CHARACTER PROFILE', p['color'], INK)
    title(sl, 0.8, 1.6, 7, p['name'].upper(), size=56)
    text(sl, 0.82, 2.55, 7, 0.4, p['role'], size=18, bold=True, color=p['color'])
    y = 3.15
    for lab, v in p['stats']:
        text(sl, 0.82, y, 1.7, 0.3, lab.upper(), size=13, font=HUD, bold=True, color='DDDDDD')
        bar(sl, 2.55, y + 0.03, 2.0, v, color=GREEN if v >= 4 else ORANGE if v >= 2 else PINK)
        y += 0.36
    for i, (lab, v) in enumerate(p['facts']):
        x = 4.9; yy = 3.1 + i * 0.56
        text(sl, x, yy, 2.4, 0.25, lab.upper(), size=11, font=HUD, bold=True, color='AAAAAA')
        text(sl, x, yy + 0.2, 2.8, 0.3, v, size=15, bold=True)
    text(sl, 0.82, 4.4, 6.6, 0.3, 'PROBLEMS', size=13, font=HUD, bold=True, color=PINK)
    checks(sl, 0.82, 4.72, 6.6, p['problems'], '✕', PINK, 15)
    text(sl, 0.82, 6.6, 6.8, 0.4, p['quote'], size=16, bold=True, color=GOLD)
    notes(sl, 'Meet ' + p['name'] + '. ' + ' '.join(p['problems']))
    return sl

def s_loadout(prs, p):
    sl = Slide(prs); picture(sl, os.path.join(SC, 'office.jpg'), 0, 0, W, H); rect(sl, 0, 0, W, H, INK, 84)
    picture(sl, os.path.join(SC, p['key'] + '-portrait.jpg'), W - 4.6, 0, 4.6, H)
    gradient(sl, W - 4.6, 0, 1.6, H, [(0, INK, 100), (100, INK, 0)])
    brand(sl); stars(sl, 1)
    tag(sl, 0.8, 1.15, 'CHAPTER 2', GREEN, INK)
    title(sl, 0.8, 1.6, 8, 'THE LOADOUT', size=56)
    text(sl, 0.82, 2.5, 8, 0.4, [[('Ready package: ', {'color': 'CCCCCC'}), (p['package'], {'color': GREEN, 'bold': True}),
                                  ('  ' + p['package_note'], {'color': 'CCCCCC'})]], size=17)
    cw, ch = 2.6, 1.25
    for i, (ic, t, who) in enumerate(p['loadout']):
        x = 0.8 + (i % 3) * (cw + 0.15); y = 3.15 + (i // 3) * (ch + 0.15)
        rect(sl, x, y, cw, ch, '17151F', 92, line='3A3650', lw=1)
        rect(sl, x, y, cw, 0.06, [GREEN, VIOLET, BLUE, PINK, ORANGE, GOLD][i])
        icon(sl, ic, x + 0.17, y + 0.22, 0.42)
        text(sl, x + 0.75, y + 0.2, cw - 0.85, 0.65, t, size=14, bold=True, shadow=False)
        text(sl, x + 0.75, y + 0.86, cw - 0.85, 0.3, 'by ' + who, size=11, color='AAAAAA', shadow=False)
    text(sl, 0.82, 6.2, 8.2, 0.5, [[('✓ ', {'color': GREEN}), ('Fits the budget: ' + p['facts'][0][1], {}),
                                     ('      ✓ ', {'color': GREEN}), ('Website live in about one week', {})]],
         size=15, bold=True)
    notes(sl, 'Here is what ' + p['name'] + ' gets. One package, one team, one contact. Photos by our photographer Jean-Paul Kieffer, 30+ years of experience.')
    return sl

def s_office(prs, p):
    sl = Slide(prs); scene(sl, 'office'); shade_bottom(sl, 92); brand(sl)
    tag(sl, 0.8, 5.0, 'CHAPTER 3', VIOLET, WHITE)
    title(sl, 0.8, 5.45, 11, 'MEET YOUR CREW', size=60)
    text(sl, 0.82, 6.5, 11, 0.4, 'Technoport, Belval. Four people, one team, one contact for you.', size=18, bold=True)
    notes(sl, 'Our office is in Technoport, right next to the blast furnaces. This is the crew that will do the job.')
    return sl

def s_crew(prs, p):
    sl = Slide(prs); picture(sl, os.path.join(SC, 'office.jpg'), 0, 0, W, H); rect(sl, 0, 0, W, H, INK, 86); brand(sl)
    title(sl, 0.8, 1.0, 11, 'THE CREW', size=48)
    cw, chh, gap = 2.85, 3.3, 0.2
    for i, (k, n, role, ab, col) in enumerate(CREW):
        x = 0.8 + i * (cw + gap); y = 1.95
        picture(sl, os.path.join(SC, 'crew-' + k + '.jpg'), x, y, cw, chh)
        gradient(sl, x, y + chh * 0.6, cw, chh * 0.4, [(0, INK, 0), (100, INK, 85)], angle=90)
        rect(sl, x, y, cw, chh, None, line=col, lw=2.5)
        text(sl, x + 0.15, y + chh - 0.6, cw - 0.3, 0.45, n.upper(), size=26, font=HEAD)
        text(sl, x, y + chh + 0.17, cw, 0.3, role.upper(), size=14, font=HUD, bold=True, color=col)
        text(sl, x, y + chh + 0.5, cw, 1.0, ab, size=13, color='DDDDDD', shadow=False)
    notes(sl, 'Ekaterina designs the website. Denis creates the logo and brand. Dan sets up domain and hosting. Ashton brings people through Google and ads.')
    return sl

def s_mission(prs, p, n, name, bg, body, star):
    sl = Slide(prs); scene(sl, bg); shade_left(sl, 93, 70)
    brand(sl); stars(sl, star)
    tag(sl, 0.8, 1.15, f'MISSION {n} / 4', GREEN, INK)
    title(sl, 0.8, 1.6, 6.6, name, size=54)
    text(sl, 0.82, 3.4, 5.6, 1.0, body, size=17, bold=True)
    return sl

def s_m1(prs, p):
    sl = s_mission(prs, p, 1, 'BUILD THE\nWEBSITE', p['key'] + '-laptop', p['m1'], 2)
    checks(sl, 0.82, 4.65, 5.6, p['m1_list'])
    text(sl, 0.82, 6.4, 6, 0.4, 'TARGET: ABOUT ONE WEEK', size=18, font=HUD, bold=True, color=GOLD)
    notes(sl, 'Zoom into the laptop: this is the first sketch of the new website.')
    return sl

def s_m2(prs, p):
    sl = s_mission(prs, p, 2, 'GET FOUND\nON GOOGLE', p['key'] + '-google',
                   'Ashton sets up SEO, Google Business Profile and Google Ads. People search, and find you first.', 3)
    x, y, w = 0.8, 4.6, 6.0
    rect(sl, x, y, w, 2.25, WHITE, shape=ROUND, radius=0.06)
    rect(sl, x + 0.25, y + 0.22, w - 0.5, 0.46, 'F1F3F4', line='DADCE0', lw=0.75, shape=ROUND, radius=0.5)
    icon(sl, '🔍', x + 0.42, y + 0.3, 0.26)
    text(sl, x + 0.85, y + 0.22, w - 1.2, 0.46, p['query'], size=14, color='202124', anchor=MIDDLE, shadow=False)
    rect(sl, x + 0.25, y + 0.92, 0.46, 0.46, GREEN, shape=OVAL)
    text(sl, x + 0.25, y + 0.95, 0.46, 0.46, '#1', size=14, font=HUD, bold=True, color=INK, align=CENTER,
         anchor=MIDDLE, shadow=False)
    text(sl, x + 0.9, y + 0.86, w - 1.1, 0.25, p['domain'], size=11, color='4D5156', shadow=False)
    text(sl, x + 0.9, y + 1.1, w - 1.1, 0.35, p['result_title'], size=13, color='1A0DAB', bold=True, shadow=False)
    text(sl, x + 0.9, y + 1.5, w - 1.1, 0.6, p['result_text'], size=12, color='4D5156', shadow=False)
    notes(sl, 'Someone searches "' + p['query'] + '". ' + p['name'] + ' is the first result.')
    return sl

def s_m3(prs, p):
    sl = s_mission(prs, p, 3, 'FILL THE\nCALENDAR', p['key'] + '-growth',
                   'New photos, a clear site and ads bring new people every week.', 4)
    y = 4.3
    for lab, a, b in p['m3']:
        text(sl, 0.82, y, 6, 0.3, lab.upper(), size=14, font=HUD, bold=True, color='DDDDDD')
        mx = max(a, b) or 1
        rect(sl, 0.82, y + 0.36, 5.4, 0.26, 'FFFFFF', 15)
        rect(sl, 0.82, y + 0.36, max(0.04, 5.4 * a / mx), 0.26, '9A9A9A')
        text(sl, 6.35, y + 0.33, 1.3, 0.35, f'{a:,}', size=16, font=HUD, bold=True, color='BBBBBB')
        rect(sl, 0.82, y + 0.7, 5.4, 0.26, 'FFFFFF', 15)
        rect(sl, 0.82, y + 0.7, max(0.04, 5.4 * b / mx), 0.26, GREEN)
        text(sl, 6.35, y + 0.67, 1.3, 0.35, f'{b:,}', size=16, font=HUD, bold=True, color=GREEN)
        y += 1.15
    text(sl, 0.82, 6.75, 6.5, 0.3, 'Grey: before.  Green: example goal after six months.', size=11, color='BBBBBB')
    notes(sl, 'These are example goals we plan together, not promises. We track them with analytics.')
    return sl

def s_m4(prs, p):
    sl = s_mission(prs, p, 4, 'OWN THE\nCITY', p['key'] + '-brand',
                   'Denis gives the brand one look everywhere. Dan connects a short, clear domain.', 5)
    rect(sl, 0.8, 4.45, 6.2, 0.9, INK, 55, line=GREEN, lw=2, shape=ROUND, radius=0.2)
    icon(sl, '🌐', 1.1, 4.67, 0.44)
    text(sl, 1.75, 4.45, 5.1, 0.9, p['domain'], size=26, font=BODY, bold=True, anchor=MIDDLE)
    checks(sl, 0.82, 5.6, 6, p['m4_list'])
    notes(sl, 'Now the brand is on the street, on the phone and in Google. And the domain is easy to remember.')
    return sl

def s_complete(prs, p):
    sl = Slide(prs); scene(sl, p['key'] + '-happy'); shade_left(sl, 88, 60)
    brand(sl); stars(sl, 5)
    title(sl, 0.8, 1.1, 7, 'MISSION\nCOMPLETE', size=72, color=GOLD)
    text(sl, 0.82, 3.6, 6, 0.4, p['name'] + ' is online. And happy.', size=20, bold=True)
    y = 4.3
    for r in p['rewards']:
        text(sl, 0.82, y, 6, 0.42, [[('+  ', {'color': GREEN}), (r.upper(), {})]], size=22, font=HUD, bold=True)
        y += 0.46
    text(sl, 0.82, 6.25, 6, 0.4, 'REPUTATION  +100', size=24, font=HUD, bold=True, color=GOLD)
    notes(sl, 'Ready-made package, one team, one week for the website. ' + p['name'] + ' now gets clients online.')
    return sl

def s_why(prs, p):
    sl = Slide(prs); scene(sl, 'strengths'); shade_left(sl, 90, 72); brand(sl)
    tag(sl, 0.8, 1.15, 'WHY BELVAL DIGITAL', GREEN, INK)
    title(sl, 0.8, 1.6, 8, 'OUR POWER-UPS', size=56)
    items = [('FAST', 'A standard website in about one week.', GREEN),
             ('CREATIVE', 'Brand, photo and video by one team, in our own studio.', VIOLET),
             ('VISIBLE', 'Google, Google Maps, AI search, social ads and local press.', PINK),
             ('READY', 'Four ready packages. Clear price and date before we start.', ORANGE)]
    for i, (h, t, c) in enumerate(items):
        y = 2.85 + i * 1.0
        rect(sl, 0.8, y, 0.12, 0.8, c)
        text(sl, 1.1, y - 0.04, 3, 0.5, h, size=30, font=HEAD, color=c)
        text(sl, 1.1, y + 0.45, 7.2, 0.4, t, size=15, bold=True)
    notes(sl, 'Fast, creative, visible. And ready-made packages, so you know the price and the date up front.')
    return sl

def s_end(prs, p):
    sl = Slide(prs); scene(sl, 'title')
    rect(sl, 0, 0, W, H, INK, 55)
    image(sl, LOGO, W / 2 - 0.55, 0.9, 1.1, 1.1)
    title(sl, 0, 2.15, W, 'YOUR MISSION\nSTARTS NOW', size=72, align=CENTER)
    bw = 4.2
    rect(sl, (W - bw) / 2, 4.45, bw, 0.7, GREEN, shape=ROUND, radius=0.5)
    text(sl, (W - bw) / 2, 4.48, bw, 0.7, '▶  BOOK A DISCOVERY CALL', size=20, font=HUD, bold=True, color=INK,
         align=CENTER, anchor=MIDDLE, shadow=False)
    text(sl, 0, 5.45, W, 0.4, 'belval-digital.vercel.app', size=20, bold=True, align=CENTER)
    text(sl, 0, 5.95, W, 0.4, 'Technoport, 9 avenue des Hauts-Fourneaux, L-4362 Esch-sur-Alzette', size=15,
         color='DDDDDD', align=CENTER)
    notes(sl, 'Tell us what you need. We send a clear scope, price and date.')
    return sl

SLIDES = [s_title, s_problem, s_select, s_profile, s_loadout, s_office, s_crew, s_m1, s_m2, s_m3, s_m4, s_complete, s_why, s_end]

def build(k, preview=None):
    p = PERSONAS[k]
    prs = Presentation(); prs.slide_width = Inches(W); prs.slide_height = Inches(H)
    slides = [f(prs, p) for f in SLIDES]
    for i, sl in enumerate(slides, 1):
        if i > 1: counter(sl, i, len(slides))
    base = os.path.join(OUT, f'belval-digital-{k}')
    prs.save(base + '.pptx')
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
    make_logo(LOGO)
    for k in which:
        print('built', os.path.relpath(build(k, preview), HERE) + '.pptx / .pdf')
