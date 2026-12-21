"""python check.py video.mp4 [final.mp4] : فحص بالأرقام. ولو فيه ملفين بيقارن بينهم."""
import re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
def ff(a): return subprocess.run(['ffmpeg', '-hide_banner'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
def one(v):
    e = ff(['-i', v, '-vf', 'scale=480:-2,blackdetect=d=0.4:pix_th=0.06,freezedetect=n=0.0005:d=1.5', '-af', 'ebur128=peak=true', '-f', 'null', '-'])
    print('==', v); t = re.search(r'Duration: ([\d:.]+)', e); print('الطول', t and t[1])
    for n, p in (('شاشة سودا', r'black_start:([\d.]+)'), ('صورة واقفة أكتر من 1.5 ثانية عند', r'freeze_start: ([\d.]+)')): m = re.findall(p, e); print(n, m[:20] or 'لا')
    i = re.findall(r'I:\s+(-?[\d.]+) LUFS', e); k = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)
    print('علو الصوت', (i or ['مفيش صوت'])[-1], 'LUFS | الذروة', (k or ['-'])[-1], 'dB')
for f in sys.argv[1:3]: one(f)
if len(sys.argv) > 2:
    e = ff(['-i', sys.argv[1], '-i', sys.argv[2], '-lavfi', '[0:v]scale=640:360,fps=10[a];[1:v]scale=640:360,fps=10[b];[a][b]ssim=stats_file=-', '-an', '-f', 'null', '-']); m = re.search(r'All:([\d.]+)', e); print('التشابه بين الملفين', m and m[1], '(أقل من 0.95 راجع الفرق)')
