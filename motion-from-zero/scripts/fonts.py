"""python fonts.py <folder> : ورقة الخطوط العربي المجانية، كل خط مكتوب بنفسه."""
import pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
H = {'Katibeh': 'كاتبة', 'Lalezar': 'لاله زار', 'Aref Ruqaa': 'عارف رقعة', 'Reem Kufi': 'ريم كوفي', 'Lemonada': 'ليموناضة', 'Changa': 'تشانجا', 'Rakkas': 'رقاص'}
B = {'Alexandria': 'الإسكندرية', 'Cairo': 'القاهرة', 'Tajawal': 'تجوال', 'Almarai': 'المراعي', 'IBM Plex Sans Arabic': 'بلكس', 'Markazi Text': 'مركزي', 'Amiri': 'أميري', 'Noto Kufi Arabic': 'نوتو كوفي'}
row = lambda f, n, t: f'<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #ddd"><span style="font:400 46px/1.7 \'{f}\'">{t}</span><small>{n} · {f}</small></div>'
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.') / 'الخطوط.html'
p.write_text('<!doctype html><html dir="rtl" lang="ar"><meta charset="utf-8"><title>الخطوط</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?' + '&'.join('family=' + f.replace(' ', '+') for f in (*H, *B)) + '&display=swap"><body style="max-width:900px;margin:40px auto;background:#f6f1e4;font-family:sans-serif"><h2>عناوين</h2>' + ''.join(row(f, n, 'القهوة بدأت من راعي غنم') for f, n in H.items()) + '<h2>نص</h2>' + ''.join(row(f, n, 'من راعي غنم في الحبشة لحد بيتك') for f, n in B.items()), encoding='utf-8'); print(p)
