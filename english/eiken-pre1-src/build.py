#!/usr/bin/env python3
# 英検準1級 単語データを作るスクリプト
#   NN.txt（1行 = 単語|品詞|意味；意味…|例文（見出し語を *…* ではさむ）|日本語訳）を全部読んで
#   ../eiken-pre1-data.js を書き出します。使い方： python3 build.py
#   col-NN.txt（1行 = 単語|よく使う組み合わせ=訳；組み合わせ=訳…）も読んで、各単語の6番目の項目に入れます。
#   ety-NN.txt（1行 = 単語|語源の説明）も読んで、各単語の7番目の項目に入れます（まだ無い単語は空）。
#   use-NN.txt（1行 = 単語|かたさ1〜5|◎○△×4|ひとこと）も読んで、11番目の項目に入れます（まだ無い単語は空）。
#   sx-NN.txt（1行 = 単語|場面 会・日・新・論|英文|日本語訳）も読んで、12番目の項目（場面に合わせた例文）に入れます（まだ無い単語は空）。
#   syn-NN.txt（1行 = 単語|=|英語での説明 か 単語|類義語|ちがいの説明）も読んで、13番目の項目（英語での説明と類義語）に入れます（まだ無い単語は空）。
#   ipa-NN.txt（1行 = 単語|発音記号）も読んで、14番目の項目（発音記号）に入れます。
#   意味は「よく使う順」に ； で区切って書きます（1番目が一番よく使う意味）。
#   mean-NN.txt（1行 = 単語|追加の意味；追加の意味 [|新しい品詞]）も読んで、意味のうしろに足します（合計3つまで）。
import json, re, glob, os, sys, unicodedata
here = os.path.dirname(os.path.abspath(__file__))
heads = json.load(open(os.path.join(here, "heads.json"), encoding="utf8"))
order = [w for w, _ in heads["main"]]
POS = {"v", "n", "adj", "adv", "prep", "conj"}
# 場面の例文：訳に残ってよい略語と、見出し語と形がちがってもよい活用形（(見出し語, 例文の中の形)）
SX_ABBR = r"GPS|UFO|DNA|SNS|CEO|NASA|WHO|GDP|PDF|ATM|NGO|NPO|HIV|USB|FBI|BBC|PCR|IOC|IMF|WTO|OECD|NATO|PTSD|LED|DVD|URL|WiFi|Wi-Fi|kcal"
SX_FORMS = {("sue", "suing")}
entries, errors = {}, []
for f in sorted(glob.glob(os.path.join(here, "[0-9]*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("|")
        where = "%s:%d" % (os.path.basename(f), n)
        if len(parts) != 5:
            errors.append(where + " 項目が5つではありません: " + line[:40]); continue
        w, pos, mean, ex, ja = [p.strip() for p in parts]
        if w not in order: errors.append(where + " 見出し語リストにない単語: " + w)
        if w in entries: errors.append(where + " 2回出てくる単語: " + w)
        if not set(pos.split("/")) <= POS: errors.append(where + " 品詞がおかしい: " + pos)
        if len(re.findall(r"\*[^*]+\*", ex)) != 1: errors.append(where + " 例文の *…* が1か所ではありません: " + w)
        m = re.search(r"\*([^*]+)\*", ex)
        if m and m.group(1).lower()[:3] != w.lower()[:3] and w not in ("overthrow",): errors.append(where + " *…* が見出し語とちがうかも: " + w + " / " + m.group(1))
        if not mean or not ja: errors.append(where + " 意味か訳が空: " + w)
        if re.search(r"[A-Za-z]{3,}", re.sub(r"GPS|UFO|DNA", "", ja)) and w not in (): errors.append(where + " 訳に英語が残っている: " + w)
        entries[w] = [w, pos, mean, ex, ja]
# 意味の追加（mean-NN.txt の 1行 = 単語|追加の意味；追加の意味 [|新しい品詞]）。NN.txt の意味のうしろに足す（よく使う順のまま、合計3つまで）。
#   よく使う意味があるときだけ書く（まれな意味は足さない）。品詞がふえるときは3項目めに「今の品詞/足す品詞」（例 adj/v）を書く
added = {}
for f in sorted(glob.glob(os.path.join(here, "mean-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = [x.strip() for x in line.split("|")]
        if len(parts) not in (2, 3) or not parts[1]: errors.append(where + " 項目が2つか3つではありません: " + line[:40]); continue
        w, more = parts[0], [x.strip() for x in parts[1].split("；")]
        if w not in entries: errors.append(where + " 単語データにない単語: " + w); continue
        if w in added: errors.append(where + " 2回出てくる単語: " + w); continue
        old = entries[w][2].split("；")
        if not all(more): errors.append(where + " 空の意味があります: " + w)
        if len(old) + len(more) > 3: errors.append(where + " 意味が合計3つをこえます: %s（今 %d ＋ 追加 %d）" % (w, len(old), len(more)))
        for x in more:
            if x in old or more.count(x) > 1: errors.append(where + " 同じ意味が2回: " + w + " / " + x)
            if re.search(r"[A-Za-z]{3,}", re.sub(r"（[^（）]*）", "", x)): errors.append(where + " 意味に英語が残っている: " + w + " / " + x)
            if "〜" not in x and "～" in x: errors.append(where + " 「～」は「〜」で書く: " + w)
        if len(parts) == 3:
            np_ = parts[2]
            if not set(np_.split("/")) <= POS or not np_.startswith(entries[w][1] + "/"): errors.append(where + " 新しい品詞は「今の品詞/足す品詞」で書く: " + w + " / " + np_)
            else: entries[w][1] = np_
        entries[w][2] = "；".join(old + more)
        added[w] = len(more)
cols = {}
for f in sorted(glob.glob(os.path.join(here, "col-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = line.split("|")
        if len(parts) != 2: errors.append(where + " 項目が2つではありません: " + line[:40]); continue
        w, c = parts[0].strip(), parts[1].strip()
        if w not in entries: errors.append(where + " 単語データにない単語: " + w)
        if w in cols: errors.append(where + " 2回出てくる単語: " + w)
        for item in c.split("；"):
            if item.count("=") != 1 or not all(x.strip() for x in item.split("=")): errors.append(where + " 「英語=訳」の形ではありません: " + item)
            elif w.lower()[:3] not in item.split("=")[0].lower(): errors.append(where + " 見出し語が入っていないかも: " + w + " / " + item)
            elif re.search(r"[A-Za-z]{3,}", item.split("=")[1]): errors.append(where + " 訳に英語が残っている: " + item)
        cols[w] = c
for w in entries:
    if w not in cols: errors.append("よく使う組み合わせがない単語: " + w)
    else: entries[w].append(cols[w])
etys = {}
for f in sorted(glob.glob(os.path.join(here, "ety-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = line.split("|")
        if len(parts) != 2 or not parts[1].strip(): errors.append(where + " 項目が2つではありません: " + line[:40]); continue
        w, t = parts[0].strip(), parts[1].strip()
        if w not in entries: errors.append(where + " 単語データにない単語: " + w)
        if w in etys: errors.append(where + " 2回出てくる単語: " + w)
        if len(t) > 90: errors.append(where + " 語源が長すぎます（90字まで）: " + w)
        etys[w] = t
noety = [w for w in order if w in entries and w not in etys]
for w in noety: errors.append("語源がない単語: " + w)
for w in entries:
    entries[w].append(etys.get(w, ""))
    # 8番目：イメージ画像（english/img/pre1/単語.svg）があれば 1、なければ 0（draw_img.py で作る）
    entries[w].append(1 if os.path.exists(os.path.join(here, "..", "img", "pre1", w + ".svg")) else 0)
# 9・10番目：2つ目の例文（ex2-NN.txt の 1行 = 単語|英文（見出し語を *…* ではさむ）|日本語訳）。音声なし。まだ無い単語は空
ex2 = {}
for f in sorted(glob.glob(os.path.join(here, "ex2-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = line.split("|")
        if len(parts) != 3 or not parts[1].strip() or not parts[2].strip(): errors.append(where + " 項目が3つではありません: " + line[:40]); continue
        w, en, ja = [x.strip() for x in parts]
        if w not in entries: errors.append(where + " 単語データにない単語: " + w)
        if w in ex2: errors.append(where + " 2回出てくる単語: " + w)
        if len(re.findall(r"\*[^*]+\*", en)) != 1: errors.append(where + " 例文2の *…* が1か所ではありません: " + w)
        m2 = re.search(r"\*([^*]+)\*", en)
        if m2 and m2.group(1).lower()[:3] != w.lower()[:3] and w not in ("overthrow",): errors.append(where + " 例文2の *…* が見出し語とちがうかも: " + w + " / " + m2.group(1))
        if re.search(r"[A-Za-z]{3,}", re.sub(r"GPS|UFO|DNA|SNS|CEO|WiFi|Wi-Fi|kcal", "", ja)): errors.append(where + " 例文2の訳に英語が残っている: " + w)
        ex2[w] = [en, ja]
for w in entries:
    entries[w] += ex2.get(w, ["", ""])
# 11番目：使われる場面（use-NN.txt の 1行 = 単語|かたさ 1〜5|会話・日常の文章・新聞ニュース・論文専門書の ◎○△ 4つ|ひとこと）。まだ無い単語は空
uses = {}
for f in sorted(glob.glob(os.path.join(here, "use-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = [x.strip() for x in line.split("|")]
        if len(parts) != 4: errors.append(where + " 項目が4つではありません: " + line[:40]); continue
        w, fm, lv, note = parts
        if w not in entries: errors.append(where + " 単語データにない単語: " + w)
        if w in uses: errors.append(where + " 2回出てくる単語: " + w)
        if fm not in "12345" or len(fm) != 1: errors.append(where + " かたさは 1〜5: " + w)
        if not re.fullmatch(r"[◎○△]{4}", lv): errors.append(where + " 場面は ◎○△ を4つ: " + w)
        uses[w] = [int(fm) if fm.isdigit() else 3, lv, note]
for w in entries:
    entries[w].append(uses.get(w, ""))
# 12番目：場面に合わせた例文（sx-NN.txt の 1行 = 単語|場面（会・日・新・論 のどれか1字）|英文（見出し語を *…* ではさむ）|日本語訳）。1語に3つくらい。音声なし。まだ無い単語は空
#   デュオとヨッシーは出さない、ふつうの例文。会話のやりとりは「A: … / B: …」のように ／ で区切る（訳も「A：… / B：…」）。その単語をよく見る場面（◎か○）で書く
sxs, SCENE = {}, "会日新論"
for f in sorted(glob.glob(os.path.join(here, "sx-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = [x.strip() for x in line.split("|")]
        if len(parts) != 4 or not all(parts): errors.append(where + " 項目が4つではありません: " + line[:40]); continue
        w, sc, en, ja = parts
        if w not in entries: errors.append(where + " 単語データにない単語: " + w); continue
        if len(sc) != 1 or sc not in SCENE: errors.append(where + " 場面は 会・日・新・論 のどれか: " + w); continue
        lv = uses[w][1] if w in uses else ""
        if lv and lv != "△△△△" and lv[SCENE.index(sc)] == "△": errors.append(where + " あまり見ない場面（△）の例文になっています: " + w + " / " + sc)
        if len(re.findall(r"\*[^*]+\*", en)) != 1: errors.append(where + " 場面の例文の *…* が1か所ではありません: " + w)
        m3 = re.search(r"\*([^*]+)\*", en)
        if m3 and m3.group(1).lower()[:3] != w.lower()[:3] and (w, m3.group(1).lower()) not in SX_FORMS: errors.append(where + " 場面の例文の *…* が見出し語とちがうかも: " + w + " / " + m3.group(1))
        if re.search(r"[A-Za-z]{3,}", re.sub(SX_ABBR, "", ja)): errors.append(where + " 場面の例文の訳に英語が残っている: " + w)
        if re.search(r"Duo|Yoshi|デュオ|ヨッシー", en + ja): errors.append(where + " デュオ・ヨッシーは出さない: " + w)
        if en.count(" / ") != ja.count(" / "): errors.append(where + " 会話の区切り（ / ）の数が英文と訳でちがう: " + w)
        sxs.setdefault(w, []).append([SCENE.index(sc), en, ja])
for w in sxs:
    if not 2 <= len(sxs[w]) <= 4: errors.append("場面の例文は1語に2〜4つ: %s（%d）" % (w, len(sxs[w])))
for w in entries:
    entries[w].append(sxs.get(w, ""))
# 13番目：英語での説明と類義語（syn-NN.txt）。まだ無い単語は空
#   単語|=|英語での説明（英英辞典ふうに、自分のことばでやさしい英語で書く。辞書の文をうつさない。意味が2つあるときは「 / 」で区切る。見出し語そのものは使わない）
#   単語|類義語|見出し語とのちがい（日本語で1〜2文。類義語は0〜5個。無理に入れない）
#   単語|類義語|見出し語とのちがい|その類義語を使った例文（*…* で類義語をかこむ）|例文の訳   ← 例文つきの書き方
#   synex-NN.txt（1行 = 単語|類義語|例文|訳）は、例文なしで書いた類義語に、あとから例文を足すためのファイル
syns = {}
def check_synex(where, w, k, ex, ja):
    if re.search(r"[^ -~]", ex): errors.append(where + " 類義語の例文に英語でない文字があります: " + w + " / " + k)
    m = re.findall(r"\*([^*]+)\*", ex)
    if len(m) != 1 or ex.count("*") != 2: errors.append(where + " 類義語の例文の *…* が1か所ではありません: " + w + " / " + k)
    elif not any(a[:1].lower() == b[:1].lower() for a in re.findall(r"[A-Za-z]+", k) for b in re.findall(r"[A-Za-z]+", m[0])): errors.append(where + " *…* の中が類義語と合いません: " + w + " / " + k + " / " + m[0])
    if len(ex) > 120: errors.append(where + " 類義語の例文が長い（120字まで）: " + w + " / " + k)
    if not re.search(r"[ぁ-んァ-ヶ一-龥]", ja): errors.append(where + " 例文の訳は日本語で: " + w + " / " + k)
    if len(ja) > 70: errors.append(where + " 例文の訳が長い（70字まで）: " + w + " / " + k)
    if "Yoshida" in ex or "吉田" in ja: errors.append(where + " Yoshi / ヨッシー と書く: " + w + " / " + k)
for f in sorted(glob.glob(os.path.join(here, "syn-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = [x.strip() for x in line.split("|")]
        if len(parts) not in (3, 5) or not all(parts): errors.append(where + " 項目が3つか5つではありません: " + line[:40]); continue
        w, k, t = parts[:3]
        if w not in entries: errors.append(where + " 単語データにない単語: " + w); continue
        d = syns.setdefault(w, ["", []])
        if k == "=":
            if len(parts) != 3: errors.append(where + " 英語での説明の行は項目3つ: " + w)
            if d[0]: errors.append(where + " 英語での説明が2つあります: " + w)
            if re.search(r"[^ -~’‘“”—–é]", t): errors.append(where + " 英語での説明に英語でない文字があります: " + w)
            if re.search(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])", t, re.I): errors.append(where + " 英語での説明に見出し語そのものが入っています: " + w)
            if not 2 <= len(t.split()) <= 45: errors.append(where + " 英語での説明の長さ（2〜45語）: " + w)
            d[0] = t
        else:
            if not re.fullmatch(r"[A-Za-z][A-Za-z' -]*", k): errors.append(where + " 類義語は英語で: " + w + " / " + k)
            if k.lower() == w.lower(): errors.append(where + " 類義語が見出し語と同じ: " + w)
            if k.lower() in [x[0].lower() for x in d[1]]: errors.append(where + " 同じ類義語が2回: " + w + " / " + k)
            if not re.search(r"[ぁ-んァ-ヶ一-龥]", t): errors.append(where + " ちがいの説明は日本語で: " + w + " / " + k)
            if len(t) > 110: errors.append(where + " ちがいの説明が長い（110字まで）: " + w + " / " + k + "（%d字）" % len(t))
            if re.search(r"Duo|Yoshi|デュオ|ヨッシー", t): errors.append(where + " デュオ・ヨッシーは出さない: " + w)
            item = [k, t]
            if len(parts) == 5: check_synex(where, w, k, parts[3], parts[4]); item += [parts[3], parts[4]]
            d[1].append(item)
for f in sorted(glob.glob(os.path.join(here, "synex-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = [x.strip() for x in line.split("|")]
        if len(parts) != 4 or not all(parts): errors.append(where + " 項目が4つではありません: " + line[:40]); continue
        w, k, ex, ja = parts
        hit = [x for x in syns.get(w, ["", []])[1] if x[0] == k]
        if not hit: errors.append(where + " その類義語がありません: " + w + " / " + k); continue
        if len(hit[0]) > 2: errors.append(where + " 類義語の例文が2つあります: " + w + " / " + k); continue
        check_synex(where, w, k, ex, ja); hit[0] += [ex, ja]
for w in syns:
    if not syns[w][0]: errors.append("英語での説明がありません: " + w)
    if len(syns[w][1]) > 5: errors.append("類義語は5個まで: %s（%d）" % (w, len(syns[w][1])))
    for x in syns[w][1]:
        if len(x) < 4: errors.append("類義語の例文がありません: %s / %s" % (w, x[0]))
for w in entries:
    entries[w].append(syns.get(w, ""))
# 14番目：発音記号（ipa-NN.txt の 1行 = 単語|発音記号）。アメリカ英語で、日本の辞書に近い書き方
#   強く読む母音のすぐ前に ' 、第2アクセントの母音のすぐ前に ` を書く（ここで á や à の形に直す）。1音節の語には書かない
#   品詞で発音が変わる語は「n:…;v:…」のように書く（n 名詞、v 動詞、adj 形容詞、adv 副詞）
ipas, IPA_V, IPA_C = {}, "ɑæɔaeɪoʊəʌiu", "bdfɡhjklmnŋprsʃtθðvwzʒ"
def ipa_form(t):
    out = ""
    it = iter(range(len(t))); i = 0
    while i < len(t):
        ch = t[i]
        if ch in "'`" and i + 1 < len(t): out += t[i + 1] + ("\u0301" if ch == "'" else "\u0300"); i += 2
        else: out += ch; i += 1
    return unicodedata.normalize("NFC", out)
def read_ipa(pattern, label):
    got = {}
    for f in sorted(glob.glob(os.path.join(here, pattern))):
        for n, line in enumerate(open(f, encoding="utf8"), 1):
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#"): continue
            where = "%s:%d" % (os.path.basename(f), n)
            parts = [x.strip() for x in line.split("|")]
            if len(parts) != 2 or not all(parts): errors.append(where + " 項目が2つではありません: " + line[:40]); continue
            w, t = parts
            if w not in entries: errors.append(where + " 単語データにない単語: " + w); continue
            if w in got: errors.append(where + " 発音記号が2回: " + w)
            forms = []
            for x in t.split(";"):
                ps, fm = x.split(":") if ":" in x else ("", x)
                if ps and ps not in entries[w][1].split("/"): errors.append(where + " 品詞がその単語にない: " + w + " / " + ps)
                if re.search("[^" + IPA_V + IPA_C + "ː'`]", fm): errors.append(where + " 発音記号に使えない文字: " + w + " / " + fm)
                if re.search("['`](?![" + IPA_V + "])", fm): errors.append(where + " ' と ` は母音のすぐ前に: " + w + " / " + fm)
                if fm.count("'") > 1: errors.append(where + " 強く読むところ（'）が2つ: " + w + " / " + fm)
                forms.append((ps + ":" if ps else "") + ipa_form(fm))
            got[w] = ";".join(forms)
    if got:
        for w in entries:
            if w not in got: errors.append(label + "がありません: " + w)
    return got
ipas = read_ipa("ipa-[0-9]*.txt", "発音記号")
# イギリス英語の発音記号（ipauk-NN.txt）。アメリカ英語とちがう語だけ「米|英」の形で入れる（同じ語は米だけ）
ipas_uk = read_ipa("ipauk-[0-9]*.txt", "発音記号（英）")
for w in entries:
    us, uk = ipas.get(w, ""), ipas_uk.get(w, "")
    entries[w].append(us + "|" + uk if us and uk and uk != us else us)
# 15番目：意味ごとの例文（mex-NN.txt）。意味が2つ以上ある単語で、「どの例文がどの意味か」を決めて、まだ例文のない意味に例文を足す
#   単語|=|例文1の意味の番号|例文2の意味の番号        （この行を書かなければ、どちらも 1 番の意味）
#   単語|意味の番号|英文（見出し語を *…* ではさむ）|日本語訳   （足す例文。音声なし）
#   mex に出てきた単語は、のっている意味のすべてに例文がないとエラーになる。入れる形は [[例文1の番号, 例文2の番号], [[番号, 英文, 訳], …]]
mex_map, mex_new, mex_left = {}, {}, 0
for f in sorted(glob.glob(os.path.join(here, "mex-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = [x.strip() for x in line.split("|")]
        if len(parts) != 4 or not all(parts): errors.append(where + " 項目が4つではありません: " + line[:40]); continue
        w = parts[0]
        if w not in entries: errors.append(where + " 単語データにない単語: " + w); continue
        nm = len(entries[w][2].split("；"))
        if parts[1] == "=":
            if w in mex_map: errors.append(where + " = の行が2回: " + w)
            if not (parts[2].isdigit() and parts[3].isdigit() and 1 <= int(parts[2]) <= nm and 1 <= int(parts[3]) <= nm): errors.append(where + " 意味の番号がおかしい: " + line[:40]); continue
            mex_map[w] = [int(parts[2]), int(parts[3])]; continue
        k, en, ja = parts[1], parts[2], parts[3]
        if not (k.isdigit() and 1 <= int(k) <= nm): errors.append(where + " 意味の番号がおかしい: " + line[:40]); continue
        if len(re.findall(r"\*[^*]+\*", en)) != 1: errors.append(where + " *…* が1か所ではありません: " + w)
        m3 = re.search(r"\*([^*]+)\*", en)
        if m3 and m3.group(1).lower()[:3] != w.lower()[:3] and w not in ("overthrow",): errors.append(where + " *…* が見出し語とちがうかも: " + w + " / " + m3.group(1))
        if re.search(r"[^\x20-\x7e]", en): errors.append(where + " 英文に使えない文字: " + w)
        if len(en) > 140: errors.append(where + " 英文が長すぎます（140字まで）: " + w)
        if len(ja) > 80: errors.append(where + " 訳が長すぎます（80字まで）: " + w)
        if re.search(r"[A-Za-z]{3,}", re.sub(r"GPS|UFO|DNA|SNS|CEO|WiFi|Wi-Fi|kcal", "", ja)): errors.append(where + " 訳に英語が残っている: " + w)
        mex_new.setdefault(w, []).append([int(k), en, ja])
for w in entries:
    nm = len(entries[w][2].split("；"))
    if w in mex_map or w in mex_new:
        a = mex_map.get(w, [1, 1]); new = sorted(mex_new.get(w, []), key=lambda x: x[0])
        miss = [k for k in range(1, nm + 1) if k not in set(a) | set(x[0] for x in new)]
        if miss: errors.append("例文のない意味があります: %s %s" % (w, miss))
        if nm < 2: errors.append("意味が1つの単語に mex があります: " + w)
        entries[w].append([a, new])
    else:
        entries[w].append("")
        if nm > 1: mex_left += 1
# 16番目：派生語・類義語・反意語（rel-NN.txt）。1級と同じ形 [[関連語, 派/類/反/関, 品詞, 意味, ひとこと], …]
#   単語|関連語|種類（派・類・反・関）|品詞（n v adj adv を / でつなぐ）|意味|ひとこと（空でもよい）
rels = {}
for f in sorted(glob.glob(os.path.join(here, "rel-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = [x.strip() for x in line.split("|")]
        if len(parts) != 6: errors.append(where + " 項目が6つではありません: " + line[:40]); continue
        w, rw, kind, rpos, rmean, note = parts
        if w not in entries: errors.append(where + " 単語データにない単語: " + w); continue
        if kind not in ("派", "類", "反", "関"): errors.append(where + " 種類は 派・類・反・関: " + rw)
        if rpos and not set(rpos.split("/")) <= {"n", "v", "adj", "adv", "prep", "conj"}: errors.append(where + " 関連語の品詞がおかしい: " + rw)
        if not rmean: errors.append(where + " 関連語の意味がない: " + rw)
        if rw in [x[0] for x in rels.get(w, [])]: errors.append(where + " 同じ関連語が2回: " + w + " / " + rw)
        rels.setdefault(w, []).append([rw, kind, rpos, rmean, note])
# 17番目：つながり（tg-NN.txt）。意味が2つ以上ある単語の、語源から見た意味のつながり
#   単語|語源ともとの意味|意味1の名前：説明|意味2の名前：説明|…|>まとめ   （意味の数と同じだけ。2つを1行にまとめるときは「2・3:…」と番号を先に書く）
#   入れる形は [語源の文, [[番号の文字, 名前：説明], …], まとめ] か 空
tgs = {}
for f in sorted(glob.glob(os.path.join(here, "tg-*.txt"))):
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"): continue
        where = "%s:%d" % (os.path.basename(f), n)
        parts = [x.strip() for x in line.split("|")]
        w = parts[0]
        if w not in entries: errors.append(where + " 単語データにない単語: " + w); continue
        if w in tgs: errors.append(where + " 2回出てくる単語: " + w)
        if len(parts) < 3 or not all(parts): errors.append(where + " 項目が足りません: " + line[:40]); continue
        nm = len(entries[w][2].split("；")); items = []; k = 1; seen = []; summ = ""
        if parts[-1].startswith(">"): summ = parts.pop()[1:].strip()
        for x in parts[2:]:
            m4 = re.match(r"^(\d+(?:・\d+)*):(.+)$", x)
            nums = [int(a) for a in m4.group(1).split("・")] if m4 else [k]
            if m4: x = m4.group(2).strip()
            if "：" not in x: errors.append(where + " 「意味の名前：説明」の：がありません: " + w)
            items.append(["・".join(str(a) for a in nums), x]); seen += nums; k = nums[-1] + 1
        if sorted(seen) != list(range(1, nm + 1)): errors.append(where + " 意味の番号が意味の数（%d）と合いません: %s" % (nm, w))
        for x in [parts[1], summ] + [i[1] for i in items]:
            if len(x) > 100: errors.append(where + " 1行が長すぎます（100字まで）: " + w)
            if re.search(r"だ。|(です|でした|ました)(。|、|$)|[しきみりいけえれせてねべげ]ます(。|、|$)", re.sub(r"「[^」]*」", "", x)): errors.append(where + " 語尾（だ。／です・ます）: " + w)
        tgs[w] = [parts[1], items, summ]
for w in entries:
    entries[w].append(rels.get(w, ""))
    entries[w].append(tgs.get(w, ""))
tg_skip = set(l.strip() for l in open(os.path.join(here, "tgskip.txt"), encoding="utf8") if l.strip() and not l.startswith("#"))
for w in tg_skip:
    if w not in entries: errors.append("tgskip.txt: 単語データにない単語: " + w)
    if w in tgs: errors.append("tgskip.txt: つながりもある単語: " + w)
tg_left = sum(1 for w in entries if w not in tgs and w not in tg_skip and len(entries[w][2].split("；")) > 1)
if errors:
    print("\n".join(errors)); sys.exit(1)
done = [entries[w] for w in order if w in entries]
out = "// 英検準1級 単語データ（english/eiken-pre1-src/build.py が自動で作るファイル。直接書きかえないでください）\n"
out += "// WORDS：見出し語（学習する順）。DATA：[単語, 品詞, 意味（よく使う順、；区切り）, 例文（*…* が見出し語）, 日本語訳, よく使う組み合わせ（英語=訳、；区切り）, 語源, イメージ画像あり=1, 例文2, 例文2の訳, 使われる場面（[かたさ1〜5, 会話・日常・ニュース・論文の◎○△, ひとこと] か 空）, 場面に合わせた例文（[[場面0〜3, 英文, 訳], …] か 空）, 英語での説明と類義語（[英語での説明, [[類義語, ちがい, 類義語の例文, その訳], …]] か 空。例文はまだ無いこともある）, 発音記号（品詞でちがう語は「n:…;v:…」。イギリス英語でちがう語は「米|英」）]\n"
# イギリス英語の音声ファイルを置かない語（端末の読み上げで読む）
uk_tts = [l.strip() for l in open(os.path.join(here, "uk-device-voice.txt"), encoding="utf8") if l.strip() and not l.startswith("#")]
for w in uk_tts:
    if w not in entries: print("uk-device-voice.txt: 単語リストにない語: " + w); sys.exit(1)
out += "window.EIKEN_PRE1 = " + json.dumps({"words": order, "data": done, "ukTts": uk_tts}, ensure_ascii=False, separators=(",", ":")) + ";\n"
open(os.path.join(here, "..", "eiken-pre1-data.js"), "w", encoding="utf8").write(out)
print("OK: %d / %d 語" % (len(done), len(order)))
print("意味ごとの例文: %d 語（足した例文 %d 文、まだの単語 %d 語）" % (len(set(mex_map) | set(mex_new)), sum(len(v) for v in mex_new.values()), mex_left))
print("語源: %d 語（まだ: %d 語）" % (len(etys), len(noety)))
print("つながり: %d 語（書かない語 %d、意味が2つ以上でまだの単語 %d 語）" % (len(tgs), len(tg_skip), tg_left))
print("例文2: %d 語" % len(ex2))
print("使われる場面: %d 語" % len(uses))
print("場面の例文: %d 語（%d 文）" % (len(sxs), sum(len(v) for v in sxs.values())))
print("発音記号: %d 語（イギリス英語でちがう語: %d 語）" % (len(ipas), sum(1 for w in ipas if ipas_uk.get(w, ipas[w]) != ipas[w])))
print("英語での説明と類義語: %d 語（類義語 %d 個、類義語なし %d 語）" % (len(syns), sum(len(v[1]) for v in syns.values()), sum(1 for v in syns.values() if not v[1])))
print("類義語の例文: %d / %d 個" % (sum(1 for v in syns.values() for x in v[1] if len(x) > 2), sum(len(v[1]) for v in syns.values())))
