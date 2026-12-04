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
def row(e):
    pic = 1 if os.path.exists(os.path.join(here, "..", "img", "yshk", e["w"] + ".svg")) else 0
    return [e["w"], e["pos"], e["mean"], e["ex"][0], e["ex"][1], e["col"], e["ety"], pic, e["ex2"][0], e["ex2"][1], "", "", [e["def"], []] if e["def"] else "", e["ipa"], "", e["rel"], ""]
words = list(entries)
# Level：100語（夜空5つ）ごと
LV = [["", "", min(100, len(words) - i), 20] for i in range(0, len(words), 100)]
out = "// Grade YSHK 単語データ（english/eiken-yshk-src/build.py が words.txt から作るファイル。直接書きかえないでください）\n"
out += "window.EIKEN_YSHK = " + json.dumps({"words": words, "data": [row(entries[w]) for w in words], "ukTts": [], "lv": LV}, ensure_ascii=False, separators=(",", ":")) + ";\n"
if "--check" not in sys.argv: open(os.path.join(here, "..", "eiken-yshk-data.js"), "w", encoding="utf8").write(out)
print("OK: %d 語" % len(words))
# ページの <script src="eiken-yshk-data.js?v=…"> を書きかえて、ブラウザに古いデータが残らないようにする
if "--check" not in sys.argv:
    import hashlib
    v = hashlib.md5(out.encode("utf8")).hexdigest()[:8]
    for name in ("eiken-yshk-quiz.html", "eiken-yshk-list.html"):
        fp = os.path.join(here, "..", name); s = open(fp, encoding="utf8").read()
        open(fp, "w", encoding="utf8").write(re.sub(r'src="eiken-yshk-data\.js(\?v=[0-9a-f]+)?"', 'src="eiken-yshk-data.js?v=' + v + '"', s))
