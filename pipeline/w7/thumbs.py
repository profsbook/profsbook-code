import sys, cairo
sys.path.insert(0, '/home/claude/profsbook/pb')
from pb import *

def base(glow_x=980):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720); c = cairo.Context(s); c.set_source_rgb(*BG); c.paint()
    g = cairo.RadialGradient(glow_x, 360, 40, glow_x, 360, 600); g.add_color_stop_rgba(0, *TEAL, 0.18); g.add_color_stop_rgba(1, *TEAL, 0); c.set_source(g); c.paint()
    return s, c

def left(c, top, big, sub, tag="+ FREE CODE", bs=112):
    text_at(c, top, 56, 150, 72, "white", align="l")
    text_at(c, big, 50, 270, bs, "teal", align="l")
    text_at(c, sub, 60, 360, 50, "white", bold=False, align="l")
    font(c, 44); e = c.text_extents(tag); rrect(c, 58, 410, e.x_advance + 52, 76, 38); c.set_source_rgb(*AMBER); c.fill(); text_at(c, tag, 84, 462, 44, BG, align="l")
    book(c, 95, 665, 56); text_at(c, "Profs", 140, 677, 34, "white", align="l"); text_at(c, "Book", 140 + 88, 677, 34, "teal", align="l")

def bars(c, rows, mx, cap, fmt, x0=880, w=300):
    for i, (lab, v, col) in enumerate(rows):
        y = 230 + i * 150; text_at(c, lab, x0, y + 50, 36, "white", align="r")
        L = max(w * v / mx, 0) + 74
        rrect(c, x0 + 20, y, L, 74, 37); c.set_source_rgb(*col); c.fill()
        text_at(c, fmt.format(v), x0 + 20 + L + 14, y + 52, 36, "white", align="l")
    text_at(c, cap, 1080, 560, 30, "muted", bold=False)

# L1 ChatGPT
s, c = base(); left(c, "HOW", "ChatGPT", "works, in 6 simple steps", "BEGINNERS")
bars(c, (("GPT-3", 175, MUTED), ("InstructGPT", 1.3, TEAL)), 175, "Parameters (billions)", "{:g}B", x0=960, w=110)
text_at(c, "Smaller won", 1080, 610, 30, "amber")
s.write_to_png("out/ProfsBook_ChatGPT_Explained_thumbnail_1280x720.png")

# L2 SQL
s, c = base(); left(c, "10 SQL", "QUERIES", "every data analyst uses")
font(c, 30)
code = ["SELECT class,", "  AVG(fare)", "FROM passengers", "GROUP BY class;"]
rrect(c, 760, 170, 470, 260, 22); c.set_source_rgb(0.06, 0.09, 0.13); c.fill_preserve(); c.set_source_rgb(*TEAL); c.set_line_width(3); c.stroke()
for i, ln in enumerate(code):
    text_at(c, ln, 790, 230 + i * 52, 36, ("teal", "white", "white", "amber")[i], align="l", mono=True) if 'mono' in text_at.__code__.co_varnames else text_at(c, ln, 790, 230 + i * 52, 36, ("teal", "white", "white", "amber")[i], align="l")
text_at(c, "+ free practice database", 995, 500, 32, "muted", bold=False)
s.write_to_png("out/ProfsBook_SQL_10_Queries_thumbnail_1280x720.png")

# L3 RAG
s, c = base(); left(c, "RAG", "EXPLAINED", "AI that answers from your docs", bs=92)
bars(c, (("With RAG", 42.7, TEAL), ("Without", 7.1, CORAL)), 42.7, "Judged more factual", "{:g}%", x0=920, w=100)
text_at(c, "Lewis et al., 2020", 1080, 605, 28, "muted", bold=False)
s.write_to_png("out/ProfsBook_RAG_Explained_thumbnail_1280x720.png")
