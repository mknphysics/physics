#!/usr/bin/env python3
# ページの見出し語とうすい数字の語を表示する（書くときの手伝い）： python3 pg.py 10 12 14
import json, sys, os
h = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "heads.json"), encoding="utf8"))
for a in sys.argv[1:]:
    p = int(a)
    print("p.%03d 見出し語: %s" % (p, ", ".join(w for w, q in h["main"] + h["theme"] if q == p)))
    print("      うすい数字: %s" % ", ".join(h["rel"].get("%03d" % p, [])))
