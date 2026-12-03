# 7分以内に花畑を完成させたとき、うんちを水で流す音（オリジナル）：
# ザバーッと水が押しよせる音＋ゴボゴボのあわ＋最後のキラキラ。本番: python3 make_flush.py flush.mp3 4.4 2.95（うずが消える時刻にキラキラ）
import numpy as np, wave, subprocess, sys
SR = 44100
L = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
CH = float(sys.argv[3]) if len(sys.argv) > 3 else -1
N = int(SR * L); T = np.arange(N) / SR
rng = np.random.default_rng(7)
def lp(x, fc):                      # 時間で変わる1次ローパス
    a = np.exp(-2 * np.pi * np.asarray(fc) / SR) * np.ones(len(x)); y = np.zeros(len(x)); s = 0.0
    for i in range(len(x)): s = a[i] * s + (1 - a[i]) * x[i]; y[i] = s
    return y
n = rng.standard_normal(N)
env = np.clip(T / 0.25, 0, 1) ** 1.5 * np.exp(-np.clip(T - 1.1, 0, None) * 1.6)
fc = 500 + 3800 * np.exp(-((T - 0.7) / 0.6) ** 2)
water = lp(n, fc) - 0.6 * lp(n, 180)                 # ザバーッ（低すぎる音は少しけずる）
water *= env * (1 + 0.25 * np.sin(2 * np.pi * 7 * T))
out = water / np.max(np.abs(water)) * 0.7
for k in range(26):                                  # ゴボゴボ（あわ）
    t0 = rng.uniform(0.2, min(L - 0.3, 2.2)); f0 = rng.uniform(300, 900); d = rng.uniform(0.04, 0.09)
    i0 = int(t0 * SR); m = int(d * SR); tt = np.arange(m) / SR
    if i0 + m >= N: continue
    out[i0:i0 + m] += 0.16 * np.sin(2 * np.pi * np.cumsum(f0 * (1 + 2.5 * tt / d)) / SR) * np.sin(np.pi * tt / d) ** 2
if CH >= 0:                                          # キラキラ（サンプル動画用）
    for j, f in enumerate([1568, 2093, 2637, 3136]):
        i0 = int((CH + j * 0.07) * SR); m = int(0.6 * SR); tt = np.arange(m) / SR
        if i0 + m < N: out[i0:i0 + m] += 0.12 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 6)
out[:100] *= np.linspace(0, 1, 100); out[-2000:] *= np.linspace(1, 0, 2000)
out = out / np.max(np.abs(out)) * 0.7
w = wave.open("/tmp/flush_tmp.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/flush_tmp.wav", "-ac", "1", "-ar", "44100", "-b:a", "96k", "-map_metadata", "-1", sys.argv[1]], check=True)
