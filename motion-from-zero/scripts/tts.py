"""بيصرف رصيد ماعدا voices، استأذن الأول.
python tts.py voices
python tts.py design وصف.txt نص_تجربة.txt فولدر      (نص التجربة من 100 لـ 1000 حرف، بيطلع 3 نسخ)
python tts.py keep GENERATED_ID "اسم الصوت" وصف.txt
python tts.py say VOICE_ID نص.txt صوت.mp3 [model]"""
import base64, json, pathlib, sys, urllib.request
from key import load
sys.stdout.reconfigure(encoding='utf-8')
def api(p, body=None):
    r = urllib.request.Request('https://api.elevenlabs.io/v1/' + p, data=json.dumps(body).encode() if body else None, headers={'xi-api-key': load(), 'Content-Type': 'application/json'}); return json.load(urllib.request.urlopen(r, timeout=300))
if sys.argv[1] == 'voices':
    for v in api('voices')['voices']: print(v['voice_id'], v['name'], v.get('labels', {}))
elif sys.argv[1] == 'design':
    o = pathlib.Path(sys.argv[4]); o.mkdir(parents=True, exist_ok=True); rd = lambda i: pathlib.Path(sys.argv[i]).read_text(encoding='utf-8').strip()
    for i, v in enumerate(api('text-to-voice/design', {'voice_description': rd(2), 'text': rd(3), 'model_id': 'eleven_multilingual_ttv_v2'})['previews'], 1):
        (o / f'صوت_{i}.mp3').write_bytes(base64.b64decode(v['audio_base_64'])); print(i, v['generated_voice_id'])
elif sys.argv[1] == 'keep':
    print(api('text-to-voice', {'voice_name': sys.argv[3], 'voice_description': pathlib.Path(sys.argv[4]).read_text(encoding='utf-8').strip(), 'generated_voice_id': sys.argv[2]})['voice_id'])
else:
    _, _, vid, src, out = sys.argv[:5]; text = pathlib.Path(src).read_text(encoding='utf-8'); print(len(text), 'حرف')
    d = api(f'text-to-speech/{vid}/with-timestamps', {'text': text, 'model_id': sys.argv[5] if len(sys.argv) > 5 else 'eleven_multilingual_v2'}); pathlib.Path(out).write_bytes(base64.b64decode(d['audio_base64']))
    a = d['alignment']; words = []; cur = None
    for c, s, e in zip(a['characters'], a['character_start_times_seconds'], a['character_end_times_seconds']):
        if c.isspace(): cur = None; continue
        if cur is None: cur = [c, s, e]; words.append(cur)
        else: cur[0] += c; cur[2] = e
    pathlib.Path(out).with_suffix('.json').write_text(json.dumps(words, ensure_ascii=False), encoding='utf-8'); print(len(words), 'كلمة')
