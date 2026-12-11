import sys, math, cairo
sys.path.insert(0, '/home/claude/profsbook/pb'); sys.path.insert(0, '.')
from pb import *
from shorts import SHORTS
def cover(sh, path):
    W, H = 1080, 1920; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(*BG); c.paint()
    g = cairo.RadialGradient(540, 820, 60, 540, 820, 800); g.add_color_stop_rgba(0, *TEAL, 0.16); g.add_color_stop_rgba(1, *TEAL, 0); c.set_source(g); c.paint()
    text_at(c, "TECH IN 60 SECONDS", 540, 360, 40, "teal")
    y = 760
    for i, ln in enumerate(sh["cover"]):
        y += text_block(c, ln, 540, y, 120, ("white", "teal")[i % 2], maxw=960, lh=1.1) + 10
    pill(c, "AI & data, explained simply", 540, y + 80, "amber", 1, size=40)
    book(c, 470, 1650, 70); text_at(c, "Profs", 520, 1665, 44, "white", align="l"); text_at(c, "Book", 520 + 114, 1665, 44, "teal", align="l")
    s.write_to_png(path)
for sh in SHORTS: cover(sh, f"out/ProfsBook_Short_{sh['id']}_cover.png")
# long thumbnail
s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720); c = cairo.Context(s); c.set_source_rgb(*BG); c.paint()
g = cairo.RadialGradient(980, 360, 40, 980, 360, 600); g.add_color_stop_rgba(0, *TEAL, 0.18); g.add_color_stop_rgba(1, *TEAL, 0); c.set_source(g); c.paint()
text_at(c, "YOUR FIRST", 56, 150, 72, "white", align="l")
text_at(c, "ML MODEL", 50, 270, 112, "teal", align="l")
text_at(c, "in Python, step by step", 60, 360, 50, "white", bold=False, align="l")
font(c, 44); e = c.text_extents("+ FREE CODE"); rrect(c, 58, 410, e.x_advance + 52, 76, 38); c.set_source_rgb(*AMBER); c.fill(); text_at(c, "+ FREE CODE", 84, 462, 44, BG, align="l")
# bars on right
for i, (lab, v, col) in enumerate((("Model", 79.4, TEAL), ("Guess", 61.4, MUTED))):
    y = 230 + i * 150; text_at(c, lab, 880, y + 50, 38, "white", align="r")
    rrect(c, 900, y, 320 * v / 100 + 20, 74, 37); c.set_source_rgb(*col); c.fill()
    text_at(c, f"{v}%", 910 + 320 * v / 100 - 20, y + 52, 36, BG, align="r")
text_at(c, "Titanic survival, test set", 1030, 560, 30, "muted", bold=False)
book(c, 95, 665, 56); text_at(c, "Profs", 140, 677, 34, "white", align="l"); text_at(c, "Book", 140 + 88, 677, 34, "teal", align="l")
s.write_to_png("out/ProfsBook_First_ML_Model_thumbnail_1280x720.png")
