#!/usr/bin/env python3
# 英検準2級の ゲーム・単語リストのページを、準1級のページ（eiken-pre1-quiz.html / eiken-pre1-list.html）から作るスクリプト
#   準1級のページを直したら、これを動かすと準2級のページにも同じ直しが入ります。使い方： python3 make_pages.py
#   準2級だけの違い：データのファイル名・保存の名前・題名・テーマ（にわとり小屋）。共テ・センター・東大のデータは空（本人：入れない）
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
eng = os.path.join(here, "..")
REP = [
    ("eiken-pre1-data.js", "eiken-p2-data.js"),
    ("eiken-pre1-cloze.js", "eiken-p2-cloze.js"),
    ("eiken-pre1-xref.js", "eiken-p2-xref.js"),
    ("eiken-pre1-kyotsu.js", "eiken-p2-kyotsu.js"),
    ("eiken-pre1-center.js", "eiken-p2-center.js"),
    ("eiken-pre1-todai.js", "eiken-p2-todai.js"),
    ("eiken-pre1-quiz.html", "eiken-p2-quiz.html"),
    ("eiken-pre1-list.html", "eiken-p2-list.html"),
    ("eiken-pre1-src/", "eiken-p2-src/"),
    ("window.EIKEN_PRE1_CLOZE", "window.EIKEN_P2_CLOZE"),
    ("window.EIKEN_PRE1_KYOTSU", "window.EIKEN_P2_KYOTSU"),
    ("window.EIKEN_PRE1_CENTER", "window.EIKEN_P2_CENTER"),
    ("window.EIKEN_PRE1_TODAI", "window.EIKEN_P2_TODAI"),
    ("window.EIKEN_PRE1 ", "window.EIKEN_P2 "),
    ('"eiken-pre1-v1"', '"eiken-p2-v1"'),
    ("audio/pre1/", "audio/p2/"),
    (" Pre-1 words", " Pre-2 words"),
    ('img/pre1/', 'img/p2/'),
    ("%E6%BA%961%E7%B4%9A", "%E6%BA%962%E7%B4%9A"),
    ("英検準1級", "英検準2級"),
    ("Eiken Grade Pre-1", "Eiken Grade Pre-2"),
    ("var LV_N = 6,", "var LV_N = 6,"),
]

# ---------- 準2級だけのテーマ：にわとり小屋（卵 → ひび → ひよこ → にわとり）。光さん 2026-12-05 の案 ----------
#   絵と名前は eiken-chick-garden.js。ここでは画面の言葉を置きかえる。準1級に新しい「花」の言葉が入ったら、下に足す
CHICK_FIX = [
    ('<script src="eiken-pre1-garden.js"></script>', '<script src="eiken-chick-garden.js?v=2"></script>'),  # 絵や段階を変えたら ?v= を上げる
    ("1マスが1語。正解すると 種 → 芽 → つぼみ → 花 と育ちます。", "1マスが1語。正解すると 卵 → ひび → ひよこ → にわとり と育ちます。"),
    ("Words grow seed → sprout → bud → flower as you answer correctly.", "Words grow egg → cracked egg → chick → chicken as you answer correctly."),
    ('T("この回で " + round.bloom + " 本の花がさきました", round.bloom + " new flower" + (round.bloom > 1 ? "s" : "") + " this round")',
     'T("この回で " + round.bloom + " 羽がにわとりになりました", round.bloom + " new chicken" + (round.bloom > 1 ? "s" : "") + " this round")'),
    ('T("この回で " + round.bud + " 本がつぼみになりました（次も正解すると花）", round.bud + " bud" + (round.bud > 1 ? "s" : "") + " this round (one more correct answer makes a flower)")',
     'T("この回で " + round.bud + " 羽がひよこになりました（次も正解するとにわとり）", round.bud + " chick" + (round.bud > 1 ? "s" : "") + " this round (one more correct answer makes a chicken)")'),
    ('" / " + D.words.length + " 本"', '" / " + D.words.length + " 羽"'),
    ('T("花がさいた！", "It bloomed!")', 'G.grow(3, lang === "en")'),
    ('s1 > s0 ? T(G.name(s1) + "に育った", "Grew into a " + G.name(s1, true).toLowerCase()) : T(G.name(s1) + "にもどった", "Back to a " + G.name(s1, true).toLowerCase())',
     's1 > s0 ? G.grow(s1, lang === "en") : G.back(s1, lang === "en")'),
    (" fields are in bloom.", " coops are full of chickens."),
    ("種にもど", "卵にもど"),
    ("go back to seeds", "go back to eggs"),
    ("back into a seed", "back into an egg"),
    ('いま花は " + k.m + " 本', 'いまにわとりは " + k.m + " 羽'),
    ("花畑", "小屋"),
    # 準2級は3段階（卵 → ひよこ → にわとり）。2回続けて正解でにわとり＝覚えた（光さん 2026-12-05「成長過程一つ減らしたい」）
    ('1マスが1語。正解すると 卵 → ひび → ひよこ → にわとり と育ちます。', '1マスが1語。正解すると 卵 → ひよこ → にわとり と育ちます。'),
    ('Words grow egg → cracked egg → chick → chicken as you answer correctly.', 'Words grow egg → chick → chicken as you answer correctly.'),
    ('function isMastered(e) { var r = rec(e); return r[0] >= 3 && r[1] === 0; }', 'function isMastered(e) { var r = rec(e); return r[0] >= 2 && r[1] === 0; }'),
    ('T("3回続けて正解すると花になり、花になった単語はもう出ません。", "Three correct answers in a row make a flower, and flowers are not asked again.")', 'T("2回続けて正解するとにわとりになり、にわとりになった単語はもう出ません。", "Two correct answers in a row make a chicken, and chickens are not asked again.")'),
    ('return s === 4 && !n ? "" : "<span>" + G.icon("acknowledge", s)', 'return (s === 4 && !n) || s === 1 ? "" : "<span>" + G.icon("acknowledge", s)'),   # ひび（1）は使わないので数の行に出さない
    # かくし要素：2秒以内の正解は、いっぱつでにわとり（苦手・うんちの単語も。光さん 2026-12-05）。説明には書かない
    ('if (ok && round.t0 && dt <= FAST_BUD) { var fr = rec(e).slice(); if (fr[5] === 2 && !fr[0]) { fr[0] = 2; fr[5] = 0; } else fr[0] = Math.min(fr[0] + 1, 9); W()[e.w] = fr; save(); }', 'if (ok && round.t0 && dt <= FAST_BUD) { var fr = rec(e).slice(); fr[0] = Math.max(fr[0], 2); fr[1] = 0; fr[5] = 0; W()[e.w] = fr; save(); }'),
    ('if (filter === "ok" && !(r[0] >= 3 && r[1] === 0)) return false;', 'if (filter === "ok" && !(r[0] >= 2 && r[1] === 0)) return false;'),
    ('r[0] >= 3 ? \'<span class="st ok">', 'r[0] >= 2 ? \'<span class="st ok">'),
]
CHICK_EN = {"garden": "coop", "gardens": "coops", "Garden": "Coop", "field": "coop", "fields": "coops", "Field": "Coop", "Fields": "Coops",
            "flower": "chicken", "flowers": "chickens", "Flower": "Chicken", "Flowers": "Chickens"}
sys.path.insert(0, eng)
import eiken_theme
def chick_theme(s, name): return eiken_theme.apply(s, name, CHICK_FIX, "にわとり", CHICK_EN)

for src, dst in (("eiken-pre1-quiz.html", "eiken-p2-quiz.html"), ("eiken-pre1-list.html", "eiken-p2-list.html")):
    s = open(os.path.join(eng, src), encoding="utf8").read()
    for a, b in REP:
        s = s.replace(a, b)
    s = chick_theme(s, dst)
    # 準2級だけ：タイピングバトル（eiken-p2-typing.html）へのボタン。光さん 2026-12-06
    TY = """(window.EikenBattle ? '<button type="button" class="btn battleb" id="battle">' + T("対戦", "Battle") + ' <small id="ebhw"></small></button>' : "") + "</div>" +"""
    if dst == "eiken-p2-quiz.html":
        if TY not in s: print("タイピングのボタンを入れる場所が見つかりません"); sys.exit(1)
        s = s.replace(TY, TY.replace(' + "</div>" +', ' + \'<a class="btn battleb" href="eiken-p2-typing.html" style="text-decoration:none">\' + T("タイピングバトル", "Typing battle") + "</a>" + "</div>" +'))
    # 品詞：準2級には 助動詞（aux）があり、前置詞・接続詞・代名詞も多いので、品詞の表に足りないものを足す
    def addpos(m):
        body = m.group(2)
        for k, v in (("prep", '["前", "prep."]'), ("conj", '["接", "conj."]'), ("pron", '["代", "pron."]'), ("aux", '["助", "aux."]')):
            if not re.search(r"\b" + k + r":", body): body = body.rstrip() + ", " + k + ": " + v + " "
        return m.group(1) + body + m.group(3)
    s = re.sub(r"((?:var POS|var P) = \{ ?)((?:v|n): \[[^}]*?)( ?\};)", addpos, s)
    left = [m for m in re.findall(r"[^\n]{0,40}(?:pre1|PRE1|準1級|Pre-1)[^\n]{0,40}", s) if "eiken-pre1-garden.js" not in m]
    if left: print(dst + " に準1級の名前が残っています:\n  " + "\n  ".join(left)); sys.exit(1)
    open(os.path.join(eng, dst), "w", encoding="utf8").write(s)
    print("OK: " + dst)
