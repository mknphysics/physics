#!/usr/bin/env python3
# 英検1級の ゲーム・単語リストのページを、準1級のページ（eiken-pre1-quiz.html / eiken-pre1-list.html）から作るスクリプト
#   準1級のページを直したら、これを動かすと1級のページにも同じ直しが入ります。使い方： python3 make_pages.py
#   1級だけの違い：データのファイル名・保存の名前・画像と音声の場所・題名・Level の数（10）
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
eng = os.path.join(here, "..")
REP = [
    ("eiken-pre1-data.js", "eiken-1-data.js"),
    ("eiken-pre1-cloze.js", "eiken-1-cloze.js"),
    ("eiken-pre1-xref.js", "eiken-1-xref.js"),
    ("eiken-pre1-kyotsu.js", "eiken-1-kyotsu.js"),
    ("eiken-pre1-center.js", "eiken-1-center.js"),
    ("eiken-pre1-todai.js", "eiken-1-todai.js"),
    ("eiken-pre1-quiz.html", "eiken-1-quiz.html"),
    ("eiken-pre1-typing.html", "eiken-1-typing.html"),
    ("eiken-pre1-list.html", "eiken-1-list.html"),
    ("eiken-pre1-src/", "eiken-1-src/"),
    ("window.EIKEN_PRE1_CLOZE", "window.EIKEN_1_CLOZE"),
    ("window.EIKEN_PRE1_KYOTSU", "window.EIKEN_1_KYOTSU"),
    ("window.EIKEN_PRE1_CENTER", "window.EIKEN_1_CENTER"),
    ("window.EIKEN_PRE1_TODAI", "window.EIKEN_1_TODAI"),
    ("window.EIKEN_PRE1 ", "window.EIKEN_1 "),
    ('"eiken-pre1-v1"', '"eiken-1-v1"'),
    ("audio/pre1/", "audio/g1/"),
    (" Pre-1 words", " Grade 1 words"),
    ('img/pre1/', 'img/g1/'),
    ("%E6%BA%961%E7%B4%9A", "1%E7%B4%9A"),
    ("英検準1級", "英検1級"),
    ("Eiken Grade Pre-1", "Eiken Grade 1"),
    ("var LV_N = 6,", "var LV_N = 10,"),
    # 1級だけ：品詞は日本語のときも英語の略（n. v. adj. adv.）で出す（本人 2026-12-05）
    ('v: ["動", "verb"], n: ["名", "noun"]', 'v: ["v.", "verb"], n: ["n.", "noun"]'),
    ('n: ["名", "n."]', 'n: ["n.", "n."]'), ('v: ["動", "v."]', 'v: ["v.", "v."]'),
    ('adj: ["形", "adj."]', 'adj: ["adj.", "adj."]'), ('adv: ["副", "adv."]', 'adv: ["adv.", "adv."]'),
    ('prep: ["前", "prep."]', 'prep: ["prep.", "prep."]'), ('conj: ["接", "conj."]', 'conj: ["conj.", "conj."]'),
    ('pron: ["代", "pron."]', 'pron: ["pron.", "pron."]'),
]

# ---------- 1級だけのテーマ：花畑ではなく「星空」（夜空・ちり → 小さな星 → 明るい星 → 一等星）----------
#   光さん 2026-12-03「1級は星空で」→ A（深い宇宙）を選んで「めちゃくちゃ綺麗なエフェクトに」。
#   絵・名前・動く夜空・一等星の演出は eiken-sky-garden.js。ここでは画面の言葉を置きかえる（しくみは eiken_theme.py、2級のフクロウと同じ）
sys.path.insert(0, eng)
import eiken_theme
SKY_FIX = [
    ('<script src="eiken-pre1-garden.js"></script>', '<script src="eiken-sky-garden.js?v=1"></script>'),
    ("1マスが1語。正解すると 種 → 芽 → つぼみ → 花 と育ちます。", "1つの光が1語。正解すると ちり → 小さな星 → 明るい星 → 一等星。20語ぜんぶ一等星になると星座になります。"),
    ("Words grow seed → sprout → bud → flower as you answer correctly.", "Words shine dust → small star → bright star → first-magnitude star. When all 20 shine, they form a constellation."),
    ("Each square is one word.", "Each light is one word."),
    ('T("この回で " + round.bloom + " 本の花がさきました", round.bloom + " new flower" + (round.bloom > 1 ? "s" : "") + " this round")',
     'T("この回で " + round.bloom + " 個が一等星になりました", round.bloom + " new first-magnitude star" + (round.bloom > 1 ? "s" : "") + " this round")'),
    ('T("この回で " + round.bud + " 本がつぼみになりました（次も正解すると花）", round.bud + " bud" + (round.bud > 1 ? "s" : "") + " this round (one more correct answer makes a flower)")',
     'T("この回で " + round.bud + " 個が明るい星になりました（次も正解すると一等星）", round.bud + " bright star" + (round.bud > 1 ? "s" : "") + " this round (one more correct answer makes a first-magnitude star)")'),
    ('" / " + D.words.length + " 本"', '" / " + D.words.length + " 個"'),
    ('T("花がさいた！", "It bloomed!")', 'G.grow(3, lang === "en")'),
    ('s1 > s0 ? T(G.name(s1) + "に育った", "Grew into a " + G.name(s1, true).toLowerCase()) : T(G.name(s1) + "にもどった", "Back to a " + G.name(s1, true).toLowerCase())',
     's1 > s0 ? G.grow(s1, lang === "en") : G.back(s1, lang === "en")'),
    (" fields are in bloom.", " skies are shining."),
    ("種にもど", "ちりにもど"),
    ("go back to seeds", "go back to dust"),
    ("back into a seed", "back into dust"),
    ('いま花は " + k.m + " 本', 'いま一等星は " + k.m + " 個'),
    ('"Word garden"', '"Word sky"'),
    ("花畑を育てよう", "夜空を光らせよう"),
    ("Keep growing your garden", "Keep lighting up your sky"),
    ("花畑", "夜空"),
]
SKY_EN = {"garden": "sky", "gardens": "skies", "Garden": "Sky", "field": "sky", "fields": "skies", "Field": "Sky", "Fields": "Skies",
          "flower": "star", "flowers": "stars", "Flower": "Star", "Flowers": "Stars"}
def sky_theme(s, name): return eiken_theme.apply(s, name, SKY_FIX, "一等星", SKY_EN)

for src, dst in (("eiken-pre1-quiz.html", "eiken-1-quiz.html"), ("eiken-pre1-list.html", "eiken-1-list.html")):
    s = open(os.path.join(eng, src), encoding="utf8").read()
    for a, b in REP:
        s = s.replace(a, b)
    s = sky_theme(s, dst)
    left = [m for m in re.findall(r"[^\n]{0,40}(?:pre1|PRE1|準1級|Pre-1)[^\n]{0,40}", s) if "eiken-pre1-garden.js" not in m]
    if left: print(dst + " に準1級の名前が残っています:\n  " + "\n  ".join(left)); sys.exit(1)
    open(os.path.join(eng, dst), "w", encoding="utf8").write(s)
    print("OK: " + dst)
