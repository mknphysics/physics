#!/usr/bin/env python3
# Grade YSHK（光さん専用の、むずかしい表現・単語を集めたもの）の ゲーム・単語リストのページを作るスクリプト
#   1級のページ（eiken-1-quiz.html / eiken-1-list.html。準1級から ../eiken-1-src/make_pages.py で作ったもの）の名前だけを置きかえる。
#   テーマは1級と同じ星空（eiken-sky-garden.js）。準1級・1級のページを直したら、1級の make_pages.py → これ の順に動かす。
#   使い方： python3 make_pages.py
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
eng = os.path.join(here, "..")
# BGM（eiken-bgm.js ＋ sfx/yshk_bgm.m4a）：いまは外している（本人の指定 2026-12-04）。また付けるときは True にして動かす
BGM = False
REP = [
    ("eiken-1-data.js", "eiken-yshk-data.js"),
    ("eiken-1-cloze.js", "eiken-yshk-cloze.js"),
    ("eiken-1-xref.js", "eiken-yshk-xref.js"),
    ("eiken-1-kyotsu.js", "eiken-yshk-kyotsu.js"),
    ("eiken-1-center.js", "eiken-yshk-center.js"),
    ("eiken-1-todai.js", "eiken-yshk-todai.js"),
    ("eiken-1-quiz.html", "eiken-yshk-quiz.html"),
    ("eiken-1-typing.html", "eiken-yshk-typing.html"),
    ("eiken-1-list.html", "eiken-yshk-list.html"),
    ("eiken-1-src/", "eiken-yshk-src/"),
    ("window.EIKEN_1_CLOZE", "window.EIKEN_YSHK_CLOZE"),
    ("window.EIKEN_1_KYOTSU", "window.EIKEN_YSHK_KYOTSU"),
    ("window.EIKEN_1_CENTER", "window.EIKEN_YSHK_CENTER"),
    ("window.EIKEN_1_TODAI", "window.EIKEN_YSHK_TODAI"),
    ("window.EIKEN_1 ", "window.EIKEN_YSHK "),
    ('"eiken-1-v1"', '"eiken-yshk-v1"'),
    ("audio/g1/", "audio/yshk/"),
    (" Grade 1 words", " YSHK words"),
    ("img/g1/", "img/yshk/"),
    ("%E8%8B%B1%E8%AA%9E/%E5%8D%98%E8%AA%9E/1%E7%B4%9A", "%E8%8B%B1%E8%AA%9E/%E5%8D%98%E8%AA%9E/YSHK"),
    ("英検1級", "Grade YSHK"),
    # 単語リストの説明は「まだそろっていません」だけ（本人の指定 2026-12-05。そろったらこの行をけす）
    ('T("単語を押すと、意味・例文・語源などが開きます。", "Tap a word for its meanings, examples and more.") + (K.years.length || C.years.length ? T("「共テ」「センター」「東大」はその試験に出た単語です。", " \\u201cCT\\u201d, \\u201cCenter\\u201d and \\u201cUTokyo\\u201d mark words from those exams.") : "")', 'T("まだ全然単語が揃っていません。しばらくお待ちください。", "Not many words yet. Please wait a while.")'),
    ("Eiken Grade 1", "Grade YSHK"),
    ("1級の星空", "星空"),
    ("（1級）", ""),
    ("（1級：", "（"),
    # 単語がまだ0語のときは、ホームに「まだ単語がありません」だけを出す（0語だと ALL CLEAR に見えてしまうため）
    ("function home() {\n", "function home() {\n  if (!D.words.length) { app.innerHTML = '<div class=\"head\"><h1>' + T(\"Grade YSHK <span>英単語ゲーム</span>\", \"Grade YSHK <span>Word Game</span>\") + '</h1></div><div class=\"card\"><p>' + T(\"まだ単語がありません。これから追加していきます。\", \"No words yet. More are coming soon.\") + '</p></div>'; return; }\n"),
]
for src, dst in (("eiken-1-quiz.html", "eiken-yshk-quiz.html"), ("eiken-1-list.html", "eiken-yshk-list.html")):
    s = open(os.path.join(eng, src), encoding="utf8").read()
    for a, b in REP:
        s = s.replace(a, b)
    # 品詞に「句」（熟語・口語の表現。words.txt では phr）を足す（1級と同じく英語の略 phr. で出す）
    s = re.sub(r'((?:var POS|var P) = \{ ?(?:v|n): \[[^}]*?)( ?\};)', r'\1, phr: ["phr.", "phr."]\2', s)
    # とても長い単語（pneumonoultramicro… など）が画面からはみ出さないように、どこでも折り返す
    s = s.replace("</style>", "#app{overflow-wrap:anywhere}.ipa .nb{white-space:normal;max-width:100%}\n</style>", 1)
    if BGM and dst == "eiken-yshk-quiz.html":   # BGM（YSHK だけ。eiken-bgm.js）：鳴っている音を教える口と、読みこみ
        a = "  solo: function () {"
        assert s.count(a) == 1
        s = s.replace(a, "  bgmState: function () { return { stop: !!catNow || !!(dkBgm && !dkBgm.paused) || !!rushSrc, duck: !!(voiceEl && !voiceEl.paused && !voiceEl.muted) || !!(synth && synth.speaking) }; },\n" + a)
        s = s.replace("</body>", '<script src="eiken-bgm.js?v=1" data-src="sfx/yshk_bgm.m4a?v=1" data-key="eiken-bgm-yshk"></script>\n</body>', 1)
    left = re.findall(r"[^\n]{0,40}(?:eiken-1-|EIKEN_1\b|(?<!準)1級|Grade 1\b|g1/)[^\n]{0,40}", s)
    if left: print(dst + " に1級の名前が残っています:\n  " + "\n  ".join(left))
    open(os.path.join(eng, dst), "w", encoding="utf8").write(s)
    print("OK: " + dst)
os.system(sys.executable + " " + os.path.join(here, "build.py"))   # データの ?v= を入れ直す
