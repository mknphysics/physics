# どっきり問題のあいだ流す、緊張感のある BGM の試作（ぜんぶオリジナル。音はこのプログラムで作っている）。
#   A：心臓どきどき（心臓の音・時計の音・低いうなり・ふるえる高い音）  テンポ80・8小節・24秒
#   B：クイズのシンキングタイム（はじく音のくり返しが半音ずつ上がる）  テンポ132・8小節・約15秒
#   C：ボス戦ふう（つきすすむ低音・ふるえるストリングス・たいこ）      テンポ160・16小節・24秒
#   使い方： python3 make_dokkiri_bgm.py A 出力.mp3
import numpy as np, wave, subprocess, sys
SR = 44100; rng = np.random.default_rng(9)
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def midi(s): return 12 * (int(s[-1]) + 1) + NOTE[s[0]] + (1 if "#" in s else 0) - (1 if "b" in s[1:] else 0)
def hz(s): return 440.0 * 2 ** ((midi(s) - 69) / 12.0)
def tt(dur): return np.arange(int(SR * dur)) / SR
class Mix:
    def __init__(self, L): self.N = int(SR * L); self.m = np.zeros((self.N, 2))
    def add(self, sig, t0, vol=1.0, pan=0.0):
        i = int(t0 * SR) % self.N; l = np.cos((pan + 1) * np.pi / 4) * vol; r = np.sin((pan + 1) * np.pi / 4) * vol
        n = min(len(sig), self.N - i); self.m[i:i + n, 0] += l * sig[:n]; self.m[i:i + n, 1] += r * sig[:n]
        if n < len(sig):   # 終わりからはみ出た分は、曲の頭に足す（くり返したときに自然につながる）
            k = min(len(sig) - n, self.N); self.m[:k, 0] += l * sig[n:n + k]; self.m[:k, 1] += r * sig[n:n + k]
def saw(ph, f, roll, top=8000.0):
    s = np.zeros(len(ph)); k = 1
    while k * f < top and k <= 24: s += np.sin(k * ph) / k ** roll; k += 1
    return s
def band(nz, lo, hi):
    F = np.fft.rfft(nz); f = np.fft.rfftfreq(len(nz), 1 / SR); F[(f < lo) | (f > hi)] = 0; return np.fft.irfft(F, len(nz))
def strings(f, dur, trem=0.0, rate=0.0, roll=1.4, att=0.06):   # ストリングスふう。trem > 0 なら、こまかくふるわせる
    t = tt(dur + 0.15); out = np.zeros(len(t))
    for det in (-0.004, 0.003): out += saw(2 * np.pi * f * (1 + det) * t, f, roll, 6500)
    env = np.minimum(t / att, 1) * np.clip((dur + 0.15 - t) / 0.15, 0, 1)
    if trem: env = env * (1 - trem + trem * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * rate * t))) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * rate * t))))
    return out * env * 0.5
def pizz(f, dur=0.35):     # はじく音
    t = tt(dur)
    s = np.sin(2 * np.pi * f * t) * np.exp(-9 * t) + 0.6 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-14 * t) + 0.35 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-22 * t) + 0.3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-26 * t) + 0.25 * np.sin(2 * np.pi * 6 * f * t) * np.exp(-40 * t)
    return s * np.minimum(t / 0.002, 1) * np.clip((dur - t) / 0.03, 0, 1)
def bell(f, dur=1.6):      # 鐘ふう
    t = tt(dur)
    s = np.sin(2 * np.pi * f * t) * np.exp(-2.5 * t) + 0.5 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-4 * t) + 0.25 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-8 * t)
    return s * np.minimum(t / 0.003, 1) * np.clip((dur - t) / 0.2, 0, 1)
def bass(f, dur):
    t = tt(dur); ph = 2 * np.pi * f * t
    s = np.sin(ph + 0.8 * np.exp(-12 * t) * np.sin(2 * ph)) + 0.35 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
    return np.tanh(1.5 * s) * np.minimum(t / 0.005, 1) * np.clip((dur - t) / 0.03, 0, 1) * (0.7 + 0.3 * np.exp(-8 * t))
def kick(f0=50, drop=120, dec=17, dur=0.22):
    t = tt(dur); f = f0 + drop * np.exp(-t * 42)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * dec) * np.minimum(t / 0.002, 1)
def thump(f0, vol):        # 心臓の音：とても低くて、やわらかい
    t = tt(0.3); f = f0 + 30 * np.exp(-t * 30)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return vol * (np.sin(ph) * np.exp(-t * 14) + (0.55 * np.sin(2 * ph) + 0.4 * np.sin(3 * ph) + 0.25 * np.sin(4 * ph)) * np.exp(-t * 24)) * np.minimum(t / 0.006, 1)
def timp(f, dur=0.9):      # ティンパニふう
    t = tt(dur); nz = band(rng.standard_normal(len(t)), 80, 900)
    return (np.sin(2 * np.pi * f * t * (1 + 0.04 * np.exp(-t * 20))) * np.exp(-t * 4.5) + 0.5 * np.sin(2 * np.pi * 1.5 * f * t) * np.exp(-t * 8) + 0.5 * nz * np.exp(-t * 30)) * np.minimum(t / 0.002, 1)
def snare():
    t = tt(0.19); nz = band(rng.standard_normal(len(t)), 1000, 9500)
    return (nz * np.exp(-t * 24) + 0.55 * np.sin(2 * np.pi * 200 * t) * np.exp(-t * 32)) * np.minimum(t / 0.001, 1)
def hat(dec=80):
    t = tt(0.05 if dec > 40 else 0.2); nz = band(rng.standard_normal(len(t)), 7000, 15000); return nz * np.exp(-t * dec)
def tick(f):               # 時計の「カチ」
    t = tt(0.05); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 110) + 0.4 * band(rng.standard_normal(len(t)), 2500, 9000) * np.exp(-t * 200)) * np.minimum(t / 0.0005, 1)
def block(f):              # 木の音「コッ」
    t = tt(0.09); return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2.4 * f * t)) * np.exp(-t * 55) * np.minimum(t / 0.001, 1)
def swell(dur, lo, hi):    # だんだん大きくなる雑音
    t = tt(dur); return band(rng.standard_normal(len(t)), lo, hi) * (t / dur) ** 2.5 * np.clip((dur - t) / 0.03, 0, 1)

def tuneA():
    BEAT = 60 / 80.0; BAR = 4 * BEAT; M = Mix(8 * BAR)
    for b in range(8):
        t0 = b * BAR
        for beat in (0, 2):                                   # どっ・くん … どっ・くん
            M.add(thump(62, 1.0), t0 + beat * BEAT, 0.42); M.add(thump(54, 1.0), t0 + beat * BEAT + 0.27, 0.30)
        for q in range(8): M.add(tick(2100 if q % 2 == 0 else 1650), t0 + q * BEAT / 2, 0.20 if q % 2 == 0 else 0.15, 0.35 if q % 2 else -0.35)   # カチ・コチ
        M.add(strings(hz("D2"), BAR, roll=1.6, att=0.4), t0, 0.09, -0.2); M.add(strings(hz("D3") * 1.008, BAR, roll=1.45, att=0.4), t0, 0.10, 0.2); M.add(strings(hz("A3"), BAR, roll=1.6, att=0.4), t0, 0.04, 0.0)   # 低いうなり
        if b % 2 == 0: M.add(bell(hz(["D4", "F4", "Ab4", "F4"][b // 2])), t0 + 1.5 * BEAT, 0.20, 0.1); M.add(bell(hz(["D3", "F3", "Ab3", "F3"][b // 2])), t0 + 1.5 * BEAT, 0.10, -0.1)   # ぽつんと鳴る低い鐘（ニ・ヘ・変イ＝不安な音）
        if True:                                              # 半音でぶつかる高い音が、ふるえながらだんだん大きくなる
            v = 0.02 + 0.011 * b
            M.add(strings(hz("D5"), BAR, 0.7, 13, 1.2), t0, v, -0.5); M.add(strings(hz("D#5"), BAR, 0.7, 13, 1.2), t0, v, 0.5)
            if b >= 6: M.add(strings(hz("A5"), BAR, 0.7, 13, 1.2), t0, v * 0.7, 0.0)
    M.add(swell(2 * BAR, 500, 6000), 6 * BAR, 0.08)
    return M
def tuneB():
    BEAT = 60 / 132.0; E8 = BEAT / 2; BAR = 4 * BEAT; M = Mix(8 * BAR)
    top = ["E4", "F4", "F#4", "G4", "G#4", "A4", "B4", "C5"]   # いちばん上の音が半音ずつ上がっていく
    for b in range(8):
        t0 = b * BAR; hi = b >= 4
        pat = ["A3", "C4", top[b], "C4", "A3", "C4", top[b], "E4" if b % 2 else "C4"]
        for q, nn in enumerate(pat):
            M.add(pizz(hz(nn)), t0 + q * E8, 0.26 if q % 2 == 0 else 0.20, -0.25 if q % 2 else 0.2)
            if hi: M.add(pizz(hz(nn) * 2), t0 + q * E8, 0.10, 0.45)
        for beat in (0, 2): M.add(bass(hz("A1") * 2, BEAT * 0.8), t0 + beat * BEAT, 0.24)
        if b % 4 == 3: M.add(bass(hz("E2"), BEAT * 0.8), t0 + 3 * BEAT, 0.28)
        for beat in (1, 3): M.add(block(1150), t0 + beat * BEAT, 0.20, 0.3)
        for q in range(16): M.add(hat(), t0 + q * E8 / 2, 0.045 if q % 4 else 0.08, -0.4)
        M.add(strings(hz("A2"), BAR, roll=1.8, att=0.2), t0, 0.07)
        if hi: M.add(strings(hz("E5"), BAR, 0.6, 2 / E8, 1.25), t0, 0.03 + 0.012 * (b - 4), 0.0)
    for k in range(8): M.add(timp(hz("E2"), 0.5), 7 * BAR + 2 * BEAT + k * E8 / 2, 0.05 + 0.03 * k)   # 最後に、たいこがだんだん大きく
    M.add(timp(hz("A1") * 2), 0, 0.38)
    return M
def tuneC():
    BEAT = 60 / 160.0; E8 = BEAT / 2; BAR = 4 * BEAT; M = Mix(16 * BAR)
    CH = {"Em": ("E2", ["E4", "G4", "B4"]), "C": ("C2", ["E4", "G4", "C5"]), "D": ("D2", ["F#4", "A4", "D5"]), "B": ("B1", ["F#4", "B4", "D#5"])}
    prog = "Em Em C D Em Em C B Em Em C D C D B B".split()
    mel = [". . . . . . . .", ". . . . . . . .", ". . . . . . . .", ". . . . . . F#5 G5",
           "E5 - - B4 E5 - G5 -", "F#5 - - - E5 - D5 -", "E5 - - C5 E5 - G5 -", "F#5 - - - D#5 - - -",
           "B5 - - A5 G5 - E5 -", "F#5 - G5 - E5 - - -", "G5 - - E5 C5 - E5 -", "A5 - - F#5 D5 - - -",
           "E5 - G5 - C6 - B5 -", "A5 - F#5 - D5 - F#5 -", "B5 - - - - - A5 -", "F#5 - - - D#5 - B4 -"]
    for b in range(16):
        t0 = b * BAR; root, notes = CH[prog[b]]; rf = hz(root)
        for q in range(8):                                    # つきすすむ低音
            f = rf * (2 if q in (3, 6) else 1); M.add(bass(f, E8 * 0.9), t0 + q * E8, 0.25 if q % 2 == 0 else 0.20)
        for j, nn in enumerate(notes): M.add(strings(hz(nn), BAR * 0.98, 0.75, 4 / BEAT, 1.2, 0.02), t0, 0.055, -0.5 + 0.5 * j)   # こまかくふるえる和音
        tok = mel[b].split(); q = 0
        while q < 8:
            if tok[q] not in "-.":
                n = 1
                while q + n < 8 and tok[q + n] == "-": n += 1
                M.add(strings(hz(tok[q]), n * E8 * 0.95, roll=1.05, att=0.02), t0 + q * E8, 0.17, 0.05); M.add(strings(hz(tok[q]) / 2, n * E8 * 0.95, roll=1.1, att=0.02), t0 + q * E8, 0.07, -0.15)
                q += n
            else: q += 1
        for beat in range(4): M.add(kick(), t0 + beat * BEAT, 0.42)
        if b >= 2:
            for beat in (1, 3): M.add(snare(), t0 + beat * BEAT, 0.18, 0.05)
        for q in range(8): M.add(hat(), t0 + q * E8, 0.06 if q % 2 == 0 else 0.04, 0.3)
        if b % 4 == 0: M.add(timp(rf * 2), t0, 0.32, -0.1)
        if b % 4 == 3:
            for q in (5, 6, 7): M.add(snare(), t0 + q * E8, 0.11 + 0.03 * (q - 5), 0.05)
    return M
M = {"A": tuneA, "B": tuneB, "C": tuneC}[sys.argv[1]]()
out = M.m.copy()
for d, g in [(0.067, .18), (0.109, .13), (0.173, .09)]:      # かんたんな残響（終わりの分は頭にまわす）
    i = int(d * SR); out[:, 0] += g * np.roll(M.m[:, 1], i); out[:, 1] += g * np.roll(M.m[:, 0], i)
out = np.tanh(out * 1.2); out = out / np.max(np.abs(out)) * 0.7
name = sys.argv[2].rsplit(".", 1)[0] + ".wav"
w = wave.open(name, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", name, "-ac", "2", "-ar", "44100", "-b:a", "112k", "-map_metadata", "-1", sys.argv[2]], check=True)
