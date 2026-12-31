"""Render a listing section with Chromium or join measured strips from browser PDFs."""
import argparse
import math
from io import BytesIO
from pathlib import Path

from PIL import Image


def web(args):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 1000},
                                device_scale_factor=args.scale)
        response = page.goto(args.url, wait_until="domcontentloaded", timeout=45000)
        if response and not response.ok:
            raise SystemExit(f"Listing returned HTTP {response.status}")
        for button in args.expand:
            page.locator(button).click(timeout=10000)
        section = page.locator(args.selector)
        section.scroll_into_view_if_needed(timeout=15000)
        page.evaluate("document.fonts.ready.then(() => true)")
        section.evaluate("""el => Promise.all(Array.from(el.querySelectorAll('img'), img => {
            img.loading = 'eager';
            return Promise.race([img.decode().catch(() => {}),
                                 new Promise(resolve => setTimeout(resolve, 10000))]);
        }))""", timeout=15000)
        png = section.screenshot(animations="disabled", scale="device", timeout=20000)
        browser.close()
    return Image.open(BytesIO(png))


def pdf(args):
    import pymupdf

    scale = max(2, math.ceil(2400 / args.width))
    strips = []
    for path, x, y, height in args.strip:
        rect = pymupdf.Rect(int(x), int(y), int(x) + args.width, int(y) + int(height))
        with pymupdf.open(path) as doc:
            if len(doc) != 1 or rect.is_empty or not doc[0].rect.contains(rect):
                raise SystemExit(f"Expected a single page and an in-bounds crop in {path}")
            pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(scale, scale), clip=rect)
            strips.append(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
    image = Image.new("RGB", (args.width * scale, sum(strip.height for strip in strips)))
    top = 0
    for strip in strips:
        image.paste(strip, (0, top))
        top += strip.height
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    modes = parser.add_subparsers(dest="mode", required=True)
    browser = modes.add_parser("web")
    browser.add_argument("url")
    browser.add_argument("selector", help="Unique Playwright locator for the listing section")
    browser.add_argument("--expand", action="append", default=[], help="Disclosure button selector")
    browser.add_argument("--scale", type=int, default=4, help="Pixels per CSS pixel")
    pages = modes.add_parser("pdf")
    pages.add_argument("width", type=int)
    pages.add_argument("--strip", nargs=4, action="append", required=True,
                       metavar=("PDF", "X", "Y", "HEIGHT"))
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a fresh output path")
    if args.mode == "web" and args.scale <= 0:
        parser.error("Scale must be positive")
    if args.mode == "pdf" and args.width <= 0:
        parser.error("Width must be positive")
    image = web(args) if args.mode == "web" else pdf(args)
    if image.width < 2400:
        parser.error(f"Only {image.width}px wide. Increase --scale to at least "
                     f"{math.ceil(args.scale * 2400 / image.width)}")
    with args.output.open("xb") as target:
        image.save(target, "PNG")
    print(f"{image.width}x{image.height} {args.output}")


if __name__ == "__main__":
    main()
