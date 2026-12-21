"""python measure.py video.mp4 [out_dir] : الطول والقطعات ونسبة الحركة وورقة صور. للدراسة بس."""
import json, pathlib, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
v = sys.argv[1]; o = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '.motion/study'); o.mkdir(parents=True, exist_ok=True)
run = lambda a: subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace')
p = json.loads(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height,r_frame_rate', '-of', 'json', v]).stdout)
d = float(p['format']['duration']); s = next(x for x in p['streams'] if x['codec_type'] == 'video')
cuts = [round(float(x), 2) for x in re.findall(r'pts_time:([\d.]+)', run(['ffmpeg', '-i', v, '-vf', "scale=320:-2,select='gt(scene,0.28)',showinfo", '-an', '-f', 'null', '-']).stderr)]
still = sum(float(x) for x in re.findall(r'freeze_duration: ([\d.]+)', run(['ffmpeg', '-i', v, '-vf', 'scale=320:-2,freezedetect=n=0.001:d=0.25', '-an', '-f', 'null', '-']).stderr))
sheet = o / 'sheet.jpg'; run(['ffmpeg', '-y', '-v', 'error', '-i', v, '-vf', f'fps={min(4, 48 / d):.4f},scale=240:-2,tile=8x6', '-frames:v', '1', str(sheet)])
r = {'seconds': round(d, 2), 'size': f"{s['width']}x{s['height']}", 'fps': s['r_frame_rate'], 'cuts': cuts, 'shots': len(cuts) + 1, 'moving_percent': round(100 * (1 - min(1, still / d))), 'sheet': str(sheet)}
(o / 'measure.json').write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding='utf-8'); print(json.dumps(r, ensure_ascii=False, indent=1))
