"""Slide 6: the Technoport entrance sign lists the companies inside. One bullet has no name; write ours there,
in the same lettering, size, slant and glass softness as the names around it.
Run from presentation/ before make_backgrounds.py:  .venv/bin/python make_sign.py
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'scenes', 'src')
im = Image.open(os.path.join(SRC, 'technoport-sign-orig.jpg')).convert('RGB')

K = 4                                            # draw 4x, scale down
GILL, SEMI = '/System/Library/Fonts/Supplemental/GillSans.ttc', 4          # Gill Sans SemiBold
probe = ImageFont.truetype(GILL, 100, index=SEMI); cap = probe.getbbox('H')[3] - probe.getbbox('H')[1]
font = ImageFont.truetype(GILL, round(100 * (15 * K) / cap), index=SEMI)       # 15 px caps, like PAYCASH
lay = Image.new('L', (260 * K, 40 * K), 0)
ImageDraw.Draw(lay).text((0, 30 * K), 'BELVAL DIGITAL', font=font, fill=255, anchor='ls')
lay = lay.rotate(-1.3, resample=Image.BICUBIC, expand=False, center=(0, 30 * K))     # same slight downward slant
lay = lay.resize((260, 40), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.5))     # glass softness
x, base = 919, 348                                                                  # after the empty bullet
alpha = lay.point(lambda v: v * 0.9)
im.paste(Image.new('RGB', lay.size, (236, 236, 234)), (x, base - 30), alpha)
im.save(os.path.join(SRC, 'technoport-sign.jpg'), quality=95)
print('sign done')
