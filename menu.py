"""Render a UTF-8 menu JSON file to a WhatsApp-ready PNG."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def render(data, output):
    items = data['items']
    if not isinstance(items, list) or not 1 <= len(items) <= 10:
        raise ValueError('Use 1 to 10 menu items.')
    width = 1080
    height = 520 + 108 * len(items)
    paper = '#fff7e5'
    ink = '#193f34'
    image = Image.new('RGB', (width, height), paper)
    draw = ImageDraw.Draw(image)

    def label(x, y, value, size, space, color=ink, bold=False):
        if not isinstance(value, str) or not value.strip() or not value.isprintable():
            raise ValueError('Labels must contain printable text on one line.')
        face = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
        while size >= 26:
            font = ImageFont.truetype(face, size)
            if draw.textlength(value, font=font) <= space:
                draw.text((x, y), value, font=font, fill=color)
                return
            size -= 2
        raise ValueError('Shorten this label: ' + value)

    draw.rectangle((0, 0, width, 250), fill=ink)
    label(64, 44, data['heading'], 32, 950, '#ffd17a')
    label(60, 110, data['kitchen'], 76, 950, paper, True)
    for i, (name, price) in enumerate(items):
        if type(price) is not int or not 1 <= price <= 99999:
            raise ValueError('Use whole rupee prices between 1 and 99999.')
        y = 284 + 108*i
        label(64, y, name, 44, 695)
        label(790, y, f'₹{price:,}', 43, 230, bold=True)
        draw.line((64, y+78, 1016, y+78), fill='#c8c8ae', width=2)
    label(64, height-157, data['cutoff'], 45, 952, bold=True)
    label(64, height-86, data['order'], 35, 952)
    image.save(output, format='PNG')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    try:
        render(json.loads(args.input.read_text(encoding='utf-8')), args.output)
    except (ValueError, TypeError, KeyError, OSError) as error:
        parser.exit(1, f'Menu error: {error}\n')
