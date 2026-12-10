# -*- coding: utf-8 -*-
"""Draws the confusion matrices in confusion_<model>.csv as one PNG panel per model (600 dpi, one paper column wide).

Each row is one true label: 20 authored sentences x 5 seeds = 100 predictions, so every cell is a percentage.
Uses only Pillow and the Times New Roman font that ships with Windows.
"""
import csv
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = r"C:\Windows\Fonts\times.ttf"
BOLD = r"C:\Windows\Fonts\timesbd.ttf"
ABBR = ["GM", "Card", "Orth", "ENT", "Derm", "Gast", "Ped", "Gyn", "Neur", "Oph"]
PANELS = [("muril", "MuRIL"), ("xlmr", "XLM-RoBERTa"), ("mbert", "mBERT"), ("indicbert", "IndicBERT")]
DPI = 600
W = int(3.15 * DPI)            # a little narrower than the 3.21 in column
LEFT, TOP, BOTTOM = 380, 300, 30
CELL = (W - LEFT - 30) // 10
pt = lambda p: int(p * DPI / 72)


def load(name):
    with open(os.path.join(HERE, f"confusion_{name}.csv"), encoding="utf-8") as f:
        rows = list(csv.reader(f))[1:]
    m = [[int(v) for v in r[1:]] for r in rows]
    assert all(sum(r) == 100 for r in m), name
    return m


def colour(v):
    # white to dark blue; the diagonal and errors use the same scale
    t = min(v, 100) / 100
    lo, hi = (255, 255, 255), (8, 48, 107)
    return tuple(int(a + (b - a) * t ** 0.8) for a, b in zip(lo, hi))


def panel(letter, name, title):
    m = load(name)
    H = TOP + CELL * 10 + BOTTOM
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f_title, f_lab, f_num, f_axis = ImageFont.truetype(BOLD, pt(10.5)), ImageFont.truetype(FONT, pt(8.5)), ImageFont.truetype(FONT, pt(9)), ImageFont.truetype(FONT, pt(9))
    d.text((W // 2, 10), f"({letter}) {title}", font=f_title, fill="black", anchor="ma")
    d.text((LEFT + CELL * 5, TOP - 185), "Predicted label", font=f_axis, fill="black", anchor="ma")
    for j, a in enumerate(ABBR):
        d.text((LEFT + CELL * j + CELL // 2, TOP - 12), a, font=f_lab, fill="black", anchor="md")
    lab = Image.new("RGB", (CELL * 10, 130), "white")
    ImageDraw.Draw(lab).text((CELL * 5, 0), "True label", font=f_axis, fill="black", anchor="ma")
    img.paste(lab.rotate(90, expand=True), (0, TOP))
    for i, a in enumerate(ABBR):
        y = TOP + CELL * i
        d.text((LEFT - 14, y + CELL // 2), a, font=f_lab, fill="black", anchor="rm")
        for j in range(10):
            x = LEFT + CELL * j
            v = m[i][j]
            d.rectangle([x, y, x + CELL, y + CELL], fill=colour(v), outline=(190, 190, 190), width=2)
            if v:
                d.text((x + CELL // 2, y + CELL // 2), str(v), font=f_num, fill="white" if v >= 45 else "black", anchor="mm")
        d.rectangle([LEFT + CELL * i, y, LEFT + CELL * (i + 1), y + CELL], outline="black", width=5)  # diagonal
    out = os.path.join(HERE, f"fig_confusion_{name}.png")
    img.save(out, dpi=(DPI, DPI))
    return out


if __name__ == "__main__":
    for k, (name, title) in enumerate(PANELS):
        print(panel("abcd"[k], name, title))
