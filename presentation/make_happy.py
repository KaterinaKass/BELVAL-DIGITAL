"""Slide 12 (psychotherapist): the same woman with her laptop, unchanged, in front of the real Technoport photo.
Mask from macOS Vision (tools/personmask). The two floating app icons are kept as rounded squares.
Run from presentation/ after make_backgrounds.py:  .venv/bin/python make_happy.py
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'scenes', 'src')
fg = Image.open(os.path.join(SRC, 'therapist-happy-orig.jpg')).convert('RGB')
m = Image.open(os.path.join(SRC, 'therapist-happy-orig-mask.png')).convert('L').resize(fg.size)
d = ImageDraw.Draw(m)
for box in [(860, 145, 930, 215), (1294, 218, 1379, 298)]:      # heart and calendar icons
    d.rounded_rectangle(box, radius=20, fill=255)
m = m.filter(ImageFilter.GaussianBlur(1.2))

bg = Image.open(os.path.join(HERE, 'scenes', 'technoport.jpg')).convert('RGB').resize(fg.size, Image.LANCZOS)
bg = bg.filter(ImageFilter.GaussianBlur(4))                     # depth of field, so she stays in focus
warm = Image.new('RGB', bg.size, (255, 170, 90))                # the warm evening light she is lit by
bg = Image.blend(bg, warm, 0.16)
bg = ImageEnhance.Brightness(bg).enhance(0.92)
bg.paste(fg, (0, 0), m)
bg.save(os.path.join(HERE, 'scenes', 'therapist-happy.jpg'), quality=90)
print('therapist-happy done')
