"""بيفحص الأدوات بس، مش بيثبت حاجة."""
import shutil, subprocess, sys
def ver(c):
    p = shutil.which(c[0])
    if not p: return None
    try: return (subprocess.run([p] + c[1:], capture_output=True, text=True, timeout=30).stdout or '').splitlines()[0][:60]
    except Exception: return None
sys.stdout.reconfigure(encoding='utf-8')
miss = 0
for name, cmd in {'Python': [sys.executable, '--version'], 'Node': ['node', '--version'], 'npx': ['npx', '--version'], 'FFmpeg': ['ffmpeg', '-version'], 'FFprobe': ['ffprobe', '-version']}.items():
    v = ver(cmd); miss += v is None
    print(('OK   ' if v else 'ناقص ') + name, v or '')
print('كله جاهز' if not miss else f'ناقص {miss}')
sys.exit(1 if miss else 0)
