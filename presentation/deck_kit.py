"""Drawing kit: every call draws the same thing twice, into a python-pptx slide and into a Pillow image.

The pptx is the editable deck. The Pillow images become the PDF, so the PDF needs no PowerPoint or Keynote.
Units are inches, font sizes are points, colours are hex strings, alpha is opacity in percent.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

W, H = 13.333, 7.5
DPI = 150
PW, PH = round(W * DPI), round(H * DPI)
LEFT, CENTER, RIGHT = PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT
TOP, MIDDLE = MSO_ANCHOR.TOP, MSO_ANCHOR.MIDDLE
RECT, ROUND, OVAL = MSO_SHAPE.RECTANGLE, MSO_SHAPE.ROUNDED_RECTANGLE, MSO_SHAPE.OVAL

SUP = '/System/Library/Fonts/Supplemental/'
MAN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'Manrope-')
FONT_FILES = {
    ('Manrope Medium', False): (MAN + 'Medium.ttf', 0), ('Manrope Medium', True): (MAN + 'Bold.ttf', 0),
    ('Manrope SemiBold', False): (MAN + 'SemiBold.ttf', 0), ('Manrope SemiBold', True): (MAN + 'Bold.ttf', 0),
    ('Manrope', False): (MAN + 'Medium.ttf', 0), ('Manrope', True): (MAN + 'Bold.ttf', 0),
    ('Manrope ExtraBold', False): (MAN + 'ExtraBold.ttf', 0), ('Manrope ExtraBold', True): (MAN + 'ExtraBold.ttf', 0),
    ('Impact', False): (SUP + 'Impact.ttf', 0), ('Impact', True): (SUP + 'Impact.ttf', 0),
    ('DIN Condensed', False): (SUP + 'DIN Condensed Bold.ttf', 0), ('DIN Condensed', True): (SUP + 'DIN Condensed Bold.ttf', 0),
    ('Avenir Next', False): ('/System/Library/Fonts/Avenir Next.ttc', 5),   # Medium
    ('Avenir Next', True): ('/System/Library/Fonts/Avenir Next.ttc', 0),    # Bold
    ('Arial', False): (SUP + 'Arial.ttf', 0), ('Arial', True): (SUP + 'Arial Bold.ttf', 0),
    ('Arial Unicode MS', False): (SUP + 'Arial Unicode.ttf', 0), ('Arial Unicode MS', True): (SUP + 'Arial Unicode.ttf', 0),
}
SYMBOLS = set('★✓✕▶▲→')
EMOJI = '/System/Library/Fonts/Apple Color Emoji.ttc'
_fc = {}

def _font(name, bold, px):
    k = (name, bold, px)
    if k not in _fc:
        f, i = FONT_FILES.get((name, bold), FONT_FILES[('Avenir Next', bold)])
        _fc[k] = ImageFont.truetype(f, px, index=i)
    return _fc[k]

def px(v): return round(v * DPI)
def ptpx(pt): return pt * DPI / 72
def rgb(h): return RGBColor.from_string(h)
def rgba(h, alpha=100): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (round(255 * alpha / 100),)


class Slide:
    def __init__(self, prs, bg='0B0A12'):
        self.pp = prs.slides.add_slide(prs.slide_layouts[6])
        self.im = Image.new('RGBA', (PW, PH), rgba(bg))

    def layer(self, img, x, y):
        self.im.alpha_composite(img, (px(x), px(y)))


def _clear_fill(spPr):
    for tag in ('a:solidFill', 'a:noFill', 'a:gradFill'):
        for e in spPr.findall(qn(tag)): spPr.remove(e)


def rect(s, x, y, w, h, color='000000', alpha=None, line=None, lw=1.5, shape=RECT, radius=None, r=None, line_alpha=None):
    if r is not None: shape = ROUND
    sp = s.pp.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if color is None: sp.fill.background()
    else:
        sp.fill.solid(); sp.fill.fore_color.rgb = rgb(color)
        if alpha is not None:
            clr = sp.fill._xPr.find(qn('a:solidFill'))[0]
            etree.SubElement(clr, qn('a:alpha')).set('val', str(int(alpha * 1000)))
    if line:
        sp.line.color.rgb = rgb(line); sp.line.width = Pt(lw)
        if line_alpha is not None:
            clr = sp.line._ln.find(qn('a:solidFill'))[0]
            etree.SubElement(clr, qn('a:alpha')).set('val', str(int(line_alpha * 1000)))
    else: sp.line.fill.background()
    if r is not None: shape, radius = shape, min(0.5, r / min(w, h))   # r: corner radius in inches
    if shape == ROUND and radius is not None: sp.adjustments[0] = radius
    sp.shadow.inherit = False
    # pixels
    bw, bh = max(1, px(w)), max(1, px(h))
    if shape == RECT and not line:
        img = Image.new('RGBA', (bw, bh), rgba(color, 100 if alpha is None else alpha) if color is not None else (0, 0, 0, 0))
    else:   # drawn 4x larger and scaled down, so round corners and outlines are smooth, not stepped
        k = 4; img = Image.new('RGBA', (bw * k, bh * k), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        fill = None if color is None else rgba(color, 100 if alpha is None else alpha)
        out = rgba(line, 100 if line_alpha is None else line_alpha) if line else None
        lwp = max(1, round(ptpx(lw) * k)) if line else 0
        box = [0, 0, bw * k - 1, bh * k - 1]
        if shape == OVAL: d.ellipse(box, fill=fill, outline=out, width=lwp)
        elif shape == ROUND: d.rounded_rectangle(box, radius=round((radius if radius is not None else 0.16667) * min(bw, bh) * k), fill=fill, outline=out, width=lwp)
        else: d.rectangle(box, fill=fill, outline=out, width=lwp)
        img = img.resize((bw, bh), Image.LANCZOS)
    s.layer(img, x, y)
    return sp


def gradient(s, x, y, w, h, stops, angle=0):
    """stops: [(position 0-100, colour, opacity 0-100)]. angle 0 = left to right, 90 = top to bottom."""
    sp = rect(s, x, y, w, h, '000000', 0)
    spPr = sp._element.spPr; _clear_fill(spPr)
    g = etree.Element(qn('a:gradFill')); g.set('rotWithShape', '1')
    gl = etree.SubElement(g, qn('a:gsLst'))
    for pos, col, al in stops:
        gs = etree.SubElement(gl, qn('a:gs')); gs.set('pos', str(int(pos * 1000)))
        c = etree.SubElement(gs, qn('a:srgbClr')); c.set('val', col)
        etree.SubElement(c, qn('a:alpha')).set('val', str(int(al * 1000)))
    lin = etree.SubElement(g, qn('a:lin')); lin.set('ang', str(int(angle * 60000))); lin.set('scaled', '0')
    spPr.insert(1, g)
    # pixels: a strip along the axis, stretched to the box
    n = px(w) if angle == 0 else px(h)
    strip = Image.new('RGBA', (n, 1))
    for i in range(n):
        t = i / max(1, n - 1) * 100
        for (p0, c0, a0), (p1, c1, a1) in zip(stops, stops[1:]):
            if p0 <= t <= p1:
                f = 0 if p1 == p0 else (t - p0) / (p1 - p0)
                ca, cb = rgba(c0, a0), rgba(c1, a1)
                strip.putpixel((i, 0), tuple(round(ca[k] + (cb[k] - ca[k]) * f) for k in range(4)))
                break
        else:
            strip.putpixel((i, 0), rgba(stops[-1][1], stops[-1][2]) if t > stops[-1][0] else rgba(stops[0][1], stops[0][2]))
    if angle == 0: img = strip.resize((px(w), px(h)))
    else: img = strip.transpose(Image.Transpose.ROTATE_270).transpose(Image.Transpose.FLIP_LEFT_RIGHT).resize((px(w), px(h)))
    s.layer(img, x, y)
    return sp


def picture(s, path, x, y, w, h, radius=None):
    """Covers the box with the image (centre crop, a little higher than centre for tall images).
    radius: corner radius in inches."""
    im = Image.open(path).convert('RGBA'); iw, ih = im.size
    p = s.pp.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        geom = p._element.spPr.find(qn('a:prstGeom')); geom.set('prst', 'roundRect')
        av = geom.find(qn('a:avLst'))
        if av is None: av = etree.SubElement(geom, qn('a:avLst'))
        gd = etree.SubElement(av, qn('a:gd')); gd.set('name', 'adj'); gd.set('fmla', f'val {int(radius / min(w, h) * 100000)}')
    box, ratio = w / h, iw / ih
    cl = cr = ct = cb = 0
    if ratio > box: cl = cr = (1 - box / ratio) / 2
    else:
        c = 1 - ratio / box; ct, cb = c * 0.2, c * 0.8
    p.crop_left, p.crop_right, p.crop_top, p.crop_bottom = cl, cr, ct, cb
    crop = im.crop((round(iw * cl), round(ih * ct), round(iw * (1 - cr)), round(ih * (1 - cb))))
    img = crop.resize((px(w), px(h)), Image.LANCZOS)
    if radius:
        k = 4; m = Image.new('L', (img.size[0] * k, img.size[1] * k), 0)   # smooth corners: drawn 4x, scaled down
        ImageDraw.Draw(m).rounded_rectangle([0, 0, m.size[0] - 1, m.size[1] - 1], radius=px(radius) * k, fill=255)
        img.putalpha(m.resize(img.size, Image.LANCZOS))
    s.layer(img, x, y)
    return p


def image(s, path, x, y, w, h):
    s.pp.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))
    s.layer(Image.open(path).convert('RGBA').resize((px(w), px(h)), Image.LANCZOS), x, y)


_emo = {}
def icon(s, ch, x, y, size):
    """An emoji, size in inches."""
    tb = s.pp.shapes.add_textbox(Inches(x), Inches(y), Inches(size * 1.3), Inches(size * 1.3))
    tf = tb.text_frame
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, m, 0)
    r = tf.paragraphs[0].add_run(); r.text = ch; r.font.size = Pt(size * 72 * 0.8); r.font.name = 'Apple Color Emoji'
    if ch not in _emo:
        f = ImageFont.truetype(EMOJI, 160)
        im = Image.new('RGBA', (200, 200), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((100, 100), ch, font=f, embedded_color=True, anchor='mm')
        _emo[ch] = im.crop(im.getbbox())
    e = _emo[ch]; sz = px(size)
    k = sz / max(e.size)
    s.layer(e.resize((max(1, round(e.size[0] * k)), max(1, round(e.size[1] * k))), Image.LANCZOS), x, y + 0.04)


def _shadow_xml(r):
    rPr = r._r.get_or_add_rPr()
    eff = etree.Element(qn('a:effectLst'))
    sh = etree.SubElement(eff, qn('a:outerShdw'))
    sh.set('blurRad', '228600'); sh.set('dist', '0'); sh.set('dir', '0'); sh.set('algn', 'ctr')   # soft halo, no drop
    c = etree.SubElement(sh, qn('a:srgbClr')); c.set('val', '000000')
    etree.SubElement(c, qn('a:alpha')).set('val', '15000')
    fill = rPr.find(qn('a:solidFill'))
    if fill is not None: fill.addnext(eff)
    else: rPr.insert(0, eff)


def text(s, x, y, w, h, runs, size=18, color='FFFFFF', font='Avenir Next', bold=False, align=LEFT,
         anchor=TOP, shadow=True, spacing=None, line=None, track=0):
    """track: letter spacing in em. runs: a string, or a list of paragraphs; a paragraph is a string or a list of (text, overrides)."""
    paras = runs if isinstance(runs, list) else [runs]
    paras = [[(p, {})] if isinstance(p, str) else p for p in paras]
    tb = s.pp.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, m, 0)
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        if line: para.line_spacing = line
        if spacing is not None: para.space_after = Pt(spacing)
        for t, o in p:
            r = para.add_run(); r.text = t
            f = r.font; f.size = Pt(o.get('size', size)); f.name = o.get('font', font)
            f.bold = o.get('bold', bold) or o.get('font', font) == 'Manrope'; f.color.rgb = rgb(o.get('color', color))
            tr = o.get('track', track)
            if tr: r._r.get_or_add_rPr().set('spc', str(int(tr * o.get('size', size) * 100)))
            if o.get('shadow', shadow): _shadow_xml(r)
    _draw_text(s, x, y, w, h, paras, size, color, font, bold, align, anchor, shadow, spacing, line, track)
    return tb


def _draw_text(s, x, y, w, h, paras, size, color, font, bold, align, anchor, shadow, spacing, line, track=0):
    bw = px(w); lm = line or 1.0
    lines = []   # (pieces[(text, font, colour, width)], line_height, ascent, para_end)
    for p in paras:
        toks = []
        for t, o in p:
            sz = round(ptpx(o.get('size', size))); fn = o.get('font', font); b = o.get('bold', bold) or fn == 'Manrope'
            col = o.get('color', color); tr = o.get('track', track) * sz
            for part in _split_words(t):
                toks.append((part, fn, b, sz, col, tr))
        cur, cw = [], 0
        def flush(end):
            nonlocal cur, cw
            while cur and cur[-1][0].isspace(): cur.pop()
            hmax = max([c[3] for c in cur] or [round(ptpx(size))])
            lines.append((cur, hmax * 1.2 * lm, hmax, end)); cur, cw = [], 0
        for tok in toks:
            tw = _measure(tok)
            if cw + tw > bw and cur and not tok[0].isspace():
                flush(False)
            if not cur and tok[0].isspace(): continue
            cur.append(tok); cw += tw
        flush(True)
    sp = ptpx(spacing or 0)
    total = sum(l[1] + (sp if l[3] else 0) for l in lines)
    pad = 40
    lay = Image.new('RGBA', (bw + 2 * pad, int(max(px(h), total) + 2 * pad)), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ty = pad + ((px(h) - total) / 2 if anchor == MIDDLE else 0)
    for pieces, lh, hmax, end in lines:
        lw = sum(_measure(t) for t in pieces)
        tx = pad + (bw - lw if align == RIGHT else (bw - lw) / 2 if align == CENTER else 0)
        base = ty + lh * 0.5 + hmax * 0.36
        for t in pieces:
            f = _pick(t)
            if t[5]:
                for ch in t[0]:
                    d.text((tx, base), ch, font=f, fill=rgba(t[4]), anchor='ls'); tx += f.getlength(ch) + t[5]
            else:
                d.text((tx, base), t[0], font=f, fill=rgba(t[4]), anchor='ls'); tx += _measure(t)
        ty += lh + (sp if end else 0)
    if shadow:
        # a wide, faint halo for legibility on photos, not a visible drop shadow
        a = lay.getchannel('A').filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(16)).point(lambda v: v * 0.18)
        sh = Image.new('RGBA', lay.size, (0, 0, 0, 0)); sh.putalpha(a)
        base = Image.new('RGBA', lay.size, (0, 0, 0, 0)); base.alpha_composite(sh); base.alpha_composite(lay)
        lay = base
    s.im.alpha_composite(lay, (px(x) - pad, px(y) - pad)) if px(x) >= pad and px(y) >= pad else _paste_clip(s, lay, px(x) - pad, px(y) - pad)


def _paste_clip(s, lay, X, Y):
    cx, cy = max(0, -X), max(0, -Y)
    s.im.alpha_composite(lay.crop((cx, cy, lay.size[0], lay.size[1])), (X + cx, Y + cy))


def _split_words(t):
    out, cur = [], ''
    for ch in t:
        if ch == ' ':
            if cur: out.append(cur); cur = ''
            out.append(' ')
        elif ch in SYMBOLS:
            if cur: out.append(cur); cur = ''
            out.append(ch)
        else: cur += ch
    if cur: out.append(cur)
    return out


def _pick(tok):
    t, fn, b, sz = tok[:4]
    if t and t[0] in SYMBOLS: return _font('Arial Unicode MS', False, sz)
    return _font(fn, b, sz)


def _measure(tok): return _pick(tok).getlength(tok[0]) + tok[5] * len(tok[0])
