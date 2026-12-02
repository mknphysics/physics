# Level 完成（花畑14個がぜんぶ完成）の効果音（オリジナル）：
# きらきら上がっていく音 → 「パッパッパー」のファンファーレ → シンバル → 和音 → きらきら（約3.4秒）
# 花畑1つの完成（perfect.mp3）より派手、全クリ（allclear.mp3）より短く控えめ。  python3 make_level.py level.mp3
import numpy as np, wave, subprocess, sys
SR = 44100; L = 3.6
out = np.zeros(int(SR * L))
rng = np.random.default_rng(7)
def add(sig, t0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i + n] += sig[:n]
def lowpass(x, a):
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s += a * (x[i] - s); y[i] = s
    return y
def brass(f, dur, vol):
    t = np.arange(int(SR * dur)) / SR
    vib = 1 + 0.005*np.sin(2*np.pi*5.5*t) * np.minimum(t/0.3, 1)
    ph = 2*np.pi*f*np.cumsum(vib)/SR
    s = sum(np.sin(k*ph) / k**1.2 for k in range(1, 8))
    env = np.minimum(t/0.02, 1) * np.where(t < dur-0.07, 1, np.maximum((dur - t)/0.07, 0))
    return vol * env * s
def bell(f, dur, vol, decay=6.0):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(t / 0.003, 1) * np.exp(-decay * t)
    return vol * env * (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2.01*f*t)*np.exp(-5*t))
def noise(dur, vol, decay, a=0.6):
    n = int(SR * dur); t = np.arange(n) / SR
    return vol * lowpass(rng.standard_normal(n), a) * np.exp(-decay * t)
def timp(f, dur, vol):
    t = np.arange(int(SR * dur)) / SR
    return vol * np.exp(-4*t) * np.sin(2*np.pi*f*t*(1 + 0.08*np.exp(-20*t)))
# きらきら上がっていく音（C メジャーの分散和音）
up = [523.25, 659.25, 783.99, 1046.5, 1318.5, 1568.0, 2093.0]
for k, f in enumerate(up):
    add(bell(f, 0.5, 0.07, 7), 0.06 * k)
add(noise(0.45, 0.06, 4, 0.3) * np.linspace(0, 1, int(SR*0.45)), 0.0)   # シューッと上がる
# ファンファーレ：パッ・パッ・パー（E5 E5 G5 → C6）
t0 = 0.5
for k, (f, d) in enumerate([(659.25, .11), (659.25, .11), (783.99, .14)]):
    for m, v in ((1, .07), (0.5, .05), (1.5, .025)):
        add(brass(f*m, d, v), t0 + 0.14*k)
    add(timp(130.8, 0.25, 0.18), t0 + 0.14*k)
t1 = t0 + 0.46
for f, v in [(130.81, .07), (261.63, .07), (329.63, .05), (392.0, .055), (523.25, .07), (659.25, .05), (1046.5, .03)]:
    add(brass(f, 1.5, v), t1)
add(noise(1.4, 0.3, 2.8, 0.9), t1)        # シンバル
add(timp(65.4, 1.0, 0.4), t1)
for k, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0, 2637.0, 3136.0]):
    add(bell(f, 0.7, 0.08, 5), t1 + 0.05 * k)
pent = [2093.0, 2349.3, 2637.0, 3136.0, 3520.0]
for k in range(16):
    add(bell(pent[rng.integers(len(pent))], 0.35, 0.025 + 0.03*rng.random(), 9), t1 + 0.3 + 1.4*rng.random())
rev = out.copy()
for d, g in [(0.047, .28), (0.083, .22), (0.127, .16), (0.191, .1)]:
    i = int(d * SR); rev[i:] += g * out[:-i]
rev *= np.minimum(1, (len(rev) - np.arange(len(rev))) / (0.5 * SR))
rev = np.tanh(rev / np.max(np.abs(rev)) * 1.3) / np.tanh(1.3) * 0.6
w = wave.open("level.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((rev * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "level.wav", "-ac", "1", "-ar", "44100", "-b:a", "112k", "-map_metadata", "-1", sys.argv[1]], check=True)
