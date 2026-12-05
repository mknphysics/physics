#!/usr/bin/env python3
# 英検準2級 空所テストのデータを作るスクリプト（python3 build_cloze.py）
#   cloze-NN.txt を全部読んで ../eiken-p2-cloze.js を書き出します。1行 = 1問（見出し語ごとに1問）:
#     見出し語|英文（答えの語を *…* ではさむ）|日本語訳|正解の理由|まちがいの語1=理由|まちがいの語2=理由|まちがいの語3=理由
#   まちがいの語は、2級リストの単語で、正解と同じ品詞のもの。文に合う形に変えるときは「見出し語:形」と書く（例 compile:compiled=理由）。
#   例文は「普通の例文」です（デュオ・ヨッシーは出さない）。
import json, re, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import extras
here = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(here, "..", "eiken-p2-data.js"), encoding="utf8").read()
_D = json.loads(_src[_src.index("{"):_src.rindex("}") + 1])
order = _D["words"]
pos = {d[0]: set(d[1].split("/")) for d in _D["data"]}
out, errors = {}, []
for f in sorted(glob.glob(os.path.join(here, "more", "cloze-*.txt"))):
    if not extras.mine(f): continue
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        p = [x.strip() for x in line.split("|")]
        if len(p) != 7 or not all(p): errors.append(where + " 項目が7つではありません: " + line[:50]); continue
        w, en, ja, why = p[:4]
        if w not in pos: errors.append(where + " 単語データにない単語: " + w); continue
        if w in out: errors.append(where + " 2回出てくる単語: " + w)
        if re.search(r"[^ -~]", en): errors.append(where + " 英文に英語でない文字があります: " + w)
        m = re.findall(r"\*([^*]+)\*", en)
        if len(m) != 1 or en.count("*") != 2: errors.append(where + " 英文の *…* が1か所ではありません: " + w); continue
        form = m[0]
        if " " in form and w.count(" ") == 0: errors.append(where + " *…* は1語だけ: " + w)
        if re.search(r"Duo|Yoshi|デュオ|ヨッシー", en + ja + why): errors.append(where + " デュオ・ヨッシーは出さない: " + w)
        if len(en) > 150: errors.append(where + " 英文が長い（150字まで）: " + w)
        if not re.search(r"[ぁ-んァ-ヶ一-龥]", ja) or len(ja) > 80: errors.append(where + " 訳は日本語で80字まで: " + w)
        if len(why) > 90: errors.append(where + " 正解の理由が長い（90字まで）: " + w)
        ds = []
        for d in p[4:]:
            if "=" not in d: errors.append(where + " まちがいの語は「語=理由」: " + d[:30]); continue
            k, r = d.split("=", 1)
            lem, _, fm = k.partition(":"); fm = fm or lem
            if lem not in pos: errors.append(where + " まちがいの語が単語リストにない: " + w + " / " + lem); continue
            if lem == w or lem in [x[0] for x in ds]: errors.append(where + " まちがいの語が重なっています: " + w + " / " + lem)
            # 前置詞・接続詞・代名詞は数が少ないので、副詞などもまちがいの語にしてよい
            okpos = pos[w] | ({"adv", "prep", "conj"} if pos[w] & {"prep", "conj", "pron"} else set())
            if not (pos[lem] & okpos): errors.append(where + " まちがいの語の品詞がちがう: " + w + " / " + lem)
            if fm.lower() == form.lower(): errors.append(where + " まちがいの語の形が正解と同じ: " + w + " / " + fm)
            if not r or len(r) > 90: errors.append(where + " 不適な理由が空か長い（90字まで）: " + w + " / " + lem)
            if fm[:1].lower() != lem[:1].lower(): errors.append(where + " 形が見出し語とちがうかも: " + lem + " / " + fm)
            ds.append([lem, fm, r])
        if form[:1].lower() != w[:1].lower(): errors.append(where + " *…* が見出し語とちがうかも: " + w + " / " + form)
        out[w] = [en, ja, why, ds]
# まちがいの語の「くわしい理由」と「皮肉」（czx-NN.txt。1行 = 見出し語|まちがいの語|くわしい理由|皮肉）
nx = 0
for f in sorted(glob.glob(os.path.join(here, "more", "czx-*.txt"))):
    if not extras.mine(f): continue
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        p = [x.strip() for x in line.split("|")]
        if len(p) != 4 or not all(p): errors.append(where + " 項目が4つではありません: " + line[:50]); continue
        w, lem, r, joke = p
        if w not in out: errors.append(where + " 空所テストにない単語: " + w); continue
        d = [x for x in out[w][3] if x[0] == lem]
        if not d: errors.append(where + " その問題のまちがいの語ではありません: " + w + " / " + lem); continue
        if len(r) > 150: errors.append(where + " くわしい理由が長い（150字まで）: " + w + " / " + lem)
        if len(joke) > 60: errors.append(where + " 皮肉が長い（60字まで）: " + w + " / " + lem)
        if re.search(r"Duo|Yoshi", r): errors.append(where + " 理由に Duo/Yoshi は出さない: " + w)
        d[0][2] = r
        if len(d[0]) > 3: d[0][3] = joke
        else: d[0].append(joke)
        nx += 1
if errors:
    print("\n".join(errors)); print("エラー %d 件（書き出していません）" % len(errors)); sys.exit(1)
data = {w: out[w] for w in order if w in out}
with open(os.path.join(here, "..", "eiken-p2-cloze.js") if "--check" not in sys.argv else os.devnull, "w", encoding="utf8") as fo:
    fo.write("// 英検準2級 空所テストのデータ（eiken-p2-src/build_cloze.py が cloze-NN.txt から作ります。直接書きかえないでください）\n")
    fo.write("window.EIKEN_P2_CLOZE = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("空所テスト: %d / %d 語（くわしい理由と皮肉: %d / %d）" % (len(data), len(order), nx, 3 * len(data)))
