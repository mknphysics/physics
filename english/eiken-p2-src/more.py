#!/usr/bin/env python3
# カードの裏の解説を書くときの手がかりを出す（英検準2級）。
#   python3 more.py NN            NN 番目の 50 語（order.json の並び、1 から）を出す。1語 = 数行：
#                                 番号 単語 | 品詞 | 意味（1 … / 2 …） / 例文1（いつも意味①） / 語源 / 発音 / 関連語の欄（類・反）
#   python3 more.py pos v [a]     2級の単語のうち、その品詞（v / n / adj / adv / prep / conj / pron）の語。a を書くとその文字で始まる語だけ（空所テストのまちがいの語さがし用）
#   python3 more.py status        どのファイルができているか
import json, os, re, sys, glob
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "..", "eiken-p2-data.js"), encoding="utf8").read()
D = json.loads(src[src.index("{"):src.rindex("}") + 1])
row = {d[0]: d for d in D["data"]}
order = D["words"]
N = (len(order) + 49) // 50
KINDS = ("ex2", "use", "sx", "syn", "mex", "tg", "tgskip", "cloze", "czx", "kyo")
if sys.argv[1:2] == ["status"]:
    for k in KINDS:
        have = sorted(int(re.search(r"(\d+)\.txt$", f).group(1)) for f in glob.glob(os.path.join(here, "more", k + "-[0-9]*.txt")))
        print(k, "できている:", have or "なし", "（全部で %d）" % N)
    sys.exit()
if sys.argv[1:2] == ["pos"]:
    p = sys.argv[2]; a = sys.argv[3].lower() if len(sys.argv) > 3 else ""
    print(" ".join(w for w in sorted(order) if p in row[w][1].split("/") and w.lower().startswith(a)))
    sys.exit()
nn = int(sys.argv[1])
assert 1 <= nn <= N, "NN は 1〜%d" % N
for i, w in enumerate(order[(nn - 1) * 50: nn * 50], (nn - 1) * 50 + 1):
    d = row[w]; ms = d[2].split("；")
    mean = " / ".join("%d %s" % (k + 1, m) for k, m in enumerate(ms)) if len(ms) > 1 else ms[0]
    print("%d %s | %s | %s" % (i, w, d[1], mean))
    print("    例文1（意味①）: %s（%s）" % (d[3], d[4]))
    print("    語源: %s" % d[6])
    rel = [r for r in d[15] if r[1] in "類反"]
    if rel: print("    欄: " + "、".join("%s(%s %s%s)" % (r[0], r[1], r[3], "：" + r[4] if r[4] else "") for r in rel))
