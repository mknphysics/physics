#!/usr/bin/env python3
# 共通テストに出た英検2級の単語をさがして ../eiken-2-kyotsu.js を作るスクリプト
#   使い方： python3 kyotsu.py [本文ファイル ...]
#   本文ファイル（省略時はプロジェクトファイルの 英語/共通テスト/共通テスト*_本文.txt）は
#   「共通テスト2026_リーディング_本文.txt」のような名前で、中は「### 第N問」の見出しで区切った英文。
#   問題の本文はサイトに置かない（著作権）。サイトに出すのは「どの単語が何年の第何問に出たか」だけ。
#   変化形（-s, -ed, -ing, 比較級, 形容詞の -ly, 不規則動詞の過去形など）も見出し語として数える。
import json, re, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import extras
here = os.path.dirname(os.path.abspath(__file__))
DRAFT = os.environ.get("KYOTSU_DRAFT")  # 出題データだけを書き出す（kyotsu-ex.txt を作るとき用）
files = [a for a in sys.argv[1:] if not a.startswith("--")] or sorted(glob.glob("/mnt/project-files/英語/共通テスト/共通テスト*_本文.txt"))
if not files: sys.exit("本文ファイルが見つかりません")

src = open(os.path.join(here, "..", "eiken-2-data.js"), encoding="utf8").read()
data = json.loads(src[src.index("{"):src.rindex("}") + 1])
pos_of = {d[0]: set(d[1].split("/")) for d in data["data"]}
words = data["words"]

# 不規則動詞（見出し語がこれで終わるとき：withstand → withstood など）
IRR = {
    "stand": "stood", "see": "saw seen", "go": "went gone", "come": "came", "take": "took taken",
    "hold": "held", "lead": "led", "ride": "rode ridden", "do": "did done", "give": "gave given",
    "get": "got gotten", "write": "wrote written", "bear": "bore borne born", "tear": "tore torn",
    "wear": "wore worn", "swear": "swore sworn", "strike": "struck stricken", "seek": "sought",
    "sell": "sold", "tell": "told", "think": "thought", "bring": "brought", "buy": "bought",
    "catch": "caught", "teach": "taught", "fight": "fought", "lay": "laid", "lie": "lay lain lying",
    "make": "made", "run": "ran", "set": "set", "put": "put", "cast": "cast", "spin": "spun",
    "spring": "sprang sprung", "sting": "stung", "stick": "stuck", "swing": "swung", "wind": "wound",
    "bind": "bound", "grind": "ground", "shake": "shook shaken", "forbid": "forbade forbidden",
    "draw": "drew drawn", "throw": "threw thrown", "grow": "grew grown", "blow": "blew blown",
    "fly": "flew flown", "break": "broke broken", "speak": "spoke spoken", "steal": "stole stolen",
    "freeze": "froze frozen", "choose": "chose chosen", "weave": "wove woven", "tread": "trod trodden",
    "strive": "strove striven", "drive": "drove driven", "rise": "rose risen", "arise": "arose arisen",
    "forsake": "forsook forsaken", "cling": "clung", "fling": "flung", "slay": "slew slain",
    "sweep": "swept", "weep": "wept", "creep": "crept", "keep": "kept", "sleep": "slept",
    "feed": "fed", "breed": "bred", "bleed": "bled", "flee": "fled", "deal": "dealt", "mean": "meant",
    "leave": "left", "lose": "lost", "send": "sent", "lend": "lent", "spend": "spent", "bend": "bent",
    "build": "built", "dig": "dug", "hang": "hung", "shine": "shone", "shoot": "shot", "slide": "slid",
    "split": "split", "spread": "spread", "burst": "burst", "shed": "shed", "thrust": "thrust",
    "bid": "bid", "hide": "hid hidden", "bite": "bit bitten", "fall": "fell fallen", "sink": "sank sunk",
    "shrink": "shrank shrunk", "stink": "stank stunk", "swim": "swam swum", "begin": "began begun",
    "sow": "sowed sown", "sew": "sewed sewn", "mow": "mowed mown", "swell": "swelled swollen",
    "light": "lit", "undergo": "underwent undergone", "overcome": "overcame",
}

# 形は同じでも別の単語として使われているもの（number は numb の比較級ではない、など）
EXCLUDE = {}
# 形は同じでも別の単語として使われているもの：more/kyo-exclude.txt（1行 = 見出し語|数えない形）。例 rest|rested（休んだ）ではなく…など、まちがって拾った形を書く
for _l in open(os.path.join(here, "more", "kyo-exclude.txt"), encoding="utf8") if os.path.exists(os.path.join(here, "more", "kyo-exclude.txt")) else []:
    _p = [x.strip() for x in _l.split("#")[0].split("|")]
    if len(_p) == 2 and _p[0]: EXCLUDE.setdefault(_p[0], set()).add(_p[1].lower())

def is_cvc(w):
    return len(w) >= 3 and w[-1] in "bdgklmnprt" and w[-2] in "aeiou" and w[-3] not in "aeiou"

def forms(w):
    p = pos_of.get(w, set())
    f = {w}
    if "-" in w:
        f.add(w.replace("-", ""))
    # 名詞の複数形・動詞の3単現
    if w.endswith("y") and w[-2:-1] not in "aeiou":
        f.add(w[:-1] + "ies")
    elif re.search(r"(s|x|z|ch|sh)$", w):
        f.add(w + "es")
    else:
        f.add(w + "s")
    if "v" in p:
        stem = w[:-1] if w.endswith("e") else w
        if w.endswith("y") and w[-2] not in "aeiou":
            f |= {w[:-1] + "ied", w + "ing"}
        elif w.endswith("ie"):
            f |= {w + "d", w[:-2] + "ying"}
        elif w.endswith("ee") or w.endswith("ye") or w.endswith("oe"):
            f |= {w + "d", w + "ing"}
        else:
            f |= {stem + "ed", stem + "ing"}
            if w.endswith("c"):
                f |= {w + "ked", w + "king"}
            if is_cvc(w):
                f |= {w + w[-1] + "ed", w + w[-1] + "ing"}
        for base, irr in IRR.items():
            if w == base or (w.endswith(base) and len(w) - len(base) >= 2):
                pre = w[: len(w) - len(base)]
                f |= {pre + x for x in irr.split()}
    if "adj" in p:
        if w.endswith("le") and len(w) > 4:
            f.add(w[:-1] + "y")                     # feasible → feasibly
        elif w.endswith("y") and w[-2] not in "aeiou":
            f |= {w[:-1] + "ily", w[:-1] + "ier", w[:-1] + "iest"}
        elif w.endswith("ic"):
            f.add(w + "ally")
        elif w.endswith("ll"):
            f.add(w + "y")
        else:
            f.add(w + "ly")
        if w.endswith("e"):
            f |= {w + "r", w + "st"}
        elif not w.endswith("y"):
            f |= {w + "er", w + "est"}
            if is_cvc(w):
                f |= {w + w[-1] + "er", w + w[-1] + "est"}
    return f - EXCLUDE.get(w, set())

def tokens(text):
    text = text.replace("’", "'").replace("‘", "'")
    text = re.sub(r"([A-Za-z])-\s+([a-z])", r"\1-\2", text)   # 行末の「mind- wandering」をつなぐ
    toks = set()
    for t in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*(?:'[A-Za-z]+)?", text):
        t = t.lower()
        if "'" in t:
            if t.endswith("n't"): continue          # haven't の haven を拾わない
            t = t.split("'")[0]
        toks.add(t)
        if "-" in t:
            toks.add(t.replace("-", ""))
            toks |= set(t.split("-"))
    return toks

form_of = {}
for w in words:
    for x in forms(w):
        form_of.setdefault(x, []).append(w)

found = {}   # word -> {year: {q: set(forms)}}
for path in files:
    m = re.search(r"(\d{4})", os.path.basename(path))
    year = m.group(1)
    q = None
    for block in re.split(r"^### ", open(path, encoding="utf8").read(), flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        q = int(re.search(r"\d+", head).group())
        for t in tokens(body):
            for w in form_of.get(t, []):
                found.setdefault(w, {}).setdefault(year, {}).setdefault(q, set()).add(t)

out = {}
for w in words:
    if w not in found: continue
    ys = []
    for y in sorted(found[w]):
        qs = found[w][y]
        fs = sorted({x for s in qs.values() for x in s if x != w})
        ys.append([int(y), sorted(qs), fs])
    out[w] = ys
if DRAFT:
    json.dump(out, open(DRAFT, "w"), ensure_ascii=False); sys.exit("下書き用の出題データを書き出しました: " + DRAFT)
# 実際に出た文（kyotsu-ex.txt：単語|年度|大問|英文（*…*）|和訳）
ex, errors = {}, []
PARTIAL = os.environ.get("PARTIAL")  # 1 のとき：出た文がまだそろっていない単語は、出題データごと入れない（書けた分だけ公開する）
for f in sorted(glob.glob(os.path.join(here, "more", "kyo-[0-9]*.txt"))):
  if not extras.mine(f): continue
  for n, line in enumerate(open(f, encoding="utf8"), 1):
    line = line.rstrip("\n")
    if not line.strip() or line.startswith("#"): continue
    parts = line.split("|")
    where = "%s:%d " % (os.path.basename(f), n)
    if len(parts) != 5 or not all(x.strip() for x in parts): errors.append(where + "項目が5つではないか、空の項目があります（和訳もいる）"); continue
    w, y, q, en, ja = [x.strip() for x in parts]
    hit = [e for e in out.get(w, []) if str(e[0]) == y and int(q) in e[1]]
    if not hit: errors.append(where + "出題データにない単語・年度・大問: " + w); continue
    m = re.findall(r"\*([^*]+)\*", en)
    if len(m) != 1 or m[0].lower().replace("-", "") not in {x.replace("-", "") for x in {w} | set(hit[0][2])}: errors.append(where + "*…* がおかしい: " + w)
    if any(x[0] == int(y) for x in ex.get(w, [])): errors.append(where + "同じ年度が2回: " + w)
    ex.setdefault(w, []).append([int(y), int(q), en, ja])
for w, v in list(out.items()):
    miss = [e[0] for e in v if not any(x[0] == e[0] for x in ex.get(w, []))]
    if miss and PARTIAL: del out[w]; ex.pop(w, None)
    elif miss: errors.append("出た文がない: %s %s" % (w, miss))
if errors:
    print("\n".join(errors)); sys.exit(1)
years = sorted({int(re.search(r"(\d{4})", os.path.basename(p)).group(1)) for p in files})
js = "// 共通テスト（英語リーディング）に出た英検2級の単語（english/eiken-2-src/kyotsu.py が自動で作るファイル。直接書きかえないでください）\n"
js += "// years：調べた年度。words：{単語: [[年度, [大問], [出てきた変化形]], …]}。ex：{単語: [[年度, 大問, 出てきた文（*…*）, 和訳], …]}（短い引用・和訳は自作）\n"
js += "window.EIKEN_2_KYOTSU = " + json.dumps({"years": years, "words": out, "ex": ex}, ensure_ascii=False, separators=(",", ":")) + ";\n"
if "--check" not in sys.argv: open(os.path.join(here, "..", "eiken-2-kyotsu.js"), "w", encoding="utf8").write(js)
print("調べた年度:", years, " 出題された単語: %d / %d 語" % (len(out), len(words)))
for y in years:
    print(" ", y, sum(1 for v in out.values() if any(e[0] == y for e in v)), "語")
