#!/usr/bin/env python3
"""
Generate app assets for QuasiClock.
This is a simple clock app - no sprite generation needed.
The icon is created using PIL similar to other MPOS apps.
"""

import os
from PIL import Image, ImageDraw

COLORS = {
    "dark_bg": "#1a1a2e",
    "card_white": "#ffffff",
    "split_black": "#000000",
    "text_gray": "#666666",
}

SCALE = 4
BASE_SIZE = 64


def create_icon():
    img = Image.new("RGBA", (BASE_SIZE, BASE_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    w, h = BASE_SIZE, BASE_SIZE

    card_w = 6
    card_h = 20
    gap = 2

    x = 4
    for i in range(4):
        draw.rectangle([x, 10, x + card_w, 10 + card_h], fill=COLORS["card_white"])
        draw.rectangle([x + card_w // 2 - 1, 20, x + card_w // 2 + 1, 22], fill=COLORS["split_black"])
        x += card_w + gap

    draw.rectangle([x, 10, x + 3, 10 + card_h], fill=COLORS["card_white"])
    x += 3 + gap

    for i in range(4):
        draw.rectangle([x, 10, x + card_w, 10 + card_h], fill=COLORS["card_white"])
        draw.rectangle([x + card_w // 2 - 1, 20, x + card_w // 2 + 1, 22], fill=COLORS["split_black"])
        x += card_w + gap

    img.save("com.quasikili.quasi_clock/icon_64x64.png", "PNG", optimize=True)
    print("Icon saved: com.quasikili.quasi_clock/icon_64x64.png")


if __name__ == "__main__":
    create_icon()