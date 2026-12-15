# 「せまる単語」の BGM と効果音（オリジナル。numpy だけで作る。make_rush.py の部品を借りる）
#   python3 make_wordrush.py  → wordrush_bgm.wav / wr_break.wav / wr_doon.wav / wr_count.wav / wr_go.wav / wr_over.wav / wr_clear.wav
#   それぞれ ffmpeg -i X.wav -ac 1 -b:a 96k X.mp3
#   BGM：クイズ番組のような、せかされるアップテンポ（光さん 2026-12-12「漢字のやつに近い感じ」）。曲はオリジナル。
#        160BPM・Eマイナー、16分のハイハット＋チクタク＋うねるベース＋シンセの刻み＋短いブラス風の合いの手。8小節ループ
import os, numpy as np, wave
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_rush.py"), encoding="utf-8").read()
exec(src[:src.index("def A():")])

def write(name, y, peak=.7):
    y = y - y.mean(); y = y / max(1e-9, np.max(np.abs(y))) * peak
    w = wave.open(os.path.join(HERE, name), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
    print(name, round(len(y) / SR, 2), "s")

def bgm():
    bpm = 160; b = 60 / bpm; bars = 8; T = Track(bars * 4 * b)
    roots = [40, 40, 36, 38, 40, 40, 36, 35]           # E E C D E E C B
    for bar in range(bars):
        r = roots[bar]
        # うねるベース（8分、オクターブと5度）
        pat = [0, 12, 0, 7, 0, 12, 10, 7]
        for e in range(8):
            m = r + pat[e]; d = b / 2 * .9
            x = lp(osc("saw", nf(m), d), 700) * env(int(d * SR), .003, .04)
            T.add(x, (bar * 8 + e) * b / 2, .38)
        # 16分のハイハット・チクタク
        for s in range(16):
            T.add(hat(.03), (bar * 16 + s) * b / 4, .22 if s % 4 == 2 else .12)
            if s % 2 == 0: T.add(click(2600 if s % 4 == 0 else 1900), (bar * 16 + s) * b / 4, .18)
        # キック・スネア（4つ打ち＋2・4拍）
        for q in range(4):
            T.add(kick(), (bar * 4 + q) * b, .7)
            if q % 2: T.add(snare(), (bar * 4 + q) * b, .4)
        # シンセの刻み（16分、マイナーの和音の高い音をくり返す）
        tri = {40: [64, 67, 71], 36: [64, 67, 72], 38: [62, 66, 69], 35: [63, 66, 71]}[r]
        for s in range(16):
            m = tri[[0, 1, 2, 1][s % 4]] + 12; d = b / 4 * .7
            x = lp(osc("pulse", nf(m), d), 3000) * env(int(d * SR), .002, .03)
            T.add(x, (bar * 16 + s) * b / 4, .06 if bar < 4 else .085)
        # 合いの手（ブラス風の短い2連打：4小節目・8小節目でかけあがる）
        hit = lambda m, at, d=.16: T.add(lp(osc("saw", nf(m), d) + osc("saw", nf(m) * 1.005, d), 2400) * env(int(d * SR), .01, .06), at, .12)
        t0 = bar * 4 * b
        hit(tri[0], t0 + 3 * b); hit(tri[0], t0 + 3.5 * b)
        if bar in (3, 7):
            for k, m in enumerate([64, 66, 67, 69, 71, 72, 74, 76]): hit(m, t0 + 2 * b + k * b / 4, .1)
    # 下でずっと鳴る、ゆっくりふくらむ持続音（緊張感）
    d = bars * 4 * b; n = int(d * SR); tt = np.arange(n) / SR
    pad = (lp(osc("saw", nf(52), d), 900) + lp(osc("saw", nf(53) , d), 900) * .5) * (0.6 + 0.4 * np.sin(2 * np.pi * tt / (4 * b)) ** 2)
    T.add(pad, 0, .07)
    return T.loop()

def brk():   # パリーン：ガラスが割れる音＋キラキラ
    d = .7; n = int(d * SR); y = hp(noise(d), 2500) * dec(n, .09) * .8
    rs = np.random.RandomState(3)
    for k in range(14):
        f = rs.uniform(2500, 6500); at = rs.uniform(0, .35); dd = .12; m = int(dd * SR)
        s = osc("sine", f, dd) * dec(m, .03); i = int(at * SR); y[i:i + m] += s * .35
    for k, m in enumerate([84, 88, 91, 96]):   # 上がる音
        dd = .12; s = osc("sine", nf(m), dd) * dec(int(dd * SR), .05); i = int((.05 + k * .05) * SR); y[i:i + len(s)] += s * .4
    return y

def doon():   # ドーン：低い衝撃＋ノイズのかたまり
    d = 1.4; n = int(d * SR); t = t_(d)
    y = np.sin(2 * np.pi * np.cumsum(38 + 90 * np.exp(-t / .05)) / SR) * dec(n, .35)
    y += lp(noise(d), 500) * dec(n, .18) * .9
    y += lp(osc("saw", 55, d) + osc("saw", 58, d), 300) * dec(n, .4) * .4
    return np.tanh(y * 1.8)

def beep(m, d):
    return lp(osc("sq", nf(m), d), 3500) * env(int(d * SR), .003, .05)
def count(): return beep(72, .16)
def go(): return np.concatenate([beep(84, .35)])
def over():   # ゲームオーバー：下がっていく音
    y = np.zeros(int(1.8 * SR))
    for k, m in enumerate([67, 66, 65, 64]):
        d = .3 if k < 3 else .7; s = lp(osc("saw", nf(m), d) + osc("saw", nf(m) * 1.006, d), 1800) * env(int(d * SR), .01, .12)
        i = int(k * .26 * SR); y[i:i + len(s)] += s
    return y
def clear():   # しのぎきった：短いファンファーレ
    y = np.zeros(int(1.6 * SR)); seq = [(64, 0, .12), (67, .12, .12), (71, .24, .12), (76, .36, .9)]
    for m, at, d in seq:
        for mm in ([m] if d < .5 else [m, m - 4, m - 9]):
            s = lp(osc("saw", nf(mm), d) + osc("pulse", nf(mm) * 1.004, d), 3000) * env(int(d * SR), .01, .2); i = int(at * SR); y[i:i + len(s)] += s * .5
    return y


# ---------- BGM の別案（光さん「何パターンか作って」2026-12-12）。A = 上の bgm() ----------
def bgmB():   # 時計きざみ＋弦のスタッカート：176BPM・Dマイナー。チクタクが主役で、だんだんせかされる
    bpm = 176; b = 60 / bpm; bars = 8; T = Track(bars * 4 * b)
    roots = [38, 38, 34, 36, 38, 38, 33, 37]
    for bar in range(bars):
        r = roots[bar]; t0 = bar * 4 * b
        for s in range(16):   # チクタク（大きめ）
            T.add(click(3400 if s % 2 == 0 else 2500), t0 + s * b / 4, .35 if s % 4 == 0 else .2)
        for e in range(8):    # 弦のスタッカート（低音）
            m = r + (0 if e % 2 == 0 else 12); d = b / 2 * .45
            x = lp(osc("saw", nf(m), d) + osc("saw", nf(m) * 1.004, d), 1400) * env(int(d * SR), .004, .05)
            T.add(x, t0 + e * b / 2, .3)
        for q in range(4):    # ティンパニ風
            if q in (0, 2): T.add(thump(nf(r - 12 + 12) / 2), t0 + q * b, .8)
        mel = [r + 24, r + 27, r + 26, r + 24, r + 22, r + 24, r + 26, r + 27]   # 高い弦の刻みメロディ
        if bar >= 2:
            for e in range(8):
                m = mel[e]; d = b / 2 * .5
                x = lp(osc("saw", nf(m), d) + osc("saw", nf(m) * 1.006, d), 2600) * env(int(d * SR), .005, .05)
                T.add(x, t0 + e * b / 2, .1)
    return T.loop()

def bgmC():   # シンセブラスの裏打ち：150BPM・Cマイナー。クイズの「考えて！」感。4小節ごとに半音ずつ上がるうねり
    bpm = 150; b = 60 / bpm; bars = 8; T = Track(bars * 4 * b)
    prog = [[48, 51, 55], [48, 51, 55], [44, 48, 51], [46, 50, 53], [48, 51, 55], [49, 53, 56], [50, 53, 57], [43, 47, 50]]
    for bar, ch in enumerate(prog):
        t0 = bar * 4 * b
        for q in range(4):
            T.add(kick(), t0 + q * b, .7); T.add(hat(.05), t0 + q * b + b / 2, .3)
            if q % 2: T.add(snare(), t0 + q * b, .45)
            for m in ch:   # 裏拍のブラス
                d = b / 2 * .55; x = lp(osc("saw", nf(m + 12), d) + osc("saw", nf(m + 12) * 1.007, d), 2200) * env(int(d * SR), .01, .06)
                T.add(x, t0 + q * b + b / 2, .07)
        for e in range(8):   # ベース
            m = ch[0] - 12 + (7 if e in (3, 7) else 0); d = b / 2 * .8
            T.add(lp(osc("sq", nf(m), d), 600) * env(int(d * SR), .003, .04), t0 + e * b / 2, .3)
        if bar % 4 == 3:   # 半音ずつ上がるかけあがり
            for k in range(8):
                m = 72 + k; d = b / 4 * .9
                T.add(lp(osc("pulse", nf(m), d), 3500) * env(int(d * SR), .003, .03), t0 + 2 * b + k * b / 4, .12)
    return T.loop()

def bgmD():   # 8ビットのカウントダウン：170BPM・Aマイナー。ピコピコの速い分散和音＋ノイズドラム
    bpm = 170; b = 60 / bpm; bars = 8; T = Track(bars * 4 * b)
    chords = [[57, 60, 64], [57, 60, 64], [53, 57, 60], [55, 59, 62], [57, 60, 64], [52, 56, 59], [53, 57, 60], [52, 56, 59]]
    lead = [81, 0, 79, 81, 84, 0, 83, 81, 79, 0, 76, 79, 81, 0, 0, 0]
    for bar, ch in enumerate(chords):
        t0 = bar * 4 * b; notes = [ch[0], ch[1], ch[2], ch[0] + 12]
        for s in range(16):
            m = notes[[0, 1, 2, 3, 2, 1, 2, 3][s % 8]] + 12; d = b / 4 * .85
            T.add(lp(osc("sq", nf(m), d), 3000) * env(int(d * SR), .002, .02), t0 + s * b / 4, .06)
            T.add(hat(.02), t0 + s * b / 4, .1)
        for e in range(8):
            m = ch[0] - 24 + (12 if e % 2 else 0); d = b / 2 * .8
            T.add(osc("tri", nf(m), d) * env(int(d * SR), .002, .03), t0 + e * b / 2, .35)
        for q in range(4):
            T.add(kick(), t0 + q * b, .55)
            if q % 2: T.add(lp(noise(.12), 6000) * dec(int(.12 * SR), .03), t0 + q * b, .35)
        if bar >= 4:
            for k in range(8):
                m = lead[(bar % 2) * 8 + k]
                if m: d = b / 2 * .85; T.add(lp(osc("pulse", nf(m), d), 3600) * env(int(d * SR), .003, .04), t0 + k * b / 2, .09)
    return T.loop()

def bgmE():   # 高速ブレイクビート＋サイレン：174BPM・Fマイナー。いちばん焦る。うなるベースと上下するサイレン音
    bpm = 174; b = 60 / bpm; bars = 8; T = Track(bars * 4 * b)
    roots = [41, 41, 37, 39, 41, 41, 37, 36]
    kpat = [0, 2.5]; spat = [1, 3]
    for bar in range(bars):
        r = roots[bar]; t0 = bar * 4 * b
        for k in kpat: T.add(kick(), t0 + k * b, .8)
        for k in spat: T.add(snare(), t0 + k * b, .5)
        T.add(snare(), t0 + 3.75 * b, .2)
        for s in range(16): T.add(hat(.025), t0 + s * b / 4, .16 if s % 2 else .08)
        d = 4 * b; n = int(d * SR); tt = np.arange(n) / SR
        wob = 0.5 + 0.5 * np.sin(2 * np.pi * tt / (b / 2))   # うなり（8分）
        x = osc("saw", nf(r - 12), d) * (0.3 + 0.7 * wob); x = lp(x, 500)
        T.add(x * env(n, .01, .05), t0, .35)
        if bar % 2 == 1:   # サイレン（上下）
            f = 700 + 400 * np.sin(2 * np.pi * tt / (2 * b)); y = np.sin(2 * np.pi * np.cumsum(f) / SR)
            T.add(y * env(n, .2, .3), t0, .05)
        for e in [0, 3, 6]:   # スタブ
            m = r + 24; dd = .09
            T.add(lp(osc("saw", nf(m), dd) + osc("saw", nf(m + 3), dd) + osc("saw", nf(m + 7), dd), 3000) * env(int(dd * SR), .002, .03), t0 + e * b / 2, .07)
    return T.loop()

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:   # BGM の案だけ作る： python3 make_wordrush.py B C D E
        for k in sys.argv[1:]: write("wordrush_bgm_%s.wav" % k, np.tile({"A": bgm, "B": bgmB, "C": bgmC, "D": bgmD, "E": bgmE}[k](), 2), .6)
        sys.exit()
    write("wordrush_bgm.wav", np.tile(bgmE(), 2), .6)   # 2026-12-15 光さんが E を選んだ（ゲームのループは 0.5秒〜0.5+32拍/174BPM）
    write("wr_break.wav", brk()); write("wr_doon.wav", doon(), .85); write("wr_count.wav", count(), .5); write("wr_go.wav", go(), .5)
    write("wr_over.wav", over(), .6); write("wr_clear.wav", clear(), .6)
