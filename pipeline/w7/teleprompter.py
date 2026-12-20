import json, sys, cairo, subprocess, os
sys.path.insert(0, '/home/claude/profsbook/pb')
from pb import *
t = json.load(open('l4out/timeline.json'))
lines = []
for s in t['scenes']:
    for l in s['lines']: lines.append((s['start'] + l['t0'], l['dur'], l['text']))
os.makedirs('tp', exist_ok=True)
W, H = 1920, 300
def wrap(c, text, size, maxw):
    font(c, size, bold=False); out, cur = [], ""
    for w in text.split():
        tr = (cur + " " + w).strip()
        if c.text_extents(tr).x_advance > maxw and cur: out.append(cur); cur = w
        else: cur = tr
    return out + [cur]
lst = open('tp/list.txt', 'w')
for i, (st, d, txt) in enumerate(lines):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(0.03, 0.05, 0.08); c.paint()
    text_at(c, f"READ NOW  ({i+1}/{len(lines)})", 60, 42, 24, "teal", align="l")
    y = 90
    for ln in wrap(c, txt, 40, W - 120)[:4]:
        text_at(c, ln, 60, y, 40, "white", bold=False, align="l"); y += 50
    if i + 1 < len(lines):
        nxt = wrap(c, "Next: " + lines[i + 1][2], 26, W - 120)[0]
        text_at(c, nxt + " ...", 60, H - 22, 26, "muted", bold=False, align="l")
    p = f"tp/{i:03d}.png"; s.write_to_png(p)
    end = lines[i + 1][0] if i + 1 < len(lines) else t['total']
    lst.write(f"file '{os.path.abspath(p)}'\nduration {end - st:.3f}\n")
lst.write(f"file '{os.path.abspath(p)}'\n"); lst.close()
print(len(lines), lines[0][0])
