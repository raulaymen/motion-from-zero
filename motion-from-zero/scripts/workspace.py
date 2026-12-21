"""python workspace.py <folder> : بيعمل فولدرات المشروع من غير ما يمسح حاجة موجودة."""
import pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
r = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
for d in ('خام', 'إلهام', 'جاهز', '.motion/projects', '.motion/sounds'): (r / d).mkdir(parents=True, exist_ok=True)
for f, t in {'.motion/TASTE.md': '# ملف الذوق\n\n## الإحساس\n## الألوان\n## الخط\n## الحركة\n## الصوت\n## ممنوع\n', '.motion/STATE.md': '# الهدف\n\n# وصلنا لهنا\n\n# الخطوة الجاية\n'}.items():
    p = r / f
    if not p.exists(): p.write_text(t, encoding='utf-8')
g = r / '.gitignore'
if not g.exists(): g.write_text('.motion/elevenlabs.key.txt\n', encoding='utf-8')
print('جاهز:', r)
