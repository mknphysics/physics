# 英検準2級：カードの裏の解説（準1級と同じ形のファイル）を読むところ。build.py から使う。
#   more/ex2-NN.txt  例文2       単語|英文（見出し語を *…* ではさむ）|日本語訳           （Duo・Yoshi の面白い例文。訳はデュオ・ヨッシー）
#   more/use-NN.txt  使われる場面 単語|かたさ1〜5|会話・日常の文章・新聞ニュース・論文専門書の ◎○△ 4つ|ひとこと
#   more/sx-NN.txt   場面の例文  単語|場面（会・日・新・論）|英文（*…*）|日本語訳         （1語に2〜4つ。Duo・Yoshi は出さない）
#   more/syn-NN.txt  英語での説明 単語|=|英語での説明  と  類義語 単語|類義語|ちがい|例文（*類義語*）|訳
#   more/mex-NN.txt  意味ごとの例文 単語|=|例文1の意味の番号|例文2の意味の番号  と  単語|意味の番号|英文|訳
#   NN は order.json の並び（覚えておいた方がいい順）で 50 語ずつ。python3 more.py syn 3 で 3 番目の 50 語を出す。
#   書き方のくわしい決まりは準1級（../eiken-pre1-src/build.py）と同じ。
import glob, os, re

SX_ABBR = r"GPS|UFO|DNA|RNA|SNS|CEO|NASA|WHO|GDP|PDF|ATM|NGO|NPO|HIV|USB|FBI|BBC|PCR|IOC|IMF|WTO|OECD|NATO|PTSD|LED|DVD|URL|WiFi|Wi-Fi|kcal|CPR|ICU|MRI|EU|UN|AI|IT|PC|TV|CD|OK"
SX_FORMS = set()   # (見出し語, 例文の中の形)：*…* の中が見出し語の頭3文字とちがってもよい形（不規則な活用など）
SCENE = "会日新論"


MORE = os.environ.get("MORE")  # MORE=04,05,06 のとき、その番号のファイルだけ読む（自分の分だけ確かめる）


def mine(f):
    if not MORE: return True
    m = re.search(r"-(\d+)\.txt$", f)
    return bool(m) and "%02d" % int(m.group(1)) in ["%02d" % int(x) for x in MORE.split(",")]


def lines(here, pat):
    for f in sorted(glob.glob(os.path.join(here, "more", pat))):
        if not mine(f): continue
        for n, line in enumerate(open(f, encoding="utf8"), 1):
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#"): continue
            yield "%s:%d" % (os.path.basename(f), n), [x.strip() for x in line.split("|")]


def head_ok(w, got, extra=()):
    a = re.sub(r"[^a-z]", "", w.lower())[:3]; b = re.sub(r"[^a-z]", "", got.lower())[:3]
    import build_irr
    return a == b or (w, got.lower()) in SX_FORMS or w in extra or got.lower() in build_irr.IRR


def load(here, ents, errors):
    """ents = {単語: (品詞, 意味)}。返り値 = (ex2, uses, sxs, syns, mex)。それぞれ {単語: データ}"""
    E = lambda where, msg: errors.append(where + " " + msg)
    ex2, uses, sxs, syns, mex_map, mex_new = {}, {}, {}, {}, {}, {}
    for where, p in lines(here, "ex2-*.txt"):
        if len(p) != 3 or not all(p): E(where, "例文2の行は 単語|英文|訳: " + "|".join(p)[:40]); continue
        w, en, ja = p
        if w not in ents: E(where, "単語データにない単語: " + w); continue
        if w in ex2: E(where, "例文2が2回: " + w)
        m = re.findall(r"\*([^*]+)\*", en)
        if len(m) != 1 or en.count("*") != 2: E(where, "例文2の *…* が1か所ではありません: " + w)
        elif not head_ok(w, m[0]): E(where, "例文2の *…* が見出し語とちがうかも: " + w + " / " + m[0])
        if re.search(r"[^\x20-\x7e]", en): E(where, "例文2の英文に使えない文字: " + w)
        if re.search(r"[A-Za-z]{3,}", re.sub(SX_ABBR, "", ja)): E(where, "例文2の訳に英語が残っている: " + w)
        if re.search(r"Yoshida|ヨシダ|吉田", en + ja): E(where, "Yoshi / ヨッシー と書く: " + w)
        if re.search(r"Duo|Yoshi", en) and re.search(r"\b(he|him|his|himself|she|her|hers|herself)\b", en, re.I): E(where, "デュオとヨッシーに he / she を使わない: " + w)
        ex2[w] = [en, ja]
    for where, p in lines(here, "use-*.txt"):
        if len(p) != 4: E(where, "使われる場面の行は 単語|かたさ|◎○△4つ|ひとこと: " + "|".join(p)[:40]); continue
        w, fm, lv, note = p
        if w not in ents: E(where, "単語データにない単語: " + w); continue
        if w in uses: E(where, "使われる場面が2回: " + w)
        if len(fm) != 1 or fm not in "12345": E(where, "かたさは 1〜5: " + w)
        if not re.fullmatch(r"[◎○△]{4}", lv): E(where, "場面は ◎○△ を4つ: " + w)
        if not note: E(where, "ひとことがない: " + w)
        uses[w] = [int(fm) if fm.isdigit() else 3, lv, note]
    for where, p in lines(here, "sx-*.txt"):
        if len(p) != 4 or not all(p): E(where, "場面の例文の行は 単語|場面|英文|訳: " + "|".join(p)[:40]); continue
        w, sc, en, ja = p
        if w not in ents: E(where, "単語データにない単語: " + w); continue
        if len(sc) != 1 or sc not in SCENE: E(where, "場面は 会・日・新・論 のどれか: " + w); continue
        lv = uses[w][1] if w in uses else ""
        if lv and lv != "△△△△" and lv[SCENE.index(sc)] == "△": E(where, "あまり見ない場面（△）の例文になっています: " + w + " / " + sc)
        m = re.findall(r"\*([^*]+)\*", en)
        if len(m) != 1 or en.count("*") != 2: E(where, "場面の例文の *…* が1か所ではありません: " + w)
        elif not head_ok(w, m[0]): E(where, "場面の例文の *…* が見出し語とちがうかも: " + w + " / " + m[0])
        if re.search(r"[^\x20-\x7e]", en): E(where, "場面の例文の英文に使えない文字: " + w)
        if re.search(r"[A-Za-z]{3,}", re.sub(SX_ABBR, "", ja)): E(where, "場面の例文の訳に英語が残っている: " + w)
        if re.search(r"Duo|Yoshi|デュオ|ヨッシー", en + ja): E(where, "場面の例文にデュオ・ヨッシーは出さない: " + w)
        if en.count(" / ") != ja.count(" / "): E(where, "会話の区切り（ / ）の数が英文と訳でちがう: " + w)
        sxs.setdefault(w, []).append([SCENE.index(sc), en, ja])
    for w in sxs:
        if not 2 <= len(sxs[w]) <= 4: errors.append("場面の例文は1語に2〜4つ: %s（%d）" % (w, len(sxs[w])))
        if w not in uses: errors.append("場面の例文があるのに、使われる場面（use）がない: " + w)
    for where, p in lines(here, "syn-*.txt"):
        if len(p) not in (3, 5) or not all(p): E(where, "項目が3つか5つではありません: " + "|".join(p)[:40]); continue
        w, k, t = p[:3]
        if w not in ents: E(where, "単語データにない単語: " + w); continue
        d = syns.setdefault(w, ["", []])
        if k == "=":
            if len(p) != 3: E(where, "英語での説明の行は項目3つ: " + w)
            if d[0]: E(where, "英語での説明が2つあります: " + w)
            if re.search(r"[^ -~’‘“”—–é]", t): E(where, "英語での説明に英語でない文字があります: " + w)
            if re.search(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])", t, re.I): E(where, "英語での説明に見出し語そのものが入っています: " + w)
            if not 2 <= len(t.split()) <= 45: E(where, "英語での説明の長さ（2〜45語）: " + w)
            d[0] = t
            continue
        if len(p) != 5: E(where, "類義語の行は 単語|類義語|ちがい|例文|訳: " + w + " / " + k); continue
        ex, ja = p[3], p[4]
        if not re.fullmatch(r"[A-Za-z][A-Za-z' -]*", k): E(where, "類義語は英語で: " + w + " / " + k)
        if k.lower() == w.lower(): E(where, "類義語が見出し語と同じ: " + w)
        if k.lower() in [x[0].lower() for x in d[1]]: E(where, "同じ類義語が2回: " + w + " / " + k)
        if not re.search(r"[ぁ-んァ-ヶ一-龥]", t): E(where, "ちがいの説明は日本語で: " + w + " / " + k)
        if len(t) > 110: E(where, "ちがいの説明が長い（110字まで）: %s / %s（%d字）" % (w, k, len(t)))
        if re.search(r"Duo|Yoshi|デュオ|ヨッシー", t): E(where, "ちがいの説明にデュオ・ヨッシーは出さない: " + w)
        if re.search(r"[^ -~]", ex): E(where, "類義語の例文に英語でない文字があります: " + w + " / " + k)
        m = re.findall(r"\*([^*]+)\*", ex)
        if len(m) != 1 or ex.count("*") != 2: E(where, "類義語の例文の *…* が1か所ではありません: " + w + " / " + k)
        elif not any(a[:1].lower() == b[:1].lower() for a in re.findall(r"[A-Za-z]+", k) for b in re.findall(r"[A-Za-z]+", m[0])): E(where, "*…* の中が類義語と合いません: " + w + " / " + k + " / " + m[0])
        if len(ex) > 120: E(where, "類義語の例文が長い（120字まで）: " + w + " / " + k)
        if not re.search(r"[ぁ-んァ-ヶ一-龥]", ja): E(where, "例文の訳は日本語で: " + w + " / " + k)
        if len(ja) > 70: E(where, "例文の訳が長い（70字まで）: " + w + " / " + k)
        if re.search(r"Yoshida|吉田", ex + ja): E(where, "Yoshi / ヨッシー と書く: " + w + " / " + k)
        if re.search(r"Duo|Yoshi", ex) and re.search(r"\b(he|him|his|himself|she|her|hers|herself)\b", ex, re.I): E(where, "デュオとヨッシーに he / she を使わない: " + w + " / " + k)
        d[1].append([k, t, ex, ja])
    for w in syns:
        if not syns[w][0]: errors.append("英語での説明がありません: " + w)
        if len(syns[w][1]) > 5: errors.append("類義語は5個まで: %s（%d）" % (w, len(syns[w][1])))
    for where, p in lines(here, "mex-*.txt"):
        if len(p) != 4 or not all(p): E(where, "項目が4つではありません: " + "|".join(p)[:40]); continue
        w = p[0]
        if w not in ents: E(where, "単語データにない単語: " + w); continue
        nm = len(ents[w][1].split("；"))
        if p[1] == "=":
            if w in mex_map: E(where, "= の行が2回: " + w)
            if not (p[2].isdigit() and p[3].isdigit() and 1 <= int(p[2]) <= nm and 1 <= int(p[3]) <= nm): E(where, "意味の番号がおかしい: " + "|".join(p)[:40]); continue
            mex_map[w] = [int(p[2]), int(p[3])]; continue
        k, en, ja = p[1], p[2], p[3]
        if not (k.isdigit() and 1 <= int(k) <= nm): E(where, "意味の番号がおかしい: " + "|".join(p)[:40]); continue
        m = re.findall(r"\*([^*]+)\*", en)
        if len(m) != 1 or en.count("*") != 2: E(where, "*…* が1か所ではありません: " + w)
        elif not head_ok(w, m[0]): E(where, "*…* が見出し語とちがうかも: " + w + " / " + m[0])
        if re.search(r"[^\x20-\x7e]", en): E(where, "英文に使えない文字: " + w)
        if len(en) > 140: E(where, "英文が長すぎます（140字まで）: " + w)
        if len(ja) > 80: E(where, "訳が長すぎます（80字まで）: " + w)
        if re.search(r"[A-Za-z]{3,}", re.sub(SX_ABBR, "", ja)): E(where, "訳に英語が残っている: " + w)
        if re.search(r"Duo|Yoshi", en) and re.search(r"\b(he|him|his|himself|she|her|hers|herself)\b", en, re.I): E(where, "デュオとヨッシーに he / she を使わない: " + w)
        mex_new.setdefault(w, []).append([int(k), en, ja])
    mex = {}
    for w in set(mex_map) | set(mex_new):
        nm = len(ents[w][1].split("；"))
        a = mex_map.get(w, [1, 1]); new = sorted(mex_new.get(w, []), key=lambda x: x[0])
        miss = [k for k in range(1, nm + 1) if k not in set(a) | set(x[0] for x in new)]
        if miss: errors.append("例文のない意味があります: %s %s" % (w, miss))
        if nm < 2: errors.append("意味が1つの単語に mex があります: " + w)
        mex[w] = [a, new]
    return ex2, uses, sxs, syns, mex


def load_tg(here, ents, errors):
    """つながり（more/tg-NN.txt）と、書かない語（more/tgskip.txt）。返り値 = ({単語: [語源の文, [[番号, 名前：説明], …], まとめ]}, set(書かない語))
    1行 = 単語|語源ともとの意味|意味1の名前：説明|意味2の名前：説明|…|>まとめ（2つを1つにまとめるときは「2・3:…」）"""
    tgs = {}
    for where, parts in lines(here, "tg-*.txt"):
        w = parts[0]
        if w not in ents: errors.append(where + " 単語データにない単語: " + w); continue
        if w in tgs: errors.append(where + " 2回出てくる単語: " + w)
        if len(parts) < 3 or not all(parts): errors.append(where + " 項目が足りません: " + "|".join(parts)[:40]); continue
        nm = len(ents[w][1].split("；")); items = []; k = 1; seen = []; summ = ""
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
    skip = set()
    for where, p in lines(here, "tgskip*.txt"):
        w = p[0]
        if w not in ents: errors.append(where + " 単語データにない単語: " + w)
        elif w in tgs: errors.append(where + " つながりもある単語: " + w)
        skip.add(w)
    return tgs, skip
