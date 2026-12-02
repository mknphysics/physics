# 全クリ（84個の花畑がぜんぶ完成）の効果音（オリジナル）：
# ドラムロール → ファンファーレ（タタタ・ターン） → シンバル → 大きな和音 → きらきら
import numpy as np, wave, subprocess, sys
SR = 44100; L = 5.6
out = np.zeros(int(SR * L))
rng = np.random.default_rng(11)
def add(sig, t0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i + n] += sig[:n]
def lowpass(x, a):
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s += a * (x[i] - s); y[i] = s
    return y
def brass(f, dur, vol):
    t = np.arange(int(SR * dur)) / SR
    vib = 1 + 0.006*np.sin(2*np.pi*5.5*t) * np.minimum(t/0.3, 1)
    ph = 2*np.pi*f*np.cumsum(vib)/SR
    s = sum(np.sin(k*ph) / k**1.15 for k in range(1, 9))          # のこぎり波っぽい明るい音
    bright = 0.55 + 0.45*np.minimum(t/0.05, 1)
    env = np.minimum(t/0.025, 1) * np.where(t < dur-0.08, 1, np.maximum((dur - t)/0.08, 0))
    return vol * env * bright * s
def bell(f, dur, vol, decay=6.0):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(t / 0.004, 1) * np.exp(-decay * t)
    return vol * env * (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2.01*f*t)*np.exp(-5*t))
def noise(dur, vol, decay, a=0.6):
    n = int(SR * dur); t = np.arange(n) / SR
    return vol * lowpass(rng.standard_normal(n), a) * np.exp(-decay * t)
def timp(f, dur, vol):
    t = np.arange(int(SR * dur)) / SR
    return vol * np.exp(-3.5*t) * np.sin(2*np.pi*f*t*(1 + 0.08*np.exp(-20*t)))
# ドラムロール（だんだん大きく）
for k in range(28):
    tt = 0.03 * k
    add(noise(0.06, 0.05 + 0.16 * k / 27, 40, 0.35), tt)
add(timp(98, 0.9, 0.35), 0.0)
# ファンファーレ：G4 G4 G4 → C5（長く）
t0 = 0.9
for k, (f, d) in enumerate([(392.0, .13), (392.0, .13), (392.0, .13)]):
    for m in (1, 1.5, 2):          # 1オクターブ上と5度を重ねて厚く
        add(brass(f*m, d, 0.06 / m), t0 + 0.15*k)
t1 = t0 + 0.45
for f, v in [(130.81, .07), (261.63, .07), (392.0, .05), (523.25, .07), (659.25, .05), (783.99, .045), (1046.5, .035)]:
    add(brass(f, 1.0, v), t1)
add(noise(1.6, 0.35, 2.6, 0.9), t1)          # シンバル
add(timp(65.4, 1.2, 0.45), t1)
# 上がっていく音 → 最後の大きな和音（F → G → C）
t2 = t1 + 1.0
for i, ch in enumerate([[349.23, 440.0, 523.25], [392.0, 493.88, 587.33]]):
    for f in ch: add(brass(f, 0.22, 0.05), t2 + 0.24*i)
    add(timp(87.3 if i == 0 else 98.0, 0.4, 0.3), t2 + 0.24*i)
t3 = t2 + 0.5
for f, v in [(130.81, .08), (261.63, .08), (329.63, .05), (392.0, .06), (523.25, .07), (659.25, .055), (783.99, .05), (1046.5, .04), (1318.5, .03)]:
    add(brass(f, 2.0, v), t3)
add(noise(2.2, 0.4, 1.8, 0.92), t3)
add(timp(65.4, 1.5, 0.5), t3)
for k, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0, 2637.0, 3136.0, 4186.0]):
    add(bell(f, 0.8, 0.09, 5), t3 + 0.05 * k)
pent = [2093.0, 2349.3, 2637.0, 3136.0, 3520.0, 4186.0]
for k in range(30):
    add(bell(pent[rng.integers(len(pent))], 0.4, 0.03 + 0.04*rng.random(), 9), t3 + 0.3 + 1.6*rng.random())
# 残響
rev = out.copy()
for d, g in [(0.053, .3), (0.089, .24), (0.131, .18), (0.197, .12), (0.271, .08)]:
    i = int(d * SR); rev[i:] += g * out[:-i]
rev *= np.minimum(1, (len(rev) - np.arange(len(rev))) / (0.6 * SR))
rev = np.tanh(rev / np.max(np.abs(rev)) * 1.4) / np.tanh(1.4) * 0.6
w = wave.open("allclear.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((rev * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "allclear.wav", "-ac", "1", "-ar", "44100", "-b:a", "112k", "-map_metadata", "-1", sys.argv[1]], check=True)
