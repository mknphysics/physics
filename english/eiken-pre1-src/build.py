#!/usr/bin/env python3
# 英検準1級 単語データを作るスクリプト
#   NN.txt（1行 = 単語|品詞|意味；意味…|例文（見出し語を *…* ではさむ）|日本語訳）を全部読んで
#   ../eiken-pre1-data.js を書き出します。使い方： python3 build.py
#   col-NN.txt（1行 = 単語|よく使う組み合わせ=訳；組み合わせ=訳…）も読んで、各単語の6番目の項目に入れます。
#   ety-NN.txt（1行 = 単語|語源の説明）も読んで、各単語の7番目の項目に入れます（まだ無い単語は空）。
#   use-NN.txt（1行 = 単語|かたさ1〜5|◎○△×4|ひとこと）も読んで、11番目の項目に入れます（まだ無い単語は空）。
#   意味は「よく使う順」に ； で区切って書きます（1番目が一番よく使う意味）。
import json, re, glob, os, sys
here = os.path.dirname(os.path.abspath(__file__))
heads = json.load(open(os.path.join(here, "heads.json"), encoding="utf8"))
order = [w for w, _ in heads["main"]]
POS = {"v", "n", "adj", "adv", "prep", "conj"}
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
if errors:
    print("\n".join(errors)); sys.exit(1)
done = [entries[w] for w in order if w in entries]
out = "// 英検準1級 単語データ（english/eiken-pre1-src/build.py が自動で作るファイル。直接書きかえないでください）\n"
out += "// WORDS：見出し語（学習する順）。DATA：[単語, 品詞, 意味（よく使う順、；区切り）, 例文（*…* が見出し語）, 日本語訳, よく使う組み合わせ（英語=訳、；区切り）, 語源, イメージ画像あり=1, 例文2, 例文2の訳, 使われる場面（[かたさ1〜5, 会話・日常・ニュース・論文の◎○△, ひとこと] か 空）]\n"
out += "window.EIKEN_PRE1 = " + json.dumps({"words": order, "data": done}, ensure_ascii=False, separators=(",", ":")) + ";\n"
open(os.path.join(here, "..", "eiken-pre1-data.js"), "w", encoding="utf8").write(out)
print("OK: %d / %d 語" % (len(done), len(order)))
print("語源: %d 語（まだ: %d 語）" % (len(etys), len(noety)))
print("例文2: %d 語" % len(ex2))
print("使われる場面: %d 語" % len(uses))
