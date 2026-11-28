"""Render the worked four-site cycle with a rotating orthographic camera (Pillow)."""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
PAPER, INK, MUTED = "#F6F2EA", "#16282B", "#4B6260"
JADE, AMBER = "#00776C", "#AA4A26"
STEPS = [
    ([1, 1, 1, 1], [0, 1, 2, 3, 4], "Unit masses", "0", 1),
    ([0, 1.5, 1, 1.5], [0.5, 0.5, 2, 3, 4.5], "After site 0 rings", "+1/2", 1),
    ([0.75, 0, 1.75, 1.5], [0.5, 1.25, 1.25, 3, 4.5], "After site 1 rings", "-1/4", 2),
]


def font(size, serif=False):
    paths = (["/System/Library/Fonts/Supplemental/Georgia.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"] if serif else
             ["/System/Library/Fonts/Supplemental/Arial.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"])
    for path in paths:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def make_frame(step, angle):
    masses, boundaries, label, current, tracer = STEPS[step]
    image = Image.new("RGB", (900, 448), PAPER)
    d = ImageDraw.Draw(image)
    d.text((28, 20), "Meteor flux on a four-site cycle", font=font(29, True), fill=INK)
    d.text((29, 63), label, font=font(18), fill=MUTED)
    nodes = []
    for i in range(4):
        a = angle + math.pi * i / 2
        nodes.append((278 + 158 * math.cos(a), 276 + 63 * math.sin(a)))
    d.line(nodes + nodes[:1], fill="#97A6A0", width=4)
    for i in sorted(range(4), key=lambda v: nodes[v][1]):
        x, y = nodes[i]
        top = y - 62 * masses[i]
        color = AMBER if i == tracer else JADE
        d.line((x, y, x, top), fill=color, width=17)
        d.ellipse((x-9, top-7, x+9, top+7), fill=color, outline=PAPER, width=2)
        d.text((x, y+10), "site " + str(i), font=font(16), fill=INK, anchor="mt")
    d.line((550, 85, 550, 340), fill="#CED3C9")
    d.text((582, 102), "Rightward current", font=font(18), fill=MUTED)
    d.text((580, 134), "Y₀ = " + current, font=font(33, True), fill=INK)
    d.text((582, 218), "Site of label y = 5/4", font=font(18), fill=MUTED)
    d.text((580, 250), "H = " + str(tracer), font=font(33, True), fill=AMBER)
    d.line((28, 370, 872, 370), fill="#B7C1B8")
    d.text((29, 389), "Column height = mass.  Amber marks the site containing the tracer.",
           font=font(19), fill=INK)
    return image


if __name__ == "__main__":
    count = 72
    frames = [make_frame(i // 24, -0.7 + 2 * math.pi * i / count) for i in range(count)]
    frames[0].save(OUT / "construction.gif", save_all=True, append_images=frames[1:],
                   duration=110, loop=0, optimize=True, disposal=2)
