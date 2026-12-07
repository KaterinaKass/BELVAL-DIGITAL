"""Embed the deck's fonts into a .pptx, so it looks the same on a computer without Manrope installed.

PowerPoint keeps embedded fonts as ppt/fonts/*.fntdata parts: Embedded OpenType (EOT), listed in presentation.xml
under <p:embeddedFontLst>. We write uncompressed EOT version 0x00020001 around the full TTF (no subsetting,
so the text stays editable with every letter). Manrope is under the SIL Open Font License, which allows embedding.
Keynote and some viewers ignore embedded fonts; PowerPoint (Windows and Mac) uses them.

Usage:  .venv/bin/python embed_fonts.py out/belval-digital-*.pptx
"""
import os, re, struct, sys, zipfile, shutil, tempfile
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
# typeface name used in the slides -> {style: ttf}. 'Manrope' is only ever used with b="1" (bold).
EMBED = {'Manrope ExtraBold': {'regular': 'Manrope-ExtraBold.ttf'},
         'Manrope SemiBold': {'regular': 'Manrope-SemiBold.ttf'},
         'Manrope Medium': {'regular': 'Manrope-Medium.ttf'},
         'Manrope': {'regular': 'Manrope-Bold.ttf', 'bold': 'Manrope-Bold.ttf'}}
REL_FONT = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/font'


def eot(path):
    """TTF -> EOT (version 0x00020001, no compression, no XOR), as PowerPoint's .fntdata."""
    data = open(path, 'rb').read()
    f = TTFont(path)
    os2, name = f['OS/2'], f['name']

    def s(i):
        b = (name.getDebugName(i) or '').encode('utf-16-le')
        return struct.pack('<H', len(b)) + b

    p = os2.panose
    panose = bytes([p.bFamilyType, p.bSerifStyle, p.bWeight, p.bProportion, p.bContrast, p.bStrokeVariation,
                    p.bArmStyle, p.bLetterForm, p.bMidline, p.bXHeight])
    body = (struct.pack('<II', 0x00020001, 0) + panose +
            struct.pack('<BBIHH', 1, 1 if os2.fsSelection & 1 else 0, os2.usWeightClass, os2.fsType, 0x504C) +
            struct.pack('<4I', os2.ulUnicodeRange1, os2.ulUnicodeRange2, os2.ulUnicodeRange3, os2.ulUnicodeRange4) +
            struct.pack('<2I', os2.ulCodePageRange1, os2.ulCodePageRange2) +
            struct.pack('<I', f['head'].checkSumAdjustment) + struct.pack('<4I', 0, 0, 0, 0) +
            struct.pack('<H', 0) + s(1) + struct.pack('<H', 0) + s(2) + struct.pack('<H', 0) + s(5) +
            struct.pack('<H', 0) + s(4) + struct.pack('<H', 0) + struct.pack('<H', 0) + data)
    return struct.pack('<II', 8 + len(body), len(data)) + body


def embed(pptx):
    tmp = tempfile.mktemp(suffix='.pptx')
    with zipfile.ZipFile(pptx) as zin, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zout:
        pres = zin.read('ppt/presentation.xml').decode()
        rels = zin.read('ppt/_rels/presentation.xml.rels').decode()
        types = zin.read('[Content_Types].xml').decode()
        if 'embeddedFontLst' in pres:
            print(pptx, 'already has embedded fonts'); return
        ids = [int(x) for x in re.findall(r'Id="rId(\d+)"', rels)]
        rid, cache, lst, newrels, fontparts = max(ids) + 1, {}, [], [], []
        for face, styles in EMBED.items():
            parts = []
            for style, ttf in styles.items():
                if ttf not in cache:
                    cache[ttf] = (f'rId{rid}', f'fonts/font{len(cache) + 1}.fntdata'); rid += 1
                    newrels.append(f'<Relationship Id="{cache[ttf][0]}" Type="{REL_FONT}" Target="{cache[ttf][1]}"/>')
                    fontparts.append(('ppt/' + cache[ttf][1], eot(os.path.join(FONTS, ttf))))
                parts.append(f'<p:{style} r:id="{cache[ttf][0]}"/>')
            lst.append(f'<p:embeddedFont><p:font typeface="{face}" pitchFamily="2" charset="0"/>{"".join(parts)}</p:embeddedFont>')
        # schema order: ... sldSz, notesSz, smartTags?, embeddedFontLst?, custShowLst?, photoAlbum?, custDataLst?, kinsoku?, defaultTextStyle
        pres = re.sub(r'(<p:notesSz [^>]*/>)', r'\1<p:embeddedFontLst>' + ''.join(lst).replace('\\', r'\\') + '</p:embeddedFontLst>', pres, 1)
        pres = pres.replace('<p:presentation ', '<p:presentation embedTrueTypeFonts="1" ', 1)
        pres = pres.replace('saveSubsetFonts="1" ', '')
        rels = rels.replace('</Relationships>', ''.join(newrels) + '</Relationships>')
        if 'Extension="fntdata"' not in types:
            types = types.replace('<Default ', '<Default Extension="fntdata" ContentType="application/x-fontdata"/><Default ', 1)
        for item in zin.infolist():
            if item.filename in ('ppt/presentation.xml', 'ppt/_rels/presentation.xml.rels', '[Content_Types].xml'):
                zout.writestr(item, {'ppt/presentation.xml': pres, 'ppt/_rels/presentation.xml.rels': rels,
                                     '[Content_Types].xml': types}[item.filename])
            else:
                zout.writestr(item, zin.read(item.filename))
        for n, b in fontparts: zout.writestr(n, b)   # after the package's own parts: [Content_Types].xml stays first
    shutil.move(tmp, pptx)
    print(pptx, 'fonts embedded:', ', '.join(EMBED))


if __name__ == '__main__':
    for a in sys.argv[1:]: embed(a)
