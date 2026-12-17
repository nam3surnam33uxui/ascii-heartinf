"""heartinf.py - a scarlet heart, and an infinity of light woven through it"""
import cv2
import numpy as np

from engine import Field, blit, pal, run, smooth

NICK = "@nam3surnam33 · 2026"
BPM = 72
PALETTE = [(255, 206, 190), (255, 52, 36), (255, 255, 255)]
SCARLET = [(92, 4, 6), (224, 22, 14), (255, 62, 36), (255, 150, 120)]
WHITE = np.array([1.0, 1.0, 1.0])
K, HY = 15.0, 6                    # heart: px per unit, shift down
A, IY = 330, -34                   # infinity: half width, shift down
T0, DRAW, T_FILL, T_BEAT, T_FIN = 0.4, 3.2, 4.0, 8.0, 18.8

R, C = np.mgrid[0:44, 0:90]
X, Y = (C + 0.5) * 8 - 360, (R + 0.5) * 16 - 352
RHO = np.hypot(X, Y)
RND = np.random.default_rng(7).random((160, 4))


def heart_curve(th, s=1.0):                   # the classic heart, in px
    c = np.cos
    x = 16 * np.sin(th) ** 3
    y = 13 * c(th) - 5 * c(2 * th) - 2 * c(3 * th) - c(4 * th)
    return x * K * s, HY - (y + 2.54) * K * s


def inf_curve(t):                             # lemniscate of Bernoulli
    d = 1 + np.sin(t) ** 2
    return A * np.cos(t) / d, IY - A * np.sin(t) * np.cos(t) / d


TH = np.linspace(0, np.pi, 260)
TI = np.linspace(0, 2 * np.pi, 640, endpoint=False)
QH = np.concatenate([1 - TH / np.pi] * 2)     # 0 at the tip, 1 at the cleft
QI = np.abs((TI - np.pi / 2 + np.pi) % (2 * np.pi) - np.pi) / np.pi
LOW = np.sin(2 * TI) < 0                      # strands that dive under


def beat(t):                                  # lub-dub every 60 / BPM s
    x = (t - T_BEAT) * BPM / 60
    if x < 0:
        return 0.0
    ph = x % 1
    return float(np.exp(-9 * ph) + 0.55 * (ph > 0.3) * np.exp(-9 * (ph - 0.3)))


def prog(t):                                  # 0 -> 1 while both strokes draw
    return float(smooth((t - T0) / DRAW))


def lap(t):                                   # where the white comets are
    return 2 * np.pi * ((t - 3.4) / 3.6 + 0.9 * max(t - T_FIN, 0) ** 2 / 5)


def nearest(px, py, keep):                    # distance to the drawn part
    if not keep.any():
        return np.full(X.shape, 999.0), np.zeros(X.shape, int)
    idx = np.flatnonzero(keep)
    d = np.hypot(X[..., None] - px[idx], Y[..., None] - py[idx])
    return d.min(-1), idx[d.argmin(-1)]


def inside(px, py):                           # is this cell in the heart?
    n = len(TH)
    poly = np.stack([np.r_[px[:n], px[n:][::-1]], np.r_[py[:n], py[n:][::-1]]], 1)
    m = np.zeros((704, 720), np.uint8)
    cv2.fillPoly(m, [(poly + [360, 352]).round().astype(np.int32)], 1)
    return m[R * 16 + 8, C * 8 + 4] > 0


def fill_heart(t, d, ins, tip, top):          # scarlet rises like liquid
    f = float(smooth((t - T_FILL) / 4.0))
    level = tip - (tip - top + 24) * f
    level = level + 7 * np.sin(X / 26 + t * 4) * (1 - f)
    liquid = ins & (Y > level)
    x = smooth(d / 170)
    spec = np.exp(-(((X + 105) / 50) ** 2 + ((Y - HY + 95) / 42) ** 2))
    lum = 0.34 + 0.32 * x + 0.14 * spec
    lum = lum + 0.35 * np.exp(-((Y - level) / 9) ** 2) * (f < 1)
    lum = lum + 0.05 * np.random.default_rng(int(t * 8)).random(X.shape)
    return lum * liquid, pal(SCARLET, 0.2 + 0.36 * x + 0.5 * spec)


def ripples(t, dh, ins):                      # rings leave on every beat
    x, ring, n = (t - T_BEAT) * BPM / 60, np.zeros(X.shape), 0
    for k in range(3):
        age = (t - T_BEAT) - (np.floor(x) - k) * 60 / BPM
        if x >= 0 and np.floor(x) >= k and 0 < age < 1.9:
            ring += 0.42 * (1 - age / 1.9) * np.exp(-((dh - age * 115) / 9) ** 2)
            n += 1
    return ring * ~ins, n


def art(t):
    p = prog(t)
    kick = 0.05 * np.exp(-4 * (t - T_FIN)) * (t > T_FIN)
    s = 1 + 0.05 * beat(t) + kick
    hx, hy = heart_curve(TH, s)
    hx, hy = np.r_[hx, -hx], np.r_[hy, hy]
    dh, jh = nearest(hx, hy, QH <= p)
    ins = inside(hx, hy) if p >= 1 else np.zeros(X.shape, bool)
    cool = 1 - smooth((t - T0 - DRAW) / 0.8)
    hot = np.exp(-(p - QH[jh]) * 9) * cool
    lum, rgb = fill_heart(t, dh, ins, hy.max(), hy.min())
    rim = dh < 10                                       # the bright outline
    lum = np.where(rim, (0.78 + 0.22 * hot) * (1 + 0.12 * beat(t)), lum)
    rgb = np.where(rim[..., None], pal(SCARLET, 0.62 + 0.38 * hot), rgb)
    ix, iy = inf_curve(TI)                              # the white infinity
    di, ji = nearest(ix, iy, QI <= p)
    under = rim & LOW[ji]                               # lower strands dive
    h, amp = lap(t), smooth((t - 3.4) / 0.6)
    tail = [np.exp(-((h + a - TI[ji]) % (2 * np.pi)) / 0.8) for a in (0, np.pi)]
    hot_i = np.exp(-(p - QI[ji]) * 9) * cool
    shine = 0.86 + 0.14 * np.maximum(hot_i, amp * np.maximum(*tail))
    core = smooth((14 - di) / 7)
    lum = lum * (1 - 0.9 * smooth((36 - di) / 16) * ~under)
    vis = (core > 0.3) & ~under
    lum = np.where(vis, core * shine * (0.94 + 0.06 * beat(t)), lum)
    rgb = np.where(vis[..., None], WHITE, rgb)
    ring, rings = ripples(t, dh, ins)
    m = (ring > lum) & (lum < 0.12)
    lum, rgb = np.where(m, ring, lum), np.where(m[..., None], pal(SCARLET, 0.7), rgb)
    ch, img = np.zeros(X.shape, int), np.zeros((704, 720, 3), np.float32)
    info = stars(t, img, lum, rgb, ch, hx, hy)
    w = (t - T_FIN) / 2.2                               # the finale's wave
    glow = np.exp(-((RHO - w * 480) / 30) ** 2) * (1 - w) * (0 < w < 1)
    lum = np.clip(lum + 0.4 * glow * (lum > 0.1), 0, 1)
    m = (lum < 0.1) & (glow > 0.1)
    lum, rgb = np.where(m, 0.3 * glow, lum), np.where(m[..., None], [1, 0.8, 0.78], rgb)
    f = Field(lum, rgb, ch, img, calm=True)
    f.info = dict(info, rings=rings, laps=max(int(h / (2 * np.pi)), 0))
    return f


def stars(t, img, lum, rgb, ch, hx, hy):      # heads, sparks, embers, dust
    p, n = prog(t), dict(sparks=0, embers=0)
    for j in range(4):                                  # four stroke heads
        for k in range(30):
            tb = T0 + DRAW * (k + RND[k, j]) / 30
            if not 0 < t - tb < 1.1:
                continue
            q, a = prog(tb), t - tb
            if j < 2:
                x, y = heart_curve(np.pi * (1 - q))
                x = x * (2 * j - 1)
            else:
                x, y = inf_curve(np.pi / 2 + (2 * j - 5) * np.pi * q)
            ang, sp = RND[k + 30, j] * 6.283, 20 + 60 * RND[k + 60, j]
            v = (1 - a / 1.1) ** 2
            col = (1.0, 0.3, 0.2) if j < 2 else (1.0, 1.0, 1.0)
            blit(img, 360 + x + np.cos(ang) * sp * a, 352 + y + np.sin(ang) * sp * a
                 + 40 * a * a, 1.3 + 1.2 * RND[k + 90, j], np.array(col) * v * 1.1)
            n["sparks"] += 1
        if 0 < p < 1:
            if j < 2:
                x, y = heart_curve(np.pi * (1 - p))
                x, col = x * (2 * j - 1), (1.0, 0.45, 0.35)
            else:
                x, y = inf_curve(np.pi / 2 + (2 * j - 5) * np.pi * p)
                col = (1.0, 1.0, 1.0)
            blit(img, 360 + x, 352 + y, 5, np.array(col) * 1.4)
            blit(img, 360 + x, 352 + y, 12, np.array(col) * 0.28)
    h, v = lap(t), smooth((t - 3.4) / 0.6)
    for a in (0, np.pi):                                # comets: bright heads
        x, y = inf_curve(h + a)
        blit(img, 360 + x, 352 + y, 5, WHITE * v * 1.2)
        blit(img, 360 + x, 352 + y, 14, WHITE * v * 0.25)
    for k in range(26):                                 # twinkles on the white
        x, y = inf_curve(RND[k, 0] * 6.283)
        x, y = x + 18 * RND[k, 1] - 9, y + 18 * RND[k, 2] - 9
        tw = (0.5 + 0.5 * np.sin(t * (2 + 3 * RND[k, 1]) + 6.283 * RND[k, 3])) ** 3
        w = tw * smooth((t - 4) / 1.5)
        r, c = int((352 + y) // 16), int((360 + x) // 8)
        if w > 0.25 and 0 <= r < 44 and 0 <= c < 90 and lum[r, c] < 0.15:
            lum[r, c], rgb[r, c], ch[r, c] = w, WHITE, ord("+*"[int(w > 0.7)])
            blit(img, 360 + x, 352 + y, 2.2, WHITE * w * 0.8)
    for k in range(36):                                 # embers from the heart
        q = (t * (0.05 + 0.06 * RND[k, 0]) + RND[k, 1]) % 1
        x = (RND[k, 2] - 0.5) * 340 * (1 - 0.5 * q) + 22 * np.sin(t + 9 * RND[k, 3])
        e = np.sin(np.pi * q) * smooth((t - T_BEAT) / 2)
        col = np.array([1.0, 0.3 + 0.5 * RND[k, 3], 0.25 + 0.4 * RND[k, 3]])
        blit(img, 360 + x, 352 + 180 - q * 470, 1.4 + 1.6 * RND[k, 0], col * e)
        n["embers"] += e > 0.1
    for k in range(40):                                 # faint dust
        x, y = (RND[k, 0] - 0.5) * 700, (RND[k + 40, 1] - 0.5) * 680
        tw = 0.5 + 0.5 * np.sin(t * (0.5 + RND[k, 2]) + 6.283 * RND[k, 3])
        blit(img, 360 + x, 352 + y - 6 * t % 680, 1.2, WHITE * 0.2 * tw)
    b = (t - T_FIN - 0.3) / 3.6                         # finale: a shower
    for k in range(60 if b > 0 else 0):
        e = 1 - (1 - min(b, 1)) ** 2
        r = (110 + 300 * RND[k, 3]) * e
        x, y = np.cos(RND[k, 2] * 6.283) * r, np.sin(RND[k, 2] * 6.283) * r * 0.8
        col = [(1.0, 0.25, 0.2), (1.0, 1.0, 1.0)][k % 2]
        blit(img, 360 + x, 352 + HY - 30 + y + 70 * b * b, 1.6 + 2 * RND[k, 1],
             np.array(col) * max(1 - b, 0) * 1.2)
        n["sparks"] += b < 1
    return n


def spark(t, u):                              # both strokes draw at once
    f = art(t)
    p = prog(t)
    f.stats = dict(heart=f"{p:.0%}", infinity=f"{p:.0%}", sparks=f.info["sparks"])
    return f


def fill(t, u):                               # scarlet fills, the white flows
    f = art(t)
    q = smooth((t - T_FILL) / 4.0)
    f.stats = dict(fill=f"{q:.0%}", laps=f.info["laps"], bpm=BPM * (t > T_BEAT))
    return f


def pulse(t, u):                              # a heartbeat, rings and embers
    f = art(t)
    f.stats = dict(bpm=BPM, rings=f.info["rings"], embers=f.info["embers"])
    return f


def finale(t, u):                             # a wave of light, a shower
    f = art(t)
    f.stats = dict(bpm=BPM, laps=f.info["laps"], sparks=f.info["sparks"])
    return f


spark.walk, fill.walk = ["heart_curve", "inf_curve"], ["fill_heart"]
pulse.walk, finale.walk = ["art"], ["stars"]
SCENES = [(spark, 4.0), (fill, 7.0), (pulse, 7.8), (finale, 5.0)]
if __name__ == "__main__":
    run(__file__, SCENES, NICK, PALETTE)
