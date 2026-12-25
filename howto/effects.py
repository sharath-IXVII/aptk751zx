"""Small sounds and light music for the how-it-works films, all made from numbers."""
import numpy as np
from scipy.signal import butter, sosfilt
SR = 48000; R = np.random.default_rng(3)
def T(s): return np.arange(int(s * SR)) / SR
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
def noise(s): return R.standard_normal(int(s * SR))
def sweep(f0, f1, s, k=6): t = T(s); f = f0 + (f1 - f0) * (t / s); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * k)
def pop(): return .5 * sweep(260, 900, .12, 18)
def thud(): t = T(.5); return .9 * sweep(120, 45, .5, 9) + .35 * lp(noise(.5), 900) * np.exp(-t * 22)
def clank(): t = T(.7); return .22 * sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((523, 9), (1370, 11), (2210, 15), (3410, 20))) + .3 * thud()[:1].sum()
def whoosh(s=.7): t = T(s); return .55 * bp(noise(s), 300, 2400) * np.sin(np.pi * t / s) ** 2
def zap(): t = T(.45); return .22 * bp(noise(.45), 1500, 7000) * (np.sin(2 * np.pi * 50 * t) > .2) * np.exp(-t * 6)
def hiss(s): t = T(s); return .32 * bp(noise(s), 2500, 9000) * np.minimum(1, t * 30) * np.exp(-t * 2.2 / s)
def hum(s, f0, f1): t = T(s); f = f0 + (f1 - f0) * np.minimum(1, t / (s * .7)); p = 2 * np.pi * np.cumsum(f) / SR; return .10 * (np.sin(p) + .5 * np.sin(2 * p) + .25 * np.sin(3.01 * p)) * np.minimum(1, t * 6) * np.minimum(1, (s - t) * 6)
def squeal(s): t = T(s); return .10 * (np.sin(2 * np.pi * (1900 * t + 9 * np.sin(2 * np.pi * 6 * t))) + .6 * np.sin(2 * np.pi * 2870 * t)) * np.minimum(1, t * 12) * np.minimum(1, (s - t) * 8) + .16 * bp(noise(s), 1500, 5000) * np.minimum(1, (s - t) * 8)
def grind(s): t = T(s); return .3 * bp(noise(s), 400, 3000) * (.6 + .4 * np.sin(2 * np.pi * 13 * t)) * np.minimum(1, t * 12) * np.minimum(1, (s - t) * 8)
def roll(s):
    t = T(s); x = .10 * lp(noise(s), 240) * np.minimum(1, t) * np.minimum(1, (s - t) * 2); c = thud()
    for b in np.arange(.3, s - .5, 1.05):
        for o in (0, .16): i = int((b + o) * SR); m = min(len(c), len(x) - i); x[i:i + m] += .30 * c[:m]
    return x
def horn(): t = T(1.3); return .10 * sum(np.sign(np.sin(2 * np.pi * f * t)) * .4 + np.sin(2 * np.pi * f * t) for f in (311, 370, 466)) * np.minimum(1, t * 20) * np.minimum(1, (1.3 - t) * 5)
def ding(): t = T(1); return .22 * sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((1046, 5), (1568, 6), (2093, 8)))


def music(n, breaks=()):
    """A light, curious groove: plucked strings, soft bass and small hand drums."""
    x = np.zeros(n); bpm = 104; q = 60 / bpm / 2; pent = [0, 2, 4, 7, 9]; base = 261.63
    def add(a, t, g):
        i = int(t * SR); m = min(len(a), n - i)
        if m > 0: x[i:i + m] += g * a[:m]
    def pluck(f, d=.5): t = T(d); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (6 + 3 * k)) / k for k in (1, 2, 3, 4)) * np.minimum(1, t * 400)
    kick, tick = sweep(110, 50, .22, 16), bp(noise(.05), 5000, 11000) * np.exp(-T(.05) * 90); tab = sweep(330, 240, .18, 20); r = np.random.default_rng(8); bars = [0, -3, 5, 7]; i = 0
    while i * q < n / SR:
        b = i // 16 % 4; s = i % 16; root = bars[b]
        if s in (0, 6, 8): add(pluck(base / 4 * 2 ** (root / 12), .7), i * q, .5)
        if s in (0, 8): add(kick, i * q, .5)
        if s in (3, 6, 11, 14): add(tab, i * q, .22)
        if s % 2: add(tick, i * q, .12)
        if (s * 5 + b) % 8 in (0, 3, 5): add(pluck(base * 2 ** ((root + pent[(s * 3 + b * 2 + int(r.integers(0, 2))) % 5]) / 12)), i * q, .20)
        i += 1
    return x


def mix(v, ev, tl):
    n = len(v); fx = np.zeros(n)
    for t, a, g in ev:
        i = max(0, int(t * SR)); m = min(len(a), n - i)
        if m > 0: fx[i:i + m] += g * a[:m]
    env = np.sqrt(np.clip(lp(v ** 2, 3), 0, None)); duck = 1 / (1 + 9 * env); m = music(n); f = np.ones(n); k = int(.8 * SR); f[-k:] = np.linspace(1, .0, k)
    y = v * 1.0 + (m * .20 * duck + fx * .55 * (.55 + .45 * duck)) * f; y = np.tanh(y * 1.1); L = y; Rr = v + (np.roll(m, 260) * .20 * duck + np.roll(fx, 90) * .55 * (.55 + .45 * duck)) * f; Rr = np.tanh(Rr * 1.1); s = np.stack([L, Rr], 1); return (s / max(1, np.abs(s).max() / .95)).astype(np.float32)
