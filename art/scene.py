import random, math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from px import *

MODE = sys.argv[1] if len(sys.argv) > 1 else 'winter'  # winter, new-year, spring, summer or autumn
NEW_YEAR = MODE == 'new-year'  # the same village, with fireworks and the fox's family
SPRING = MODE == 'spring'  # dawn, cherry blossom and a kit with big ears
SUMMER = MODE == 'summer'  # dusk, fireflies and a fox that is all legs
AUTUMN = MODE == 'autumn'  # golden hour, falling leaves and a second fox
MILD = SPRING or SUMMER or AUTUMN
COLD = not MILD
R = random.Random(29)
out = []
add = out.append
lerp = lambda a, b, t: a + (b - a) * t

# ---------- sky ----------
sky = ['#2b2742', '#3b2e4a', '#50374e', '#6b434e', '#8a524c', '#ab6748', '#cb8348', '#e4a352', '#f7c96e'] if AUTUMN else ['#0c1a33', '#0f2544', '#133354', '#184664', '#235e72', '#3f7a7c', '#7d9576', '#c9a76a', '#f0a45c'] if SUMMER else ['#1f1b3f', '#2b2350', '#3b2c62', '#513772', '#6e4580', '#8f5688', '#b16b8d', '#d18690', '#eaa895'] if SPRING else ['#080d22', '#0a1129', '#0d1631', '#101c3a', '#142345', '#192b51', '#1f345e', '#27406c', '#324d7b']
edges = [30, 54, 76, 95, 112, 127, 141, 155] if AUTUMN else [20, 38, 56, 73, 89, 104, 121, 141] if SUMMER else [26, 50, 73, 95, 116, 136, 155, 173]
y0 = 0
for i, c in enumerate(sky):
    y1 = edges[i] if i < len(edges) else 205
    add(f'<path fill="{c}" d="M0 {y0}h{W}v{y1 - y0}h-{W}z"/>')
    if i:
        p = sky[i]
        for k, (dy, den) in enumerate([(-7, 1), (-5, 1), (-4, 2), (-3, 2), (-2, 2), (-1, 3)]):
            add(dither(y0 + dy, p, den, (k * 2) % 4 if den != 2 else k % 2))
    y0 = y1

# milky dust and stars
L = Layer(); n = noise2(5, 26, 14)
for _ in range(1500 if COLD else 0):
    x = R.randrange(W); y = R.randrange(150)
    band = abs((y - 20) - (x - 150) * .28)
    if R.random() < max(0, 1 - band / 34) * .55 * n(x, y):
        L.px(x, y, R.choice(['#1c2a55', '#26376a', '#33467c']))
for _ in range(150 if COLD else 0):
    x, y = R.randrange(W), int(R.random() ** 1.4 * 165)
    L.px(x, y, R.choice(['#4a5f96', '#6d84bb', '#9fb5e0', '#dfe9ff', '#ffe9c4']))
if SPRING:
    for _ in range(34): L.px(R.randrange(W), int(R.random() ** 1.6 * 70), R.choice(['#6a5a96', '#9a86c0', '#e8d8f0']))
if SUMMER:
    for _ in range(150): L.px(R.randrange(W), int(R.random() ** 1.5 * 112), R.choice(['#2f5578', '#5f8aa6', '#a8c8d0', '#fff0cc']))
add(L)
for g in range(0 if SPRING or AUTUMN else 3):
    L = Layer()
    for _ in range(8):
        L.px(R.randrange(W), R.randrange(130), '#ffffff')
    for _ in range(2):
        x, y = R.randrange(20, W - 20), R.randrange(16, 95)
        L.rect(x - 2, y, 5, 1, '#6d84bb'); L.rect(x, y - 2, 1, 5, '#6d84bb')
        L.rect(x - 1, y, 3, 1, '#c9d8fa'); L.rect(x, y - 1, 1, 3, '#c9d8fa'); L.px(x, y, '#ffffff')
    add(L.svg(f'class="t" style="animation-delay:-{g * 3}s"'))

# ---------- aurora: curtains made of rays, in three groups that shimmer apart ----------
def curtain(seed, base, amp, tall, cols, op):
    a, b, c = noise(seed, 70), noise(seed + 1, 9), noise(seed + 2, 34)
    groups = [Layer() for _ in range(3)]
    for x in range(0, W, 4):
        y = base + (a(x) - .5) * 2 * amp + math.sin(x / 38 + seed) * 5
        power = max(0, c(x) * 1.5 - .3)
        t = int(tall * (.35 + .8 * b(x)) * min(1, power + .15))
        if t < 5: continue
        g = groups[(x // 4 * 7 // 5) % 3]
        cut = [.12, .34, .62, 1]; prev = 0
        for q, col in zip(cut, cols):
            v = int(t * q)
            g.rect(x, y - v, 4, v - prev, col); prev = v
        g.rect(x, y, 4, 1, cols[1]); g.rect(x + 1, y + 1, 2, 2, cols[2])
    for i, g in enumerate(groups):
        add(g.svg(f'class="n" opacity="{op}" style="animation-delay:-{i * 5 + seed % 7}s"'))
if MODE == 'winter': curtain(11, 72, 20, 46, ['#8df5c4', '#46c99a', '#2f8f95', '#4a559f'], .34)
if MODE == 'winter': curtain(41, 102, 16, 36, ['#7fe6d0', '#3aa99f', '#3a6fa5', '#5a4a9c'], .24)

# ---------- moon ----------
mx, my, mr = (50, 127, 19) if AUTUMN else (80, 54, 11) if SUMMER else (78, 52, 13) if COLD else (86, 127, 17)
for r, o in ((38, .03), (30, .04), (23, .06), (17, .09)) if COLD or SUMMER else ((74, .05), (56, .06), (41, .08), (30, .10), (21, .16)):
    L = Layer(); L.disc(mx, my, r, '#cfe0ff' if COLD else '#ffeec4' if SUMMER else '#ffd27a' if AUTUMN else '#ffd9a8'); add(L.svg(f'opacity="{o}"'))
L = Layer(); L.disc(mx, my, mr, '#f6f0d8' if COLD else '#ffe0a0')
if AUTUMN: L.disc(mx, my, mr, '#ffd27a'); L.disc(mx - 1, my - 2, mr - 3, '#ffe9a8'); L.disc(mx - 2, my - 4, mr - 8, '#fff6d0')
if SPRING:
    L.disc(mx, my - 2, mr - 4, '#fff0c0')
    for k, w in ((3, 1), (7, 2), (11, 2)):
        for x, y in [q for q in L.p if 0 <= q[1] - my - k < w]: L.px(x, y, '#ffb87c')
if SUMMER: L.p = {(x, y): '#fff3cc' for x, y in L.p if math.hypot(x - mx - 5, y - my + 3) > 10.5}  # a young moon
for j in range(-mr, mr + 1) if COLD else ():
    for i in range(-mr, mr + 1):
        if (mx + i, my + j) in L.p:
            d = math.hypot(i + 5, j + 5)
            if d > 15 or (d > 13.5 and (i + j) % 2): L.px(mx + i, my + j, '#cfc6a6')
            elif d > 11.5 or (d > 10 and (i + j) % 2): L.px(mx + i, my + j, '#e6dfc1')
            elif d < 4: L.px(mx + i, my + j, '#fffbea')
for x, y, w, h in [] if MILD else [(-7, -3, 4, 3), (-6, -4, 2, 1), (1, 2, 5, 3), (2, 5, 3, 1), (-3, 6, 3, 2), (3, -7, 3, 2), (-1, -2, 2, 1), (7, -1, 2, 2)]:
    L.rect(mx + x, my + y, w, h, '#d3caa9'); L.rect(mx + x, my + y, w, 1, '#bdb38f')
add(L)

if MILD:
    # clouds: flat undersides lit from below
    TINT = ['#ffc9b8', '#f3a3a8', '#c97f9f', '#96649a', '#ffdcc4', '#3b2c62'] if SPRING else ['#ffe3a4', '#f0b070', '#c08058', '#85585a', '#fff0c4', '#33233a'] if AUTUMN else ['#ffcf8c', '#eda878', '#b48a7c', '#6d7f82', '#ffe2a4', '#0f2a3c']
    def cloud(x, y, w, h, seed):
        L = Layer(); f = noise(seed, 7); g = noise(seed + 1, 19)
        for i in range(w):
            q = math.sin(math.pi * i / w) ** .6; t = int(h * q * (.45 + .75 * f(i)) * (.6 + .6 * g(i))) + 1
            for j in range(t): L.px(x + i, y - j, TINT[0] if j < 1 else TINT[1] if j < t * .4 else TINT[2] if j < t * .75 else TINT[3])
            if q > .5 and i % 9 < 6: L.px(x + i, y + 1, TINT[4])
        return L
    for x, y, w, h, k in [(118, 66, 92, 11, 1), (262, 50, 118, 13, 2), (392, 88, 84, 10, 3), (10, 84, 58, 8, 4), (196, 96, 70, 7, 5)] if SPRING else [(96, 88, 96, 9, 1), (236, 62, 128, 12, 2), (382, 98, 88, 8, 3), (10, 66, 74, 8, 4), (330, 118, 58, 6, 5)] if AUTUMN else [(132, 112, 84, 7, 1), (286, 98, 120, 9, 2), (404, 118, 66, 6, 3), (14, 100, 60, 6, 4)]:
        add(cloud(x, y, w, h, k * 7).svg(f'class="c{k % 2 + 1}" opacity=".78"'))
    # a few birds on their way home
    for k, up in enumerate((1, 0)):
        L = Layer()
        for x, y in [(0, 0), (11, 5), (12, -5), (23, 9), (25, -8)] + ([(34, 14), (37, -12), (46, 18), (50, -15)] if AUTUMN else []):
            for i, j in ((-3, 0), (-2, -1), (-1, 0), (0, 1), (1, 0), (2, -1), (3, 0)) if up else ((-3, 2), (-2, 1), (-1, 0), (0, 0), (1, 0), (2, 1), (3, 2)): L.px(300 + x + i, 78 + y + j, TINT[5])
        frame = L.svg('class="w%d"%s' % (k + 1, ' opacity="0"' if k else '')); add(f'<g class="bd">{frame}</g>')

# ---------- fireworks: each shape is painted once as seven frames, then set off in many colors ----------
PERIOD, FRAME = 20, .42
BURSTS = [(400, 58, 0, '#ff8fae'), (126, 84, 2, '#7fdcff'), (238, 54, 1, '#ffd27a'), (352, 92, 2, '#8df2b8'), (46, 100, 0, '#ff9a78'), (428, 84, 1, '#ffe2a0'), (174, 60, 0, '#b9a6ff'), (306, 66, 2, '#ff9df0'), (112, 96, 1, '#ffc58a'), (376, 70, 0, '#8fc8ff')]
LAKE = []

def frames(kind):
    rays, reach, fall = [((18, 36), (10, 21)), ((14, 33),), ((13, 23), (7, 12))][kind], None, [9, 20, 7][kind]
    rr = random.Random(kind + 3); parts = []
    for n, r in rays:
        parts += [((i + rr.random() * .35) / n * math.tau, r * rr.uniform(.9, 1.06)) for i in range(n)]
    where = lambda a, r, t: (math.cos(a) * r * (1 - (1 - min(1, t)) ** 2.4), math.sin(a) * r * .94 * (1 - (1 - min(1, t)) ** 2.4) + fall * t ** 2.6)
    for f, t in enumerate([.1, .26, .44, .62, .8, .96, 1.1]):
        L = Layer(); tail = ([.1, .16, .2, .2, .13, .06, 0], [.1, .2, .32, .42, .42, .34, .24], [.1, .16, .18, .16, .1, .04, 0])[kind][f]
        for i, (a, r) in enumerate(parts):
            if f == 6 and i % 2: continue
            for k in range(7):
                x, y = where(a, r, max(0, t - tail * (1 - k / 6)))
                if f > 3 and k % 2 and kind != 1: continue
                L.px(round(x), round(y), 'currentColor')
            x, y = where(a, r, t)
            if f in (1, 2, 3) or (f in (4, 5) and i % 3 == 0): L.px(round(x), round(y), '#fffbe8')
        if f == 0: L.disc(0, 0, 2, '#fffbe8')
        yield L.svg(free=True), [1, 1, 1, 1, .9, .7, .4][f]

if NEW_YEAR:
    defs = ''
    for kind in range(3):
        for f, (art, o) in enumerate(frames(kind)): defs += f'<g id="{"abc"[kind]}{f}" opacity="{o}">{art}</g>'
    L = Layer(); L.disc(0, 0, 40, 'currentColor'); defs += f'<g id="g">{L.svg(free=True)}</g>'
    L = Layer()
    for y, x, w in [(0, -5, 9), (2, -9, 7), (2, 3, 6), (4, -6, 14), (6, -11, 6), (6, 0, 11), (8, -4, 8), (10, -8, 5), (10, 2, 6)]: L.rect(x, y, w, 1, 'currentColor')
    defs += f'<g id="l">{L.svg(free=True)}</g>'
    add(f'<defs>{defs}</defs>')
    for j, (x, y, kind, c) in enumerate(BURSTS):
        at = j * PERIOD / len(BURSTS) - PERIOD; rest = j in (0, 1, 2)
        s = f'<use href="#g" class="q" style="animation-delay:{at:.1f}s"/>'
        s += f'<path class="u" stroke="#ffe9c4" d="M0 .5h1M0 1.5h1M0 3.5h1M0 6.5h1" style="animation-delay:{at:.1f}s"/>'
        for f in range(7):
            s += f'<use href="#{"abc"[kind]}{f}" class="k" style="{"opacity:1;" if rest and f == 4 else ""}animation-delay:{at + 1.6 + f * FRAME:.2f}s"/>'
        add(f'<g color="{c}" transform="translate({x} {y})">{s}</g>')
        LAKE.append(f'<g color="{c}" transform="translate({int(236 + (x - 240) * .27)} 221)"><use href="#l" class="v" style="{"opacity:.4;" if rest else ""}animation-delay:{at:.1f}s"/></g>')

# shooting star, resting unseen
L = Layer()
for i in range(16): L.px(300 - i * 2, 30 - i, ['#ffffff', '#dfe9ff', '#9fb5e0', '#6d84bb'][min(3, i // 4)]); L.px(299 - i * 2, 30 - i, ['#ffffff', '#c9d8fa', '#8ba1d2', '#566ca3'][min(3, i // 4)])
if not SPRING and not AUTUMN: add(L.svg('class="z" opacity="0"'))

# ---------- mountains ----------
def mountains(peaks, base, pal, snow, seed, rough=5):
    lit, mid, shade, slit, smid, sshade = pal
    n1, n2, jag = noise(seed, 5), noise(seed + 1, 17), noise(seed + 2, 2.6)
    tex = noise2(seed + 3, 10, 14)
    rr = random.Random(seed)
    L = Layer()
    # tall peaks first; each lower one stands in front with its own slope
    for px, py, sl, sr in sorted(peaks, key=lambda p: p[1]):
        ridge, x, drift = {}, float(px), rr.choice([-.25, .2, .3])
        for y in range(int(py) - 9, base + 1):
            x += drift + rr.choice([-1, 0, 0, 1]) * .9
            if rr.random() < .08: drift = -drift * rr.uniform(.6, 1.3)
            ridge[y] = x
        for x in range(W):
            near = min(1, abs(x - px) / 14)
            top = int(py + abs(x - px) * (sl if x < px else sr) + ((n1(x + py * 9) - .5) * rough + (n2(x + py * 9) - .5) * rough * 2) * near)
            line = py + snow * (.75 + .5 * n2(x)) + (jag(x) - .5) * snow * .7
            for y in range(top, base):
                e = x - ridge.get(y, px)
                t = tex(x + (y * .6 if e < 0 else -y * .6), y)
                if e < 0: tone = 0 if t < .6 else 1
                elif e < 3 + t * 6: tone = 1
                else: tone = 2 if t < .7 else 1
                white = y < line + (6 if tone == 0 else 0) or y - top < 1
                L.px(x, y, (slit, smid, sshade)[tone] if white else (lit, mid, shade)[tone])
    add(L)

def fog(y, c, op, rows=9):
    s = ''.join(dither(y + k, c, 1 if k < 3 else 2 if k < 6 else 3, k * 2 % 4 if k < 3 or k > 5 else k % 2) for k in range(rows))
    add(f'<g opacity="{op}">{s}</g>')

mountains([(-10, 128, .5, .55), (92, 136, .6, .5), (170, 112, .62, .7), (238, 126, .6, .6), (306, 100, .66, .62), (392, 122, .6, .55), (470, 112, .6, .6)],
          200, ['#2d4270', '#283b67', '#22335c', '#7f98c8', '#6079ac', '#465d92'] if COLD else ['#94656a', '#805664', '#69485c', '#ffdca6', '#dca988', '#ad7f7c'] if AUTUMN else ['#4d7d84', '#3f6b78', '#315867', '#e9bb88', '#a99a86', '#5f8488'] if SUMMER else ['#94709f', '#7f5f94', '#684f86', '#f7c6c0', '#d3a2b8', '#a57fab'], 24 if COLD else 13 if AUTUMN else 5 if SUMMER else 19, 3, 4)
fog(176, '#3d5688' if COLD else '#d9a56c' if SUMMER else '#e0a468' if AUTUMN else '#d79aa6', .55, 12)
mountains([(28, 146, .62, .66), (128, 158, .55, .6), (206, 142, .7, .62), (276, 156, .6, .6), (350, 138, .66, .7), (440, 144, .62, .6)],
          206, ['#34508a', '#2b4377', '#203462', '#d6e4fa', '#a3bbe3', '#6883b8'] if COLD else ['#96583e', '#7c483f', '#603a3f', '#cf8f4c', '#ab6a42', '#85503f'] if AUTUMN else ['#3f7268', '#335f5c', '#284d50', '#8fae7c', '#5f8a70', '#3f6b64'] if SUMMER else ['#6d7199', '#5a608a', '#484e78', '#ffe4d8', '#dcbccd', '#a896c0'], 19 if COLD else 5 if AUTUMN else 2 if SUMMER else 9, 17, 6)
fog(192, '#46639a' if COLD else '#7f9a78' if SUMMER else '#c98850' if AUTUMN else '#a98db0', .5, 10)

# ---------- woods ----------
FIR = dict(lit='#2f6a5e', mid='#1f4f4c', dark='#153a3e', snow='#e8f2ff', snow2='#a9c3ea', trunk='#3a2a2c')
FAR = dict(lit='#25426f', mid='#25426f', dark='#1c3460', snow='#6480b6', snow2='#456299', trunk='#1a2a4c')
MID = dict(lit='#2a5a66', mid='#1f4757', dark='#173648', snow='#bcd0f0', snow2='#7c97c9', trunk='#2a2536')
NEAR = dict(lit='#1c3f4a', mid='#14303d', dark='#0d2230', snow='#9db6e2', snow2='#5f7ab0', trunk='#20182a')

if SPRING:
    FIR = dict(lit='#4a8f63', mid='#337355', dark='#26564a', snow='#9ccf7a', snow2='#5f9f66', trunk='#4a3230')
    FAR = dict(lit='#4d6a7c', mid='#4d6a7c', dark='#3d5269', snow='#6f8f92', snow2='#5b7a86', trunk='#3a4560')
    MID = dict(lit='#4b8468', mid='#386c5e', dark='#2b5452', snow='#8cbf7e', snow2='#5f9a6c', trunk='#3f3038')
    NEAR = dict(lit='#23504a', mid='#1a3d3d', dark='#122c30', snow='#4f8a63', snow2='#37694f', trunk='#20182a')

if SUMMER:
    FIR = dict(lit='#3f8055', mid='#2c6549', dark='#1f4c40', snow='#8db85e', snow2='#558f52', trunk='#46302a')
    FAR = dict(lit='#2f6460', mid='#2f6460', dark='#245052', snow='#4f8468', snow2='#3f7364', trunk='#1f4042')
    MID = dict(lit='#3c7a58', mid='#2b6150', dark='#1f4b46', snow='#7fa95c', snow2='#4d8555', trunk='#3a2c2c')
    NEAR = dict(lit='#1b443e', mid='#133332', dark='#0c2426', snow='#3f7350', snow2='#2a5a45', trunk='#16161c')
if AUTUMN:  # green firs among golden larches
    FIR = dict(lit='#5c7a4a', mid='#435f42', dark='#304a3c', snow='#a9a45a', snow2='#7c8248', trunk='#46302a')
    FAR = dict(lit='#6f4c42', mid='#6f4c42', dark='#573c3e', snow='#a06a42', snow2='#835642', trunk='#3a2832')
    MID = dict(lit='#d1943e', mid='#ab6d34', dark='#7d4a30', snow='#f0c45c', snow2='#c98a3e', trunk='#42292a')
    NEAR = dict(lit='#33453a', mid='#243330', dark='#182326', snow='#7c7344', snow2='#4f553c', trunk='#1a1618')
# a round tree's crown, from sunlit to shade, and the gaps in it
GOLD = ['#ffe88a', '#f5c446', '#d99a30', '#ab6c2a', '#6e4228']
MAPLE = ['#ff9a62', '#e8603a', '#c23f30', '#8e2c30', '#5c2230']
CROWN = ['#ffd070', '#f29a3c', '#d86c2c', '#a84728', '#6b2e28'] if AUTUMN else ['#b4cf68', '#6fa653', '#438748', '#2c6844', '#1d4a3c'] if SUMMER else ['#ffe3ea', '#ffbdd2', '#f092b6', '#c76a9c', '#8a4a7c']

def cherry(L, cx, base, h, w, seed=1):
    """A cherry tree in full bloom, lit from the left."""
    rr = random.Random(seed); t = noise2(seed + 5, 3.4, 2.6)
    crown = {112: MAPLE, 331: GOLD, 340: MAPLE, 450: GOLD, 196: GOLD, 281: MAPLE}.get(cx, CROWN) if AUTUMN else CROWN
    top = base - h; mid = base - int(h * .42)
    for y in range(mid - 6, base + 1):
        q = (y - mid + 6) / (base - mid + 6); x = cx + int(math.sin(q * 3 + seed) * 1.6); r = 1 + (q > .85)
        L.rect(x - r, y, 2 * r + 1, 1, '#5a3a3c'); L.px(x - r, y, '#8a5d52'); L.px(x + r, y, '#3d2730')
    for s in (-1, 1):
        for k in range(int(w * .55)): L.px(cx + s * (1 + k), mid - int(k * .75), '#5a3a3c'); L.px(cx + s * (1 + k), mid - int(k * .75) + 1, '#3d2730')
    blobs = [(0, -.72, .5), (-.55, -.5, .42), (.55, -.52, .42), (-.25, -.36, .4), (.3, -.34, .4), (-.8, -.3, .26), (.82, -.32, .26)]
    for y in range(top - 2, mid + 5):
        for x in range(cx - w - 3, cx + w + 4):
            best = -9
            for bx, by, br in blobs:
                X, Y, Q = cx + bx * w, base + by * h * 1.08, br * w * 1.05
                d = 1 - math.hypot(x - X, (y - Y) * 1.15) / Q
                if d > best: best = d; lx = (X - x) / Q + (Y - y) / Q
            if best < -.02 + (t(x, y) - .5) * .34: continue
            v = lx * .55 + (t(x + 40, y) - .5) * 1.5
            if best > .12 and t(x + 90, y + 30) < .13: c = crown[4]
            else: c = crown[0 if v > .62 else 1 if v > .16 else 2 if v > -.38 else 3]
            L.px(x, y, c)
    for _ in range(0 if SUMMER else w * 3 if AUTUMN else w): L.px(cx + rr.randrange(-w, w), base + rr.randrange(0, 4), rr.choice(crown[:4] if AUTUMN else ['#ffbdd2', '#f092b6']))

def fir(L, cx, base, h, half, pal, seed=0, snowy=.5):
    rr = random.Random(seed * 77 + cx * 13 + h)
    tiers = max(3, h // 8)
    trunk = max(2, h // 11)
    L.rect(cx - max(1, half // 9), base - trunk - 1, max(2, half // 4), trunk + 1, pal['trunk'])
    top = base - h; body = h - trunk
    ys = [top + int(body * (i / tiers) ** .92) for i in range(tiers + 1)]
    for t in range(tiers - 1, -1, -1):
        a, b = ys[t], ys[t + 1] + (2 if t < tiers - 1 else 0)
        w0 = half * t / tiers * .5; w1 = half * (t + 1) / tiers
        for y in range(a, b):
            q = (y - a) / max(1, b - a - 1)
            w = lerp(w0, w1, q ** .85)
            wl = int(w + rr.random() * 1.3); wr = int(w + rr.random() * 1.3)
            for x in range(cx - wl, cx + wr + 1):
                e = (x - cx) / max(1, w)
                c = 'lit' if e < -.35 else 'mid' if e < .3 else 'dark'
                if q > .82 and e > -.7: c = 'dark'
                if y == a and t: c = 'dark'
                L.px(x, y, pal[c])
        # snow lying on each bough
        for x in range(cx - int(w1), cx + int(w1) + 1):
            e = abs(x - cx) / max(1, w1)
            if rr.random() < .25 + snowy * .8:
                y = int(lerp(a, b - 1, min(1, max(0, (e * w1 - w0) / max(1, w1 - w0))) ** 1.1))
                thick = 1 + (rr.random() < .5 and h > 24)
                for k in range(thick):
                    if (x, y + k) in L.p: L.px(x, y + k, pal['snow' if x < cx + w1 * .25 else 'snow2'])
    L.px(cx, top - 1, pal['snow']); L.px(cx, top, pal['snow'])

if MILD: add(f'<path fill="{"#245052" if SUMMER else "#573c3e" if AUTUMN else "#3d5269"}" d="M0 200h480v24h-480z"/>')
ground = lambda x: int(214 - 11 * math.exp(-((x - 70) / 62) ** 2) - 12 * math.exp(-((x - 408) / 66) ** 2) + 1.6 * math.sin(x / 17))
L = Layer()
for x in range(-2, W + 4, 5):
    h = 13 + R.randrange(9); fir(L, x + R.randrange(3), ground(min(W - 1, max(0, x))) - 1, h, h // 4 + 1, FAR, x, -.16)
add(L)
fog(203, '#a8703f' if AUTUMN else '#3a5890', .45, 7)
L = Layer()
for x, h in [(134, 24), (147, 30), (159, 21), (196, 18), (212, 25), (224, 20), (268, 22), (281, 28), (296, 19), (318, 25), (331, 32), (343, 23), (48, 40), (36, 34), (112, 36), (450, 38), (462, 44), (392, 34)]:
    if MILD and x in (112, 331, 343, 450, 147) or AUTUMN and x in (196, 281): cherry(L, x, ground(x) + 2, h - 2, int(h * .46), x)
    else: fir(L, x, ground(x) + 1, h, int(h * .27) + 1, MID if h < 30 else FIR, x)
add(L)

# ---------- snowfield and frozen lake ----------
L = Layer(); n = noise2(9, 30, 5); e1 = noise(61, 12)
for x in range(W):
    g = ground(x)
    for y in range(g, H):
        d = y - g; t = n(x, y)
        c = '#4c659a' if d < 13 + 5 * e1(x) else '#425a8d' if d < 30 + 6 * e1(x + 99) else '#384f80'
        if t > .75 and d > 3: c = '#5872a8'
        if t < .22 and d > 3: c = '#3d5487' if d < 24 else '#334876'
        L.px(x, y, c)
    L.px(x, g, '#e4eefc'); L.px(x, g + 1, '#a9c0e6')
    if e1(x) > .4: L.px(x, g + 2, '#7891c4')
lx, ly, la, lb = 236, 227, 82, 9
wob = noise(77, 11)
for y in range(ly - lb, ly + lb + 1):
    half = la * math.sqrt(max(0, 1 - ((y - ly) / lb) ** 2)) + (wob(y * 9) - .5) * 14
    for x in range(int(lx - half), int(lx + half) + 1):
        c = '#2b4274'
        if y < ly - lb + 4: c = '#22365f'
        elif (y * 3 + x // 9) % 7 == 0 and wob(x + y * 31) > .5: c = '#3d5a94'
        L.px(x, y, c)
    L.px(int(lx - half), y, '#8ba6d6'); L.px(int(lx + half), y, '#8ba6d6')
    if y == ly + lb: L.rect(lx - half, y, half * 2, 1, '#9db6e2')
for x, y, w in [(190, 224, 17), (200, 226, 9), (221, 229, 24), (232, 231, 11), (262, 223, 13), (270, 225, 20), (205, 232, 8), (246, 220, 9)]:
    L.rect(x, y, w, 1, '#6f8fca'); L.rect(x + 3, y, w // 2, 1, '#b9cff4')
for x, y in [(212, 221), (213, 222), (214, 222), (215, 223), (216, 223), (217, 224), (217, 225), (218, 226), (252, 228), (253, 227), (254, 227), (255, 226), (256, 226), (257, 225)]:
    L.px(x, y, '#54729f')
if MILD:
    GREEN = {'#4c659a': '#3f6f55', '#425a8d': '#376350', '#384f80': '#2f5648', '#5872a8': '#4d8058', '#3d5487': '#355e4c', '#334876': '#294c41', '#e4eefc': '#b4d87e', '#a9c0e6': '#7fb468', '#7891c4': '#5a9160', '#2b4274': '#665a94', '#22365f': '#504c80', '#3d5a94': '#8a6ea4', '#8ba6d6': '#6fa463', '#9db6e2': '#7fb468', '#6f8fca': '#dd97ac', '#b9cff4': '#ffd6c4'}
    if SUMMER: GREEN = {'#4c659a': '#3d6b4a', '#425a8d': '#345f45', '#384f80': '#2c523e', '#5872a8': '#4f7c4b', '#3d5487': '#325843', '#334876': '#264839', '#e4eefc': '#d3cc6c', '#a9c0e6': '#8aaa54', '#7891c4': '#5c8c4e',
                        '#2b4274': '#2c6678', '#22365f': '#20505f', '#3d5a94': '#3c7e8c', '#8ba6d6': '#c9a468', '#9db6e2': '#d9b877', '#6f8fca': '#dd9e60', '#b9cff4': '#ffd890'}
    if AUTUMN: GREEN = {'#4c659a': '#6a6540', '#425a8d': '#5b583b', '#384f80': '#4a4935', '#5872a8': '#7d7343', '#3d5487': '#555238', '#334876': '#403f31', '#e4eefc': '#ecc963', '#a9c0e6': '#b8954a', '#7891c4': '#8c7843',
                        '#2b4274': '#4d5674', '#22365f': '#3b4362', '#3d5a94': '#7b7080', '#8ba6d6': '#8f7a48', '#9db6e2': '#a88e4c', '#6f8fca': '#e09a50', '#b9cff4': '#ffdf98'}
    MEADOW = {GREEN[k] for k in ('#4c659a', '#425a8d', '#384f80', '#5872a8')}
    L.p = {k: GREEN.get(c, c) for k, c in L.p.items()}
    for (x, y), c in list(L.p.items()):
        if c == '#54729f': L.p[(x, y)] = GREEN['#2b4274']
    rr = random.Random(8); grass = noise2(12, 24, 6)
    for _ in range(900):
        x, y = rr.randrange(W), rr.randrange(206, H)
        if y > ground(x) + 3 and L.p.get((x, y)) in MEADOW and grass(x, y) > .6:
            if rr.random() < .3: L.px(x, y, rr.choice(['#ffe28a', '#ffffff', '#ff9a6a', '#ffd24d', '#e8f0a0'] if SUMMER else ['#d9622f', '#e89a3a', '#c2412d', '#f0c04a', '#a8562c'] if AUTUMN else ['#ffd6e4', '#ffe28a', '#ffffff', '#f09ac0', '#c9a6ff'])); L.px(x, y + 1, '#403f31' if AUTUMN else '#2a5040')
            elif rr.random() < .3: L.rect(x, y, 1, 2, '#a3914c' if AUTUMN else '#69a062')
    if AUTUMN:  # leaves drawn into drifts
        for _ in range(420):
            x, y = rr.randrange(W), rr.randrange(208, 262)
            if y > ground(x) + 2 and L.p.get((x, y)) in MEADOW and grass(x + 70, y) > .52: L.rect(x, y, rr.choice([1, 1, 2]), 1, rr.choice(['#c25a2e', '#d98a36', '#9c4a2c', '#e0b048']))
    if SUMMER:  # a beach on the near shore
        water = {GREEN[k] for k in ('#2b4274', '#22365f', '#3d5a94', '#6f8fca', '#b9cff4')}
        shore = noise(301, 9); speck = noise2(302, 2.2, 1.6)
        for x in range(W):
            for y in range(214, 252):
                q = ((x - 262) / 104) ** 2 + ((y - 228) / 17) ** 2 + (shore(x) - .5) * .3
                if q > 1 or y < ground(x) + 4 or L.p.get((x, y)) in water: continue
                wet = any(L.p.get((x + i, y + j)) in water for i, j in ((-2, 0), (2, 0), (0, -1), (0, -2)))
                L.px(x, y, '#93734f' if wet else '#a98055' if q > .86 else '#d2ab72' if speck(x, y) > .72 else '#ad8659' if speck(x, y) < .2 else '#c19a66')
        for x, y, c in [(214, 243, '#f6e6d0'), (232, 247, '#ff9a7a'), (301, 242, '#f6e6d0'), (318, 238, '#ff9a7a'), (268, 245, '#e8c8ff')]: L.rect(x, y, 2, 1, c); L.px(x, y - 1, c)
add(L)
for x in LAKE: add(x)
GL = []  # warm pools of light, drawn over the snow

# ---------- village ----------
SN = ['#f4f9ff', '#cfe0f8', '#9db6e2'] if COLD else ['#cf8268', '#b0664f', '#824840']  # snow on the roofs, or their tiles
ON = SN if COLD else ['#8d6a58', '#9a8f9c', '#6b5a62']  # what lies on fences, steps and lamps
TIP, LEE = ('#ffffff', '#6f8cc0') if COLD else ('#e8a184', '#94524a')
V = Layer(); glow = Layer(); win = Layer(); smoke = []

def window(x, y, w, h):
    V.rect(x - 1, y - 1, w + 2, h + 2, '#2e1a18')
    for j in range(h):
        for i in range(w):
            V.px(x + i, y + j, '#fff3bd' if (i < w - 2 and j < h // 2) else '#ffd06a' if j < h - 1 else '#f5a642')
    V.rect(x + w // 2, y, 1, h, '#7c4a24'); V.rect(x, y + h // 2, w, 1, '#7c4a24')
    V.rect(x - 1, y + h + 1, w + 2, 1, ON[0]); V.rect(x - 1, y - 2, w + 2, 1, '#6d4330')
    if MILD:  # window boxes
        for i in range(w + 2): V.px(x - 1 + i, y + h, (['#7c8a48', '#f0833a', '#7c8a48', '#d0483a'] if AUTUMN else ['#5f9f56', '#ff9dc0', '#5f9f56', '#ffe28a'])[(i + x) % 4])
    win.rect(x, y, w, h, '#ff8a3c')
    GL.append((x + w // 2, y + h // 2, w + 3))

def logs(x, y, w, h, pal=('#8a5638', '#6e4129', '#51301f')):
    for j in range(h):
        c = pal[0] if j % 4 == 0 else pal[1] if j % 4 < 3 else pal[2]
        V.rect(x, y + j, w, 1, c)
    for _ in range(w * h // 26): V.rect(x + R.randrange(max(1, w - 3)), y + R.randrange(h) // 4 * 4 + 1, 2, 1, pal[2])
    for j in range(0, h, 4):
        V.rect(x - 1, y + j, 2, 3, pal[0]); V.px(x - 1, y + j + 1, '#c78a5a')
        V.rect(x + w - 1, y + j, 2, 3, pal[2]); V.px(x + w, y + j + 1, pal[0])
    V.rect(x, y, w, 2, '#3a2118')

def chimney(x, y, h):
    V.rect(x, y, 6, h, '#7b5450')
    for j in range(h):
        for i in range(6):
            if j % 3 == 2: V.px(x + i, y + j, '#5b3a3a')
            elif (i + (j // 3 % 2) * 2) % 4 == 3: V.px(x + i, y + j, '#5b3a3a')
        V.px(x + 5, y + j, '#4a2f33')
    V.rect(x - 1, y - 1, 8, 1, SN[1]); V.rect(x, y - 2, 6, 1, SN[0])
    smoke.append((x + 2, y - 4))

def slab(x, y, w, h, over=4, SN=SN):
    """A long side of roof, thick with snow."""
    for j in range(h):
        k = int(over * j / (h - 1)); a = x - k; b = w + 2 * k
        for i in range(b):
            c = SN[0] if j < h * .55 else SN[1]
            if j >= h - 2: c = SN[2]
            if i > b * .7 and j > 1: c = SN[1] if j < h * .6 else SN[2]
            if COLD and j in (h // 2, h // 2 + 1) and (i * 7 + j) % 11 < 4: c = SN[1]
            if MILD: c = SN[2] if j % 4 == 3 or (a + i + j // 4 * 2) % 5 == 0 else SN[0] if i < b * .45 else SN[1]
            V.px(a + i, y + j, c)
    for i in range(0, w + 2 * over if COLD else 0, 1):
        if (i * 5) % 7 in (0, 3): V.rect(x - over + i, y + h, 1, 1 + (i * 3) % 4, '#dbe9ff' if i % 2 else SN[2])
    V.rect(x, y - 1, w, 1, TIP)

def door(x, y, w, h, c, d, wreath=True):
    V.rect(x - 1, y - 1, w + 2, h + 1, '#2e1a18'); V.rect(x, y, w, h, c); V.rect(x + w - 1, y, 1, h, d); V.rect(x + w // 2, y, 1, h, d)
    V.px(x + w - 2, y + h // 2 + 1, '#ffd06a')
    if wreath:
        for i, j in [(0, -1), (1, 0), (0, 1), (-1, 0), (-1, -1), (1, 1), (1, -1), (-1, 1)]: V.px(x + w // 2 + i, y + 3 + j, '#e0903a' if AUTUMN else '#3f9a5f')
        V.px(x + w // 2, y + 4, '#e8555c')
    V.rect(x - 2, y + h, w + 4, 1, ON[1])

# left: the big log cabin
bx, by = 60, 208
chimney(bx + 28, by - 41, 14)
logs(bx, by - 18, 38, 18)
TEAL = ['#6fa3a0', '#558784', '#3c6467']
slab(bx + 1, by - 34, 36, 17, 5, SN if COLD else TEAL)
window(bx + 4, by - 12, 7, 7); window(bx + 27, by - 12, 7, 7); door(bx + 16, by - 13, 7, 13, '#3f6f95', '#2c5475')
# lit dormer
V.rect(bx + 14, by - 31, 11, 9, '#6e4129'); window(bx + 17, by - 29, 5, 5)
for k in range(6): V.rect(bx + 19 - k - 1, by - 36 + k, 2 * k + 3, 1, (SN if COLD else TEAL)[0 if k < 4 else 1])
# wood pile
for j in range(3):
    for i in range(4 - j): V.rect(bx + 41 + i * 3 + j, by - 2 - j * 3, 3, 3, '#8a5638'); V.px(bx + 42 + i * 3 + j, by - 1 - j * 3, '#d9a06c')
if COLD: V.rect(bx + 43, by - 9, 7, 1, SN[0]); V.rect(bx + 41, by - 6, 1, 1, SN[0])

# right: gabled house, clock tower, small cabin
gx, gy = 356, 208
chimney(gx + 21, gy - 36, 14)
V.rect(gx, gy - 17, 28, 17, '#8d4a3f')
for j in range(0, 17, 3): V.rect(gx, gy - 17 + j, 28, 1, '#74382f')
V.rect(gx + 26, gy - 17, 2, 17, '#5d2b27')
for k in range(17):
    w = int(k * 1.06) + 1; V.rect(gx + 14 - w, gy - 34 + k, 2 * w, 1, '#8d4a3f' if k % 3 else '#74382f')
    for s in (-1, 1):
        x = gx + 14 + s * (w + 1) - (1 if s > 0 else 2)
        V.rect(x - (2 if s < 0 else 0), gy - 36 + k, 4, 2, SN[0] if s < 0 else SN[1]); V.px(x + (1 if s < 0 else 0), gy - 34 + k, SN[2])
V.rect(gx + 12, gy - 37, 4, 2, TIP)
for i in range(0, 28, 7): V.rect(gx + i, gy - 17, 1, 17, '#5d2b27')
window(gx + 11, gy - 27, 6, 6); window(gx + 3, gy - 12, 6, 6); window(gx + 20, gy - 12, 5, 6); door(gx + 11, gy - 11, 6, 11, '#2f7a58', '#1f5a40')

tx, ty = 393, 204
V.rect(tx, ty - 38, 15, 38, '#8f97ad')
for j in range(38):
    for i in range(15):
        c = '#8790a8'
        if i < 3: c = '#a9b2c8'
        if i > 10: c = '#646c88'
        if j % 4 == 3 or (i + (j // 4 % 2) * 3) % 6 == 5: c = '#5c6480' if i > 10 else '#757e98'
        V.px(tx + i, ty - 38 + j, c)
V.rect(tx - 1, ty - 39, 17, 2, SN[1]); V.rect(tx - 1, ty - 40, 17, 1, SN[0])
for k in range(20):
    w = int(k * .42) + 1; V.rect(tx + 7 - w + (0), ty - 60 + k, w, 1, SN[0]); V.rect(tx + 7, ty - 60 + k, w + 1, 1, LEE if k % 4 else SN[2])
V.rect(tx + 7, ty - 65, 1, 5, '#ffd06a'); V.rect(tx + 6, ty - 63, 3, 1, '#ffd06a')
V.disc(tx + 7, ty - 30, 4, '#5a3a28'); V.disc(tx + 7, ty - 30, 3, '#fff0b8'); V.rect(tx + 7, ty - 32, 1, 3, '#3a2430'); V.rect(tx + 7, ty - 30, 3, 1, '#3a2430')
GL.append((tx + 7, ty - 30, 8))
window(tx + 6, ty - 21, 4, 7); door(tx + 5, ty - 9, 5, 9, '#6b3a2a', '#4d281d', False)

cx, cy = 418, 210
chimney(cx + 5, cy - 32, 12)
logs(cx, cy - 14, 26, 14, ('#7d5a48', '#634434', '#463026'))
slab(cx + 1, cy - 26, 24, 13, 4)
window(cx + 3, cy - 9, 6, 5); door(cx + 15, cy - 11, 6, 11, '#a8434a', '#7e2f38')

# the village tree
fx, fy = 344, 213
if COLD: fir(V, fx, fy, 34, 10, FIR, 5, .2)
else: cherry(V, fx - 4, fy + 1, 44, 21, 3)
STAR = ['...y...', '...y...', '.yywyy.', '..ywy..', '.yy.yy.']
if COLD: V.art(fx - 3, fy - 39, STAR, {'y': '#ffd24d', 'w': '#fff8d8'})
if COLD: GL.append((fx, fy - 37, 7))
add(V)
bulbs = [Layer(), Layer(), Layer()]
cols = ['#ffb04d', '#ffe08a', '#ff8a4a'] * 2 if AUTUMN else ['#ff6b6b', '#ffd24d', '#7ff0a8', '#7cc4ff', '#ff9df0']
k = 0
for j in range(5, 31, 4) if COLD else ():
    for i in range(-int(j * .27), int(j * .27) + 1, 3):
        bulbs[k % 3].px(fx + i + (j // 4 % 2), fy - 34 + j + (i % 2), cols[k % 5]); k += 1
# strings between buildings
wire = Layer()
def string(x0, y0, x1, y1, sag):
    global k
    for x in range(x0, x1 + 1):
        t = (x - x0) / (x1 - x0); y = int(lerp(y0, y1, t) + sag * 4 * t * (1 - t))
        wire.px(x, y, '#18233f')
        if SPRING:
            if (x - x0) % 4 == 1: wire.rect(x, y + 1, 3, 1, cols[k % 5]); wire.px(x + 1, y + 2, cols[k % 5]); k += 1
        elif (x - x0) % 4 == 2: bulbs[k % 3].rect(x, y + 1, 1, 2, cols[k % 5]); k += 1
string(383, 190, 393, 186, 3); string(408, 184, 420, 188, 4); string(102, 191, 118, 189, 5)
add(wire)

# lamps, fence, snowman, sled
P = Layer()
def lamp(x, y):
    P.rect(x, y - 20, 1, 20, '#141b33'); P.rect(x - 1, y - 1, 3, 1, '#141b33'); P.rect(x - 2, y - 25, 5, 5, '#141b33')
    P.rect(x - 1, y - 24, 3, 4, '#ffe08a'); P.px(x, y - 23, '#fffbe6'); P.rect(x - 2, y - 26, 5, 1, ON[0]); P.px(x, y - 27, ON[0])
    GL.append((x, y - 22, 9)); GL.append((x, y, 6))
lamp(119, 214); lamp(389, 215)
for x in range(24, 58, 7):
    y = ground(x) + 8
    P.rect(x, y - 7, 2, 7, '#5a3a2e'); P.rect(x, y - 8, 2, 1, ON[0])
    if x < 50: P.rect(x + 2, y - 5, 5, 1, '#6e4a3a'); P.rect(x + 2, y - 2, 5, 1, '#4a2f28'); P.rect(x + 2, y - 6, 5, 1, ON[1])
if NEW_YEAR: PARTY = ['.......yy.......', '.......pp.......', '......ppqq......', '......qqpp......', '.....pppqqq.....']
SNOWMAN = [
    '.....kkkkkk.....', '.....kKkkkk.....', '.....kKkkkk.....', '.....rrrrrr.....', '...kkkkkkkkkk...', '....wwwwwwss....', '...wwewwewwss...', '...wwwwoowwss...',
    '...wwwwwoooss...', '...wkwwwkwwss...', '....wkkkwwss....', '...rrrrrrrrRR...', '..wrrrrrrrrRRs..', '.wwwwwwwRrwwss..', 'bwwwwwkwRrwwwss.', '.bbwwwwwwRrwsssb', '.wwwwwwwwwwwssbs', '.wwwwwkwwwwwsss.', '.wwwwwwwwwwwsss.', '..wwwwwwwwwsss..', '...wwwwwwssss...']
if NEW_YEAR: SNOWMAN[:5] = PARTY
if SUMMER:  # he is made of sand now, and has sunglasses
    SNOWMAN[6] = '...kkkwkkkss....'
    for x in range(118, 152):
        for y in range(224, 231):
            q = ((x - 135) / 16) ** 2 + ((y - 227) / 3.4) ** 2
            if q < 1: P.px(x, y, '#c19a66' if q < .6 else '#a98055')
    P.art(146, 221, ['.mmm.', 'm...m', 'rrrrr', 'rRrrr', '.rrr.', '.rrr.'], {'m': '#c9d3d8', 'r': '#e8605a', 'R': '#ff958a'})
    for x, h in ((26, 15), (33, 12), (40, 16), (47, 13), (54, 15)):
        y = ground(x) + 8 - h
        P.rect(x, y, 1, h, '#4d8a45'); P.px(x - 1, y + h - 5, '#6fa653'); P.px(x + 1, y + h - 7, '#6fa653')
        P.art(x - 2, y - 3, ['.yyy.', 'yybyy', 'ybBby', 'yybyy', '.oyo.'], {'y': '#ffcf3f', 'o': '#e89a2c', 'b': '#7a4a26', 'B': '#4f2f1c'})
    # the jetty
    for x in (300, 314, 328): P.rect(x, 221, 2, 10, '#4d3426'); P.rect(x, 231, 2, 1, '#20505f')
    P.rect(296, 220, 46, 3, '#a8784e'); P.rect(296, 220, 46, 1, '#cf9c68'); P.rect(296, 223, 46, 1, '#5f4030')
    for x in range(299, 342, 4): P.rect(x, 220, 1, 3, '#7b5238')
    P.rect(297, 212, 1, 8, '#2a2230'); P.rect(296, 209, 3, 3, '#ffe08a'); P.rect(296, 208, 3, 1, '#2a2230'); GL.append((297, 210, 8))
if SPRING: SNOWMAN = [''] * 11 + [  # what is left of him
    '....kkkkkk......', '....kKkkkk......', '....rrrrrr......', '..kkkkkkkkkk....', '...wwewwess.....', '..wwwwoooss.....', '..rrrrrrrRRs....', '.wwwwwRrwwsss.b.', 'uwwwwwRrwwwssbb.', 'uuuwwwwwwsssuuuu', '..uuuUUuuuuuu...']
if AUTUMN:  # same hat, same scarf, new job
    SNOWMAN = SNOWMAN[:5] + ['....oOOooood....', '...oOeooeoodd...', '...oOoooooodd...', '...oeoeoeoodd...', '....ooeoeodd....', '...rrrrrrrrRR...', 'yy.bbbPbbPbbb.yy', 'yybbbbPbbPbRbbyy', '.y..PPPPPRrP..y.', '....bbPbbRrb....',
                               '....bbPbbPbb....', '....PPPPPPPP....', '....y.yyy.yy....', '.......ww.......', '.......ww.......', '......yywyy.....']
    P.art(42, 202, SNOWMAN, {'k': '#141b33', 'K': '#2c3863', 'r': '#e0525a', 'R': '#a8343f', 'o': '#ee8a34', 'O': '#ffb35a', 'd': '#b85a26', 'e': '#3a1c1e', 'b': '#4f7d92', 'P': '#355a72', 'y': '#e8c566', 'w': '#a87a4c'})
    P.art(55, 209, ['.cc..', 'yccc.', '.cccc', '..ccc', '..c..'], {'c': '#1c1a2c', 'y': '#e8a840'})
    BIG = ['...g...', '..gg...', '.oOoOo.', 'oOoOood', 'oOoOood', 'oOoOodd', '.oododd'[:7]]; SMALL = ['..g..', '.oOo.', 'oOood', '.odd.']; LIT = ['...g...', '..gg...', '.oOoOo.', 'oyoOyod', 'oOooood', 'oyyyyyd', '.oyoyd.']
    pump = {'g': '#6f8040', 'o': '#e8802f', 'O': '#ffac52', 'd': '#b45524', 'y': '#fff0a0'}
    for x, y in ((56, 223), (69, 227), (367 - 9, 205), (441, 206)): P.rect(x, y + 7, 8, 1, '#403f31'); P.art(x, y, BIG, pump)
    for x, y in ((33, 225), (65, 225), (78, 223), (70, 206), (376, 208), (426, 209)): P.rect(x, y + 4, 5, 1, '#403f31'); P.art(x, y, SMALL, pump)
    P.art(85, 204, LIT, pump); GL.append((88, 208, 8))
    for x, y in ((60, 231), (67, 232), (74, 232), (52, 229), (46, 228)): P.rect(x, y - 1, 4, 1, '#7c8a48'); P.px(x + 1, y - 2, '#7c8a48')
    for x, y in ((402, 219), (412, 221)):  # hay bales
        for j in range(8):
            for i in range(12): P.px(x + i, y + j, '#8a6a34' if i in (3, 8) else '#f0d078' if j == 0 else '#d9b25a' if (i * 5 + j * 3) % 7 < 4 else '#bb9246')
        P.rect(x, y + 8, 12, 1, '#403f31')
    P.art(407, 213, SMALL, pump)
else: P.art(127, 206, SNOWMAN, {'u': '#7f78b0', 'U': '#ffd6c4', 'y': '#fff3bd', 'p': '#ff9df0', 'q': '#ffd24d', 'k': '#141b33', 'K': '#2c3863', 'r': '#e0525a', 'R': '#a8343f', 'w': '#e9c88e' if SUMMER else '#f6faff', 's': '#bd955f' if SUMMER else '#b4c9ec', 'e': '#141b33', 'o': '#ff9a47', 'b': '#5a3a2e'})
add(P)

# rabbit by the woodpile
B = Layer()
B.art(70 if AUTUMN else 110, 215 if AUTUMN else 218, ['.w.w....', '.w.w....', '.www....', 'wewwww..', 'pwwwwww.', '.wwwwwsw', '.wswwss.'], {'w': '#f6faff' if COLD else '#c99a78', 's': '#b4c9ec' if COLD else '#fff0e0', 'e': '#141b33', 'p': '#ff9db0'})
if SUMMER:  # nearly grown
    for x, y, f in ((98, 220, False), (120, 217, True)): B.art(x, y, ['.w.w....', '.w.w....', '.www....', 'wewwww..', 'pwwwwww.', '.wwwwwsw', '.wswwss.'], {'w': '#dcb08c', 's': '#fff0e0', 'e': '#141b33', 'p': '#ff9db0'}, f)
if AUTUMN:  # a hedgehog, bringing a leaf home
    B.art(87, 225, ['...l.....', '..hhllh..', '.hHhHhhh.', 'fhHhHhhhh', 'nffhhhhh.', '.f.f..f..'], {'h': '#6b4a40', 'H': '#a07a62', 'f': '#e0b890', 'n': '#1a1018', 'l': '#e8603a'})
if SPRING:
    for x in (101, 119): B.art(x, 221, ['w.w..', 'www..', 'ewww.', 'wwwws'], {'w': '#dcb08c', 's': '#fff0e0', 'e': '#141b33'}, x > 110)
add(B.svg('class="h"'))

def pools():
    """Window light on the ground."""
    L = Layer()
    for x, y, w in [(64, 209, 7), (87, 209, 7), (359, 209, 6), (376, 209, 5), (421, 211, 6)]:
        for j in range(4): L.rect(x - j, y + j, w + j, 1, (['#d9a173', '#b98d7c', '#97808a', '#7a7592'] if COLD else ['#d9ae5c', '#b8924e', '#978046', '#7d7040'] if AUTUMN else ['#a89a62', '#83905e', '#66805a', '#4f7658'])[j])
    add(L)

# ---------- the fox ----------
fpal = {'o': '#f0843a', 'O': '#ffa65c', 'd': '#c85f28', 'w': '#fff6ea', 's': '#dccfcd', 'k': '#2b1a22', 'n': '#1a1018', 'p': '#8a3f2a'}
FOX = [
    '..k....k................',
    '..ok..ok................',
    '..oOooOo................',
    '.oOOOOooo...............',
    '.oOeOOeoo...............',
    'wwOOOOooooooooooo.......',
    'nwwwOoooOOOOOOooooo.....',
    '.wwwwoooOOOOOOoooood....',
    '...wwwooooooooooooodd...',
    '....wwwoooooooooooodd...',
    '.....wwoooooddooooodd...',
    '......oowww....ooodd....',
    '......kd.kd.....kd.kd...',
    '......kk.kk.....kk.kk...',
    '......k..k......k..k....']
fpal['e'] = '#1a1018'
OTHER = {**fpal, 'o': '#cf5530', 'O': '#ee7f4e', 'd': '#9c3a2a', 's': '#e6cfc4'}  # the redder fox from across the lake
TA = ['.......ww.', '......wwws', '.....Owwws', '....OOowss', '...OOoood.', '..Oooood..', 'ooooood...', 'oooodd....', 'ood.......']
TB = ['..........', '........ww', '......wwws', '.....Owwws', '....OOowss', '..OOoooss.', 'ooooood...', 'ooooodd...', 'ood.......']
SIT = [
    '....k....k.......',
    '....ok..ok.......',
    '....oOooOo.......',
    '...oOOOOooo......',
    '..ooeOOOeoo......',
    '..wwwOOwwoo......',
    '...wwnnwwoo......',
    '....wwwwooo......',
    '....wwwooooo.....',
    '...wwwwoOoooo....',
    '...wwwwOOooooo...',
    '...owwwOOooooo...',
    '...oowoOOoooood..',
    '...oo.oOOoooood..',
    '...oo.oOoooooodd.',
    '...oo.oooooooodd.',
    '...kk.kkoooooddd.']
TAIL = ['.....ooo..', '...Ooooood', 'wwOooooodd', 'wwwsooodd.', '.sss......']
def put(rows, x, y, cls='', flip=False, line=None, pal=None):
    pal = pal or fpal
    F = Layer()
    if line:
        for i, j in ((-1, 0), (1, 0), (0, -1)): F.art(x + i, y + j, rows, dict.fromkeys(fpal, line), flip)
    F.art(x, y, rows, pal, flip); add(F.svg(f'class="{cls}"') if cls else F)
if MODE == 'winter':
    X, Y = 362, 214
    for i, (x, y) in enumerate([(392, 228), (398, 229), (405, 228), (412, 227), (420, 227), (428, 225), (437, 225), (446, 223)]):
        S = Layer() if i == 0 else S
        S.rect(x, y + (i % 2), 2, 1, '#33497a')
    add(S)
    S = Layer()  # and a second line of prints
    for i, (x, y) in enumerate([(424, 230), (430, 229), (437, 230), (444, 229), (451, 227)]): S.rect(x, y + (i % 2), 2, 1, '#33497a')
    add(S)
    for X, Y, pal, lid, late in ((394, 215, OTHER, '#b8492a', 'style="animation-delay:-3.4s"'), (362, 214, fpal, '#d9742f', '')):
        F = Layer(); F.rect(X + 5, Y + 15, 19, 1, '#33497a'); F.art(X, Y, FOX, pal); add(F)
        F = Layer(); F.art(X + 17, Y - 1, TA, pal); add(F.svg(f'class="w1" {late}'))
        F = Layer(); F.art(X + 17, Y - 1, TB, pal); add(F.svg(f'class="w2" opacity="0" {late}'))
        F = Layer(); F.px(X + 3, Y + 4, lid); F.px(X + 6, Y + 4, lid); add(F.svg(f'class="bl" opacity="0" {late}'))
elif SUMMER:
    TEEN = [
        '.k....k.............',
        '.ok..ok.............',
        '.opo.opo............',
        '.oppoopo............',
        '.oOOOOoo..........w.',
        'ooeOOeoo.........www',
        'owwOOwwo........owws',
        '.wwnnwwo......ooood.',
        '..wwwwooooooooooood.',
        '...wwoOOOOOOoooodd..',
        '...wwooooooooood....',
        '....owoowwwooood....',
        '....oo.oo...oo.oo...',
        '....oo.oo...oo.oo...',
        '....oo..o...o..oo...',
        '....kk..k...k..kk...',
        '....kk..kk..kk.kk...']
    fpal['p'] = '#ffb3b0'
    pools()
    F = Layer(); F.rect(363, 230, 16, 1, '#264839'); add(F)
    F = Layer(); F.art(359, 213, TEEN, fpal); F2 = Layer(); F2.px(361, 218, '#d9742f'); F2.px(364, 218, '#d9742f')
    lids = F2.svg('class="bl" opacity="0"'); add(f'<g class="leap">{F.svg()}{lids}</g>')
    F = Layer(); F.disc(351, 210, 3, '#ffe45a'); halo = F.svg('opacity=".34"'); F = Layer(); F.disc(351, 210, 1, '#ffe66a'); F.px(351, 210, '#fffde0'); add(f'<g class="pf">{halo}{F.svg()}</g>')
    # the ducklings have caught up with their mother
    D = Layer()
    for k, (x, y) in enumerate(((210, 218), (224, 219), (237, 218), (250, 219))):
        D.art(x, y, ['..gg......', '.yegg.....', 'yygg....b.', '..wwbbbbbb', '..bbbBBBb.', '...bbbbb..'], {'g': '#3f8f6a' if k == 0 else '#8a7258', 'e': '#141b33', 'y': '#ffc04d', 'w': '#f6faff' if k == 0 else '#c4a582', 'b': '#a98a78', 'B': '#7d6258'})
        D.rect(x - 1, y + 6, 12, 1, '#5f9ca4')
    add(D.svg('class="dk"'))
    # a rowing boat, tied up for the night
    F = Layer(); F.art(272, 219, ['r..................r', 'rr................rr', 'wwwwwwwwwwwwwwwwwwww', '.rrrrrrrrrrrrrrrrrr.', '..RRRRRRRRRRRRRRRR..', '...RRRRRRRRRRRRRR...'], {'r': '#d9604f', 'R': '#a8443f', 'w': '#f0dcb8'})
    F.rect(278, 221, 2, 2, '#8a5d42'); F.rect(285, 221, 2, 2, '#8a5d42'); F.rect(274, 225, 16, 1, '#1d4857'); add(F.svg('class="bob"'))
elif AUTUMN:
    # fully grown, with somebody looking back from the other shore
    pools()
    F = Layer(); F.rect(354, 230, 24, 1, '#403f31'); F.rect(93, 230, 24, 1, '#403f31'); add(F)
    put(SIT, 354, 213); put(TAIL, 361, 225, 'w3')
    put(SIT, 100, 213, flip=True, pal=OTHER); put(TAIL, 100, 225, 'w3 lt', True, pal=OTHER)
    F = Layer()
    for x, y in ((359, 217), (363, 217), (107, 217), (111, 217)): F.px(x, y, '#c4602c')
    add(F.svg('class="bl" opacity="0"'))
    for x, y, cls in ((358, 206, 'ht'), (108, 206, 'ht lt')):
        F = Layer(); F.art(x, y, ['a.a', 'aaa', '.a.'], {'a': '#ff8fa0'}); add(F.svg(f'class="{cls}" opacity="0"'))
    # leaves afloat
    F = Layer(); rr = random.Random(12)
    for _ in range(26):
        x, y = rr.randrange(176, 300), rr.randrange(221, 234); F.rect(x, y, 2, 1, rr.choice(['#e8603a', '#f5c446', '#d86c2c'])); F.px(x + 1, y + 1, '#3b4362')
    add(F.svg('class="lf"'))
elif SPRING:
    KIT = [
        'k.......k.......',
        'ok.....ko.......',
        'opo...opo.......',
        'oppo.oppo.......',
        'oppoOoppo.......',
        '.ooOOOoo........',
        'ooeOOOeoo....ww.',
        'owwOOOwwo...wwwo',
        '.wwwnwww...owwoo',
        '..wwwwwoooooooo.',
        '...wwwoOOOooood.',
        '...owwooooooood.',
        '...oo.oowwwoood.',
        '...oo.oo..oo.oo.',
        '...kk.kk..kk.kk.']
    fpal['p'] = '#ffb3b0'
    pools()  # under the kit, which leaps across it
    F = Layer(); F.rect(367, 229, 14, 1, '#294c41'); add(F)
    F = Layer(); F.art(365, 214, KIT, fpal); F2 = Layer(); F2.px(367, 220, '#d9742f'); F2.px(371, 220, '#d9742f')
    lids = F2.svg('class="bl" opacity="0"'); add(f'<g class="hop">{F.svg()}{lids}</g>')
    wings = [['p.p', 'pkp', 'p.p'], ['...', '.k.', '.p.']]
    s = ''
    for k, rows in enumerate(wings):
        F = Layer(); F.art(356, 212, rows, {'p': '#bfe3ff', 'k': '#3b2c62'}); s += F.svg(f'class="fw{k}"' + (' opacity="0"' if k else ''))
    add(f'<g class="bf">{s}</g>')
    # ducks out for the first swim of the year
    D = Layer()
    D.art(262, 218, ['..gg......', '.yegg.....', 'yygg....b.', '..wwbbbbbb', '..bbbBBBb.', '...bbbbb..'], {'g': '#3f8f6a', 'e': '#141b33', 'y': '#ffc04d', 'w': '#f6faff', 'b': '#a98a78', 'B': '#7d6258'})
    D.rect(260, 224, 13, 1, '#a994c4')
    for x, y in ((276, 220), (283, 221), (290, 220)):
        D.art(x, y, ['.yy..', 'oyyyy', '.yyy.'], {'y': '#ffe28a', 'o': '#ff9a47'}); D.rect(x, y + 3, 5, 1, '#a994c4')
    add(D.svg('class="dk"'))
else:
    fpal['c'] = '#7a3526'
    NAP = [
        '.......oooo..',
        '.k.k.ooOOOoo.',
        '.oo.oOOOOOooo',
        'oOOoOOOoooood',
        'occOooooooood',
        'nwwoowwwwoodd',
        '.wwwwwwwwsdd.']
    LOOK = [
        '.k...k...',
        '.oo.oo...',
        '.oOOOo...',
        'oeOOeoo..',
        'wwnwwoo..',
        '.wwwoo...',
        '..wwooo..',
        '..wwOooo.',
        '..oooood.',
        '..k.kowws']
    F = Layer(); F.rect(349, 229, 46, 1, '#33497a'); F.rect(353, 230, 36, 1, '#3d5487'); add(F)
    put(SIT, 351, 212, flip=True, pal=OTHER); put(SIT, 373, 212)
    put(TAIL, 351, 224, 'w3', True, pal=OTHER); put(TAIL, 380, 224)
    F = Layer()
    for x in (362, 366, 377, 381): F.px(x - (x < 370), 216, '#b8492a' if x < 370 else '#d9742f')
    add(F.svg('class="bl" opacity="0"'))
    put(LOOK, 366, 215, line='#a34d24'); put(NAP, 357, 223, line='#a34d24'); put(NAP, 370, 224, flip=True, line='#a34d24', pal={**OTHER, 'c': fpal['c']})
    F = Layer(); F.px(362, 222, '#c9d8f5'); F.rect(364, 219, 2, 1, '#c9d8f5'); F.px(365, 220, '#c9d8f5'); F.rect(364, 221, 2, 1, '#c9d8f5'); add(F.svg('class="zz" opacity="0"'))

# ---------- warm light ----------
for scale, o in ((1.7, .06), (1.2, .08), (.8, .10)):
    L = Layer()
    for x, y, r in GL: L.disc(x, y, int(r * scale), '#ffb04d')
    add(L.svg(f'opacity="{o}"'))
if COLD: pools()
add(win.svg('class="fl" opacity=".12"'))
for i, b in enumerate(bulbs): add(b.svg(f'class="b" style="animation-delay:-{i * 2}s"'))

# smoke, one puff at a time
for i, (x, y) in enumerate([] if SUMMER else smoke):
    for j in range(3):
        L = Layer(); L.disc(x + 1, y, 2 + (j == 1), '#8b9cc4' if COLD else '#d8b8a4' if AUTUMN else '#e0b9c6'); L.rect(x, y - 1, 2, 1, '#aebcdd' if COLD else '#ffe0dc')
        add(L.svg(f'class="s" opacity=".35" style="animation-delay:-{(j * 3 + i * 1.3):.1f}s"'))

# ---------- close pines that frame the view ----------
L = Layer()
for x, b, h, w in [(-4, 262, 120, 32), (24, 268, 78, 21), (484, 264, 128, 34), (458, 270, 74, 20)]: fir(L, x, b, h, w, NEAR, h, .45)
n = noise(91, 40)
for x in range(W):
    e = abs(x - W / 2) / (W / 2); y = int(262 - 14 * max(0, e - .45) - 5 * n(x))
    for j in range(y, H): L.px(x, j, ('#2c4070' if j > y + 3 else '#34497c') if COLD else ('#37372b' if j > y + 3 else '#434230') if AUTUMN else '#22453d' if j > y + 3 else '#2a5245')
    L.px(x, y, '#90abda' if COLD else '#b8954a' if AUTUMN else '#7fb468'); L.px(x, y + 1, '#5871a6' if COLD else '#6a6540' if AUTUMN else '#4d8058')
if MILD:  # a branch leaning into the view
    t = noise2(33, 4, 3); rr = random.Random(4)
    for k in range(112):
        x = 484 - k; y = int(20 + 13 * math.sin(k / 40) + k * .1); r = 3 - k // 38
        L.rect(x, y, 1, r + 1, '#4a2f38'); L.px(x, y, '#7a5050')
        if k > 14 and k % 7 == 0:
            for q in range(6 + rr.randrange(8)): L.px(x - q // 2, y + (q if k % 14 else -q), '#4a2f38')
    for k in range(10, 118, 6):
        x = 484 - k + rr.randrange(-3, 4); y = int(20 + 13 * math.sin(k / 40) + k * .1) + rr.randrange(-7, 9); r = rr.choice([4, 5, 6, 7])
        for j in range(-r, r + 1):
            for i in range(-r, r + 1):
                if math.hypot(i, j * 1.2) < r * (.72 + .5 * t(x + i, y + j)):
                    v = -(i + j) / r + (t(x + i + 50, y + j) - .5) * 2.4
                    L.px(x + i, y + j, CROWN[0 if v > .9 else 1 if v > .1 else 2 if v > -.8 else 3])
add(L)

# ---------- snowfall ----------
def snow(count, cls, colors, drift, size=1):
    L = Layer()
    for _ in range(count):
        x, y = R.randrange(-drift, W + drift), R.randrange(H); c = R.choice(colors)
        L.rect(x, y, size, size, c); L.rect(x + drift, y - H, size, size, c)
    add(L.svg(f'class="{cls}"'))
DRIFT = (20, 45, 80) if COLD else (90, 130, 190)
if COLD:
    snow(120, 'f1', ['#6f88bd', '#8ba3d4'], DRIFT[0]); snow(75, 'f2', ['#c9d8f5', '#ffffff'], DRIFT[1]); snow(20, 'f3', ['#ffffff', '#e4eefc'], DRIFT[2], 2)
elif SUMMER:  # a little fluff on the breeze, and fireflies
    snow(16, 'f1', ['#e8dcb0', '#c9c79a'], DRIFT[0])
    rr = random.Random(61)
    for g in range(7):
        A, B = Layer(), Layer()
        for _ in range(6):
            x, y = rr.randrange(18, W - 18), int(230 - 62 * rr.random() ** 1.5)
            A.disc(x, y, 3, '#ffe45a'); B.disc(x, y, 1, '#ffe66a'); B.px(x, y, '#fffde0')
        lit = A.svg('opacity=".3"') + B.svg('opacity="1"'); add(f'<g class="ff{g % 2}" style="animation-delay:-{g * 2.3:.1f}s"><g class="gl" style="animation-delay:-{g * 1.7:.1f}s">{lit}</g></g>')
elif AUTUMN:  # leaves coming down
    snow(34, 'f1', ['#c25a2e', '#b8803a'], DRIFT[0]); snow(30, 'f2', ['#e8603a', '#f5c446', '#f29a3c'], DRIFT[1]); snow(18, 'f3', ['#f29a3c', '#e8603a', '#f5c446'], DRIFT[2], 2)
else:  # petals on the wind
    snow(46, 'f1', ['#d890b4', '#f0a8c4'], DRIFT[0]); snow(40, 'f2', ['#ffbdd2', '#ffe3ea'], DRIFT[1]); snow(16, 'f3', ['#ffd0de', '#f7a8c4'], DRIFT[2], 2)

# hide what later solid layers cover
hidden = set()
for i in range(len(out) - 1, -1, -1):
    if isinstance(out[i], Layer):
        layer = out[i]; out[i] = layer.svg(hidden=hidden); hidden |= set(layer.p)

css = (
    '.t{animation:t 9s steps(6) infinite}.n{animation:n 15s steps(24) infinite}.b{animation:t 6s steps(5) infinite}'
    '.z{animation:z 47s linear infinite}.fl{animation:fl 7s steps(6) infinite}.s{animation:s 9s steps(18) infinite}'
    '.h{animation:h 13s steps(1) infinite}.w1{animation:w1 5s steps(1) infinite}.w2{animation:w2 5s steps(1) infinite}.bl{animation:bl 8s steps(1) infinite}'
    '.f1{animation:f1 75s steps(270) infinite}.f2{animation:f2 48s steps(270) infinite}.f3{animation:f3 32s steps(270) infinite}'
    '@keyframes t{50%{opacity:.35}}@keyframes n{50%{opacity:.08}}@keyframes fl{50%{opacity:.34}}'
    '@keyframes z{0%,95%{opacity:0;transform:none}95.6%{opacity:1}98%,100%{opacity:0;transform:translate(110px,55px)}}'
    '@keyframes s{0%{opacity:0;transform:none}15%{opacity:.45}100%{opacity:0;transform:translate(11px,-26px)}}'
    '@keyframes h{0%,86%,90%,94%{transform:none}84%,88%,92%{transform:translateY(-2px)}}'
    '@keyframes w1{0%,60%,80%{opacity:1}50%,70%,90%{opacity:0}}@keyframes w2{0%,60%,80%{opacity:0}50%,70%,90%{opacity:1}}'
    '@keyframes bl{0%,97%{opacity:0}94%{opacity:1}}'
    '@keyframes f1{to{transform:translate(-20px,270px)}}@keyframes f2{to{transform:translate(-45px,270px)}}@keyframes f3{to{transform:translate(-80px,270px)}}')
if SPRING: css = css.replace('-20px,270px', '-90px,270px').replace('-45px,270px', '-130px,270px').replace('-80px,270px', '-190px,270px') + (
    '.c1{animation:c 90s steps(60) infinite alternate}.c2{animation:c 130s steps(60) infinite alternate-reverse}'
    '.bd{animation:bd 80s steps(200) infinite}.bd .w1,.bd .w2{animation-duration:4s}'
    '.hop{animation:hop 6s steps(1) infinite}.bf{animation:bf 6s steps(4) infinite}.fw0{animation:w1 3s steps(1) infinite}.fw1{animation:w2 3s steps(1) infinite}'
    '.dk{animation:dk 80s steps(110) infinite}'
    '@keyframes c{to{transform:translateX(24px)}}@keyframes bd{0%{transform:translate(200px,30px)}100%{transform:translate(-360px,-50px)}}'
    '@keyframes hop{0%,72%{transform:none}50%{transform:translate(-1px,-2px)}54%{transform:translate(-3px,-6px)}58%{transform:translate(-4px,-8px)}62%{transform:translate(-4px,-5px)}66%{transform:translate(-2px,-2px)}}'
    '@keyframes bf{0%,100%{transform:none}20%{transform:translate(-5px,-4px)}40%{transform:translate(2px,-2px)}56%{transform:translate(1px,-11px)}78%{transform:translate(-7px,-9px)}}'
    '@keyframes dk{0%{opacity:0;transform:translateX(24px)}6%{opacity:1}94%{opacity:1}100%{opacity:0;transform:translateX(-82px)}}')
if SUMMER: css = css.replace('-20px,270px', '-90px,270px') + (
    '.c1{animation:c 110s steps(60) infinite alternate}.c2{animation:c 150s steps(60) infinite alternate-reverse}'
    '.bd{animation:bd 90s steps(200) infinite}.bd .w1,.bd .w2{animation-duration:4s}'
    '.dk{animation:dk 80s steps(110) infinite}.bob{animation:bob 5s steps(1) infinite}'
    '.ff0{animation:fa 17s steps(26) infinite}.ff1{animation:fb 21s steps(26) infinite}.gl{animation:gl 6s steps(8) infinite}'
    '.leap{animation:lp 7s steps(1) infinite}.pf{animation:pf 7s steps(5) infinite}'
    '@keyframes c{to{transform:translateX(24px)}}@keyframes bd{0%{transform:translate(200px,30px)}100%{transform:translate(-360px,-50px)}}'
    '@keyframes dk{0%{opacity:0;transform:none}6%{opacity:1}94%{opacity:1}100%{opacity:0;transform:translateX(-46px)}}'
    '@keyframes bob{50%{transform:translateY(1px)}}@keyframes gl{0%,100%{opacity:1}50%{opacity:.1}}'
    '@keyframes fa{0%,100%{transform:none}25%{transform:translate(9px,-7px)}50%{transform:translate(16px,3px)}75%{transform:translate(4px,8px)}}'
    '@keyframes fb{0%,100%{transform:none}30%{transform:translate(-12px,-5px)}60%{transform:translate(-5px,-13px)}80%{transform:translate(6px,-6px)}}'
    '@keyframes lp{0%,84%{transform:none}46%{transform:translate(1px,1px)}54%{transform:translate(-2px,-5px)}57%{transform:translate(-5px,-9px)}60%{transform:translate(-8px,-10px)}63%{transform:translate(-10px,-7px)}66%{transform:translate(-11px,-3px)}69%{transform:translate(-11px,0)}80%{transform:translate(-5px,0)}}'
    '@keyframes pf{0%,100%{transform:none}25%{transform:translate(-3px,-3px)}52%{transform:translate(1px,1px)}60%{transform:translate(9px,-15px)}80%{transform:translate(4px,-8px)}}')
if AUTUMN: css = css.replace('-20px,270px', '-90px,270px').replace('-45px,270px', '-130px,270px').replace('-80px,270px', '-190px,270px') + (
    '.c1{animation:c 100s steps(60) infinite alternate}.c2{animation:c 140s steps(60) infinite alternate-reverse}'
    '.bd{animation:bd 95s steps(220) infinite}.bd .w1,.bd .w2{animation-duration:4s}'
    '.w3{animation:h 7s steps(1) infinite}.ht{animation:ht 14s steps(12) infinite}.lt{animation-delay:-5s}.lf{animation:lf 60s steps(40) infinite alternate}'
    '@keyframes c{to{transform:translateX(24px)}}@keyframes bd{0%{transform:translate(200px,20px)}100%{transform:translate(-380px,-40px)}}'
    '@keyframes lf{to{transform:translateX(-22px)}}@keyframes ht{0%,60%{opacity:0;transform:none}66%{opacity:1}78%{opacity:1}90%,100%{opacity:0;transform:translateY(-9px)}}')
if NEW_YEAR: css += (
    '.k,.u,.q,.v{opacity:0}.k{animation:k 20s steps(3) infinite}.u{animation:u 20s steps(16) infinite}.q{animation:q 20s steps(5) infinite}.v{animation:v 20s steps(5) infinite}'
    '.w3{animation:h 6s steps(1) infinite}.zz{animation:zz 7s steps(6) infinite}'
    '@keyframes k{0%,2.6%{opacity:1}5%,100%{opacity:0}}@keyframes u{0%{opacity:.8;transform:translateY(115px)}8%{opacity:.8;transform:none}8.1%,100%{opacity:0;transform:none}}'
    '@keyframes q{0%,8%{opacity:0}11%{opacity:.055}24%,100%{opacity:0}}@keyframes v{0%,8%{opacity:0}11%{opacity:.6}27%,100%{opacity:0}}'
    '@keyframes zz{0%{opacity:0;transform:none}30%{opacity:.8}100%{opacity:0;transform:translate(4px,-9px)}}')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" shape-rendering="crispEdges">'
       f'<style>{css}</style>{"".join(out)}</svg>')
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here, 'scene.svg' if MODE == 'winter' else MODE + '.svg'), 'w').write(svg)
    print('length', len(svg), 'paths', svg.count('<path'), 'sizes', [(i, len(o)) for i, o in enumerate(out) if len(o) > 2500])
