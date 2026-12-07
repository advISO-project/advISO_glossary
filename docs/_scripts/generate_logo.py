"""Compose logo_base.png + subtitle text -> logo.png.

The advISO Guide Series uses a shared dark navy sidebar. On it, the logo is
drawn in white, with the guide's own colour for "ISO" and the helix. Pass
`accent` (a hex colour) to recolour the logo for a dark sidebar: dark parts
of the base logo become white and light parts become the accent colour.
Without `accent` the logo is left as drawn (black and white).
"""

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',       # Linux / CI
    '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',
    '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf',
    '/System/Library/Fonts/Helvetica.ttc',                         # macOS
    'C:/Windows/Fonts/arialbd.ttf',                                # Windows
]

DEFAULT_SUBTITLE_COLOR = (23, 24, 23)
DARK_SIDEBAR_SUBTITLE_COLOR = (255, 255, 255)


def _find_font():
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return path
    return None


def _hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))


def _recolour(img, accent_rgb):
    """Map each pixel by its lightness: black -> white, white -> accent."""
    img = img.convert('RGBA')
    px = img.load()
    ar, ag, ab = accent_rgb
    for x in range(img.width):
        for y in range(img.height):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            t = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
            px[x, y] = (round(255 + (ar - 255) * t), round(255 + (ag - 255) * t), round(255 + (ab - 255) * t), a)
    return img


def generate_logo(subtitle, accent=None, docs_dir=None):
    if docs_dir is None:
        docs_dir = Path(__file__).parent.parent
    else:
        docs_dir = Path(docs_dir)

    base_path = docs_dir / '_static' / 'base' / 'logo_base.png'
    out_path = docs_dir / '_static' / 'images' / 'logo.png'
    out_path.parent.mkdir(parents=True, exist_ok=True)

    base = Image.open(base_path).convert('RGBA')
    if accent:
        base = _recolour(base, _hex_to_rgb(accent))
    base_w, base_h = base.size

    font_path = _find_font()
    font_size = int(base_w * 0.13)
    max_text_w = base_w - 40

    if font_path:
        font = ImageFont.truetype(font_path, font_size)
        while font_size > 10:
            bbox = font.getbbox(subtitle)
            if (bbox[2] - bbox[0]) <= max_text_w:
                break
            font_size -= 2
            font = ImageFont.truetype(font_path, font_size)
    else:
        font = ImageFont.load_default()

    bbox = font.getbbox(subtitle)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]

    padding = int(text_h * 0.4)
    canvas_h = base_h + padding + text_h
    canvas = Image.new('RGBA', (base_w, canvas_h), (0, 0, 0, 0))
    canvas.paste(base, (0, 0))

    draw = ImageDraw.Draw(canvas)
    text_x = (base_w - text_w) // 2
    text_y = base_h + padding - bbox[1]
    colour = DARK_SIDEBAR_SUBTITLE_COLOR if accent else DEFAULT_SUBTITLE_COLOR
    draw.text((text_x, text_y), subtitle, fill=colour, font=font)

    canvas.save(out_path)


if __name__ == '__main__':
    from conf import guide_subtitle, guide_color
    generate_logo(guide_subtitle, guide_color)
