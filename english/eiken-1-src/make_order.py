# 英検1級の単語の並び順（覚えておいた方がいい順）を作る
# 英語でどのくらい使われるか（wordfreq の出現頻度、活用形の合計）で並べる。
# 同じつづりの別の語に引っぱられるものは OVERRIDE で手直しする。
import json, math
from wordfreq import word_frequency as f, zipf_frequency
OVERRIDE = {"woo": 3.0, "mar": 3.0, "jay": 3.0, "cod": 3.3, "coin": 3.9, "redolence": 1.5, "inter": 2.6, "lance": 2.6, "flint": 2.6}
h = json.load(open("heads.json"))
ws = [w for w, p in h["main"]] + [w for w, p in h["theme"]]
def forms(w):
    lw = w.lower(); F = {lw}
    if len(lw) > 3: F |= {lw + "s", lw + "es"}
    F |= {lw + "ed", lw + "d", lw + "ing"}
    if lw.endswith("e"): F.add(lw[:-1] + "ing")
    if lw.endswith("y"): F |= {lw[:-1] + "ies", lw[:-1] + "ied"}
    return F
def score(w):
    if w in OVERRIDE: return OVERRIDE[w]
    if " " in w or "-" in w: return zipf_frequency(w, "en")
    s = sum(f(x, "en") for x in forms(w))
    return round(math.log10(s * 1e9), 2) if s > 0 else 0
sc = {w: score(w) for w in ws}
# 準1級の見出し語と同じ語、ふつうの意味ならだれでも知っている語（頻度 4.3 以上）は、
# 1級として新しく覚える語ではないので最後（復習のレベル）に回す（光さん「簡単な単語多い」2026-12-03）
_s = open("../eiken-pre1-data.js", encoding="utf8").read().split("\n")[2]
PRE1 = set(json.loads(_s[_s.index("=") + 1:].strip().rstrip(";"))["words"])
def later(w): return 1 if (w in PRE1 or sc[w] >= 4.3) else 0
main = [w for w, p in h["main"]]
order = sorted(main, key=lambda w: (later(w), -sc[w], ws.index(w)))
# p.408 以降（テーマ別）はテクニカルタームなので、メインの Level から外して「分野別の専門用語」の花畑にする
# （光さん 2026-12-03。2ページ＝1分野、1ページ＝1つの花畑。ページの中は本の順のまま）
order += [w for w, p in h["theme"]]
json.dump({"order": order, "score": sc}, open("order.json", "w"), ensure_ascii=False)
print(len(order), order[:30])
