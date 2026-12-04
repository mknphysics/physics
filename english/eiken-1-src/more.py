#!/usr/bin/env python3
# カードの裏の解説を書くときの手がかりを出す（英検1級）。
#   python3 more.py KIND NN      KIND = syn / ex2 / use（sx もいっしょ） / mex / tg。NN = 何番目の 50 語か（order.json の並び、1 から）
#   python3 more.py status       どのファイルができているか
#   1行 = 番号 単語 | 品詞 | 意味（1 … / 2 …） | 例文1 [| 例文2] [| 類義語・反意語の欄]
import json, os, re, sys, glob
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "..", "eiken-1-data.js"), encoding="utf8").read()
D = json.loads(src[src.index("{"):src.rindex("}") + 1])
row = {d[0]: d for d in D["data"]}
order = D["words"]
N = (len(order) + 49) // 50
if sys.argv[1:2] == ["status"]:
    for k in ("syn", "ex2", "use", "sx", "mex", "tg"):
        have = sorted(int(re.search(r"(\d+)", os.path.basename(f)).group(1)) for f in glob.glob(os.path.join(here, "more", k + "-*.txt")))
        print(k, "できている:", have or "なし", "（全部で %d）" % N)
    sys.exit()
kind, nn = sys.argv[1], int(sys.argv[2])
assert 1 <= nn <= N, "NN は 1〜%d" % N
for i, w in enumerate(order[(nn - 1) * 50: nn * 50], (nn - 1) * 50 + 1):
    d = row[w]; ms = d[2].split("；")
    if kind in ("mex", "tg") and len(ms) < 2: continue
    mean = " / ".join("%d %s" % (k + 1, m) for k, m in enumerate(ms)) if len(ms) > 1 else ms[0]
    out = "%d %s | %s | %s | 例文1: %s（%s）" % (i, w, d[1], mean, d[3], d[4])
    if kind == "tg": out = "%d %s | %s | %s | 語源: %s" % (i, w, d[1], mean, d[6])
    if kind in ("mex", "ex2") and d[8]: out += " | 例文2: %s（%s）" % (d[8], d[9])
    if kind == "ex2" and d[8]: out += "  ← 例文2はもうある（書かない）"
    if kind == "syn" and d[15]:
        out += " | 欄: " + "、".join("%s(%s %s%s)" % (r[0], r[1], r[3], "：" + r[4] if r[4] else "") for r in d[15] if r[1] in "類反")
    print(out)
