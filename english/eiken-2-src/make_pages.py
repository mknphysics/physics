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
for src, dst in (("eiken-pre1-quiz.html", "eiken-2-quiz.html"), ("eiken-pre1-list.html", "eiken-2-list.html")):
    s = open(os.path.join(eng, src), encoding="utf8").read()
    for a, b in REP:
        s = s.replace(a, b)
    left = [m for m in re.findall(r"[^\n]{0,40}(?:pre1|PRE1|準1級|Pre-1)[^\n]{0,40}", s) if "eiken-pre1-garden.js" not in m]
    if left: print(dst + " に準1級の名前が残っています:\n  " + "\n  ".join(left)); sys.exit(1)
    open(os.path.join(eng, dst), "w", encoding="utf8").write(s)
    print("OK: " + dst)
