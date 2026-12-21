"""Render all covers to PNG (1600x1000) + contact sheet.

Usage:  python build.py [slug ...]
Needs: playwright (chromium) + Pillow.
"""
import io
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).parent))
import motifs  # noqa: E402
from scenes import SCENES  # noqa: E402

OUT = Path(__file__).resolve().parent.parent
MAX_BYTES = 250 * 1024


def optimise(png_bytes, dest):
    im = Image.open(io.BytesIO(png_bytes)).convert("RGB")
    best = None
    for colors, dither in ((256, Image.Dither.FLOYDSTEINBERG), (256, Image.Dither.NONE), (192, Image.Dither.NONE), (128, Image.Dither.NONE)):
        q = im.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=dither)
        buf = io.BytesIO()
        q.save(buf, "PNG", optimize=True)
        best = buf.getvalue()
        if len(best) <= MAX_BYTES:
            break
    dest.write_bytes(best)
    return len(best)


def contact_sheet(slugs):
    tw, th, lab, cols = 400, 250, 44, 5
    rows = (len(slugs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * 16, rows * (th + lab) + (rows + 1) * 16), "#0d1230")
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("arial.ttf", 13)
    except OSError:
        font = ImageFont.load_default()
    for i, s in enumerate(slugs):
        r, c = divmod(i, cols)
        x, y = 16 + c * (tw + 16), 16 + r * (th + lab + 16)
        im = Image.open(OUT / f"{s}.png").convert("RGB").resize((tw, th), Image.LANCZOS)
        sheet.paste(im, (x, y))
        label = f"{i+1}. {s}"
        if len(label) > 56:
            label = label[:55] + "…"
        d.text((x, y + th + 8), label, fill="#E8EEF6", font=font)
    sheet.save(OUT / "_contact-sheet.png", optimize=True)


def main():
    only = sys.argv[1:]
    slugs = list(SCENES)
    todo = [s for s in slugs if not only or s in only]
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 1600, "height": 1000})
        for s in todo:
            motifs.new_scene()
            body = SCENES[s]()
            svg = motifs.svg_doc(body)
            page.set_content(f'<html><body style="margin:0">{svg}</body></html>')
            png = page.screenshot(clip={"x": 0, "y": 0, "width": 1600, "height": 1000})
            n = optimise(png, OUT / f"{s}.png")
            print(f"{n//1024:4d} KB  {s}")
        b.close()
    contact_sheet(slugs)
    print("count:", len(slugs))


if __name__ == "__main__":
    main()
