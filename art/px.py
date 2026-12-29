"""A tiny pixel canvas that packs what it draws into short SVG paths."""
import random, math

W, H = 480, 270


def noise(seed, scale):
    """Smooth 1-D value noise in 0..1."""
    rnd = random.Random(seed)
    v = [rnd.random() for _ in range(4096)]

    def f(x):
        x = x / scale + 1000
        i = int(math.floor(x)); t = x - i; t = t * t * (3 - 2 * t)
        return v[i % 4096] * (1 - t) + v[(i + 1) % 4096] * t
    return f


def noise2(seed, sx, sy):
    rnd = random.Random(seed)
    v = [[rnd.random() for _ in range(128)] for _ in range(128)]

    def f(x, y):
        x = x / sx + 64; y = y / sy + 64
        i = int(math.floor(x)); j = int(math.floor(y)); a = x - i; b = y - j
        g = lambda p, q: v[q % 128][p % 128]
        return (g(i, j) * (1 - a) + g(i + 1, j) * a) * (1 - b) + (g(i, j + 1) * (1 - a) + g(i + 1, j + 1) * a) * b
    return f


class Layer:
    def __init__(self):
        self.p = {}

    def px(self, x, y, c):
        self.p[(int(x), int(y))] = c

    def rect(self, x, y, w, h, c):
        for j in range(int(y), int(y + h)):
            for i in range(int(x), int(x + w)):
                self.p[(i, j)] = c

    def art(self, x, y, rows, pal, flip=False):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in pal:
                    self.p[(x + i, y + j)] = pal[ch]

    def disc(self, cx, cy, r, c):
        for j in range(-r, r + 1):
            for i in range(-r, r + 1):
                if i * i + j * j <= r * r + r * .6:
                    self.p[(cx + i, cy + j)] = c

    def svg(self, attrs='', hidden=(), free=False):
        """Colors go from most used to least; each may run under the ones drawn later."""
        shown = {k: c for k, c in self.p.items() if k not in hidden and 0 <= k[1] < H and 0 <= k[0] < W} if not (attrs or free) else self.p
        count = {}
        for c in shown.values():
            count[c] = count.get(c, 0) + 1
        order = sorted(count, key=lambda c: -count[c])
        rank = {c: i for i, c in enumerate(order)}
        rows = {}
        for (x, y), c in shown.items():
            rows.setdefault(y, {})[x] = rank[c]
        for x, y in hidden:  # anything may run beneath what a later layer covers
            if y in rows: rows[y][x] = 9999
        base = len(shown) > 3000 and not attrs  # a solid base seals hairlines between rows
        out = []
        for k, c in enumerate(order):
            live, d, at = {}, [], [0, 0]
            done = []
            for y in sorted(rows):
                row = rows[y]; runs = {}
                xs = sorted(x for x, r in row.items() if r == k or (base and k == 0 and r < 9999))
                i = 0
                while i < len(xs):
                    a = b = xs[i]
                    while True:
                        n = b + 1
                        while row.get(n, -1) > k and not (base and k == 0 and row[n] < 9999):
                            n += 1
                        if row.get(n, -1) == k or (base and k == 0 and -1 < row.get(n, -1) < 9999):
                            b = n
                        else:
                            break
                    runs[(a, b - a + 1)] = y
                    while i < len(xs) and xs[i] <= b:
                        i += 1
                nxt = {}
                for key in runs:
                    if key in live and live[key][1] == y - 1:
                        nxt[key] = [live[key][0], y]; live.pop(key)
                    else:
                        nxt[key] = [y, y]
                done += [(k2, v) for k2, v in live.items()]
                live = nxt
            done += list(live.items())
            done.sort(key=lambda t: (t[1][0], t[0][0]))
            thin, at2 = [], [0, 0]
            for (x, w), (y0, y1) in done:
                if y1 == y0:  # one row: a stroke costs half what a box does
                    dx, dy = x - at2[0], y0 - at2[1]
                    thin.append(f"m{dx}{'' if dy < 0 else ' '}{dy}h{w}"); at2 = [x + w, y0]
                    continue
                dx, dy = x - at[0], y0 - at[1]
                d.append(f"m{dx}{'' if dy < 0 else ' '}{dy}h{w}v{y1 - y0 + 1}h-{w}z"); at = [x, y0]
            if d: out.append(f'<path fill="{c}" d="M0 0{"".join(d)}"/>')
            if thin: out.append(f'<path stroke="{c}" d="M0 .5{"".join(thin)}"/>')
        s = ''.join(out)
        return f'<g {attrs}>{s}</g>' if attrs else s


def dither(y, c, density, shift=0):
    dash = {1: '1 3', 2: '1 1', 3: '3 1'}[density]
    return f'<path stroke="{c}" stroke-dasharray="{dash}" stroke-dashoffset="{shift}" d="M0 {y}.5h{W}"/>'
