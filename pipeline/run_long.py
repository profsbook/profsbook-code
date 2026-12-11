import sys, os, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pb, json
spec = importlib.util.spec_from_file_location("content", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
out = sys.argv[2]; mode = sys.argv[3]; os.makedirs(out, exist_ok=True)
if mode == "voice":
    tl = pb.make_voice(m.CONTENT, out); print(f"total {tl['total']:.1f}s")
    for i, s in enumerate(tl["scenes"]): print(i, f"{s['start']:.0f}", s["title"])
else:
    tl = json.load(open(os.path.join(out, "timeline.json")))
    if mode == "stills":
        picks = [(i, round(l["t0"] + 2.0, 1)) for i, s in enumerate(tl["scenes"]) for l in s["lines"]]
        pb.stills(m.CONTENT, tl, "long", out, picks)
    elif mode == "scene":
        pb.render_scene(m.CONTENT, tl, "long", int(sys.argv[4]), out)
    elif mode == "finish":
        pb.finish(tl, out, sys.argv[4])
