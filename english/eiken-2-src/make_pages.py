#!/usr/bin/env python3
# 英検2級の ゲーム・単語リストのページを、準1級のページ（eiken-pre1-quiz.html / eiken-pre1-list.html）から作るスクリプト
#   準1級のページを直したら、これを動かすと2級のページにも同じ直しが入ります。使い方： python3 make_pages.py
#   2級だけの違い：データのファイル名・保存の名前・画像と音声の場所・題名・Level の数（D.lv で決まる）
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
eng = os.path.join(here, "..")
REP = [
    ("eiken-pre1-data.js", "eiken-2-data.js"),
    ("eiken-pre1-cloze.js", "eiken-2-cloze.js"),
    ("eiken-pre1-kyotsu.js", "eiken-2-kyotsu.js"),
    ("eiken-pre1-quiz.html", "eiken-2-quiz.html"),
    ("eiken-pre1-list.html", "eiken-2-list.html"),
    ("eiken-pre1-src/", "eiken-2-src/"),
    ("window.EIKEN_PRE1_CLOZE", "window.EIKEN_2_CLOZE"),
    ("window.EIKEN_PRE1_KYOTSU", "window.EIKEN_2_KYOTSU"),
    ("window.EIKEN_PRE1 ", "window.EIKEN_2 "),
    ('"eiken-pre1-v1"', '"eiken-2-v1"'),
    ("audio/pre1/", "audio/g2/"),
    (" Pre-1 words", " Grade 2 words"),
    ('img/pre1/', 'img/g2/'),
    ("%E6%BA%961%E7%B4%9A", "2%E7%B4%9A"),
    ("英検準1級", "英検2級"),
    ("Eiken Grade Pre-1", "Eiken Grade 2"),
    ("var LV_N = 6,", "var LV_N = 17,"),
]

# ---------- 2級だけのテーマ：花畑ではなく「フクロウの巣」（森・卵 → ひび → ひな → フクロウ）----------
#   光さん 2026-12-03「2級はふくろうでいい？」。準1級・1級は花畑のまま（1級は星空にする予定）。
#   絵と名前は eiken-owl-garden.js。ここでは画面の言葉を置きかえる。準1級に新しい「花」の言葉が入ったら、下の OWL_* に足す
OWL_FIX = [
    ('<script src="eiken-pre1-garden.js"></script>', '<script src="eiken-owl-garden.js"></script>'),
    ("1マスが1語。正解すると 種 → 芽 → つぼみ → 花 と育ちます。", "1マスが1語。正解すると 卵 → ひび → ひな → フクロウ と育ちます。"),
    ("Words grow seed → sprout → bud → flower as you answer correctly.", "Words grow egg → cracked egg → chick → owl as you answer correctly."),
    ('T("この回で " + round.bloom + " 本の花がさきました", round.bloom + " new flower" + (round.bloom > 1 ? "s" : "") + " this round")',
     'T("この回で " + round.bloom + " 羽がフクロウになりました", round.bloom + " new owl" + (round.bloom > 1 ? "s" : "") + " this round")'),
    ('T("この回で " + round.bud + " 本がつぼみになりました（次も正解すると花）", round.bud + " bud" + (round.bud > 1 ? "s" : "") + " this round (one more correct answer makes a flower)")',
     'T("この回で " + round.bud + " 羽がひなになりました（次も正解するとフクロウ）", round.bud + " chick" + (round.bud > 1 ? "s" : "") + " this round (one more correct answer makes an owl)")'),
    ('" / " + D.words.length + " 本"', '" / " + D.words.length + " 羽"'),
    ('T("花がさいた！", "It bloomed!")', 'G.grow(3, lang === "en")'),
    ('s1 > s0 ? T(G.name(s1) + "に育った", "Grew into a " + G.name(s1, true).toLowerCase()) : T(G.name(s1) + "にもどった", "Back to a " + G.name(s1, true).toLowerCase())',
     's1 > s0 ? G.grow(s1, lang === "en") : G.back(s1, lang === "en")'),
    (" fields are in bloom.", " forests are full of owls."),
    ("種にもど", "卵にもど"),
    ("go back to seeds", "go back to eggs"),
    ("back into a seed", "back into an egg"),
    ('いま花は " + k.m + " 本', 'いまフクロウは " + k.m + " 羽'),
    ("花畑", "森"),
]
OWL_EN = {"garden": "forest", "gardens": "forests", "Garden": "Forest", "field": "forest", "fields": "forests", "Field": "Forest", "Fields": "Forests",
          "flower": "owl", "flowers": "owls", "Flower": "Owl", "Flowers": "Owls"}
def owl_theme(s, name):
    for a, b in OWL_FIX:
        if a not in s and name.endswith("quiz.html"): print("注意: " + name + " に見つからない: " + a[:50])
        s = s.replace(a, b)
    s = re.sub(r"花(?!火|びら)", "フクロウ", s)
    # 英語：" … " の中の文だけ（コードの名前 round.bloom・pooField・EikenGarden などは変えない）
    out = []
    for line in s.split("\n"):
        res, i, q = [], 0, None
        while i < len(line):
            c = line[i]
            if q is None:
                if c in "\"'": q, start = c, i
                elif line.startswith("//", i) and not line[max(0, i - 1)] == ":": res.append(line[i:]); i = len(line); continue
                res.append(c) if q is None else None
            else:
                if c == "\\": i += 2; continue
                if c == q:
                    lit = line[start:i + 1]
                    if q == '"' and " " in lit or (q == '"' and re.search(r"[A-Z]", lit[1:2] or "")):
                        lit = re.sub(r"(?<![\w.\-])(" + "|".join(OWL_EN) + r")(?![\w\-]|\.\w)", lambda m: OWL_EN[m.group(1)], lit)
                        lit = re.sub(r"\b([Aa]) owl", r"\1n owl", lit)
                    res.append(lit); q = None
            i += 1
        if q is not None: res.append(line[start:])
        out.append("".join(res))
    return "\n".join(out)

for src, dst in (("eiken-pre1-quiz.html", "eiken-2-quiz.html"), ("eiken-pre1-list.html", "eiken-2-list.html")):
    s = open(os.path.join(eng, src), encoding="utf8").read()
    for a, b in REP:
        s = s.replace(a, b)
    s = owl_theme(s, dst)
    left = [m for m in re.findall(r"[^\n]{0,40}(?:pre1|PRE1|準1級|Pre-1)[^\n]{0,40}", s) if "eiken-pre1-garden.js" not in m]
    if left: print(dst + " に準1級の名前が残っています:\n  " + "\n  ".join(left)); sys.exit(1)
    open(os.path.join(eng, dst), "w", encoding="utf8").write(s)
    print("OK: " + dst)
