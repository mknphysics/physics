#!/usr/bin/env python3
# 英検準2級 単語データを作るスクリプト（使い方： python3 build.py）
#   pNNN.txt（本のページごと。1ページに見出し語10語、p.010〜200）を全部読んで ../eiken-p2-data.js を書き出します。
#   1級（../eiken-1-src/build.py）と同じ形。ちがうのは並び順（本のページの小さい順）と Level の分け方だけ。
#   1語の書き方（行の頭の1文字で種類を決める。空行と # で始まる行は読まない）
#     @単語|品詞|意味；意味；意味          品詞は v n adj adv prep conj pron（2つ以上は v/n）。意味はよく使う順に3つまで
#     e|例文（見出し語を *…* ではさむ）|日本語訳     1つ目の例文（音声あり）。登場人物は Yoshi（訳はヨッシー）と Duo（デュオ）
#     f|例文|日本語訳                    2つ目の例文（なくてもよい）
#     c|組み合わせ=訳；組み合わせ=訳      よく使う組み合わせ 2〜3個
#     o|語源                             90字まで
#     p|アメリカ英語の発音記号[|イギリス英語の発音記号]   書き方は準1級と同じ（強く読む母音の前に ' 、第2アクセントに `）
#     d|英語での説明                     英英辞典ふう。自分のことばで（なくてもよい）
#     r|関連語|種類|品詞|意味|ひとこと     種類は 派（派生語）・類（類義語）・反（反意語）・関（関連語）。ひとことは空でもよい
#   索引で「うすい数字」だった語（heads.json の rel）は、そのページのどれかの見出し語の r 行に必ず入れる
#   カードの裏の解説（例文2・使われる場面・場面の例文・英語での説明と類義語・意味ごとの例文）は more/ のファイル（extras.py を見てください）
#   python3 build.py --check で、ファイルを書き出さずにまちがいだけ調べる
import json, re, glob, os, sys, unicodedata
here = os.path.dirname(os.path.abspath(__file__))
heads = json.load(open(os.path.join(here, "heads.json"), encoding="utf8"))
# ゲームの並び順は本のページの小さい順（同じページの中はよく使う語から。make_order.py が作る order.json）
order = json.load(open(os.path.join(here, "order.json"), encoding="utf8"))["order"] if os.path.exists(os.path.join(here, "order.json")) else [w for w, _ in heads["main"]] + [w for w, _ in heads["theme"]]
assert sorted(order) == sorted([w for w, _ in heads["main"]] + [w for w, _ in heads["theme"]])
page_of = {w: p for w, p in heads["main"] + heads["theme"]}
POS = {"v", "n", "adj", "adv", "prep", "conj", "pron", "aux"}
IPA_V, IPA_C = "ɑæɔaeɪoʊəʌiuɜɒ", "bdfɡhjklmnŋprsʃtθðvwzʒ"
JA_OK = r"GPS|UFO|DNA|SNS|CEO|NASA|WHO|GDP|PDF|ATM|NGO|NPO|HIV|USB|IT|AI|PC|TV|CD|DVD|LED|kcal|Wi-Fi|WiFi|OK"
entries, errors, relseen = {}, [], {}
def err(where, msg): errors.append(where + " " + msg)
def ipa_form(t):
    out, i = "", 0
    while i < len(t):
        ch = t[i]
        if ch in "'`" and i + 1 < len(t): out += t[i + 1] + ("́" if ch == "'" else "̀"); i += 2
        else: out += ch; i += 1
    return unicodedata.normalize("NFC", out)
def check_ipa(where, w, t):
    t = t.replace("g", "ɡ")   # ふつうの g は発音記号の ɡ に直す
    t = t.replace("ˈ", "'").replace("ˌ", "`")   # 辞書式の強勢記号も使えるようにする
    t = re.sub(r"(['`])([" + IPA_C + r"]+)", lambda m: m.group(2) + m.group(1), t)   # 子音の前に書いた ' ` を母音のすぐ前へ動かす
    for x in t.split(";"):
        ps, fm = x.split(":") if ":" in x else ("", x)
        if re.search("[^" + IPA_V + IPA_C + "ː'` ]", fm): err(where, "発音記号に使えない文字: " + w + " / " + fm)
        if re.search("['`](?![" + IPA_V + "])", fm): err(where, "' と ` は母音のすぐ前に: " + w + " / " + fm)
        if fm.count("'") > 1: err(where, "強く読むところ（'）が2つ: " + w + " / " + fm)
    return ";".join((x.split(":")[0] + ":" + ipa_form(x.split(":")[1])) if ":" in x else ipa_form(x) for x in t.split(";"))
# 不規則な活用（*…* の中が見出し語の頭3文字とちがってもよい形）
from build_irr import IRR
def check_ex(where, w, en, ja, label):
    if len(re.findall(r"\*[^*]+\*", en)) != 1 or en.count("*") != 2: err(where, label + "の *…* が1か所ではありません: " + w)
    m = re.search(r"\*([^*]+)\*", en)
    stem = re.sub(r"[^a-z]", "", w.lower())[:3]
    if m and re.sub(r"[^a-z]", "", m.group(1).lower())[:3] != stem and m.group(1).lower() not in IRR: err(where, label + "の *…* が見出し語とちがうかも: " + w + " / " + m.group(1))
    if re.search(r"[^\x20-\x7e’‘“”—–é]", en): err(where, label + "の英文に使えない文字: " + w)
    if not ja or re.search(r"[A-Za-z]{3,}", re.sub(JA_OK, "", ja)): err(where, label + "の訳がないか、英語が残っている: " + w)
    if re.search(r"Yoshida|ヨシダ|吉田", en + ja): err(where, "Yoshi / ヨッシー と書く: " + w)
    if re.search(r"Duo|Yoshi", en) and re.search(r"\b(he|him|his|himself|she|her|hers|herself)\b", en, re.I): err(where, "デュオとヨッシーに he / she を使わない（名前で書く）: " + w)
# ONLY=020-046（,で区切って複数も可）のように書くと、そのページのファイルだけを読んで調べる（手分けして書くとき用。python3 build.py --check といっしょに。--write をつけると、そのページだけで eiken-p2-data.js を書き出す＝書きかけのページを公開しない）
ONLY = os.environ.get("ONLY")
STRICT = os.environ.get("STRICT")   # STRICT=1 で、意味の数だけ例文があるかも調べる
def _only(f):
    if not ONLY: return True
    p = int(os.path.basename(f)[1:4])
    for r in ONLY.split(","):
        a, b = (r.split("-") + [r])[:2]
        if int(a) <= p <= int(b): return True
    return False
for f in sorted(x for x in glob.glob(os.path.join(here, "p[0-9][0-9][0-9].txt")) if _only(x)):
    pg = int(os.path.basename(f)[1:4]); cur = None
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        if line.startswith("@"):
            parts = [x.strip() for x in line[1:].split("|")]
            if len(parts) != 3: err(where, "@ の行は 単語|品詞|意味: " + line[:40]); cur = None; continue
            w, pos, mean = parts
            if w not in page_of: err(where, "見出し語リストにない単語: " + w); cur = None; continue
            if page_of[w] != pg: err(where, "%s は p.%03d の見出し語です" % (w, page_of[w]))
            if w in entries: err(where, "2回出てくる単語: " + w)
            if not set(pos.split("/")) <= POS: err(where, "品詞がおかしい: " + w + " / " + pos)
            ms = mean.split("；")
            if not all(ms) or len(ms) > 3: err(where, "意味は1〜3つ（；区切り）: " + w)
            if any(re.search(r"[A-Za-z]{3,}", re.sub(r"（[^（）]*）", "", x)) for x in ms): err(where, "意味に英語が残っている: " + w)
            cur = entries[w] = {"w": w, "pos": pos, "mean": mean, "ex": None, "ex2": ["", ""], "col": "", "ety": "", "ipa": "", "def": "", "rel": [], "mx": []}
            continue
        if cur is None: err(where, "@ の行より前に書かれています"); continue
        k, rest = line[0], line[2:] if line[1:2] == "|" else None
        if rest is None: err(where, "行の頭は「1文字|」: " + line[:30]); continue
        parts = [x.strip() for x in rest.split("|")]
        w = cur["w"]
        if k in "ef":
            if len(parts) != 2: err(where, "例文の行は 英文|訳: " + w); continue
            check_ex(where, w, parts[0], parts[1], "例文" if k == "e" else "例文2")
            if k == "e": cur["ex"] = parts
            else: cur["ex2"] = parts
        elif k == "m":   # m|意味の番号|例文|訳：3つ目からの意味の例文（光さん 2026-12-05「意味の数だけ例文を」。① は e、② は f）
            if len(parts) != 3 or not parts[0].isdigit(): err(where, "m の行は 意味の番号|英文|訳: " + w); continue
            n = int(parts[0])
            if not 3 <= n <= len(cur["mean"].split("；")): err(where, "m の意味の番号がおかしい: " + w)
            check_ex(where, w, parts[1], parts[2], "意味%dの例文" % n)
            cur["mx"].append([n, parts[1], parts[2]])
        elif k == "c":
            for item in rest.split("；"):
                if item.count("=") != 1 or not all(x.strip() for x in item.split("=")): err(where, "「英語=訳」の形ではありません: " + item)
                elif re.search(r"[A-Za-z]{3,}", re.sub(JA_OK, "", item.split("=")[1])): err(where, "組み合わせの訳に英語が残っている: " + item)
            if not 2 <= len(rest.split("；")) <= 3: err(where, "組み合わせは2〜3個: " + w)
            cur["col"] = rest.strip()
        elif k == "o":
            if len(rest) > 90: err(where, "語源が長すぎます（90字まで）: " + w)
            cur["ety"] = rest.strip()
        elif k == "p":
            if len(parts) not in (1, 2) or not all(parts): err(where, "発音の行は 米[|英]: " + w); continue
            us = check_ipa(where, w, parts[0]); uk = check_ipa(where, w, parts[1]) if len(parts) == 2 else ""
            cur["ipa"] = us + ("|" + uk if uk and uk != us else "")
        elif k == "d":
            if re.search(r"[^ -~’‘“”—–é]", rest): err(where, "英語での説明に英語でない文字: " + w)
            if re.search(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])", rest, re.I): err(where, "英語での説明に見出し語そのものが入っています: " + w)
            cur["def"] = rest.strip()
        elif k == "r":
            if len(parts) != 5: err(where, "r の行は 関連語|種類|品詞|意味|ひとこと（ひとことは空でもよい）: " + rest[:40]); continue
            rw, kind, rpos, rmean, note = parts
            if kind not in ("派", "類", "反", "関"): err(where, "種類は 派・類・反・関: " + rw)
            if rpos and not set(rpos.split("/")) <= POS: err(where, "関連語の品詞がおかしい: " + rw)
            if not rmean or re.search(r"[A-Za-z]{3,}", re.sub(r"（[^（）]*）", "", rmean)): err(where, "関連語の意味がないか、英語が残っている: " + rw)
            if len(note) > 90: err(where, "ひとことは90字まで: " + rw)
            if rw in [x[0] for x in cur["rel"]]: err(where, "同じ関連語が2回: " + w + " / " + rw)
            cur["rel"].append([rw, kind, rpos, rmean, note])
            relseen.setdefault(pg, []).append(rw)
        else: err(where, "行の頭の文字がおかしい（@ e f m c o p d r）: " + line[:30])
# 書いた語のチェック
pages_done = set()
for w, e in entries.items():
    if not e["ex"]: errors.append("例文（e）がない: " + w)
    if not e["col"]: errors.append("組み合わせ（c）がない: " + w)
    if not e["ety"]: errors.append("語源（o）がない: " + w)
    if not e["ipa"]: errors.append("発音（p）がない: " + w)
    pages_done.add(page_of[w])
# ページの見出し語を全部書いたら、そのページのうすい数字の語が全部どこかに入っているか確かめる
for pg in sorted(pages_done):
    allw = [w for w, p in heads["main"] + heads["theme"] if p == pg]
    if any(w not in entries for w in allw): continue
    need = heads["rel"].get("%03d" % pg, [])
    got = relseen.get(pg, [])
    miss = [x for x in need if x not in got]
    if miss: errors.append("p.%03d のうすい数字の語が入っていません: %s" % (pg, ", ".join(miss)))
import extras
X_EX2, X_USE, X_SX, X_SYN, X_MEX = extras.load(here, {w: (e["pos"], e["mean"]) for w, e in entries.items()}, errors)
X_TG, X_TGSKIP = extras.load_tg(here, {w: (e["pos"], e["mean"]) for w, e in entries.items()}, errors)
for w in X_EX2:
    if w in entries and entries[w]["ex2"][0]: errors.append("例文2が pNNN.txt の f 行と more/ex2 の両方にあります: " + w)
    elif w in entries: entries[w]["ex2"] = X_EX2[w]
# 意味ごとの例文：① = e、② = f、③〜 = m の行（more/mex に書いた語はそちらを使う）
for w, e in entries.items():
    nm = len(e["mean"].split("；"))
    if w in X_MEX or nm < 2: continue
    if e["mx"] or e["ex2"][0]: X_MEX[w] = [[1, 2 if e["ex2"][0] else 1], sorted(e["mx"])]
    if nm >= 2 and not e["ex2"][0]: errors.append("意味②の例文（f）がない: " + w) if STRICT else None
    if nm >= 3 and not any(x[0] == 3 for x in e["mx"]): errors.append("意味③の例文（m|3）がない: " + w) if STRICT else None
for w in X_SYN:
    if w in entries and entries[w]["def"]: errors.append("英語での説明が pNNN.txt の d 行と more/syn の両方にあります: " + w)
if errors:
    print("\n".join(errors)); sys.exit(1)
def row(e):
    pic = 1 if os.path.exists(os.path.join(here, "..", "img", "p2", e["w"] + ".svg")) else 0
    w = e["w"]
    syn = X_SYN.get(w) or ([e["def"], []] if e["def"] else "")
    return [w, e["pos"], e["mean"], e["ex"][0], e["ex"][1], e["col"], e["ety"], pic, e["ex2"][0], e["ex2"][1], X_USE.get(w, ""), X_SX.get(w, ""), syn, e["ipa"], X_MEX.get(w, ""), e["rel"], X_TG.get(w, "")]
done = [row(entries[w]) for w in order if w in entries]
out = "// 英検準2級 単語データ（english/eiken-p2-src/build.py が自動で作るファイル。直接書きかえないでください）\n"
out += "// 形は準1級（eiken-pre1-data.js）と同じ。16番目は 派生語・類義語・反意語 [[単語, 種類 派/類/反/関, 品詞, 意味, ひとこと], …]、17番目は つながり（[語源の文, [[番号, 名前：説明], …], まとめ] か 空）\n"
# Level の分け方：本文 p.010〜200 の見出し語 960 語を Level 1〜6（1 Level = にわとり小屋8つ = 160語、1つの小屋 = 20語）
MAIN_LV = 6
n_main = len(heads["main"]); LV = []
for i in range(MAIN_LV): LV.append(["", "", n_main * (i + 1) // MAIN_LV - n_main * i // MAIN_LV, 20])
assert sum(L[2] for L in LV) == len(order)
# まだ書いていない語があるときは、書いた語だけで出す（Level もその数で切る。全部できたら本と同じ 6 Level）
words_done = [w for w in order if w in entries]
if len(words_done) < len(order):
    left, LV2 = len(words_done), []
    for L in LV:
        if left <= 0: break
        LV2.append(L[:2] + [min(L[2], left)] + L[3:]); left -= L[2]
    LV = LV2
out += "window.EIKEN_P2 = " + json.dumps({"words": words_done, "data": done, "ukTts": [], "lv": LV}, ensure_ascii=False, separators=(",", ":")) + ";\n"
if "--check" not in sys.argv and (not ONLY or "--write" in sys.argv): open(os.path.join(here, "..", "eiken-p2-data.js"), "w", encoding="utf8").write(out)
print("OK: %d / %d 語" % (len(done), len(order)))
print("派生語・類義語・反意語: %d 個" % sum(len(e["rel"]) for e in entries.values()))
nm2 = sum(1 for w in entries if len(entries[w]["mean"].split("；")) > 1)
print("例文2: %d 語 / 使われる場面: %d 語 / 場面の例文: %d 語（%d 文）" % (sum(1 for e in entries.values() if e["ex2"][0]), len(X_USE), len(X_SX), sum(len(v) for v in X_SX.values())))
print("英語での説明と類義語: %d 語（類義語 %d 個） / 意味ごとの例文: %d / %d 語（足した例文 %d 文）" % (len(X_SYN), sum(len(v[1]) for v in X_SYN.values()), len(X_MEX), nm2, sum(len(v[1]) for v in X_MEX.values())))
print("つながり: %d 語（書かない語 %d、意味が2つ以上でまだの単語 %d 語）" % (len(X_TG), len(X_TGSKIP), sum(1 for w in entries if w not in X_TG and w not in X_TGSKIP and len(entries[w]["mean"].split("；")) > 1)))
