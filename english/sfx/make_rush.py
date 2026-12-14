# 焦るBGM（オリジナル。numpy だけで作る）。サンプル A〜D のうち、光さんが C（サスペンスの弦）を選んだ（2026-12-03）。
# 英単語ゲームの rush.mp3 の作り方:
#   python3 make_rush.py C rush.wav 2 && ffmpeg -i rush.wav -ac 1 -b:a 96k rush.mp3
#   同じ13.7秒を2回ならべたファイル。ゲームは 0.5秒〜0.5+13.71秒 をくり返すので、mp3 の頭とおしりのすき間が入らない。
import sys, numpy as np, wave
SR = 44100
def t_(d): return np.arange(int(SR * d)) / SR
def osc(kind, f, d, ph=0):
    t = t_(d); x = (f * t + ph) % 1
    if kind == "sine": return np.sin(2 * np.pi * x)
    if kind == "sq": return np.where(x < 0.5, 1.0, -1.0)
    if kind == "pulse": return np.where(x < 0.25, 1.0, -1.0)
    if kind == "tri": return 2 * np.abs(2 * x - 1) - 1
    if kind == "saw": return 2 * x - 1
def env(n, a=0.005, r=0.05, sus=1.0):
    e = np.ones(n) * sus; na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)[:n] if na <= n else np.linspace(0, 1, n)
    if nr < n: e[-nr:] *= np.linspace(1, 0, nr)
    return e
def dec(n, tau): return np.exp(-np.arange(n) / (tau * SR))
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def hp(x, fc): return x - lp(x, fc)
def noise(d): return np.random.RandomState(7).uniform(-1, 1, int(SR * d))
def nf(m): return 440 * 2 ** ((m - 69) / 12)
class Track:
    def __init__(s, sec): s.buf = np.zeros(int(SR * sec) + SR * 3); s.L = int(SR * sec)
    def add(s, sig, at, vol=1.0):
        i = int(at * SR); s.buf[i:i + len(sig)] += sig * vol
    def loop(s):   # はみ出た分を頭に重ねて、つなぎ目なしでくりかえせるようにする
        y = s.buf[:s.L].copy(); tail = s.buf[s.L:]; y[:len(tail)] += tail; return y

def kick(): n = int(.22 * SR); t = t_(.22); return np.sin(2 * np.pi * np.cumsum(50 + 110 * np.exp(-t / .03)) / SR) * dec(n, .07)
def hat(d=.04): x = hp(noise(d), 6000); return x * dec(len(x), .012)
def snare(): x = lp(noise(.18), 5000) * dec(int(.18 * SR), .045); return x + osc("tri", 190, .18) * dec(int(.18 * SR), .03) * .6
def click(f): n = int(.03 * SR); return (osc("sine", f, .03) * .7 + hp(noise(.03), 3000) * .5) * dec(n, .006)
def thump(f=55): n = int(.3 * SR); t = t_(.3); return np.sin(2 * np.pi * np.cumsum(f + 40 * np.exp(-t / .02)) / SR) * dec(n, .09)

def A():   # 時計とこどう：チクタク＋心臓の音＋低いうなり。だんだん重なる
    bpm = 120; b = 60 / bpm; bars = 8; T = Track(bars * 4 * b)
    for k in range(bars * 4 * 2):
        T.add(click(3200 if k % 2 == 0 else 2300), k * b / 2, .55)
    for k in range(bars * 4):
        if k % 2 == 0: T.add(thump(58), k * b, .9); T.add(thump(52), k * b + .2, .6)
    d = bars * 4 * b
    for f in (nf(33), nf(34), nf(45)):   # A1・Bb1・A2 がぶつかるうなり
        x = lp(osc("saw", f, d), 380) * (0.7 + 0.3 * np.sin(2 * np.pi * np.arange(int(d * SR)) / SR / (2 * b)))   # 2拍ごとにふくらむ（ループしても切れない）
        T.add(x, 0, .22)
    mel = [69, 70, 69, 70, 72, 70, 69, 68]   # 8分の刻み（後半から）
    for k in range(bars * 8):
        if k >= 16:
            m = mel[(k // 2) % 8] - 12; x = lp(osc("pulse", nf(m), .18), 1600) * env(int(.18 * SR), .003, .08)
            T.add(x, k * b / 2, .16 if k % 2 == 0 else .1)
    return T.loop()

def B():   # 8ビットの追いかけっこ：速い分散和音＋ベース＋太鼓
    bpm = 168; b = 60 / bpm; bars = 8; T = Track(bars * 4 * b)
    chords = [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 56, 59]] * 2   # Am F G E
    for bar, ch in enumerate(chords):
        notes = [ch[0], ch[1], ch[2], ch[0] + 12]
        for s in range(16):
            m = notes[[0, 1, 2, 3, 2, 1, 2, 3][s % 8]] + 12
            x = lp(osc("sq", nf(m), b / 4 * .9), 2600) * env(int(b / 4 * .9 * SR), .002, .03)
            T.add(x, (bar * 16 + s) * b / 4, .07)
        for e8 in range(8):
            m = ch[0] - 24 + (12 if e8 % 2 else 0)
            x = osc("tri", nf(m), b / 2 * .85) * env(int(b / 2 * .85 * SR), .003, .04)
            T.add(x, (bar * 8 + e8) * b / 2, .32)
        for q in range(4):
            T.add(kick(), (bar * 4 + q) * b, .6 if q % 2 == 0 else 0)
            if q % 2: T.add(snare(), (bar * 4 + q) * b, .35)
            T.add(hat(), (bar * 4 + q) * b + b / 2, .25)
    lead = [76, 0, 76, 77, 76, 74, 72, 74, 72, 0, 72, 74, 72, 71, 69, 71]   # 2小節ごとのメロディ（後半）
    for k in range(64):
        m = lead[k % 16]
        if m and k >= 32:
            x = lp(osc("pulse", nf(m), b / 2 * .9), 3200) * env(int(b / 2 * .9 * SR), .004, .05)
            T.add(x, k * b / 2, .09)
    return T.loop()

def C():   # サスペンスの弦：きざむ低い弦＋ティンパニ＋高いトレモロ
    bpm = 140; b = 60 / bpm; bars = 8; T = Track(bars * 4 * b)
    roots = [52, 52, 53, 53, 55, 55, 56, 56]   # E → F → G → Ab と少しずつ上がる
    for bar, r in enumerate(roots):
        for s in range(16):
            m = r + (1 if s % 4 == 2 else 0) - 12
            d = b / 4 * .7; x = lp(osc("saw", nf(m), d) + osc("saw", nf(m) * 1.004, d), 1400) * env(int(d * SR), .004, .05)
            T.add(x, (bar * 16 + s) * b / 4, .11 if s % 4 == 0 else .07)
        for q in (0, 2):
            n = int(.6 * SR); x = np.sin(2 * np.pi * np.cumsum(nf(r - 24) * (1 + .15 * np.exp(-t_(.6) / .03))) / SR) * dec(n, .25) + lp(noise(.6), 900) * dec(n, .04) * .5
            T.add(x, (bar * 4 + q) * b, .55)
    d = bars * 4 * b; n = int(d * SR); t = t_(d)
    trem = (0.55 + 0.45 * np.sin(2 * np.pi * 12 * t)) * np.linspace(0, 1, n) ** 2
    x = lp(osc("saw", nf(88), d) + osc("saw", nf(88) * 1.003, d), 3500) * trem
    T.add(x * env(n, .1, .2), 0, .07)
    return T.loop()

def D():   # あせあせコミカル：はねるベース＋木琴＋ウッドブロック
    bpm = 184; b = 60 / bpm; bars = 8; T = Track(bars * 4 * b)
    bass = [45, 52, 45, 52, 44, 52, 44, 52, 43, 50, 43, 50, 42, 49, 41, 40]
    for k in range(bars * 8):
        m = bass[k % 16]; d = b / 2 * .55; x = osc("tri", nf(m), d) * env(int(d * SR), .002, .03) + osc("sine", nf(m + 12), d) * dec(int(d * SR), .03) * .4
        T.add(x, k * b / 2, .4)
    mel = [81, 80, 81, 80, 81, 0, 76, 0, 79, 78, 79, 78, 79, 0, 74, 0, 77, 76, 77, 76, 77, 0, 72, 74, 76, 0, 75, 0, 76, 0, 0, 0]
    for k in range(bars * 8):
        m = mel[k % 32]
        if m:
            d = .22; n = int(d * SR); x = (osc("sine", nf(m), d) + .35 * osc("sine", nf(m) * 3.98, d) * dec(n, .02)) * dec(n, .07)
            T.add(x, k * b / 2, .2)
    for k in range(bars * 4):
        n = int(.06 * SR); x = (osc("sine", 1250, .06) + .5 * osc("sine", 1870, .06)) * dec(n, .012)
        T.add(x, k * b + b / 2, .25)
        if k % 2 == 1: T.add(snare(), k * b, .18)
    return T.loop()

if __name__ == "__main__":
    kind, out = sys.argv[1], sys.argv[2]; rep = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    y = {"A": A, "B": B, "C": C, "D": D}[kind]()
    y = y - y.mean(); y = np.tile(y, rep); y = y / max(1e-9, np.max(np.abs(y))) * 0.7
    w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
    print(kind, round(len(y) / SR, 2), "s")
