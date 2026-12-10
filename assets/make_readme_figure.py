# -*- coding: utf-8 -*-
"""Draws assets/results_overview.png and assets/confusion_matrices.png for the README from the numbers in the paper
(mean over five seeds). Requires Pillow. Run: python assets/make_readme_figure.py"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
S = 2  # supersampling factor
W, H = 1600, 640
BLUE, ORANGE = (37, 125, 224), (244, 114, 48)
INK, INK2, GRID, BG = (25, 25, 25), (102, 102, 102), (228, 228, 228), (255, 255, 255)

MODELS = ["XLM-R", "mBERT", "IndicBERT", "MuRIL"]
PANELS = [
    ("Synthetic accuracy hides failures",
     "Accuracy (%): synthetic test set vs 200 authored Tamil sentences",
     ("Synthetic test", "Authored sentences"),
     [(100.0, 59.7), (100.0, 42.6), (100.0, 27.3), (100.0, 76.0)]),
    ("600 negation examples fix negation",
     "Accuracy (%) on new negation wording after retraining",
     ("+600 ordinary sentences", "+600 negation sentences"),
     [(49.9, 97.7), (49.8, 76.8), (47.3, 70.1), (51.0, 98.6)]),
]


def font(size, bold=False):
    names = ["arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold else ["arial.ttf", "DejaVuSans.ttf"]
    for n in names:
        try:
            return ImageFont.truetype(n, size * S)
        except OSError:
            pass
    return ImageFont.load_default()


def text(d, xy, s, f, fill, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)


def rect(d, x0, y0, x1, y1, fill, r=4):
    d.rounded_rectangle((x0 * S, y0 * S, x1 * S, y1 * S), radius=r * S, fill=fill)


img = Image.new("RGB", (W * S, H * S), BG)
d = ImageDraw.Draw(img)
F_T, F_S, F_L, F_V, F_A = font(26, True), font(17), font(18), font(15, True), font(15)

pw = W / 2
for k, (title, sub, legend, vals) in enumerate(PANELS):
    x0 = k * pw + 70
    x1 = (k + 1) * pw - 40
    top, base = 190, 560
    text(d, (x0 - 40, 30), title, F_T, INK)
    text(d, (x0 - 40, 72), sub, F_S, INK2)
    # legend
    lx = x0 - 40
    for c, lab in zip((BLUE, ORANGE), legend):
        rect(d, lx, 118, lx + 18, 136, c, 3)
        text(d, (lx + 26, 127), lab, F_A, INK, "lm")
        lx += 40 + d.textlength(lab, font=F_A) / S
    # grid
    for g in (0, 25, 50, 75, 100):
        y = base - (base - top) * g / 100
        d.line((x0 * S, y * S, x1 * S, y * S), fill=GRID if g else INK2, width=S)
        text(d, (x0 - 10, y), str(g), F_A, INK2, "rm")
    gw = (x1 - x0) / len(MODELS)
    bw = gw * 0.30
    for i, (m, pair) in enumerate(zip(MODELS, vals)):
        cx = x0 + gw * (i + 0.5)
        for j, (v, c) in enumerate(zip(pair, (BLUE, ORANGE))):
            bx = cx - bw - 1 if j == 0 else cx + 1
            y = base - (base - top) * v / 100
            rect(d, bx, y, bx + bw, base, c)
            d.rectangle((bx * S, (base - 4) * S, (bx + bw) * S, base * S), fill=c)  # square base
            text(d, (bx + bw / 2, y - 8), f"{v:.0f}" if v == 100 else f"{v:.1f}", F_V, INK, "ms")
        text(d, (cx, base + 26), m, F_L, INK, "mm")

img = img.resize((W, H), Image.LANCZOS)
img.save(os.path.join(HERE, "results_overview.png"), optimize=True)
print("wrote assets/results_overview.png")

# Combine the four confusion-matrix panels (Fig. 2 of the paper) into one image.
DA = os.path.join(os.path.dirname(HERE), "adapteval2", "department_analysis")
panels = [Image.open(os.path.join(DA, f"fig_confusion_{m}.png")).convert("RGB")
          for m in ("muril", "xlmr", "mbert", "indicbert")]
pw_, ph_ = panels[0].size
gap = 60
grid = Image.new("RGB", (2 * pw_ + gap, 2 * ph_ + gap), "white")
for k, p in enumerate(panels):
    grid.paste(p, ((k % 2) * (pw_ + gap), (k // 2) * (ph_ + gap)))
grid.thumbnail((1600, 1600), Image.LANCZOS)
grid.save(os.path.join(HERE, "confusion_matrices.png"), optimize=True)
print("wrote assets/confusion_matrices.png")
