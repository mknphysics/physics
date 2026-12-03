#!/usr/bin/env python3
# 共通テストで出た文の下書きを作る（英検2級）。python3 kyo_draft.py NN → more/kyo-NN.txt（order.json の NN 番目の 50 語ぶん）
#   1行 = 単語|年度|大問|出てきた文（*形*）|和訳（空。ここを書く）
#   文はいちばん短い文を自動でえらんでいるだけ。長いときは … で切って短くする（1文まで、だいたい25語まで）。
#   見出し語の意味とちがう使い方（同じつづりの別の語）で拾っているときは、その行を消して more/kyo-exclude.txt に「見出し語|形」を足す。
import json, os, re, subprocess, sys, glob
here = os.path.dirname(os.path.abspath(__file__))
nn = int(sys.argv[1])
tmp = os.path.join(here, "more", ".kyo-draft.json")
subprocess.run([sys.executable, os.path.join(here, "kyotsu.py")], env=dict(os.environ, KYOTSU_DRAFT=tmp), capture_output=True)
found = json.load(open(tmp)); os.remove(tmp)
src = open(os.path.join(here, "..", "eiken-2-data.js"), encoding="utf8").read()
D = json.loads(src[src.index("{"):src.rindex("}") + 1])
words = D["words"][(nn - 1) * 50: nn * 50]
text = {}
for path in sorted(glob.glob("/mnt/project-files/英語/共通テスト/共通テスト*_本文.txt")):
    y = int(re.search(r"(\d{4})", os.path.basename(path)).group(1))
    for block in re.split(r"^### ", open(path, encoding="utf8").read(), flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        q = int(re.search(r"\d+", head).group())
        body = re.sub(r"([A-Za-z])-\s+([a-z])", r"\1-\2", body).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
        body = re.sub(r"\s+", " ", body)
        text[(y, q)] = re.split(r"(?<=[.!?])\s+(?=[A-Z\"(])", body)
out = []
for w in words:
    for y, qs, fs in found.get(w, []):
        best = None
        for q in qs:
            for s in text.get((y, q), []):
                for f in [w] + fs:
                    m = re.search(r"(?<![A-Za-z-])" + re.escape(f) + r"(?![A-Za-z])", s, re.I)
                    if m and (best is None or len(s) < len(best[1])):
                        best = (q, s, m)
                        break
        if not best: out.append("# 見つからない: %s %d %s" % (w, y, qs)); continue
        q, s, m = best
        s2 = s[:m.start()] + "*" + m.group(0) + "*" + s[m.end():]
        ws = s2.split(" ")
        if len(ws) > 26:
            i = next(k for k, t in enumerate(ws) if "*" in t)
            a, b = max(0, i - 12), min(len(ws), i + 13)
            s2 = ("… " if a else "") + " ".join(ws[a:b]) + (" …" if b < len(ws) else "")
        out.append("%s|%d|%d|%s|" % (w, y, q, re.sub(r"[^ -~…]", "", s2).strip()))
p = os.path.join(here, "more", "kyo-%02d.txt" % nn)
if os.path.exists(p): sys.exit("もうあります（上書きしない）: " + p)
open(p, "w", encoding="utf8").write("# 共通テストで出た文（%d〜%d語目）。和訳を書く。\n" % ((nn - 1) * 50 + 1, nn * 50) + "\n".join(out) + "\n")
print("書きました:", p, len(out), "行")
