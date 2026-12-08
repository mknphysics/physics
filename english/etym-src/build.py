# 語源フローチャートのデータを作る：etym-src/ef-*.txt → etym/<頭文字>.json
# 書き方（1語ずつ @単語 で始める）:
#   @lucrative
#   ラベル | 語形 | 意味            … 箱（4つ目に「推定」と書くと点線の箱）
#   ラベル | 語形 | 意味 || ラベル | 語形 | 意味   … 2つの箱を横にならべる
#   > 説明                          … ↓ の矢印（説明は空でもよい）
#   >> 説明                         … ↘↙ 合流の矢印（2つの箱のあと）
#   + 見出し | 単語：説明 | 単語：説明  … すぐ上の箱の横に出す「なかまの単語」
#   = lucr:利益:* | at:〜した | ive:〜の性質   … 分けてみると（* はその語の芯）
#   == 利益を生む性質がある ＝ **もうかる**   … まとめ（** で太字）
#   ! ひとこと                       … 下の小さな注
# いちばん最後の箱が英語（色つき）になる。
import json, os, glob, re, sys

here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "..", "etym")


def node(s):
    p = [x.strip() for x in s.split("|")]
    if len(p) < 3:
        raise ValueError("箱は「ラベル | 語形 | 意味」: " + s)
    n = p[:3]
    if len(p) > 3 and p[3] == "推定":
        n.append("est")
    return n


def parse(path):
    words, cur, name = {}, None, None
    for ln, raw in enumerate(open(path, encoding="utf-8"), 1):
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        try:
            if s.startswith("@"):
                name = s[1:].strip()
                cur = {"flow": []}
                words[name] = cur
            elif s.startswith(">>") or s.startswith(">"):
                m = s.startswith(">>")
                st = cur["flow"][-1]
                st["a"] = s[2 if m else 1:].strip()
                if m:
                    st["m"] = 1
            elif s.startswith("+"):
                p = [x.strip() for x in s[1:].split("|")]
                cur["flow"][-1]["br"] = [p[0]] + [x.split("：", 1) for x in p[1:]]
            elif s.startswith("=="):
                cur["sum"] = s[2:].strip()
            elif s.startswith("="):
                cur["parts"] = [[y.strip() for y in x.split(":")] for x in s[1:].split("|")]
            elif s.startswith("!"):
                cur["note"] = s[1:].strip()
            else:
                cur["flow"].append({"n": [node(x) for x in s.split("||")]})
        except Exception as e:
            sys.exit("%s:%d %s (%s)" % (os.path.basename(path), ln, e, name))
    for w, e in words.items():
        if len(e["flow"]) < 2:
            sys.exit("箱が2つ以上いる: " + w)
        last = e["flow"][-1]["n"][-1]
        if len(last) == 3:
            last.append("en")
    return words


allw = {}
for f in sorted(glob.glob(os.path.join(here, "ef-*.txt"))):
    for w, e in parse(f).items():
        allw[w] = e

os.makedirs(out, exist_ok=True)
for f in glob.glob(os.path.join(out, "*.json")):
    os.remove(f)
groups = {}
for w, e in allw.items():
    k = w[0].lower()
    k = k if "a" <= k <= "z" else "other"
    groups.setdefault(k, {})[w] = e
for k, g in groups.items():
    with open(os.path.join(out, k + ".json"), "w", encoding="utf-8") as fp:
        json.dump(g, fp, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
print(len(allw), "words")
