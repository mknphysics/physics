#!/usr/bin/env python3
# NN.txt の行を単語ごとに直す道具。使い方： python3 patch.py < 直し.txt
#   直し.txt の1行 = 単語|品詞|意味|例文|訳 （空の項目は元のまま）
import sys, glob, os
here = os.path.dirname(os.path.abspath(__file__))
fix = {}
for l in sys.stdin:
    p = l.rstrip("\n").split("|")
    if len(p) == 5: fix[p[0]] = p
    elif l.strip(): sys.exit("項目が5つではない: " + l)
done = set()
for f in sorted(glob.glob(os.path.join(here, "[0-9]*.txt"))):
    out, ch = [], False
    for l in open(f, encoding="utf8"):
        p = l.rstrip("\n").split("|")
        if len(p) == 5 and p[0] in fix:
            q = fix[p[0]]; p = [q[i] or p[i] for i in range(5)]; done.add(p[0]); ch = True
        out.append("|".join(p) + "\n")
    if ch: open(f, "w", encoding="utf8").writelines(out)
print("直した単語：%d" % len(done), "見つからない：", sorted(set(fix) - done))
