# 全問正解の効果音（オリジナル）：明るいアルペジオ → 和音 → きらきら
import numpy as np, wave, subprocess, sys
SR = 44100; L = 2.2
out = np.zeros(int(SR * L))
rng = np.random.default_rng(7)
def add(sig, t0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i + n] += sig[:n]
def bell(f, dur, vol, decay=6.0):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(t / 0.006, 1) * np.exp(-decay * t)
    s = np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t)*np.exp(-4*t) + 0.12*np.sin(2*np.pi*3.01*f*t)*np.exp(-9*t)
    return vol * env * s
def pad(f, dur, vol):
    t = np.arange(int(SR * dur)) / SR
    vib = 1 + 0.004*np.sin(2*np.pi*5.2*t) * np.minimum(t/0.4, 1)
    ph = 2*np.pi*f*np.cumsum(vib)/SR
    s = np.sin(ph) + 0.3*np.sin(3*ph) + 0.12*np.sin(5*ph) + 0.18*np.sin(2*ph)
    env = np.minimum(t/0.03, 1) * np.where(t < dur-0.6, 1, np.maximum((dur - t)/0.6, 0)) * (0.75 + 0.25*np.exp(-3*t))
    return vol * env * s
# アルペジオ C5 E5 G5 C6 E6
for k, f in enumerate([523.25, 659.25, 783.99, 1046.5, 1318.5]):
    add(bell(f, 0.9, 0.32), 0.075 * k)
# 和音（C メジャー）
t0 = 0.42
for f, v in [(261.63, .14), (523.25, .16), (659.25, .13), (783.99, .13), (1046.5, .10)]:
    add(pad(f, 1.55, v), t0)
add(bell(2093.0, 1.2, 0.16, 3.5), t0)
# きらきら（高い音をランダムに）
pent = [2093.0, 2349.3, 2637.0, 3136.0, 3520.0, 4186.0]
for k in range(14):
    add(bell(pent[rng.integers(len(pent))], 0.35, 0.05 + 0.04*rng.random(), 10), 0.5 + 1.1*rng.random())
# かんたんな残響
rev = out.copy()
for d, g in [(0.061, .32), (0.097, .25), (0.143, .18), (0.211, .12)]:
    i = int(d * SR); rev[i:] += g * out[:-i]
rev *= np.minimum(1, (len(rev) - np.arange(len(rev))) / (0.25 * SR))   # 最後をフェードアウト
rev = rev / np.max(np.abs(rev)) * 0.5
w = wave.open("perfect.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((rev * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "perfect.wav", "-ac", "1", "-ar", "44100", "-b:a", "96k", "-map_metadata", "-1", sys.argv[1]], check=True)
