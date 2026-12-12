#!/usr/bin/env python3
# 「せまる単語」（english/eiken-<級>-rush.html）を template.html から作る。使い方： python3 english/rush-src/make.py
#   級ごとにちがうのはデータと色だけ（色はタイピングバトルの make.py と同じ）。遊び方を直すときは template.html を直してから、これを動かす
#   2026-12-12 準1級でお試し → 光さんOKで全級に
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); EN = os.path.dirname(HERE)
ON = ["p2", "2", "pre1", "1", "yshk"]
src = open(os.path.join(EN, "typing-src", "make.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(EN, "typing-src", "make.py")}
exec(src[:src.index("tpl = open")], ns)   # GRADES（級・データ・色）だけ借りる
tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
for g, var, gname, title, vars_, foe in ns["GRADES"]:
    if g not in ON: continue
    s = tpl.replace("{{G}}", g).replace("{{VAR}}", var).replace("{{GNAME}}", gname).replace("{{TITLE}}", title).replace("{{VARS}}", vars_)
    assert "{{" not in s
    open(os.path.join(EN, "eiken-%s-rush.html" % g), "w", encoding="utf-8").write(s)
    print("OK: eiken-%s-rush.html" % g)
