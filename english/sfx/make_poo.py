# 花畑の花がぜんぶうんちになったときの効果音（オリジナル）：
# ぼとっ・ぼとっ・ぼとっ（落ちてくる音） → ワ・ワ・ワ・ワ〜ン（がっかりトロンボーン） → ぶりっ・ぶりぶりぶり〜っ（最後のだめおし）
import numpy as np, wave, subprocess, sys
SR = 44100; L = 5.4
out = np.zeros(int(SR * L))
def add(sig, t0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i + n] += sig[:n]
def plop(f0, vol):   # 低くてやわらかい「ぼとっ」：高さが急に下がる正弦波＋少しの雑音
    n = int(SR * 0.28); t = np.arange(n) / SR
    f = f0 * (1 + 2.2 * np.exp(-t * 38))
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 14)
    rng = np.random.default_rng(int(f0))
    sq = rng.standard_normal(n) * np.exp(-t * 60) * 0.25
    return vol * (body + sq) * np.minimum(t / 0.003, 1)
def bone(f, dur, vol, slide=0.0, wob=0.0):   # トロンボーンっぽい音（下がりながら、最後はゆらす）
    t = np.arange(int(SR * dur)) / SR
    ff = f * (1 - slide * t / dur) * (1 + wob * np.sin(2 * np.pi * 6.5 * t) * np.minimum(t / 0.25, 1))
    ph = 2 * np.pi * np.cumsum(ff) / SR
    s = sum(np.sin(k * ph) * (0.9 ** k) / k ** 0.6 for k in range(1, 10))
    bright = 0.6 + 0.4 * np.minimum(t / 0.06, 1)
    env = np.minimum(t / 0.035, 1) * np.where(t < dur - 0.12, 1, np.maximum((dur - t) / 0.12, 0))
    return vol * env * bright * s
def buri(f0, dur, vol, f1=None, seed=1):   # 「ぶりっ」：低いブザー音を、ばたばたと不規則にふるわせる＋湿った雑音
    rng = np.random.default_rng(seed)
    n = int(SR * dur); t = np.arange(n) / SR
    f1 = f0 if f1 is None else f1
    f = (f0 + (f1 - f0) * t / dur) * (1 + 0.08 * np.sin(2 * np.pi * 7 * t) + 0.05 * rng.standard_normal(n).cumsum() / np.sqrt(np.arange(1, n + 1)))
    ph = 2 * np.pi * np.cumsum(f) / SR
    buzz = np.sign(np.sin(ph)) * 0.55 + np.sin(ph) * 0.45 + 0.35 * np.sin(2 * ph)
    flap = np.clip(np.sin(2 * np.pi * np.cumsum(28 + 18 * rng.random(n)) / SR) * 1.4 + 0.3, 0, 1)   # ばたばた
    wet = rng.standard_normal(n); a = 0.12; y = np.empty(n); z = 0.0
    for i in range(n): z += a * (wet[i] - z); y[i] = z
    env = np.minimum(t / 0.01, 1) * np.minimum((dur - t) / 0.04, 1).clip(0, 1)
    return vol * env * (buzz * (0.35 + 0.65 * flap) + 2.2 * y * flap)
add(plop(150, 0.55), 0.00)
add(plop(130, 0.55), 0.22)
add(plop(110, 0.65), 0.44)
t0 = 0.95
for k, f in enumerate([233.08, 220.0, 207.65]):     # B♭3 → A3 → A♭3
    add(bone(f, 0.36, 0.11, 0.015), t0 + 0.42 * k)
add(bone(196.0, 1.35, 0.12, 0.05, 0.035), t0 + 1.26)   # G3（下がりながら、ゆらゆら）
add(buri(95, 0.22, 0.32, 80, 3), 3.70)                 # ぶりっ
add(buri(110, 0.16, 0.30, 95, 4), 4.02)                # ぶり
add(buri(100, 0.16, 0.30, 90, 5), 4.20)                # ぶり
add(buri(92, 0.62, 0.34, 58, 6), 4.38)                 # ぶりぶり〜っ（下がっていく）
add(plop(90, 0.5), 5.00)                               # ぼてっ
# 部屋の響きを少し
rev = out.copy()
for d, g in ((0.031, 0.25), (0.053, 0.18), (0.079, 0.12)):
    k = int(d * SR); rev[k:] += out[:-k] * g
rev = np.tanh(rev / np.max(np.abs(rev)) * 1.3) / np.tanh(1.3) * 0.62
w = wave.open("poo.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((rev * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "poo.wav", "-ac", "1", "-ar", "44100", "-b:a", "112k", "-map_metadata", "-1", sys.argv[1] if len(sys.argv) > 1 else "poo.mp3"], check=True)
