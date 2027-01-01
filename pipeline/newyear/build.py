import sys, subprocess, os, cairo
sys.path.insert(0, '/home/claude/profsbook/pb')
from pb import *
U = '/mnt/user-data/uploads/'
A = U + '20261231_212819.mp4'; C = U + 'ae7ce1b9-20261231_213334.mp4'
SEG = [(C, 1.8), (A, 34), (C, 99), (C, 104), (C, 141.9), (A, 138.6), (C, 195.4), (A, 148), (A, 170), (C, 262.6), (C, 275)]
D = 3.0
os.makedirs('seg', exist_ok=True)
for i, (f, t) in enumerate(SEG):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-t', str(D), '-i', f,
        '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,eq=saturation=1.15:contrast=1.05',
        '-af', f'aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.15,afade=t=out:st={D-0.2}:d=0.2',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac', '-b:a', '160k', f'seg/{i:02d}.mp4'], check=True)
# end card background: last frame blurred, 4s
END = 4.0
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.1', '-i', 'seg/10.mp4', '-frames:v', '1', '-vf', 'boxblur=20:2,eq=brightness=-0.25', 'endbg.png'], check=True)
W, H = 1080, 1920
def card(path, lines, logo_y=None, panel=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if panel:
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0.55); g.add_color_stop_rgba(0.45, 0, 0, 0, 0.0); c.set_source(g); c.paint()
    if logo_y:
        book(c, W/2 - 150, logo_y, 70); text_at(c, "Profs", W/2 - 90, logo_y + 18, 64, "white", align="l"); text_at(c, "Book", W/2 + 70, logo_y + 18, 64, "teal", align="l")
    for (txt, y, size, col, bold) in lines: text_at(c, txt, W/2, y, size, col, bold=bold)
    s.write_to_png(path)
card('title.png', [("Happy New Year", 300, 104, "white", True), ("2027", 480, 150, "amber", True), ("from ProfsBook", 590, 60, "teal", True)], panel=True)
card('end.png', [("Happy New Year", 780, 100, "white", True), ("2027", 910, 120, "amber", True), ("Thank you for learning with me", 1040, 54, "white", False), ("this year", 1110, 54, "white", False),
                 ("New AI and data tutorials every week", 1260, 46, "teal", False), ("+ free code", 1330, 50, "amber", True)], logo_y=560)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(END), '-i', 'endbg.png', '-loop', '1', '-t', str(END), '-i', 'end.png',
    '-f', 'lavfi', '-t', str(END), '-i', 'anullsrc=r=48000:cl=stereo',
    '-filter_complex', '[1:v]format=rgba,fade=t=in:st=0:d=0.6:alpha=1[o];[0:v]scale=1080:1920,fps=30,format=yuv420p[b];[b][o]overlay=0:0,format=yuv420p[v]',
    '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac', '-b:a', '160k', 'seg/99.mp4'], check=True)
open('list.txt', 'w').write(''.join(f"file 'seg/{i:02d}.mp4'\n" for i in range(len(SEG))) + "file 'seg/99.mp4'\n")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'joined.mp4'], check=True)
total = len(SEG) * D + END
make_music(total + 1, 'music.wav', seed=7)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'joined.mp4', '-loop', '1', '-t', '3.6', '-i', 'title.png', '-i', 'music.wav',
    '-filter_complex',
    '[1:v]format=rgba,fade=t=in:st=0.2:d=0.5:alpha=1,fade=t=out:st=3.0:d=0.6:alpha=1[t];[0:v][t]overlay=0:0:eof_action=pass,format=yuv420p[v];'
    f'[0:a]volume=0.8[fx];[2:a]volume=0.35,afade=t=out:st={total-2}:d=2[m];[fx][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]',
    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart',
    'ProfsBook_Happy_New_Year_2027.mp4'], check=True)
# cover
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '28', '-i', 'joined.mp4', '-frames:v', '1', 'cover_bg.png'], check=True)
s = cairo.ImageSurface.create_from_png('cover_bg.png'); c = cairo.Context(s)
cs = cairo.ImageSurface.create_from_png('title.png'); c.set_source_surface(cs, 0, 0); c.paint()
s.write_to_png('ProfsBook_Happy_New_Year_2027_cover.png')
print('total', total)
