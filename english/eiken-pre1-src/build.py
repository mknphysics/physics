#!/usr/bin/env python3
# 英検準1級 単語データを作るスクリプト
#   NN.txt（1行 = 単語|品詞|意味；意味…|例文（見出し語を *…* ではさむ）|日本語訳）を全部読んで
#   ../eiken-pre1-data.js を書き出します。使い方： python3 build.py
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
if errors:
    print("\n".join(errors)); sys.exit(1)
done = [entries[w] for w in order if w in entries]
out = "// 英検準1級 単語データ（english/eiken-pre1-src/build.py が自動で作るファイル。直接書きかえないでください）\n"
out += "// WORDS：見出し語（学習する順）。DATA：[単語, 品詞, 意味（；区切り）, 例文（*…* が見出し語）, 日本語訳]\n"
out += "window.EIKEN_PRE1 = " + json.dumps({"words": order, "data": done}, ensure_ascii=False, separators=(",", ":")) + ";\n"
open(os.path.join(here, "..", "eiken-pre1-data.js"), "w", encoding="utf8").write(out)
print("OK: %d / %d 語" % (len(done), len(order)))
