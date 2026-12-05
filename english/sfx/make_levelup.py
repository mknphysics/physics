# 自分のレベルが上がったときの効果音（オリジナル）：
# ふわっと下から上がる音 → マリンバの5音がのぼっていく → あたたかい和音がひろがって、小さくきらっ（約2.2秒）
# 「育った・成長した」感じ。花畑の音（ベル・ファンファーレ）とはちがう、木の音とやわらかい和音。  python3 make_levelup.py levelup.mp3
import numpy as np, wave, subprocess, sys
SR = 44100; L = 2.3
out = np.zeros(int(SR * L))
def add(sig, t0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i + n] += sig[:n]
def marimba(f, dur, vol):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(t / 0.002, 1)
    return vol * env * (np.sin(2*np.pi*f*t) * np.exp(-7*t) + 0.25*np.sin(2*np.pi*4*f*t) * np.exp(-28*t) + 0.12*np.sin(2*np.pi*10*f*t) * np.exp(-60*t))
def pad(fs, dur, vol):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(t / 0.12, 1) * np.exp(-1.6 * t)
    s = sum(np.sin(2*np.pi*f*t + 0.3*np.sin(2*np.pi*0.7*t)) + 0.3*np.sin(2*np.pi*2*f*t) for f in fs)
    return vol * env * s / len(fs)
def rise(dur, vol):
    t = np.arange(int(SR * dur)) / SR
    f = 220 * (2 ** (2.5 * t / dur))
    ph = 2*np.pi*np.cumsum(f)/SR
    env = np.sin(np.pi * t / dur) ** 2
    return vol * env * (np.sin(ph) + 0.4*np.sin(2*ph))
def twinkle(f, vol):
    t = np.arange(int(SR * 0.5)) / SR
    return vol * np.exp(-9*t) * np.sin(2*np.pi*f*t)
add(rise(0.35, 0.18), 0.0)
notes = [523.25, 659.25, 783.99, 1046.5, 1318.5]   # ド ミ ソ ド ミ
for k, f in enumerate(notes):
    add(marimba(f, 0.9, 0.42), 0.22 + k * 0.085)
add(pad([261.63, 329.63, 392.0, 493.88, 587.33], 1.7, 0.42), 0.62)   # Cmaj9 のあたたかい和音
for k, f in enumerate([2093.0, 2637.0, 3136.0]):
    add(twinkle(f, 0.10), 0.75 + k * 0.07)
out = out / np.max(np.abs(out)) * 0.85
fade = int(SR * 0.15); out[-fade:] *= np.linspace(1, 0, fade)
tmp = "/tmp/levelup.wav"
with wave.open(tmp, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-b:a", "96k", sys.argv[1] if len(sys.argv) > 1 else "levelup.mp3"], check=True)
