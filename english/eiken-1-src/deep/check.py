#!/usr/bin/env python3
# じっくり読む例文（1級）の raw/<単語>.json（2つ目は raw/<単語>.2.json）を調べる。 python3 check.py [単語 …]（なしなら全部）
# 1語の形：{"f": 分野, "en": 英文（見出し語を *…* で1回はさむ）, "ja": 和訳, "s": 要旨, "u": 見出し語のポイント,
#           "g": [[構文の部分, 説明], …]（6個以上）, "bg": 背景, "v": [[語句, 意味], …]（4個以上）}
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
def check(w):
    p = os.path.join(here, "raw", w + ".json"); e = []
    try: d = json.load(open(p, encoding="utf8"))
    except Exception as x: return ["読めない: %s" % x]
    for k in "f en ja s u g bg v".split():
        if k not in d: e.append("ない: " + k)
    if e: return e
    extra = set(d) - set("f en ja s u g bg v".split())
    if extra: e.append("よけいなキー: %s" % extra)
    en = d["en"]
    if len(re.findall(r"\*[^*]+\*", en)) != 1 or en.count("*") != 2: e.append("en の *…* は1回だけ")
    n = len(en.split())
    if not 45 <= n <= 140: e.append("en の語数 %d（45〜140）" % n)
    if re.search(r"\b(Yoshi|Duo)\b", en): e.append("Yoshi/Duo は使わない")
    if not re.search(r"[ぁ-んァ-ン一-龥]", d["ja"]) or len(d["ja"]) < 60: e.append("ja が短い")
    if len(d["s"]) < 15: e.append("s が短い")
    if len(d["u"]) < 30: e.append("u が短い")
    if not isinstance(d["g"], list) or len(d["g"]) < 6 or any(not (isinstance(x, list) and len(x) == 2 and x[0] and len(x[1]) >= 15) for x in d["g"]): e.append("g は [部分, 説明] を6個以上（説明15字以上）")
    else:
        for x in d["g"]:
            frag = re.sub(r"[…\.]{1,3}|\(.*?\)|[A-Z]\b", " ", x[0]).replace("*", "")
            parts = [t for t in re.split(r"\s{1,}|…", frag) if len(t) > 3 and re.match(r"[A-Za-z]", t)]
            miss = [t for t in parts if t.strip(",.;:\"'").lower() not in en.lower().replace("*", "")]
            if miss and len(miss) > len(parts) / 2: e.append("g の部分が英文にない?: " + x[0])
    if len(d["bg"]) < 120: e.append("bg が短い（120字以上）")
    if not isinstance(d["v"], list) or len(d["v"]) < 4 or any(not (isinstance(x, list) and len(x) == 2 and x[0] and x[1]) for x in d["v"]): e.append("v は [語句, 意味] を4個以上")
    if len(d["f"]) > 12: e.append("f は短く")
    return e
ws = sys.argv[1:] or sorted(f[:-5] for f in os.listdir(os.path.join(here, "raw")) if f.endswith(".json"))
bad = 0
for w in ws:
    e = check(w)
    if e: bad += 1; print(w + ": " + " / ".join(e))
print("OK %d / %d" % (len(ws) - bad, len(ws)))
