import sys, os, importlib.util, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pb
spec = importlib.util.spec_from_file_location("content", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
out_root = sys.argv[2]; mode = sys.argv[3]; only = sys.argv[4:]
for sh in m.SHORTS:
    if only and sh["id"] not in only: continue
    out = os.path.join(out_root, sh["id"]); os.makedirs(out, exist_ok=True)
    tl = pb.make_voice(sh, out, gap=0.25, scene_gap=0.6, lead=0.3)
    print(sh["id"], f"{tl['total']:.1f}s")
    if mode == "stills":
        sc = tl["scenes"][0]; pb.stills(sh, tl, "short", out, [(0, round(l["t0"] + 1.2, 1)) for l in sc["lines"]])
    elif mode == "render":
        for i in range(len(tl["scenes"])): pb.render_scene(sh, tl, "short", i, out)
        pb.finish(tl, out, os.path.join(out_root, f"ProfsBook_Short_{sh['id']}.mp4"), music_vol=0.10)
