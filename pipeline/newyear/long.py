import sys, subprocess, os, cairo
sys.path.insert(0, '/home/claude/profsbook/pb')
from pb import *
U = '/mnt/user-data/uploads/'
A = U + '20261231_212819.mp4'; B = U + '4e46e6ef-20261231_213301.mp4'; C = U + 'ae7ce1b9-20261231_213334.mp4'
SEG = [(A, 30, 70, 'p'), (A, 136, 45, 'p'), (B, 0, 17, 'l'), (C, 0, 40, 'p'), (C, 88, 45, 'p'), (C, 190, 35, 'p'), (C, 252, 36, 'p')]
os.makedirs('lseg', exist_ok=True)
PORT = '[0:v]split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:3,eq=brightness=-0.12[bg];[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,setsar=1,fps=30,eq=saturation=1.12:contrast=1.04'
LAND = '[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,fps=30,eq=saturation=1.12:contrast=1.04'
for i, (f, t, d, k) in enumerate(SEG):
    if os.path.exists(f'lseg/{i:02d}.mp4'): continue
    vf = (PORT if k == 'p' else LAND) + f',fade=t=in:d=0.4,fade=t=out:st={d-0.4}:d=0.4[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-t', str(d), '-i', f, '-filter_complex', vf,
        '-map', '[v]', '-map', '0:a', '-af', f'aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.4,afade=t=out:st={d-0.5}:d=0.5',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '26', '-maxrate', '2400k', '-bufsize', '4800k', '-c:a', 'aac', '-b:a', '160k', f'lseg/{i:02d}.mp4'], check=True)
W, H = 1920, 1080
def card(path, lines, logo_y=None, bg=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if bg: c.set_source_rgb(*BG); c.paint()
    if logo_y:
        book(c, W/2 - 160, logo_y, 76); text_at(c, "Profs", W/2 - 96, logo_y + 20, 70, "white", align="l"); text_at(c, "Book", W/2 + 76, logo_y + 20, 70, "teal", align="l")
    for (txt, y, size, col, bold) in lines: text_at(c, txt, W/2, y, size, col, bold=bold)
    s.write_to_png(path)
card('lintro.png', [("Happy New Year", 460, 120, "white", True), ("2027", 650, 160, "amber", True), ("New Year's Eve fireworks in Melbourne", 800, 52, "white", False)], logo_y=260, bg=True)
card('lend.png', [("Happy New Year 2027", 450, 100, "white", True), ("Thank you for learning with me this year", 580, 56, "white", False),
                  ("New AI and data tutorials every week, with free code", 690, 50, "teal", False), ("Subscribe so you don't miss the next one", 790, 50, "amber", True)], logo_y=260, bg=True)
for name, d in (('lintro', 6), ('lend', 8)):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(d), '-i', name + '.png', '-f', 'lavfi', '-t', str(d), '-i', 'anullsrc=r=48000:cl=stereo',
        '-vf', f'format=yuv420p,fps=30,fade=t=in:d=0.6,fade=t=out:st={d-0.6}:d=0.6', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', f'lseg/{name}.mp4'], check=True)
files = ['lseg/lintro.mp4'] + [f'lseg/{i:02d}.mp4' for i in range(len(SEG))] + ['lseg/lend.mp4']
open('llist.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'llist.txt', '-c', 'copy', 'ljoined.mp4'], check=True)
total = 6 + sum(s[2] for s in SEG) + 8
make_music(total + 1, 'lmusic.wav', seed=11)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'ljoined.mp4', '-i', 'lmusic.wav', '-filter_complex',
    f'[0:a]volume=0.85[fx];[1:a]volume=0.3,afade=t=in:d=2,afade=t=out:st={total-3}:d=3[m];[fx][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]',
    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', 'ProfsBook_New_Year_2027_Fireworks_5min.mp4'], check=True)
print('total', total)
