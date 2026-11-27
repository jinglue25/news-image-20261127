"""Draw a deterministic newspaper front page using only Pillow primitives."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
PAPER = '#FFFFFF'
INK = '#171B20'
RED = '#BD352F'
BLUE = '#547B91'
FONT_DIR = Path('/usr/share/fonts/truetype/dejavu')


def font(size, bold=False, serif=False):
    name = 'DejaVuSerif-Bold.ttf' if serif else (
        'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')
    return ImageFont.truetype(str(FONT_DIR / name), size)


image = Image.new('RGB', (1024, 1024), PAPER)
draw = ImageDraw.Draw(image)


def text(x, y, value, size=18, bold=False, color=INK, serif=False):
    draw.text((x, y), value, font=font(size, bold, serif), fill=color)


def centered(y, value, size, bold=False, serif=False, color=INK):
    face = font(size, bold, serif)
    width = draw.textlength(value, font=face)
    draw.text(((1024 - width) / 2, y), value, font=face, fill=color)


def wrapped(x, y, value, width, size=18, leading=23):
    face = font(size)
    lines = []
    line = ''
    for word in value.split():
        candidate = (line + ' ' + word).strip()
        if draw.textlength(candidate, font=face) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    for index, line in enumerate(lines):
        text(x, y + index * leading, line, size)
    return y + len(lines) * leading


def arrow(x, y, height=100):
    draw.rectangle((x - 9, y + 25, x + 9, y + height), fill=RED)
    draw.polygon([(x - 25, y + 28), (x, y), (x + 25, y + 28)], fill=RED)


def lead_story():
    text(32, 146, '01 / TRADE & ECONOMY', 18, True, RED)
    text(32, 179, 'U.S. TO RAISE', 39, True)
    text(32, 224, 'TARIFFS', 50, True)
    wrapped(32, 294,
            'Washington moves to raise tariffs on China, the EU, Brazil and others over subsidised factories.',
            475, size=22, leading=29)

    # Factory silhouettes and rising tariff arrows form the lead illustration.
    for x, label in [(560, 'CHINA'), (710, 'EU'), (860, 'BRAZIL')]:
        draw.rectangle((x + 8, 218, x + 27, 306), fill=INK)
        draw.polygon([(x, 292), (x + 36, 268), (x + 36, 292),
                      (x + 75, 268), (x + 75, 292), (x + 116, 268),
                      (x + 116, 339), (x, 339)], fill=BLUE)
        for wx in [x + 14, x + 49, x + 84]:
            draw.rectangle((wx, 311, wx + 17, 325), fill=PAPER)
        arrow(x + 73, 174, 77)
        text(x + 9, 351, label, 19, True)
    draw.line((546, 340, 989, 340), fill=INK, width=3)
    text(566, 384, 'SUBSIDISED FACTORIES', 21, True, BLUE)


def masthead():
    draw.rectangle((32, 20, 992, 25), fill=INK)
    centered(30, 'THE DAILY SIGNAL', 63, serif=True)
    centered(105, 'FRIDAY, 27 NOVEMBER 2026   |   THE WORLD IN ONE PAGE', 21, True)
    draw.line((32, 138, 992, 138), fill=INK, width=3)


def gavel(x, y):
    draw.rectangle((x + 16, y + 56, x + 103, y + 65), fill=BLUE)
    draw.polygon([(x + 39, y + 19), (x + 47, y + 12),
                  (x + 90, y + 49), (x + 82, y + 57)], fill=INK)
    draw.polygon([(x + 16, y + 21), (x + 42, y),
                  (x + 63, y + 25), (x + 37, y + 47)], fill=INK)
    draw.line((x + 103, y + 9, x + 103, y + 39), fill=RED, width=6)
    draw.line((x + 88, y + 24, x + 118, y + 24), fill=RED, width=6)


def storm(x, y):
    # A parade balloon under cloud, rain, and lightning.
    draw.ellipse((x + 61, y + 27, x + 103, y + 62), fill=RED)
    draw.line((x + 82, y + 62, x + 82, y + 74), fill=INK, width=2)
    for box in [(0, 7, 44, 34), (22, 0, 70, 36), (53, 10, 94, 36)]:
        draw.ellipse(tuple(v + (x if i % 2 == 0 else y) for i, v in enumerate(box)), fill=INK)
    draw.rectangle((x + 18, y + 23, x + 78, y + 36), fill=INK)
    for dx in [12, 30, 48]:
        draw.line((x + dx, y + 45, x + dx - 6, y + 59), fill=BLUE, width=3)
    draw.polygon([(x + 50, y + 32), (x + 40, y + 49),
                  (x + 49, y + 49), (x + 41, y + 66),
                  (x + 62, y + 42), (x + 53, y + 42)], fill=BLUE)


def refinery(x, y):
    for dx, top in [(10, 30), (36, 22), (62, 35)]:
        draw.rectangle((x + dx, y + top, x + dx + 14, y + 67), fill=BLUE)
    draw.rectangle((x + 4, y + 53, x + 84, y + 68), fill=BLUE)
    for box in [(63, 3, 98, 27), (82, 0, 117, 24), (47, 12, 82, 35)]:
        draw.ellipse(tuple(v + (x if i % 2 == 0 else y) for i, v in enumerate(box)), fill=INK)
    draw.polygon([(x + 71, y + 65), (x + 52, y + 48),
                  (x + 62, y + 26), (x + 71, y + 37),
                  (x + 81, y + 21), (x + 95, y + 50),
                  (x + 87, y + 65)], fill=RED)
    draw.polygon([(x + 74, y + 61), (x + 69, y + 48),
                  (x + 78, y + 39), (x + 84, y + 61)], fill=PAPER)


def satellite(x, y):
    draw.ellipse((x + 4, y + 33, x + 84, y + 105), fill=BLUE)
    draw.arc((x + 18, y + 38, x + 71, y + 102), 190, 340, fill=PAPER, width=2)
    draw.line((x + 12, y + 58, x + 77, y + 58), fill=PAPER, width=2)
    # White masks keep the Earth within this story's illustration area.
    draw.rectangle((x, y + 74, x + 120, y + 108), fill=PAPER)
    draw.line((x + 62, y + 20, x + 104, y + 20), fill=INK, width=4)
    draw.rectangle((x + 45, y + 8, x + 67, y + 29), fill=BLUE)
    draw.rectangle((x + 98, y + 8, x + 120, y + 29), fill=BLUE)
    draw.rectangle((x + 74, y + 11, x + 91, y + 28), fill=INK)
    draw.line((x + 83, y + 11, x + 89, y + 1), fill=RED, width=3)
    draw.arc((x + 77, y + 32, x + 100, y + 50), 70, 160, fill=RED, width=2)


def story(x, y, number, category, headline, summary, illustration):
    illustration(x + 3, y + 5)
    text(x + 145, y + 25, f'{number} / {category}', 18, True, BLUE)
    for i, line in enumerate(headline):
        text(x, y + 87 + 32 * i, line, 28, True)
    end = wrapped(x, y + 159, summary, 462, size=18, leading=22)
    assert end <= y + 275, f'Story {number} overflows: {end}'


def remaining_stories():
    draw.line((32, 429, 992, 429), fill=INK, width=3)
    draw.line((512, 444, 512, 995), fill=INK, width=1)
    draw.line((32, 715, 992, 715), fill=INK, width=1)
    story(32, 439, '02', 'U.S. COURTS',
          ['JUDGE BLOCKS', 'BIRTHRIGHT ORDER'],
          "A U.S. judge blocks President Trump's new birthright citizenship order.", gavel)
    story(530, 439, '03', 'NEW YORK',
          ['STORM HALTS', 'THANKSGIVING PARADE'],
          "A huge storm forces the Macy's Thanksgiving Day Parade in New York to be postponed for the first time in 100 years; over half a million homes lose power.", storm)
    story(32, 726, '04', 'THAILAND',
          ['BANGKOK REFINERY FIRE'],
          'A major explosion and fire at the Bangchak oil refinery in Bangkok sends thick black smoke over the city; residents told to evacuate.', refinery)
    story(530, 726, '05', 'SPACE & TECH',
          ['SPACEX CLEARED FOR', '1M SATELLITES'],
          'The U.S. clears SpaceX to launch up to one million satellites for orbital data centres.', satellite)
    draw.line((32, 1008, 992, 1008), fill=INK, width=3)


def render(output):
    masthead()
    lead_story()
    remaining_stories()
    image.save(output, format='PNG', optimize=False, compress_level=9)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', nargs='?', type=Path, default=ROOT / 'entry.png')
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    render(args.output)
