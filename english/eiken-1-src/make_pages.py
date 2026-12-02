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
    ("eiken-pre1-kyotsu.js", "eiken-1-kyotsu.js"),
    ("eiken-pre1-quiz.html", "eiken-1-quiz.html"),
    ("eiken-pre1-list.html", "eiken-1-list.html"),
    ("eiken-pre1-src/", "eiken-1-src/"),
    ("window.EIKEN_PRE1_CLOZE", "window.EIKEN_1_CLOZE"),
    ("window.EIKEN_PRE1_KYOTSU", "window.EIKEN_1_KYOTSU"),
    ("window.EIKEN_PRE1 ", "window.EIKEN_1 "),
    ('"eiken-pre1-v1"', '"eiken-1-v1"'),
    ("audio/pre1/", "audio/g1/"),
    (" Pre-1 words", " Grade 1 words"),
    ('img/pre1/', 'img/g1/'),
    ("%E6%BA%961%E7%B4%9A", "1%E7%B4%9A"),
    ("英検準1級", "英検1級"),
    ("Eiken Grade Pre-1", "Eiken Grade 1"),
    ("var LV_N = 6,", "var LV_N = 10,"),
]
for src, dst in (("eiken-pre1-quiz.html", "eiken-1-quiz.html"), ("eiken-pre1-list.html", "eiken-1-list.html")):
    s = open(os.path.join(eng, src), encoding="utf8").read()
    for a, b in REP:
        s = s.replace(a, b)
    left = [m for m in re.findall(r"[^\n]{0,40}(?:pre1|PRE1|準1級|Pre-1)[^\n]{0,40}", s) if "eiken-pre1-garden.js" not in m]
    if left: print(dst + " に準1級の名前が残っています:\n  " + "\n  ".join(left)); sys.exit(1)
    open(os.path.join(eng, dst), "w", encoding="utf8").write(s)
    print("OK: " + dst)
