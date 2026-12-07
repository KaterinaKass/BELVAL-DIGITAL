"""Slide 3 character cards (café, conference, salon): each person photographed in one frame inside their own place
(coffee shop, conference hall, hair salon), so light and depth match. Framed like the psychotherapist's card:
face about 207 px wide on a 1024 x 1536 card. The psychotherapist's card stays as it is.
Run from presentation/:  .venv/bin/python make_portraits.py
"""
import os
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'scenes', 'src')

for key in ('cafe', 'conf', 'salon'):
    im = Image.open(os.path.join(SRC, f'{key}-portrait-orig.jpg')).convert('RGB')
    ImageOps.fit(im, (1024, 1536), Image.LANCZOS).save(os.path.join(HERE, 'scenes', f'{key}-portrait.jpg'), quality=90)
print('portraits done')
