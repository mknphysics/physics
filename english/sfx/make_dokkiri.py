# どっきり問題が出たときの効果音（オリジナル）：
# ひゅっ（かけ上がる音） → ジャ・ジャーン！（あやしい和音を2回、2回目は大きく長く）＋ドン（低い太鼓）＋シャーン（シンバルふうの雑音）
import numpy as np, wave, subprocess, sys
SR = 44100; L = 1.25
out = np.zeros(int(SR * L))
rng = np.random.default_rng(11)
def add(sig, t0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i + n] += sig[:n]
def riser(dur, vol):   # ひゅっ：高さがかけ上がる正弦波＋だんだん明るくなる雑音
    n = int(SR * dur); t = np.arange(n) / SR
    f = 380 * (1500 / 380) ** (t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    nz = rng.standard_normal(n); nz = np.diff(nz, prepend=0)
    env = (t / dur) ** 1.5 * np.minimum((dur - t) / 0.01, 1).clip(0, 1)
    return vol * env * (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.25 * nz)
def stab(freqs, dur, vol, decay, hd=0.9):   # 金管ふうの和音「ジャン」
    n = int(SR * dur); t = np.arange(n) / SR; s = np.zeros(n)
    for f in freqs:
        vib = 1 + 0.004 * np.sin(2 * np.pi * 6 * t) * np.minimum(t / 0.2, 1)
        ph = 2 * np.pi * f * np.cumsum(vib) / SR
        s += sum(np.sin(k * ph) / k ** 0.9 * np.exp(-t * (0.5 + hd * k)) for k in range(1, 12))
    env = np.minimum(t / 0.008, 1) * np.exp(-decay * t) * np.minimum((dur - t) / 0.05, 1).clip(0, 1)
    return vol * env * s / len(freqs)
def drum(f0, vol):     # ドン：低い太鼓
    n = int(SR * 0.5); t = np.arange(n) / SR
    f = f0 * (1 + 1.6 * np.exp(-t * 30))
    return vol * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * np.minimum(t / 0.003, 1)
def crash(dur, vol):   # シャーン：高い雑音
    n = int(SR * dur); t = np.arange(n) / SR
    nz = rng.standard_normal(n); nz = np.diff(nz, prepend=0); nz = np.diff(nz, prepend=0)
    return vol * nz * np.exp(-t * 7) * np.minimum(t / 0.004, 1)
add(riser(0.12, 0.30), 0.00)
A = [164.81, 233.08, 329.63, 392.00, 466.16]             # E3 B♭3 E4 G4 B♭4（あやしい和音）
B = [82.41, 164.81, 233.08, 329.63, 392.00, 466.16, 554.37, 659.26]   # 同じ和音を広く＋D♭5 E5
add(stab(A, 0.16, 0.9, 9), 0.12); add(drum(95, 0.5), 0.12)
add(stab(B, 0.95, 1.1, 1.3, 0.45), 0.30); add(drum(70, 0.8), 0.30); add(crash(0.9, 0.05), 0.30)
# かんたんな残響
rev = out.copy()
for d, g in [(0.047, .28), (0.083, .2), (0.131, .13)]:
    i = int(d * SR); rev[i:] += g * out[:-i]
rev *= np.minimum(1, (len(rev) - np.arange(len(rev))) / (0.2 * SR))   # 最後をフェードアウト
rev = rev / np.max(np.abs(rev)) * 0.5
w = wave.open("dokkiri.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((rev * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "dokkiri.wav", "-ac", "1", "-ar", "44100", "-b:a", "96k", "-map_metadata", "-1", sys.argv[1]], check=True)
