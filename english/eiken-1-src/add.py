# 使い方: python3 add.py まとめて書いたファイル
# @で始まる見出し語ごとのかたまりを、その語のページの pNNN.txt に追記する（ファイルがなければ作る）
import json, sys, os
here = os.path.dirname(os.path.abspath(__file__))
h = json.load(open(os.path.join(here, "heads.json"), encoding="utf8"))
page_of = {w: p for w, p in h["main"] + h["theme"]}
blocks, cur = [], None
for l in open(sys.argv[1], encoding="utf8"):
    l = l.rstrip("\n")
    if not l.strip() or l.startswith("#"): continue
    if l.startswith("@"): cur = [l]; blocks.append(cur)
    else: cur.append(l)
for b in blocks:
    w = b[0][1:].split("|")[0]
    pg = page_of[w]
    fn = os.path.join(here, "p%03d.txt" % pg)
    if os.path.exists(fn):
        txt = open(fn, encoding="utf8").read()
        if ("\n@" + w + "|") in txt: print("もうある:", w); continue
    else:
        txt = "# 英検1級 p.%03d\n" % pg
    if not txt.endswith("\n"): txt += "\n"
    open(fn, "w", encoding="utf8").write(txt + "\n".join(b) + "\n")
    print("p.%03d に追加: %s" % (pg, w))
