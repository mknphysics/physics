#!/usr/bin/env python3
# センター試験（英語・筆記 2011〜2020年）に出た単語をさがして、各級の eiken-<級>-center.js を作るスクリプト
#   本文：プロジェクトファイルの 英語/センター/センター20XX_筆記_本文.txt（PDF を読みとって、「### 第N問」で区切った英文）。
#         同じものを Google ドライブ「英語のHP_データ」/共通テスト にも置いている。第1問（発音・アクセント）は入れていない。
#   単語の形（変化形）のさがし方は、各級の kyotsu.py（共通テスト）をそのまま使う（KYOTSU_DRAFT で出題データだけ書き出させる）。
#   出た文と和訳：center-ex.txt（1行 = 年|大問|英文|和訳）。1つの文を、そこに出てくる単語みんなで使いまわす。
#   使い方：
#     python3 center.py draft   … 足りない文を center-ex.txt の後ろに足す（和訳は空。ここを書く）
#     python3 center.py         … 各級の ../eiken-<級>-center.js を作る（和訳がない文があると止まる）
#   まちがって拾った語（同じつづりの別の語など）は center-exclude.txt に「級|見出し語|形」（形を * にするとその語ぜんぶ）を書く。
#   問題の本文はサイトに置かない（著作権）。サイトに出すのは、どの単語が何年の第何問に出たかと、その1文（短い引用）・自作の和訳だけ。
import json, os, re, subprocess, sys, glob
here = os.path.dirname(os.path.abspath(__file__))
eng = os.path.join(here, "..")
# python3 center.py --todai [draft] … 東大（英語）でも同じことをする。本文：英語/東大/東大20XX_英語_本文.txt、文と和訳：todai-ex.txt、作るファイル：eiken-<級>-todai.js
TODAI = "--todai" in sys.argv
if TODAI: sys.argv.remove("--todai")
KIND, NAME = ("todai", "東大（英語）") if TODAI else ("center", "センター試験（英語・筆記）")
FILES = sorted(glob.glob("/mnt/project-files/英語/東大/東大*_英語_本文.txt" if TODAI else "/mnt/project-files/英語/センター/センター*_筆記_本文.txt"))
if not FILES: sys.exit("本文ファイルが見つかりません")
GRADES = [(g, "EIKEN_%s_%s" % (g.upper(), KIND.upper())) for g in ("2", "pre1", "1", "yshk")]
EXF = os.path.join(here, KIND + "-ex.txt")
EXCL = os.path.join(here, KIND + "-exclude.txt")

def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"([A-Za-z])-\s+([a-z])", r"\1-\2", s)
    return re.sub(r"\s+", " ", s).strip()

def year_of(p): return int(re.search(r"(\d{4})", os.path.basename(p)).group(1))

# 文に分ける（. ! ? のあと。; : でも切って、長すぎる文を短くする）
SENT = {}   # (年, 大問) -> [文]
for p in FILES:
    y = year_of(p)
    for block in re.split(r"^### ", open(p, encoding="utf8").read(), flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        q = int(re.search(r"\d+", head).group())
        out = SENT.setdefault((y, q), [])
        for line in body.split("\n"):
            line = re.sub(r"\b(Mr|Ms|Mrs|Dr|Mt|St|a\.m|p\.m|B\.C|U\.S|vs)\. ", lambda m: m.group(1) + ".\x01", norm(line))
            for s in re.split(r'(?:(?<=[.!?;:])|(?<=[.!?]"))\s+(?=["(A-Z0-9])', line):
                s = s.replace("\x01", " ").strip()
                if len(re.findall(r"[A-Za-z]+", s)) >= 2 and s not in out: out.append(s)

def hits_for(g):
    if g == "yshk":
        src = open(os.path.join(eng, "eiken-yshk-data.js"), encoding="utf8").read()
        D = json.loads(src[src.index("{"):src.rindex("}") + 1])
        out = {}
        for w in D["words"]:
            for (y, q), ss in SENT.items():
                if any(re.search(r"(?<![A-Za-z-])" + re.escape(w) + r"(?:s|es|ed|d|ing)?(?![A-Za-z])", s, re.I) for s in ss):
                    out.setdefault(w, {}).setdefault(y, []).append(q)
        return {w: [[y, sorted(qs), []] for y, qs in sorted(v.items())] for w, v in out.items()}
    tmp = os.path.join(here, ".draft-%s.json" % g)
    r = subprocess.run([sys.executable, os.path.join(eng, "eiken-%s-src" % g, "kyotsu.py")] + FILES, env=dict(os.environ, KYOTSU_DRAFT=tmp), capture_output=True, text=True)
    if not os.path.exists(tmp): sys.exit("kyotsu.py が動きませんでした（%s）\n%s" % (g, r.stdout + r.stderr))
    h = json.load(open(tmp)); os.remove(tmp)
    return h

excl = {}
if os.path.exists(EXCL):
    for l in open(EXCL, encoding="utf8"):
        p = [x.strip() for x in l.split("#")[0].split("|")]
        if len(p) == 3 and p[0]: excl.setdefault((p[0], p[1]), set()).add(p[2].lower())

def find(s, forms):
    for f in forms:
        m = re.search(r"(?<![A-Za-z'-])" + re.escape(f).replace(r"\-", "[- ]?") + r"(?![A-Za-z])", s, re.I)
        if m: return m
    return None

HITS = {}   # 級 -> {単語: [[年, [大問], [形]]]}
for g, _ in GRADES:
    h = hits_for(g)
    for w in list(h):
        ex = excl.get((g, w), set())
        if "*" in ex: del h[w]; continue
        if ex:
            v = []
            for y, qs, fs in h[w]:
                fs2 = [f for f in fs if f not in ex]
                if w in ex and not fs2: continue
                v.append([y, qs, fs2])
            if v: h[w] = v
            else: del h[w]
    HITS[g] = h

# center-ex.txt を読む
EX = {}   # (年, 大問, 文) -> 和訳
order = []
if os.path.exists(EXF):
    for n, line in enumerate(open(EXF, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        p = line.split("|")
        if len(p) != 4: sys.exit("center-ex.txt:%d 項目が4つではありません" % n)
        k = (int(p[0]), int(p[1]), p[2].strip())
        EX[k] = p[3].strip(); order.append(k)

# 単語・年ごとに使う文をきめる（なるべく同じ文を使いまわし、短い文をえらぶ）
need = []   # (級, 単語, 年, [大問], [形])
for g, _ in GRADES:
    for w, v in HITS[g].items():
        for y, qs, fs in v:
            need.append((g, w, y, qs, [w] + fs))
cands = {}
for i, (g, w, y, qs, forms) in enumerate(need):
    c = []
    for q in qs:
        for s in SENT.get((y, q), []):
            if find(s, forms): c.append((y, q, s))
    cands[i] = c
cover = {}
for i, c in cands.items():
    for k in c: cover[k] = cover.get(k, 0) + 1
chosen = {}
for i in sorted(cands, key=lambda i: len(cands[i])):
    c = cands[i]
    if not c: continue
    have = [k for k in c if k in EX or k in chosen.values()]
    pool = have or c
    def cost(k):
        n = len(k[2].split())
        return (0 if k in EX else 1, -min(cover[k], 4) * 6 + max(n, 8) + (25 if n > 32 else 0))
    chosen[i] = min(pool, key=cost)

if sys.argv[1:2] == ["draft"]:
    new = []
    for i, k in chosen.items():
        if k not in EX and k not in new: new.append(k)
    new.sort()
    with open(EXF, "a", encoding="utf8") as f:
        if not order: f.write("# " + NAME + "で実際に出た文と、自作の和訳。形式：年|大問|英文|和訳\n# center.py " + ("--todai " if TODAI else "") + "draft が足りない文を足す（和訳は空）。和訳を書いたら python3 center.py。\n")
        for y, q, s in new: f.write("%d|%d|%s|\n" % (y, q, s))
    print("足した文: %d（全部で %d）" % (len(new), len(order) + len(new)))
    for g, _ in GRADES: print(" ", g, len(HITS[g]), "語", sum(len(v) for v in HITS[g].values()), "回")
    sys.exit()

missing = []
for g, var in GRADES:
    words, ex = {}, {}
    for i, (gg, w, y, qs, forms) in enumerate(need):
        if gg != g: continue
        k = chosen.get(i)
        if not k: continue   # self-control などのつなぎ語・見出しだけの行は、文として出せないので入れない
        ja = EX.get(k)
        if not ja: missing.append("和訳がない: %d|%d|%s" % k); continue
        m = find(k[2], forms)
        s = k[2][:m.start()] + "*" + m.group(0) + "*" + k[2][m.end():]
        ex.setdefault(w, []).append([y, k[1], s, ja])
    for w, v in HITS[g].items():
        ys = {e[0] for e in ex.get(w, [])}
        v = [x for x in v if x[0] in ys]
        if v: words[w] = v
    years = sorted({year_of(p) for p in FILES})
    js = "// " + NAME + "に出た単語（english/center-src/center.py " + ("--todai " if TODAI else "") + "が自動で作るファイル。直接書きかえないでください）\n"
    js += "// years：調べた年。words：{単語: [[年, [大問], [出てきた変化形]], …]}。ex：{単語: [[年, 大問, 出てきた文（*…*）, 和訳], …]}（短い引用・和訳は自作）\n"
    js += "window.%s = " % var + json.dumps({"years": years, "words": words, "ex": ex}, ensure_ascii=False, separators=(",", ":")) + ";\n"
    open(os.path.join(eng, "eiken-%s-%s.js" % (g, KIND)), "w", encoding="utf8").write(js)
    print(g, "出題された単語: %d 語（%d 回）" % (len(words), sum(len(v) for v in words.values())))
if not missing:   # 使っていない文（区切り方を変えて残った古い文など）は center-ex.txt から消す
    used = set(chosen.values())
    keep = [l for l in open(EXF, encoding="utf8") if l.startswith("#") or not l.strip() or (lambda p: (int(p[0]), int(p[1]), p[2].strip()) in used)(l.split("|"))]
    open(EXF, "w", encoding="utf8").writelines(keep)
if missing:
    print("\n".join(sorted(set(missing))[:40])); print("…ほか %d 件" % max(0, len(set(missing)) - 40)); sys.exit(1)
