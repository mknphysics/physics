# 4問連続でまちがえたあと、一言が出ているあいだ（約2.9秒）に鳴る緊張の音（オリジナル）：
# 低い音のかたまりが、うなりながらせり上がってくる。そのあと poo.mp3 が鳴る
import numpy as np, wave, subprocess, sys
SR = 44100; L = 2.9; N = int(SR * L); T = np.arange(N) / SR
def saw(f, t, vib=0.0, rate=5.0, cut=None):      # 倍音の多い音（cut で明るさを時間で変える）
    ph = 2 * np.pi * np.cumsum(f * (1 + vib * np.sin(2 * np.pi * rate * t))) / SR
    s = np.zeros(len(t))
    for k in range(1, 26):
        w = 1.0 / k
        if cut is not None: w = w / (1 + np.exp((k * f - cut) / (0.18 * cut + 30)))
        s += w * np.sin(k * ph)
    return s
def fin(out, tail=0.0):
    out = out.copy()
    if tail: out[int((L - tail) * SR):] *= np.linspace(1, 0, N - int((L - tail) * SR)) ** 2
    out[:200] *= np.linspace(0, 1, 200)
    return out / np.max(np.abs(out)) * 0.62

# 不穏なうなり：低い音のかたまりが、うなりながらせり上がってくる
cut = 180 * (2600 / 180) ** (T / L)
b = saw(65.4, T, 0.004, 4.3, cut) + saw(69.6, T, 0.005, 5.1, cut) + 0.8 * saw(92.5, T, 0.004, 3.7, cut) + 0.5 * saw(131.2, T, 0.006, 5.6, cut)
b *= (0.12 + 0.88 * (T / L) ** 1.6)
rise = np.sin(2 * np.pi * np.cumsum(220 * (880 / 220) ** ((T / L) ** 1.5)) / SR)
trem = 0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(4 + 16 * (T / L) ** 2) / SR)
b += 0.9 * rise * trem * (T / L) ** 2.2
B = fin(b, 0.05)
w = wave.open("tense.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(B, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "tense.wav", "-ac", "1", "-ar", "44100", "-b:a", "96k", "-map_metadata", "-1", sys.argv[1]], check=True)
