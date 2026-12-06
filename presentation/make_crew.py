"""Crew cards (slide 7): the team's own studio portraits (one shoot, red-to-violet light), every face the same size:
eyes on one line, chins on one line. Face landmarks from macOS Vision (tools/facemarks.swift). Build it once:
    swiftc -O tools/facemarks.swift -o tools/facemarks
Run from presentation/:  .venv/bin/python make_crew.py
"""
import os, subprocess
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
TEAM = os.path.join(HERE, 'scenes', 'src', 'team')
MARKS = os.path.join(HERE, 'tools', 'facemarks')
W, H = 1032, 1200            # crew card, 2.8 x 3.25 in
EYE_CHIN, EYE_Y = 282, 420   # eyes to chin this many px, eyes at this height on the card

PEOPLE = {'ekaterina': 'ekaterina.jpg', 'jeanpaul': 'jeanpaul.jpg', 'denis': 'denis.jpg', 'anastasia': 'anastasia.jpg'}

def card(key):
    path = os.path.join(TEAM, PEOPLE[key])
    im = Image.open(path).convert('RGB')
    cx, ey, chin = map(int, subprocess.run([MARKS, path], capture_output=True, text=True).stdout.split())
    s = max(EYE_CHIN / (chin - ey), W / im.width, H / im.height)   # never smaller than the card
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(0, max(W - im.width, round(W / 2 - cx * s)))
    y = min(0, max(H - im.height, round(EYE_Y - ey * s)))
    out = Image.new('RGB', (W, H)); out.paste(im, (x, y))
    out.save(os.path.join(HERE, 'scenes', f'crew-{key}.jpg'), quality=90)
    print(key, 'scale %.3f' % s, 'eyes at', round(ey * s + y), 'chin at', round(chin * s + y))

if __name__ == '__main__':
    for k in PEOPLE: card(k)
