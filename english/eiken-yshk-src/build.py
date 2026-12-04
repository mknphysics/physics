#!/usr/bin/env python3
# Grade YSHK の単語データを作るスクリプト（使い方： python3 build.py）
#   words.txt を読んで ../eiken-yshk-data.js を書き出す（書き方は words.txt の頭）。並びは書いた順。
#   形は2級・準1級・1級（eiken-2-data.js など）と同じ。空所テスト・共通テストのデータは まだ空（eiken-yshk-cloze.js / eiken-yshk-kyotsu.js）
import json, re, os, sys, unicodedata
here = os.path.dirname(os.path.abspath(__file__))
POS = {"v", "n", "adj", "adv", "prep", "conj", "pron", "phr"}
entries, errors, cur = {}, [], None
IPA_V, IPA_C = "ɑæɔaeɪoʊəʌiuɜɒ", "bdfɡhjklmnŋprsʃtθðvwzʒ"
def ipa(t):   # 2級の build.py と同じ：' ` を母音のすぐ前へ動かして、アクセント記号つきの母音にする
    t = t.replace("g", "ɡ").replace("ˈ", "'").replace("ˌ", "`")
    t = re.sub(r"(['`])([" + IPA_C + r"]+)", lambda m: m.group(2) + m.group(1), t)
    out, i = "", 0
    while i < len(t):
        if t[i] in "'`" and i + 1 < len(t): out += t[i + 1] + ("\u0301" if t[i] == "'" else "\u0300"); i += 2
        else: out += t[i]; i += 1
    return unicodedata.normalize("NFC", out)
for n, line in enumerate(open(os.path.join(here, "words.txt"), encoding="utf8"), 1):
    line = line.rstrip("\n")
    if not line.strip() or line.startswith("#"): continue
    where = "words.txt:%d" % n
    if line.startswith("@"):
        parts = [x.strip() for x in line[1:].split("|")]
        if len(parts) != 3: errors.append(where + " @ の行は 単語|品詞|意味"); cur = None; continue
        w, pos, mean = parts
        if w in entries: errors.append(where + " 2回出てくる: " + w)
        if not set(pos.split("/")) <= POS: errors.append(where + " 品詞がおかしい: " + pos)
        cur = entries[w] = {"w": w, "pos": pos, "mean": mean, "ex": None, "ex2": ["", ""], "col": "", "ety": "", "ipa": "", "def": "", "rel": []}
        continue
    if cur is None: errors.append(where + " @ の行より前に書かれています"); continue
    k, rest = line[0], line[2:] if line[1:2] == "|" else None
    if rest is None: errors.append(where + " 行の頭は「1文字|」"); continue
    parts = [x.strip() for x in rest.split("|")]
    if k in "ef":
        if len(parts) != 2 or "*" not in parts[0]: errors.append(where + " 例文は 英文（*…* つき）|訳"); continue
        if k == "e": cur["ex"] = parts
        else: cur["ex2"] = parts
    elif k == "c": cur["col"] = rest.strip()
    elif k == "o": cur["ety"] = rest.strip()
    elif k == "p": cur["ipa"] = "|".join(ipa(x) for x in parts)
    elif k == "d": cur["def"] = rest.strip()
    elif k == "r":
        if len(parts) != 5: errors.append(where + " r の行は 関連語|種類|品詞|意味|ひとこと"); continue
        cur["rel"].append(parts)
    else: errors.append(where + " 行の頭の文字がおかしい（@ e f c o p d r）")
for w, e in entries.items():
    if not e["ex"]: errors.append("例文（e）がない: " + w)
if errors: print("\n".join(errors)); sys.exit(1)
sys.path.insert(0, here)
from more import MORE   # カードの裏の解説（more.py）
for w, x in MORE.items():
    if w not in entries: errors.append("more.py にあるが words.txt にない: " + w); continue
    nm = len(entries[w]["mean"].split("；"))
    if nm > 1 and ("mex" not in x or "tg" not in x): errors.append("意味が2つ以上なので mex と tg がいる: " + w)
    for k in ("ex2",) + tuple(t[1] for t in x.get("syn", [])) * 0:
        pass
    if "ex2" in x and x["ex2"][0].count("*") != 2: errors.append("例文2の *…* : " + w)
    for sc in x.get("sx", []):
        if sc[1].count("*") != 2 or re.search(r"Yoshi|Duo", sc[1]): errors.append("場面の例文（*…* が1か所、ヨッシー・デュオなし）: " + w)
    if "cz" in x and (x["cz"][0].count("*") != 2 or len(x["cz"][3]) != 3): errors.append("空所テスト: " + w)
if errors: print("\n".join(errors)); sys.exit(1)
def row(e):
    pic = 1 if os.path.exists(os.path.join(here, "..", "img", "yshk", e["w"] + ".svg")) else 0
    x = MORE.get(e["w"], {})
    ex2 = x.get("ex2") or e["ex2"]
    syn = [x["df"], [list(t) for t in x.get("syn", [])]] if x.get("df") else ([e["def"], []] if e["def"] else "")
    mex = [list(x["mex"][0]), [list(t) for t in x["mex"][1]]] if x.get("mex") else ""
    tg = [x["tg"][0], [list(t) for t in x["tg"][1]], x["tg"][2]] if x.get("tg") else ""
    rel = e["rel"] + [list(t) for t in x.get("rel", []) if t[0] not in [r[0] for r in e["rel"]]]
    return [e["w"], e["pos"], e["mean"], e["ex"][0], e["ex"][1], e["col"], e["ety"], pic, ex2[0], ex2[1], list(x["use"]) if x.get("use") else "", [list(t) for t in x.get("sx", [])], syn, e["ipa"], mex, rel, tg]
words = list(entries)
# Level：100語（夜空5つ）ごと
LV = [["", "", min(100, len(words) - i), 20] for i in range(0, len(words), 100)]
out = "// Grade YSHK 単語データ（english/eiken-yshk-src/build.py が words.txt から作るファイル。直接書きかえないでください）\n"
out += "window.EIKEN_YSHK = " + json.dumps({"words": words, "data": [row(entries[w]) for w in words], "ukTts": [], "lv": LV}, ensure_ascii=False, separators=(",", ":")) + ";\n"
cz = {w: [x["cz"][0], x["cz"][1], x["cz"][2], [list(t) for t in x["cz"][3]]] for w, x in MORE.items() if x.get("cz") and w in entries}
if "--check" not in sys.argv:
    open(os.path.join(here, "..", "eiken-yshk-data.js"), "w", encoding="utf8").write(out)
    open(os.path.join(here, "..", "eiken-yshk-cloze.js"), "w", encoding="utf8").write("// Grade YSHK 空所テストのデータ（eiken-yshk-src/build.py が more.py の cz から作ります。直接書きかえないでください）\nwindow.EIKEN_YSHK_CLOZE = " + json.dumps(cz, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("OK: %d 語" % len(words))
# 例文などの中の、2級・準1級・1級の単語（押すと意味と単語リストへのリンクが出る。eiken-yshk-links.js が使う）→ ../eiken-yshk-xref.js
def grade_words():
    G = {}
    for gid, f, var in (("g2", "eiken-2-data.js", "EIKEN_2"), ("pre1", "eiken-pre1-data.js", "EIKEN_PRE1"), ("g1", "eiken-1-data.js", "EIKEN_1")):
        t = open(os.path.join(here, "..", f), encoding="utf8").read(); t = t[t.index("{"):t.rstrip().rindex(";")]
        for r in json.loads(t)["data"]:
            w = r[0]
            if " " in w or w.lower() in G: continue   # 低い級を優先
            G[w.lower()] = None if gid == "g2" else [w, gid, re.split("[；、]", r[2])[0]]   # 2級の語はしるしをつけない（多すぎて読みにくいので。光さん 2026-12-04）
    return G
def forms(t):
    c = [t]
    if t.endswith("ies") or t.endswith("ied"): c.append(t[:-3] + "y")
    if t.endswith("es"): c.append(t[:-2])
    if t.endswith("s") and not t.endswith("ss"): c.append(t[:-1])
    for suf in ("ed", "ing", "er", "est"):
        if t.endswith(suf) and len(t) > len(suf) + 2:
            b = t[:-len(suf)]; c += [b, b + "e"]
            if len(b) > 2 and b[-1] == b[-2]: c.append(b[:-1])
            if b.endswith("i"): c.append(b[:-1] + "y")
    return c
def texts(r, x):
    out = [r[3], r[8]] + [t[1] for t in x.get("sx", [])] + [x.get("df", "") or (r[12][0] if r[12] else "")] + [t[2] for t in x.get("syn", [])] + [t[0] for t in x.get("syn", [])]
    if x.get("mex"): out += [t[1] for t in x["mex"][1]]
    return out
if "--check" not in sys.argv:
    GW = grade_words(); mine = set(w.lower() for w in words); idx, W, F = {}, [], {}
    for w in words:
        r = row(entries[w]); x = MORE.get(w, {})
        for tx in texts(r, x):
            for tok in re.findall(r"[A-Za-z][A-Za-z'-]*", re.sub(r"\*[^*]+\*", " ", tx)):
                k = tok.lower()
                if k.endswith("'s"): k = k[:-2]
                if k in F or k in mine or k in ("minute", "minutes"): continue   # minute（準1級は「ごく小さな」）など、意味がちがう語はつなげない
                for c in forms(k):
                    if c in GW and c not in mine:
                        if GW[c] is None: break
                        if c not in idx: idx[c] = len(W); W.append(GW[c])
                        F[k] = idx[c]; break
    open(os.path.join(here, "..", "eiken-yshk-xref.js"), "w", encoding="utf8").write("// Grade YSHK：例文などの中の、2級〜1級の単語（eiken-yshk-src/build.py が作ります。直接書きかえないでください）\n// w：[単語, 級, 意味]、f：{文の中の形: w の番号}\nwindow.EIKEN_YSHK_XREF = " + json.dumps({"w": W, "f": F}, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("例文の中の2級〜1級の単語: %d 語（%d 形）" % (len(W), len(F)))
# ページの <script src="eiken-yshk-data.js?v=…"> を書きかえて、ブラウザに古いデータが残らないようにする
if "--check" not in sys.argv:
    import hashlib
    v = hashlib.md5(out.encode("utf8")).hexdigest()[:8]
    for name in ("eiken-yshk-quiz.html", "eiken-yshk-list.html"):
        fp = os.path.join(here, "..", name); s = open(fp, encoding="utf8").read()
        s = re.sub(r'src="eiken-yshk-data\.js(\?v=[0-9a-f]+)?"', 'src="eiken-yshk-data.js?v=' + v + '"', s)
        s = re.sub(r'src="eiken-yshk-cloze\.js(\?v=[0-9a-f]+)?"', 'src="eiken-yshk-cloze.js?v=' + v + '"', s)
        open(fp, "w", encoding="utf8").write(re.sub(r'src="eiken-yshk-xref\.js(\?v=[0-9a-f]+)?"', 'src="eiken-yshk-xref.js?v=' + v + '"', s))
