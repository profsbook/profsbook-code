import sys, os, cairo
sys.path.insert(0, '/home/claude/profsbook/pb')
from pb import *
from PIL import Image
W, H = 1080, 1350
os.makedirs("out/carousel", exist_ok=True)
def base(n, total):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(*BG); c.paint()
    g = cairo.RadialGradient(540, 300, 50, 540, 300, 900); g.add_color_stop_rgba(0, *TEAL, 0.10); g.add_color_stop_rgba(1, *TEAL, 0); c.set_source(g); c.paint()
    book(c, 80, 1280, 46); text_at(c, "Profs", 118, 1291, 30, "white", align="l"); text_at(c, "Book", 118 + 78, 1291, 30, "teal", align="l")
    text_at(c, f"{n}/{total}", W - 70, 1291, 28, "muted", bold=False, align="r"); return s, c
def card(c, y, h, num, name, what, note, col):
    panel(c, 60, y, 960, h, col); text_at(c, num, 130, y + 120, 90, col); text_at(c, name, 220, y + 115, 62, "white", align="l")
    n = text_block(c, what, 100, y + 220, 40, "white", bold=False, maxw=880, align="l")
    rrect(c, 100, y + 220 + n, 880, 80, 16); c.set_source_rgb(*DARK); c.fill()
    text_at(c, note, 124, y + 220 + n + 52, 29, col, bold=False, align="l", mono=True)
def save(out, name):
    for i, s in enumerate(out):
        p = f"/tmp/{name}_{i}.png"; s.write_to_png(p); Image.open(p).convert("RGB").save(f"out/carousel/ProfsBook_{name}_carousel_{i+1}.jpg", quality=93)
    ims = [Image.open(f"out/carousel/ProfsBook_{name}_carousel_{i+1}.jpg").resize((360, 450)) for i in range(len(out))]
    sh = Image.new("RGB", (360 * len(out), 450)); [sh.paste(im, (i * 360, 0)) for i, im in enumerate(ims)]; sh.save(f"/tmp/{name}_sheet.jpg")
def closing(n, total, line1, line2):
    s, c = base(n, total); text_at(c, line1, 540, 420, 76, "white"); text_at(c, line2, 540, 500, 38, "muted", bold=False)
    rrect(c, 160, 580, 760, 90, 45); c.set_source_rgb(*AMBER); c.fill(); text_at(c, "Full video: link in bio", 540, 640, 44, BG)
    text_at(c, "github.com/profsbook/profsbook-code", 540, 760, 34, "teal", bold=False)
    text_at(c, "Save this for later", 540, 920, 44, "white"); text_at(c, "Follow @profsbook", 540, 1000, 42, "teal"); return s

# C1: How ChatGPT works in 6 steps
T = 6; out = []
s, c = base(1, T); text_at(c, "How", 540, 400, 100, "white"); text_at(c, "ChatGPT works", 540, 520, 110, "teal"); text_at(c, "in 6 simple steps", 540, 620, 60, "white", bold=False)
pill(c, "for complete beginners", 540, 740, "amber", 1, size=34); text_at(c, "Swipe →", 540, 1000, 44, "muted", bold=False); out.append(s)
ST = [("1", "Tokens", "Your message is cut into small pieces and each piece becomes a number.", "1 token ≈ 4 characters", TEAL),
      ("2", "Next token", "It predicts the next token, adds it, and repeats until the answer is done.", "one token at a time", AMBER),
      ("3", "Pretraining", "It learned by guessing the next word in huge amounts of text, billions of times.", "wrong guess → small fix", CORAL),
      ("4", "Attention", "For every word it checks which earlier words matter most.", "Transformer, Google 2017", TEAL),
      ("5", "Human feedback", "People ranked its answers, and it learned what a helpful answer looks like.", "RLHF, InstructGPT 2022", AMBER),
      ("6", "Limits", "Likely is not the same as true. It can make things up with confidence.", "always check sources", CORAL)]
for k in range(3):
    s, c = base(k + 2, T); y = 90
    for st in ST[2 * k: 2 * k + 2]: card(c, y, 520, *st); y += 580
    out.append(s)
s, c = base(5, T); text_at(c, "Size isn't everything", 540, 200, 64, "white")
for i, (lab, v, col) in enumerate((("GPT-3", 175, MUTED), ("InstructGPT", 1.3, TEAL))):
    y = 360 + i * 200; text_at(c, lab, 100, y, 44, "white", align="l"); L = 700 * v / 175 + 70
    rrect(c, 100, y + 30, L, 80, 40); c.set_source_rgb(*col); c.fill(); text_at(c, f"{v:g}B", 100 + L + 20, y + 86, 42, "white", align="l")
text_block(c, "People preferred answers from the 1.3B model trained with human feedback over the 175B GPT-3 (Ouyang et al., 2022).", 540, 860, 36, "muted", bold=False, maxw=900)
out.append(s)
out.append(closing(6, T, "Watch the full video", "6 steps explained simply, in 10 minutes"))
save(out, "ChatGPT_6_Steps")

# C2: SQL cheat sheet, 10 queries
T = 7; out = []
s, c = base(1, T); text_at(c, "SQL cheat sheet", 540, 420, 100, "white"); text_at(c, "10 queries", 540, 540, 120, "teal"); text_at(c, "every data analyst uses", 540, 640, 56, "white", bold=False)
pill(c, "real results from the Titanic data", 540, 760, "amber", 1, size=34); text_at(c, "Swipe →", 540, 1000, 44, "muted", bold=False); out.append(s)
Q = [("1", "SELECT + LIMIT", "Look at the first rows of a table.", "SELECT * FROM passengers LIMIT 5;", TEAL),
     ("2", "WHERE", "Keep only the rows you need.", "WHERE age < 10 AND pclass = 1", AMBER),
     ("3", "ORDER BY", "Sort, highest first. Top fare: £512.33.", "ORDER BY fare DESC LIMIT 5", CORAL),
     ("4", "COUNT, AVG, SUM", "891 passengers, average age 29.7, 342 survived.", "COUNT(*), AVG(age), SUM(survived)", TEAL),
     ("5", "Missing values", "177 ages and 688 decks are missing.", "COUNT(*) - COUNT(age)", AMBER),
     ("6", "GROUP BY", "Survival: women 74.2%, men 18.9%.", "GROUP BY sex", CORAL),
     ("7", "Two columns", "First-class women 96.8%, third-class men 13.5%.", "GROUP BY pclass, sex", TEAL),
     ("8", "HAVING", "Filter groups, not rows: decks with 30+ people.", "HAVING COUNT(*) >= 30", AMBER),
     ("9", "CASE WHEN", "Make your own groups. Children survived 54.0%.", "CASE WHEN age < 18 THEN 'child' ...", CORAL),
     ("10", "JOIN", "Add the port name from a second table.", "JOIN ports ON embarked = ports.code", TEAL)]
for k in range(5):
    s, c = base(k + 2, T); y = 90
    for q in Q[2 * k: 2 * k + 2]: card(c, y, 520, *q); y += 580
    out.append(s)
out.append(closing(7, T, "Practise them free", "the database and all 10 queries are on GitHub"))
save(out, "SQL_Cheat_Sheet")
