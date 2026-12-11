import sys, cairo
sys.path.insert(0, '/home/claude/profsbook/pb')
from pb import *
from PIL import Image
W, H = 1080, 1350
def base(n, total=6):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(*BG); c.paint()
    g = cairo.RadialGradient(540, 300, 50, 540, 300, 900); g.add_color_stop_rgba(0, *TEAL, 0.10); g.add_color_stop_rgba(1, *TEAL, 0); c.set_source(g); c.paint()
    book(c, 80, 1280, 46); text_at(c, "Profs", 118, 1291, 30, "white", align="l"); text_at(c, "Book", 118 + 78, 1291, 30, "teal", align="l")
    text_at(c, f"{n}/{total}", W - 70, 1291, 28, "muted", bold=False, align="r"); return s, c
def step(c, y, h, num, name, what, code, col):
    panel(c, 60, y, 960, h, col); text_at(c, num, 130, y + 120, 90, col); text_at(c, name, 220, y + 115, 66, "white", align="l")
    n = text_block(c, what, 100, y + 220, 42, "white", bold=False, maxw=880, align="l")
    rrect(c, 100, y + 220 + n, 880, 80, 16); c.set_source_rgb(*DARK); c.fill()
    text_at(c, code, 124, y + 220 + n + 52, 29, col, bold=False, align="l", mono=True)
out = []
s, c = base(1); text_at(c, "Your first", 540, 400, 100, "white"); text_at(c, "ML project", 540, 520, 120, "teal"); text_at(c, "in 6 steps", 540, 620, 60, "white", bold=False)
pill(c, "with real numbers from the Titanic data", 540, 740, "amber", 1, size=34); text_at(c, "Swipe →", 540, 1000, 44, "muted", bold=False); out.append(s)
STEPS = [("1", "Features", "Turn every column into a number. Fill missing values.", 'df["female"] = (df["sex"] == "female")', TEAL),
         ("2", "Split", "Keep 25% aside as a test set. Never train on it.", "train_test_split(X, y, test_size=0.25)", AMBER),
         ("3", "Baseline", "Score of always guessing the most common answer: 61.4%.", "y_train.mode()[0]", CORAL),
         ("4", "Train", "Fit a simple model first. A decision tree, 4 levels deep.", "DecisionTreeClassifier(max_depth=4)", TEAL),
         ("5", "Check", "Test accuracy 79.4%. Then read the confusion matrix.", "confusion_matrix(y_test, pred)", AMBER),
         ("6", "Compare", "Try other models on the same split. Random forest: 82.1%.", "RandomForestClassifier()", CORAL)]
for k in range(3):
    s, c = base(k + 2); y = 90
    for st in STEPS[2 * k: 2 * k + 2]: step(c, y, 520, *st); y += 580
    out.append(s)
s, c = base(5); text_at(c, "The results", 540, 200, 64, "white")
rows = [("Random forest", 82.1, TEAL), ("Decision tree", 79.4, AMBER), ("Logistic regression", 76.7, CORAL), ("Always guess", 61.4, MUTED)]
for i, (lab, v, col) in enumerate(rows):
    y = 320 + i * 170; text_at(c, lab, 100, y, 40, "white", align="l"); rrect(c, 100, y + 30, 800 * v / 100, 70, 35); c.set_source_rgb(*col); c.fill()
    text_at(c, f"{v}%", 100 + 800 * v / 100 + 20, y + 80, 40, "white", align="l")
text_block(c, "Test accuracy on 223 passengers the models never saw.", 540, 1060, 34, "muted", bold=False, maxw=900); out.append(s)
s, c = base(6); text_at(c, "Build it yourself", 540, 420, 76, "white"); text_at(c, "full step-by-step video + free code", 540, 500, 38, "muted", bold=False)
rrect(c, 160, 580, 760, 90, 45); c.set_source_rgb(*AMBER); c.fill(); text_at(c, "Full video: link in bio", 540, 640, 44, BG)
text_at(c, "github.com/profsbook/profsbook-code", 540, 760, 34, "teal", bold=False)
text_at(c, "Save this for your first project", 540, 920, 44, "white"); text_at(c, "Follow @profsbook", 540, 1000, 42, "teal"); out.append(s)
for i, s in enumerate(out):
    s.write_to_png(f"/tmp/c3_{i}.png"); Image.open(f"/tmp/c3_{i}.png").convert("RGB").save(f"ProfsBook_ML_Project_carousel_{i+1}.jpg", quality=93)
ims = [Image.open(f"ProfsBook_ML_Project_carousel_{i+1}.jpg").resize((360, 450)) for i in range(6)]
sh = Image.new("RGB", (2160, 450)); [sh.paste(im, (i * 360, 0)) for i, im in enumerate(ims)]; sh.save("/tmp/c3sheet.png")
