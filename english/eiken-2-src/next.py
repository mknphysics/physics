# つぎに書く単語（覚えておいた方がいい順で、まだ書いていない語）を出す
# 使い方: python3 next.py 24
import json, glob, sys, os
here = os.path.dirname(os.path.abspath(__file__))
h = json.load(open(os.path.join(here, "heads.json"), encoding="utf8"))
order = json.load(open(os.path.join(here, "order.json"), encoding="utf8"))["order"]
page_of = {w: p for w, p in h["main"] + h["theme"]}
done, relused = set(), {}
for f in glob.glob(os.path.join(here, "p*.txt")):
    pg = int(os.path.basename(f)[1:4])
    for l in open(f, encoding="utf8"):
        if l.startswith("@"): done.add(l[1:].split("|")[0])
        if l.startswith("r|"): relused.setdefault(pg, set()).add(l.split("|")[1])
n = int(sys.argv[1]) if len(sys.argv) > 1 else 24
todo = [w for w in order if w not in done][:n]
bypg = {}
for w in todo: bypg.setdefault(page_of[w], []).append(w)
for pg in sorted(bypg):
    allw = [w for w, p in h["main"] + h["theme"] if p == pg]
    left = [w for w in allw if w not in done]
    need = [x for x in h["rel"].get("%03d" % pg, []) if x not in relused.get(pg, set())]
    print("p.%03d 書く: %s" % (pg, ", ".join(bypg[pg])))
    print("      このページの残り見出し語: %s" % ", ".join(left))
    print("      まだ入れていないうすい数字: %s" % ", ".join(need))
print("のこり %d 語" % (len(order) - len(done)))
