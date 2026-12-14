#!/usr/bin/env python3
"""Generate PWA icons for the Beszel dashboard."""
from PIL import Image, ImageDraw

def make_icon(size, path):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # rounded-rect background
    r = int(size * 0.22)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=r, fill=(10, 12, 18, 255))
    # accent border
    d.rounded_rectangle([int(size*0.03), int(size*0.03), size - int(size*0.03) - 1, size - int(size*0.03) - 1],
                        radius=int(r*0.85), outline=(94, 234, 212, 255), width=max(2, size // 48))
    # simple bar-chart glyph (3 bars)
    bw = int(size * 0.14)
    gap = int(size * 0.10)
    total = 3 * bw + 2 * gap
    x0 = (size - total) // 2
    base = int(size * 0.72)
    heights = [0.28, 0.44, 0.34]
    colors = [(94, 234, 212, 255), (129, 140, 248, 255), (244, 114, 182, 255)]
    for i, (h, c) in enumerate(zip(heights, colors)):
        x = x0 + i * (bw + gap)
        y1 = base
        y0 = base - int(size * h)
        d.rounded_rectangle([x, y0, x + bw, y1], radius=max(2, bw // 4), fill=c)
    img.save(path)

make_icon(192, "icons/icon-192.png")
make_icon(512, "icons/icon-512.png")
make_icon(1024, "icons/icon-1024.png")
print("icons written")