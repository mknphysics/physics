# 選択肢を押したときの軽い音（オリジナル）。光さんが 2（ぷにっ）を選んだ（2026-12-03）→ sfx/tap.mp3（対戦で選択肢を押したとき）
#   python3 make_tap.py            … sfx/tap.mp3 を作る
#   python3 make_tap.py OUTDIR     … サンプル4つを OUTDIR に作る
#  1 ぽよっ：下からふわっと上がる、やわらかいゴムのような音
#  2 ぷにっ：小さな泡がはじけるような、高い音がすっと下がる音
#  3 ポン：木琴ふうの、まるい1音
#  4 ピコッ：ゲームの決定音ふうの、短い2音
import numpy as np, wave, subprocess, sys, os
SR = 44100
def save(sig, path):
    sig = sig / max(1e-9, np.max(np.abs(sig))) * 0.8
    pad = np.zeros(int(SR * 0.01)); sig = np.concatenate([pad, sig, pad])
    tmp = path + ".wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((sig * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-codec:a", "libmp3lame", "-b:a", "96k", path], check=True)
    os.remove(tmp)
def t_(dur): return np.arange(int(SR * dur)) / SR
def poyo():
    t = t_(0.2); f = 260 + 420 * (1 - np.exp(-t * 28)) + 18 * np.sin(2 * np.pi * 22 * t) * np.exp(-t * 12)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.minimum(t / 0.006, 1) * np.exp(-t * 16)
    return env * (np.sin(ph) + 0.18 * np.sin(2 * ph))
def puni():
    t = t_(0.11); f = 1500 * np.exp(-t * 22) + 500
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.minimum(t / 0.002, 1) * np.exp(-t * 38)
    return env * np.sin(ph)
def pon():
    t = t_(0.32); f = 784
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 14) + 0.35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 40) + 0.12 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t * 90)
    return np.minimum(t / 0.002, 1) * s
def piko():
    def blip(f, dur):
        t = t_(dur); s = np.sign(np.sin(2 * np.pi * f * t)) * 0.5 + np.sin(2 * np.pi * f * t) * 0.5
        return s * np.minimum(t / 0.002, 1) * np.minimum((dur - t) / 0.01, 1).clip(0, 1) * np.exp(-t * 10)
    return np.concatenate([blip(988, 0.045), blip(1319, 0.08)]) * 0.6
if len(sys.argv) < 2:
    save(puni(), os.path.join(os.path.dirname(os.path.abspath(__file__)), "tap.mp3")); print("ok tap.mp3"); sys.exit()
out = sys.argv[1]
for name, fn in (("1_poyo", poyo), ("2_puni", puni), ("3_pon", pon), ("4_piko", piko)):
    save(fn(), os.path.join(out, "tap_" + name + ".mp3"))
    print("ok", name)
