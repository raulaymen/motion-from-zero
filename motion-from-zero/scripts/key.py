"""python key.py open|check : مفتاح ElevenLabs في ملف محلي. القيمة مش بتتطبع أبدا."""
import os, pathlib, subprocess, sys, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
P = pathlib.Path('.motion/elevenlabs.key.txt')
def load(): return os.environ.get('ELEVENLABS_API_KEY') or (P.read_text(encoding='utf-8-sig').strip() if P.exists() else '')
if __name__ == '__main__':
    if sys.argv[1:] == ['open']:
        P.parent.mkdir(exist_ok=True); P.touch()
        if sys.platform == 'win32': os.startfile(P)
        else: subprocess.run(['open' if sys.platform == 'darwin' else 'xdg-open', str(P)])
        print('الزق المفتاح في الملف اللي اتفتح، احفظه، واقفله، واكتب: تم')
    else:
        k = load()
        if not k: sys.exit('الملف فاضي')
        try: urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io/v1/voices', headers={'xi-api-key': k}), timeout=30); print('المفتاح شغال')
        except Exception as e: sys.exit(f'المفتاح مش شغال أو ناقصه صلاحية الأصوات: {getattr(e, "code", e)}')
