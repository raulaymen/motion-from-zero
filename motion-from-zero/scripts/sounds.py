"""python sounds.py <folder> : بيولد أكتر من 200 مؤثر حركة على الجهاز (WAV 44.1k). من غير نت ولا حساب ولا مكتبات."""
import array, math, pathlib, random, sys, wave
sys.stdout.reconfigure(encoding='utf-8')
SR = 44100; TAU = 2 * math.pi
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'sounds'); out.mkdir(parents=True, exist_ok=True)
def save(name, x):
    pk = max(1e-6, max(abs(v) for v in x)); f = min(len(x), 300)
    for i in range(f): x[-1 - i] *= i / f
    a = array.array('h', (int(v / pk * 26000) for v in x))
    with wave.open(str(out / (name + '.wav')), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
def rng(d): return range(int(d * SR))
def noise(d, fc, r, q=.35):
    """ضوضا بفلتر متحرك: fc(t 0..1) بالهرتز"""
    lo = bp = 0.; n = int(d * SR); o = []
    for i in range(n):
        f = 2 * math.sin(math.pi * min(9000, fc(i / n)) / SR); hi = r.uniform(-1, 1) - lo - q * bp; bp += f * hi; lo += f * bp; o.append(bp)
    return o
def click(r, k): f = 1500 + 260 * k; d = .035 + .004 * k; return [(math.sin(TAU * f * i / SR) * .6 + r.uniform(-1, 1) * .5) * math.exp(-i / SR * (190 - 8 * k)) for i in rng(d)]
def pop(r, k): f = 260 + 45 * k; return [math.sin(TAU * (f * t + f * 5 * t * t)) * math.exp(-t * (26 + k)) for t in (i / SR for i in rng(.16))]
def whoosh(r, k):
    d = .28 + .05 * k; x = noise(d, lambda u: 300 + (1300 + 260 * k) * math.sin(math.pi * u) ** 2, r); n = len(x); return [v * math.sin(math.pi * i / n) ** 2 for i, v in enumerate(x)]
def swipe(r, k):
    d = .14 + .015 * k; x = noise(d, lambda u: 900 + (4200 + 200 * k) * (u if k % 2 else 1 - u), r, .5); n = len(x); return [v * math.sin(math.pi * i / n) for i, v in enumerate(x)]
def impact(r, k):
    f = 78 - 3 * k; return [(math.sin(TAU * f * t * math.exp(-t * 2)) + r.uniform(-1, 1) * .35 * math.exp(-t * 45)) * math.exp(-t * (6 + .5 * k)) for t in (i / SR for i in rng(.7))]
def ding(r, k): f = 620 * 2 ** (k / 12); return [sum(math.sin(TAU * f * m * t) * a * math.exp(-t * q) for m, a, q in ((1, 1, 5), (2.76, .4, 9), (5.4, .18, 15))) for t in (i / SR for i in rng(.8))]
def tick(r, k): f = 2400 + 180 * k; return [math.sin(TAU * f * i / SR) * math.exp(-i / SR * 260) for i in rng(.03)]
def riser(r, k):
    d = .8 + .12 * k; x = noise(d, lambda u: 250 + 5200 * u * u, r, .4); n = len(x); return [(v * .7 + .3 * math.sin(TAU * (180 + 40 * k + 500 * (i / n) ** 2) * i / SR * .5)) * (i / n) ** 2 for i, v in enumerate(x)]
def glitch(r, k):
    o = []
    while len(o) < int((.22 + .02 * k) * SR): f = r.choice([90, 180, 420, 900, 1800, 3600]); m = int(r.uniform(.008, .035) * SR); g = r.choice([0, .5, 1]); o += [g * (1 if math.sin(TAU * f * i / SR) > 0 else -1) for i in range(m)]
    return o
def typing(r, k):
    o = [0.] * int((.5 + .08 * k) * SR); p = 0
    while p < len(o) - 1500:
        f = r.uniform(1300, 2600)
        for i in range(1200): o[p + i] += (math.sin(TAU * f * i / SR) * .4 + r.uniform(-1, 1)) * math.exp(-i / SR * 230) * r.uniform(.7, 1)
        p += int(r.uniform(.06, .12) * SR)
    return o
def bubble(r, k): f = 420 + 60 * k; return [math.sin(TAU * (f * t + 1800 * t * t * t * 8)) * math.exp(-t * 30) * min(1, t * 300) for t in (i / SR for i in rng(.13))]
def sparkle(r, k):
    o = [0.] * int(.9 * SR)
    for j in range(7 + k % 4):
        f = 1600 * 2 ** (r.choice([0, 2, 4, 7, 9, 12, 14]) / 12) * (1 + k * .03); s = int(j * .06 * SR)
        for i in range(int(.35 * SR)): o[s + i] += math.sin(TAU * f * i / SR) * math.exp(-i / SR * 14)
    return o
def scratch(r, k):
    d = .3 + .06 * k; x = noise(d, lambda u: 2600 + 900 * math.sin(u * (18 + k * 2)), r, .6); n = len(x); return [v * (.35 + .65 * abs(math.sin(i / n * (9 + k)))) * math.sin(math.pi * i / n) ** .5 for i, v in enumerate(x)]
def sub(r, k): f = 62 - 2 * k; return [math.sin(TAU * f * t * math.exp(-t * (.6 + .05 * k))) * math.exp(-t * 2.4) * min(1, t * 120) for t in (i / SR for i in rng(1.1))]
def blip(r, k): f = 330 * 2 ** ([0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19, 21, 24][k] / 12); return [(1 if math.sin(TAU * f * i / SR) > 0 else -1) * math.exp(-i / SR * 24) for i in rng(.14)]
KIT = {'click': click, 'pop': pop, 'whoosh': whoosh, 'swipe': swipe, 'impact': impact, 'ding': ding, 'tick': tick, 'riser': riser, 'glitch': glitch, 'typing': typing, 'bubble': bubble, 'sparkle': sparkle, 'scratch': scratch, 'sub': sub, 'blip': blip}
n = 0
for name, fn in KIT.items():
    for k in range(14): save(f'{name}_{k + 1:02d}', fn(random.Random(f'{name}{k}'), k)); n += 1
print(n, 'مؤثر في', out)
