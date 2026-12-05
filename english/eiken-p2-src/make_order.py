# 英検準2級の単語の並び順を作る（光さん 2026-12-03「基本的に数字の小さい順に花畑とレベルにまとめる。同じ数字であれば順番は任せる」）
# 本のページの小さい順。同じページの中は、英語でよく使う語から（wordfreq の出現頻度、活用形の合計）。
# p.306 以降（テーマ別）はテクニカルタームなので、最後の「分野別の専門用語」の花畑にまとめる（1ページ＝1つの花畑）。
import json, math
from wordfreq import word_frequency as f, zipf_frequency
h = json.load(open("heads.json"))
def forms(w):
    lw = w.lower(); F = {lw}
    if len(lw) > 3: F |= {lw + "s", lw + "es"}
    F |= {lw + "ed", lw + "d", lw + "ing"}
    if lw.endswith("e"): F.add(lw[:-1] + "ing")
    if lw.endswith("y"): F |= {lw[:-1] + "ies", lw[:-1] + "ied"}
    return F
def score(w):
    if " " in w or "-" in w: return zipf_frequency(w, "en")
    s = sum(f(x, "en") for x in forms(w))
    return round(math.log10(s * 1e9), 2) if s > 0 else 0
ws = h["main"] + h["theme"]
sc = {w: score(w) for w, _ in ws}
order = [w for w, p in sorted(ws, key=lambda x: (x[1], -sc[x[0]], x[0]))]
json.dump({"order": order, "score": sc}, open("order.json", "w"), ensure_ascii=False)
print(len(order), order[:24])
