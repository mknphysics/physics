# ネイティブの使用頻度（10段階の目安）を作る：python3 english/native-src/build.py
# 元：wordfreq の Zipf 値（英語の本・ニュース・字幕・SNS などでの出やすさ）。点数 = Zipf×2−2 を 1〜10 に丸める。
# 熟語などで合わないものは override.txt（「単語|点数」）で上書きする。
import json, os, re
from wordfreq import zipf_frequency
H = os.path.dirname(os.path.abspath(__file__)); E = os.path.dirname(H)
ov = {}
p = os.path.join(H, "override.txt")
if os.path.exists(p):
    for ln in open(p, encoding="utf-8"):
        ln = ln.split("#")[0].strip()
        if "|" in ln:
            w, n = ln.rsplit("|", 1); ov[w.strip()] = int(n)
out = {}
for g in ["pre1", "1"]:  # 本人の指定（2026-12-11）：準1級・1級だけ
    s = open(os.path.join(E, f"eiken-{g}-data.js"), encoding="utf-8").read()
    d = json.loads(re.search(r"=\s*(\{.*\})\s*;?\s*$", s, re.S).group(1))
    for r in d["data"]:
        w = r[0]
        if w in out: continue
        n = ov.get(w)
        if n is None:
            n = round(zipf_frequency(w, "en") * 2 - 2)
        out[w] = max(1, min(10, n))
js = open(os.path.join(H, "head.js"), encoding="utf-8").read().replace("/*DATA*/{}", json.dumps(out, ensure_ascii=False, separators=(",", ":")))
open(os.path.join(E, "eiken-native.js"), "w", encoding="utf-8").write(js)
print(len(out), "words")
