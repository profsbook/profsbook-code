"""ProfsBook video pipeline: Kokoro voice with word timings, procedural music, cairo visuals, word-synced captions.

Usage from a content file:
    import pb
    pb.build(CONTENT, out_dir, fmt="long" | "short")
CONTENT = dict(title=..., label=..., scenes=[dict(title=..., lines=[(text, visual_or_None, say_or_None), ...]), ...])
A visual is a dict like {"type": "big", ...}; None keeps the previous visual of the scene.
"""
import os, re, json, math, hashlib, subprocess, sys
import numpy as np
import cairo

BG = (0.043, 0.071, 0.125); TEAL = (0.176, 0.831, 0.749); AMBER = (0.961, 0.620, 0.043)
CORAL = (0.984, 0.443, 0.522); WHITE = (0.96, 0.97, 0.99); MUTED = (0.58, 0.64, 0.74)
PANEL = (0.09, 0.13, 0.21); DARK = (0.035, 0.055, 0.10)
COL = {"teal": TEAL, "amber": AMBER, "coral": CORAL, "white": WHITE, "muted": MUTED}
FPS = 30; SR = 24000
VOICE = os.environ.get("PB_VOICE", "am_michael")
SPEED = float(os.environ.get("PB_SPEED", "1.0"))

def C(c): return COL.get(c, c) if isinstance(c, str) else c
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def prog(t, a, d=0.45): return ease((t - a) / d) if d > 0 else float(t >= a)
def rgba(c, a=1): return (*C(c), a)

def font(ctx, size, bold=True, mono=False):
    fam = "DejaVu Sans Mono" if mono else "Inter"
    ctx.select_font_face(fam, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def wrap(ctx, text, maxw):
    out = []
    for para in str(text).split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if ctx.text_extents(t).x_advance > maxw and cur: out.append(cur); cur = w
            else: cur = t
        out.append(cur)
    return out

def rrect(ctx, x, y, w, h, r):
    r = min(r, h / 2, w / 2); ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); ctx.close_path()

def text_at(ctx, s, x, y, size, col, a=1, bold=True, align="c", mono=False):
    font(ctx, size, bold, mono); e = ctx.text_extents(s)
    xx = x - e.x_advance / 2 if align == "c" else (x - e.x_advance if align == "r" else x)
    ctx.set_source_rgba(*rgba(col, a)); ctx.move_to(xx, y); ctx.show_text(s); ctx.new_path()
    return e.x_advance

def text_block(ctx, s, x, y, size, col, a=1, bold=True, maxw=1400, lh=1.25, align="c"):
    font(ctx, size, bold); lines = wrap(ctx, s, maxw)
    for i, ln in enumerate(lines): text_at(ctx, ln, x, y + i * size * lh, size, col, a, bold, align)
    return len(lines) * size * lh

def pill(ctx, s, x, y, col, a=1, size=36, filled=False):
    if a <= 0: return
    font(ctx, size); e = ctx.text_extents(s); w = e.x_advance + size * 1.4; h = size * 1.75
    rrect(ctx, x - w / 2, y - h / 2, w, h, h / 2)
    if filled: ctx.set_source_rgba(*rgba(col, a)); ctx.fill(); tc = BG
    else:
        ctx.set_source_rgba(*rgba(col, 0.14 * a)); ctx.fill_preserve(); ctx.set_source_rgba(*rgba(col, a)); ctx.set_line_width(3); ctx.stroke(); tc = col
    text_at(ctx, s, x, y + size * 0.36, size, tc, a)

def panel(ctx, x, y, w, h, col, a=1, r=26, fill=PANEL):
    if a <= 0: return
    rrect(ctx, x, y, w, h, r); ctx.set_source_rgba(*rgba(fill, 0.95 * a)); ctx.fill_preserve()
    ctx.set_source_rgba(*rgba(col, 0.75 * a)); ctx.set_line_width(3); ctx.stroke()

def arrow(ctx, x0, y0, x1, y1, col, a=1, w=6, head=22):
    if a <= 0: return
    ang = math.atan2(y1 - y0, x1 - x0); ctx.set_source_rgba(*rgba(col, a)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    bx, by = x1 - head * 0.7 * math.cos(ang), y1 - head * 0.7 * math.sin(ang)
    ctx.move_to(x0, y0); ctx.line_to(bx, by); ctx.stroke(); ctx.move_to(x1, y1)
    ctx.line_to(x1 - head * math.cos(ang - 0.45), y1 - head * math.sin(ang - 0.45)); ctx.line_to(x1 - head * math.cos(ang + 0.45), y1 - head * math.sin(ang + 0.45)); ctx.close_path(); ctx.fill()

def book(ctx, x, y, s, a=1):
    """ProfsBook logo mark: an open book."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s / 100, s / 100); ctx.set_line_width(7); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for side, col in ((-1, TEAL), (1, AMBER)):
        ctx.move_to(0, -30); ctx.curve_to(side * 20, -42, side * 45, -42, side * 50, -34); ctx.line_to(side * 50, 34)
        ctx.curve_to(side * 45, 26, side * 20, 26, 0, 38); ctx.close_path(); ctx.set_source_rgba(*rgba(col, a)); ctx.stroke()
    ctx.restore()

# ------------------------------------------------------------------ voice
_k = None
MODEL_DIR = os.environ.get("PB_MODELS", "/home/claude/models")
def tts(text, cache_dir):
    """Returns (audio float32, words [(word, start, end)]) with Kokoro (ONNX), cached by text.
    Kokoro ONNX gives no word timestamps, so words are spread over the speech span by length."""
    global _k
    key = hashlib.md5((VOICE + f"|{SPEED}|" + text).encode()).hexdigest()[:16]
    f = os.path.join(cache_dir, key)
    if os.path.exists(f + ".npy"):
        return np.load(f + ".npy"), json.load(open(f + ".json"))
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(os.path.join(MODEL_DIR, "kokoro-v1.0.onnx"), os.path.join(MODEL_DIR, "voices-v1.0.bin"))
    audio, sr = _k.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    audio = np.asarray(audio, np.float32)
    env = np.convolve(np.abs(audio), np.ones(480) / 480, mode="same"); on = np.where(env > 0.01)[0]
    st, en = (on[0] / SR, on[-1] / SR) if len(on) else (0.0, len(audio) / SR)
    words = retime(text.split(), [[None, st, st], [None, en, en]], len(audio) / SR)
    np.save(f + ".npy", audio); json.dump(words, open(f + ".json", "w"))
    return audio, words

def apply_say(text, say):
    for a, b in say: text = re.sub(r"(?<![\w])" + re.escape(a) + r"(?![\w])", b, text)
    return text

def make_voice(content, out, gap=0.35, scene_gap=0.7, lead=0.6):
    cache = os.path.join(out, "cache"); os.makedirs(cache, exist_ok=True)
    say = content.get("say", [])
    chunks, tl, t = [np.zeros(int(lead * SR), np.float32)], {"scenes": []}, lead
    for sc in content["scenes"]:
        s = {"title": sc.get("title", ""), "start": t, "lines": []}
        for ln in sc["lines"]:
            text, vis, spoken = (list(ln) + [None, None])[:3]
            audio, words = tts(spoken or apply_say(text, say), cache)
            # map spoken words back to display words by position (same count when no override changes word count)
            words = retime(text.split(), words, len(audio) / SR)
            s["lines"].append({"text": text, "vis": vis, "t0": t - s["start"], "dur": len(audio) / SR,
                               "words": [[w, a + t - s["start"], b + t - s["start"]] for w, a, b in words]})
            chunks += [audio, np.zeros(int(gap * SR), np.float32)]; t += len(audio) / SR + gap
        chunks.append(np.zeros(int(scene_gap * SR), np.float32)); t += scene_gap
        s["dur"] = t - s["start"]; tl["scenes"].append(s)
    tl["total"] = t
    voice = np.concatenate(chunks)
    import soundfile as sf
    sf.write(os.path.join(out, "voice.wav"), voice, SR)
    json.dump(tl, open(os.path.join(out, "timeline.json"), "w"))
    return tl

def retime(disp, words, dur):
    """Spread display words over the spoken words' time span, weighted by length."""
    if not words: start, end = 0.05, dur - 0.05
    else: start, end = words[0][1], words[-1][2]
    lens = [max(2, len(re.sub(r"\W", "", w))) + (4 if re.search(r"[.,!?:;]$", w) else 0) for w in disp]; tot = sum(lens); out, t = [], start
    for w, l in zip(disp, lens):
        d = (end - start) * l / tot; out.append([w, t, t + d * 0.95]); t += d
    return out

# ------------------------------------------------------------------ music
def make_music(dur, path, seed=3):
    """Soft ambient pad: slow chord changes, gentle pulse, no melody to fight the voice."""
    rng = np.random.default_rng(seed); sr = 44100; n = int(dur * sr); t = np.arange(n) / sr
    chords = [[57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 67], [52, 55, 59, 64]]
    out = np.zeros(n); seg = 8.0
    for i in range(int(dur / seg) + 1):
        a, b = int(i * seg * sr), min(n, int((i + 1) * seg * sr + sr))
        if a >= n: break
        tt = t[a:b] - i * seg; env = np.clip(tt / 1.5, 0, 1) * np.clip((seg + 1 - tt) / 1.5, 0, 1)
        for m in chords[i % 4]:
            f = 440 * 2 ** ((m - 69) / 12)
            out[a:b] += env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt + 0.3)) * 0.05
    pulse = (0.5 + 0.5 * np.sin(2 * np.pi * t * 1.5)) ** 4
    out += 0.015 * pulse * np.sin(2 * np.pi * 110 * t)
    out = np.convolve(out, np.ones(30) / 30, mode="same")
    out /= np.abs(out).max() + 1e-9; out *= 0.6
    import soundfile as sf
    sf.write(path, np.stack([out, out], 1).astype(np.float32), sr)

# ------------------------------------------------------------------ visuals
class V:
    """Visual renderers. Each gets (ctx, spec, t, a, L) where t = seconds since the visual appeared,
    a = overall alpha, L = layout dict (W, H, cx, cy, top, bottom)."""

    @staticmethod
    def big(ctx, s, t, a, L):
        lines = s["text"]; size = s.get("size", L["big"])
        font(ctx, size); hs = [len(wrap(ctx, ln[0] if isinstance(ln, (list, tuple)) else ln, L["maxw"])) * size * 1.15 for ln in lines]
        y = L["cy"] - sum(hs) / 2 + size * 0.8
        for i, ln in enumerate(lines):
            txt, col = (ln if isinstance(ln, (list, tuple)) else (ln, "white"))
            p = prog(t, 0.15 * i, 0.4) * a
            text_block(ctx, txt, L["cx"], y + (1 - p) * 20, size, col, p, maxw=L["maxw"], lh=1.15); y += hs[i]
        if s.get("pill"): pill(ctx, s["pill"], L["cx"], y + 30, s.get("pill_col", "teal"), prog(t, 0.6) * a, size=L["small"])

    @staticmethod
    def number(ctx, s, t, a, L):
        text_at(ctx, s["value"], L["cx"], L["cy"], L["big"] * 1.8, s.get("col", "teal"), prog(t, 0, 0.4) * a)
        text_block(ctx, s.get("label", ""), L["cx"], L["cy"] + L["big"] * 0.9, L["small"] * 1.1, "white", prog(t, 0.4) * a, bold=False, maxw=L["maxw"])

    @staticmethod
    def bullets(ctx, s, t, a, L):
        items = s["items"]; size = s.get("size", L["med"]); y0 = L["cy"] - (len(items) * size * 1.9) / 2 + size
        if s.get("title"): text_at(ctx, s["title"], L["cx"], y0 - size * 1.6, size * 1.1, s.get("title_col", "teal"), prog(t, 0) * a)
        step = s.get("step", 0.5)
        for i, it in enumerate(items):
            txt, col = (it if isinstance(it, (list, tuple)) else (it, "white"))
            p = prog(t, 0.2 + step * i) * a; y = y0 + i * size * 1.9
            ctx.arc(L["bx"], y - size * 0.32, size * 0.22, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(col, p)); ctx.fill()
            text_block(ctx, txt, L["bx"] + size * 0.8, y, size, "white", p, bold=False, maxw=L["W"] - L["bx"] - size * 0.8 - 80, align="l")

    @staticmethod
    def steps(ctx, s, t, a, L):
        items = s["items"]; n = len(items); size = s.get("size", L["small"])
        if L["W"] > L["H"]:  # horizontal row of boxes
            gap = 40; w = min(380, (L["W"] - 200 - gap * (n - 1)) / n); x0 = L["cx"] - (n * w + (n - 1) * gap) / 2
            for i, it in enumerate(items):
                p = prog(t, 0.15 + s.get("step", 0.45) * i) * a; x = x0 + i * (w + gap); col = (TEAL, AMBER, CORAL)[i % 3]
                panel(ctx, x, L["cy"] - 110, w, 220, col, p)
                text_at(ctx, str(i + 1), x + w / 2, L["cy"] - 40, size * 1.6, col, p)
                text_block(ctx, it, x + w / 2, L["cy"] + 30, size * 0.85, "white", p, maxw=w - 30)
                if i < n - 1: arrow(ctx, x + w + 6, L["cy"], x + w + gap - 6, L["cy"], MUTED, p, w=4, head=14)
        else:
            h = 150; gap = 40; y0 = L["cy"] - (n * h + (n - 1) * gap) / 2
            for i, it in enumerate(items):
                p = prog(t, 0.15 + s.get("step", 0.45) * i) * a; y = y0 + i * (h + gap); col = (TEAL, AMBER, CORAL)[i % 3]
                panel(ctx, 120, y, L["W"] - 240, h, col, p)
                text_at(ctx, str(i + 1), 200, y + h / 2 + size * 0.5, size * 1.5, col, p)
                text_block(ctx, it, 280, y + h / 2 + size * 0.35 - (size * 0.6 if len(it) > 26 else 0), size, "white", p, maxw=L["W"] - 440, align="l")

    @staticmethod
    def bars(ctx, s, t, a, L):
        rows = s["rows"]; vmax = s.get("max", max(r[1] for r in rows)); n = len(rows)
        size = s.get("size", L["small"]); bh = s.get("bh", 64); gap = s.get("gap", 46)
        lw = s.get("label_w", L["label_w"]); x0 = L["bars_x"] + lw; wmax = L["bars_w"] - lw
        y0 = L["cy"] - (n * bh + (n - 1) * gap) / 2
        if s.get("title"): text_at(ctx, s["title"], L["cx"], y0 - 60, size, "muted", prog(t, 0) * a, bold=False)
        for i, (lab, v, *rest) in enumerate(rows):
            col = rest[0] if rest else ("teal", "amber", "coral")[i % 3]; fmt = s.get("fmt", "{:g}")
            p = prog(t, 0.2 + s.get("step", 0.5) * i, 0.6) * a; y = y0 + i * (bh + gap)
            text_at(ctx, lab, x0 - 24, y + bh * 0.68, size, "white", p, align="r")
            rrect(ctx, x0, y, wmax, bh, bh / 2); ctx.set_source_rgba(*rgba(PANEL, p)); ctx.fill()
            w = max(bh, wmax * v / vmax * prog(t, 0.2 + s.get("step", 0.5) * i, 0.9)); rrect(ctx, x0, y, w, bh, bh / 2); ctx.set_source_rgba(*rgba(col, p)); ctx.fill()
            text_at(ctx, fmt.format(v), x0 + w + 20, y + bh * 0.68, size, "white", p, align="l")

    @staticmethod
    def table(ctx, s, t, a, L):
        cols = s["cols"]; rows = s["rows"]; size = s.get("size", L["small"] * 0.9); rh = size * 1.9
        widths = s.get("widths") or [L["tw"] / len(cols)] * len(cols); tw = sum(widths); x0 = L["cx"] - tw / 2
        y0 = L["cy"] - (len(rows) + 1) * rh / 2
        panel(ctx, x0 - 20, y0 - rh * 0.75, tw + 40, (len(rows) + 1) * rh + rh * 0.3, "muted", a * prog(t, 0))
        x = x0
        for c, w in zip(cols, widths): text_at(ctx, c, x + 16, y0, size, "teal", a * prog(t, 0), align="l"); x += w
        for i, r in enumerate(rows):
            p = prog(t, 0.3 + s.get("step", 0.3) * i) * a; x = x0; hl = i in s.get("hl", [])
            if hl: rrect(ctx, x0 - 8, y0 + (i + 1) * rh - rh * 0.68, tw + 16, rh * 0.92, 10); ctx.set_source_rgba(*rgba(AMBER, 0.18 * p)); ctx.fill()
            for v, w in zip(r, widths): text_at(ctx, str(v), x + 16, y0 + (i + 1) * rh, size, "white", p, bold=hl, align="l", mono=s.get("mono", False)); x += w

    @staticmethod
    def code(ctx, s, t, a, L):
        lines = s["lines"]; size = s.get("size", L["code"]); lh = size * 1.5
        w = L["code_w"]; x0 = L["cx"] - w / 2; h = len(lines) * lh + 90; y0 = L["cy"] - h / 2
        panel(ctx, x0, y0, w, h, "teal", a * prog(t, 0), fill=DARK)
        for k, c in enumerate((CORAL, AMBER, TEAL)): ctx.arc(x0 + 34 + k * 30, y0 + 30, 9, 0, 2 * math.pi); ctx.set_source_rgba(*rgba(c, a)); ctx.fill()
        if s.get("file"): text_at(ctx, s["file"], x0 + 140, y0 + 39, 22, "muted", a, bold=False, align="l", mono=True)
        chars = int(max(0, t - 0.2) * s.get("cps", 120)); shown = 0
        for i, ln in enumerate(lines):
            y = y0 + 80 + (i + 0.8) * lh
            if i in s.get("hl", []):
                rrect(ctx, x0 + 12, y - lh * 0.78, w - 24, lh, 8); ctx.set_source_rgba(*rgba(AMBER, 0.16 * a * prog(t, 0.6))); ctx.fill()
            vis = ln[:max(0, chars - shown)] if not s.get("instant") else ln; shown += len(ln) + 1
            col = MUTED if ln.strip().startswith("#") else (TEAL if re.match(r"\s*(import|from|def|for|print|return)\b", ln) else WHITE)
            text_at(ctx, vis, x0 + 30, y, size, col, a, bold=False, align="l", mono=True)

    @staticmethod
    def matrix(ctx, s, t, a, L):
        (tn, fp), (fn, tp) = s["m"]; size = L["small"]; cs = s.get("cell", 230); x0 = L["cx"] - cs; y0 = L["cy"] - cs + 30
        for c, lab in enumerate(("died", "survived")):
            text_at(ctx, "Predicted", x0 + cs * (c + 0.5), y0 - 62, size * 0.6, "muted", a, bold=False)
            text_at(ctx, lab, x0 + cs * (c + 0.5), y0 - 22, size * 0.75, "white", a)
        for r, lab in enumerate(("died", "survived")):
            text_at(ctx, "Really", x0 - 24, y0 + cs * (r + 0.5) - 10, size * 0.6, "muted", a, bold=False, align="r")
            text_at(ctx, lab, x0 - 24, y0 + cs * (r + 0.5) + 28, size * 0.75, "white", a, align="r")
        cells = [(0, 0, tn, TEAL), (0, 1, fp, CORAL), (1, 0, fn, CORAL), (1, 1, tp, TEAL)]
        for k, (r, c, v, col) in enumerate(cells):
            p = prog(t, 0.2 + 0.35 * k) * a; hl = (r, c) in [tuple(x) for x in s.get("hl", [])]
            rrect(ctx, x0 + c * cs + 8, y0 + r * cs + 8, cs - 16, cs - 16, 18); ctx.set_source_rgba(*rgba(col, (0.45 if hl else 0.18) * p)); ctx.fill_preserve()
            ctx.set_source_rgba(*rgba(col, p)); ctx.set_line_width(3); ctx.stroke()
            text_at(ctx, str(v), x0 + c * cs + cs / 2, y0 + r * cs + cs / 2 + size * 0.5, size * 1.6, "white", p)

    @staticmethod
    def tree(ctx, s, t, a, L):
        """Small decision tree: root question, two child questions, four leaves."""
        n = s["nodes"]; cx, cy = L["cx"], L["cy"] - 170; dx = L["tree_dx"]; size = L["small"] * 0.8
        def node(x, y, txt, col, p, w=None):
            font(ctx, size); w = w or ctx.text_extents(txt).x_advance + 50
            panel(ctx, x - w / 2, y - 40, w, 80, col, p, r=40); text_at(ctx, txt, x, y + size * 0.35, size, "white", p)
        p0 = prog(t, 0.1) * a; node(cx, cy, n[0], TEAL, p0)
        for k, side in enumerate((-1, 1)):
            p = prog(t, 0.6 + 0.4 * k) * a; x = cx + side * dx
            arrow(ctx, cx + side * 40, cy + 42, x, cy + 130, MUTED, p, w=4, head=14)
            text_at(ctx, ("no", "yes")[k], (cx + x) / 2 + side * 30, cy + 80, size * 0.8, "muted", p, bold=False)
            node(x, cy + 170, n[1 + k], AMBER, p)
            for j, side2 in enumerate((-1, 1)):
                q = prog(t, 1.3 + 0.3 * (2 * k + j)) * a; xx = x + side2 * dx * 0.48
                arrow(ctx, x + side2 * 30, cy + 212, xx, cy + 300, MUTED, q, w=4, head=14)
                leaf = n[3 + 2 * k + j]; node(xx, cy + 340, leaf, CORAL if "died" in leaf.lower() else TEAL, q)

    @staticmethod
    def split(ctx, s, t, a, L):
        """Train/test split bar."""
        tr = s.get("train", 0.75); x0 = L["cx"] - L["bars_w"] / 2; w = L["bars_w"]; y = L["cy"] - 50; size = L["small"]
        p1 = prog(t, 0.1, 0.8) * a; p2 = prog(t, 0.7, 0.6) * a
        rrect(ctx, x0, y, w * tr * p1, 100, 20); ctx.set_source_rgba(*rgba(TEAL, a)); ctx.fill()
        rrect(ctx, x0 + w * tr + 10, y, w * (1 - tr) - 10, 100, 20); ctx.set_source_rgba(*rgba(AMBER, p2)); ctx.fill()
        text_at(ctx, s.get("l1", "train"), x0 + w * tr / 2, y + 64, size, BG, p1)
        text_at(ctx, s.get("l2", "test"), x0 + w * tr + w * (1 - tr) / 2 + 5, y + 64, size, BG, p2)
        if s.get("note"): text_block(ctx, s["note"], L["cx"], y + 190, size * 0.9, "muted", prog(t, 1.2) * a, bold=False, maxw=L["maxw"])

    @staticmethod
    def end(ctx, s, t, a, L):
        book(ctx, L["cx"], L["cy"] - 150, L["big"] * 1.6, prog(t, 0) * a)
        text_block(ctx, s.get("text", "AI & data explained simply + code"), L["cx"], L["cy"] + 60, L["med"], "white", prog(t, 0.3) * a, maxw=L["maxw"])
        pulse = 1 + 0.04 * math.sin(t * 5)
        ctx.save(); ctx.translate(L["cx"], L["cy"] + 200); ctx.scale(pulse, pulse); pill(ctx, s.get("cta", "SUBSCRIBE"), 0, 0, "coral", prog(t, 0.6) * a, size=L["med"], filled=True); ctx.restore()

LAYOUT = {
    "long": dict(W=1920, H=1080, cx=960, cy=470, big=96, med=48, small=40, code=31, maxw=1500, bx=360, label_w=420,
                 bars_x=260, bars_w=1400, tw=1400, code_w=1560, tree_dx=420, sub_y=950, sub_size=46, sub_max=1500),
    "short": dict(W=1080, H=1920, cx=540, cy=820, big=104, med=52, small=46, code=31, maxw=920, bx=150, label_w=330,
                  bars_x=80, bars_w=880, tw=940, code_w=1000, tree_dx=250, sub_y=1430, sub_size=62, sub_max=920),
}

def subtitles(ctx, line, lt, L, a=1):
    """Show the current group of up to 6 words, highlight the word being spoken."""
    words = line["words"]
    if not words: return
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 6 or re.search(r"[.,!?:;]$", w[0]) and len(cur) >= 3: groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = next((g for g in groups if lt <= g[-1][2] + 0.25), groups[-1])
    size = L["sub_size"]; font(ctx, size); text = " ".join(w[0] for w in g)
    lines = wrap(ctx, text, L["sub_max"]); y = L["sub_y"] - (len(lines) - 1) * size * 0.6
    if L["W"] > L["H"]:
        rrect(ctx, L["cx"] - L["sub_max"] / 2 - 30, y - size * 1.15, L["sub_max"] + 60, len(lines) * size * 1.25 + size * 0.6, 20)
        ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.fill()
    idx = 0
    for li, ln in enumerate(lines):
        ws = ln.split(" "); font(ctx, size); total = ctx.text_extents(ln).x_advance; x = L["cx"] - total / 2
        for w in ws:
            wd = g[min(idx, len(g) - 1)]; on = wd[1] - 0.05 <= lt <= wd[2] + 0.1; idx += 1
            col = AMBER if on else WHITE
            ctx.set_source_rgba(*rgba(col, a)); ctx.move_to(x, y + li * size * 1.25); ctx.show_text(w + " "); x += ctx.text_extents(w + " ").x_advance
    ctx.new_path()

def frame(content, tl, fmt, si, t):
    L = LAYOUT[fmt]; W, H = L["W"], L["H"]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_source_rgb(*BG); ctx.paint()
    g = cairo.RadialGradient(L["cx"], L["cy"], 60, L["cx"], L["cy"], W * 0.6); g.add_color_stop_rgba(0, *TEAL, 0.09); g.add_color_stop_rgba(1, *TEAL, 0); ctx.set_source(g); ctx.paint()
    sc = tl["scenes"][si]; spec = content["scenes"][si]
    # header
    if fmt == "long":
        book(ctx, 70, 62, 44); text_at(ctx, "Profs", 110, 74, 30, "white", 1, align="l"); text_at(ctx, "Book", 110 + 78, 74, 30, "teal", 1, align="l")
        if sc["title"]: text_at(ctx, sc["title"], W - 60, 74, 30, "muted", 1, bold=False, align="r")
    else:
        text_at(ctx, content.get("label", "TECH IN 60 SECONDS"), L["cx"], 250, 34, "teal")
        gt = sc["start"] + t; rrect(ctx, 140, 285, 800, 8, 4); ctx.set_source_rgba(1, 1, 1, 0.1); ctx.fill()
        rrect(ctx, 140, 285, max(8, 800 * gt / tl["total"]), 8, 4); ctx.set_source_rgba(*TEAL, 0.9); ctx.fill()
    # current line and the visual in force
    lines = sc["lines"]; cur = 0
    for i, ln in enumerate(lines):
        if t >= ln["t0"] - 0.05: cur = i
    vis_i = None
    for i in range(cur, -1, -1):
        if spec["lines"][i][1] is not None: vis_i = i; break
    if vis_i is not None:
        v = spec["lines"][vis_i][1]; vt = t - lines[vis_i]["t0"]
        nxt = next((j for j in range(vis_i + 1, len(lines)) if spec["lines"][j][1] is not None), None)
        a = 1.0
        if nxt is not None: a = 1 - prog(t, lines[nxt]["t0"] - 0.3, 0.3)
        a *= prog(t, 0, 0.3) if si > 0 or fmt == "short" else 1
        if a > 0: getattr(V, v["type"])(ctx, v, vt, a, L)
    ln = lines[cur]; lt = t
    if t <= ln["t0"] + ln["dur"] + 0.3: subtitles(ctx, ln, lt, L)
    return surf

def render_scene(content, tl, fmt, si, out):
    L = LAYOUT[fmt]; sc = tl["scenes"][si]; path = os.path.join(out, f"sc{si:02d}.mp4"); tmp = path + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{L['W']}x{L['H']}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(round(sc["dur"] * FPS))):
        p.stdin.write(bytes(frame(content, tl, fmt, si, i / FPS).get_data()))
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, path)

def finish(tl, out, final, music_vol=0.13, short=False):
    n = len(tl["scenes"])
    open(os.path.join(out, "list.txt"), "w").write("".join(f"file 'sc{i:02d}.mp4'\n" for i in range(n)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(out, "list.txt"), "-c", "copy", os.path.join(out, "video.mp4")], check=True)
    make_music(tl["total"] + 1, os.path.join(out, "music.wav"))
    flt = f"[2:a]volume={music_vol}[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(out, "video.mp4"), "-i", os.path.join(out, "voice.wav"), "-i", os.path.join(out, "music.wav"),
                    "-filter_complex", flt, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final], check=True)

def stills(content, tl, fmt, out, picks):
    for si, t in picks: frame(content, tl, fmt, si, t).write_to_png(os.path.join(out, f"still_{si}_{t}.png"))
