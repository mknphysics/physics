# スペルバトル用の小さい単語データ（english/spell-words.js）を、各級のデータから作る
#   各級の eiken-*-data.js を書きかえたら、これも動かす：python3 english/spell-src/build.py
#   1語 = [単語, 短い意味]（意味は最初の「；」まで。長いときは最初の「、」まで）
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); EN = os.path.dirname(HERE)
GRADES = [("g2", "eiken-2-data.js"), ("p1", "eiken-pre1-data.js"), ("g1", "eiken-1-data.js"), ("yk", "eiken-yshk-data.js")]
def short(m):
    m = m.split("；")[0].strip()
    if len(m) > 18 and "、" in m: m = m.split("、")[0]
    return m
out = {}
for k, f in GRADES:
    s = open(os.path.join(EN, f), encoding="utf-8").read()
    d = json.loads(s[s.index("{"):s.rindex("}") + 1])
    by = {x[0]: x for x in d["data"]}
    out[k] = [[w, short(by[w][2])] for w in d["words"] if w in by]
js = "// スペルバトル用の単語データ（english/spell-src/build.py が自動で作るファイル。直接書きかえないでください）\n// g2=2級, p1=準1級, g1=1級, yk=Grade YSHK。[単語, 短い意味] を学習する順に\nwindow.SPELL_WORDS = " + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n"
open(os.path.join(EN, "spell-words.js"), "w", encoding="utf-8").write(js)
print({k: len(v) for k, v in out.items()}, len(js.encode()) // 1024, "KB")
