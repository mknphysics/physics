# 意味ごとの品詞（pos-src/*.txt）から ../eiken-mpos.js を作る。単語データを作り直したあとに  python3 pos-src/build.py
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, "..")
GR = [("p2", "EIKEN_P2"), ("2", "EIKEN_2"), ("pre1", "EIKEN_PRE1"), ("1", "EIKEN_1"), ("yshk", "EIKEN_YSHK")]
OK = {"vt", "vi", "vt/vi", "n", "adj", "adv", "prep", "conj", "pron", "aux", "phr"}
out, errors, left = {}, [], 0
for g, var in GR:
    s = open(os.path.join(root, "eiken-%s-data.js" % g), encoding="utf8").read()
    data = {r[0]: r for r in json.loads(s[s.index("{"):s.rindex("}") + 1])["data"]}
    m = {}
    for n, line in enumerate(open(os.path.join(here, g + ".txt"), encoding="utf8"), 1):
        line = line.strip()
        if not line or line.startswith("#"): continue
        w, _, tags = line.partition("|")
        t = tags.split(",")
        if w not in data: errors.append("%s.txt:%d 単語データにない単語: %s" % (g, n, w)); continue
        if len(t) != len(data[w][2].split("；")): errors.append("%s.txt:%d 意味の数とちがう: %s" % (g, n, w)); continue
        if not set(t) <= OK: errors.append("%s.txt:%d 品詞がおかしい: %s" % (g, n, w)); continue
        m[w] = ",".join(t)
    for w, r in data.items():
        P = r[1].split("/")
        if w not in m and (len(P) > 1 or "v" in P): left += 1
    out[var] = m
if errors:
    print("\n".join(errors)); sys.exit(1)
HELPER = """
// 見出しの品詞と、意味ごとの品詞の小さな印（単語リストで使う）。dv はデータ名（EIKEN_PRE1 など）
window.EikenPos = (function () {
  var L = { v: "v.", vt: "vt.", vi: "vi.", "vt/vi": "vt./vi.", n: "n.", adj: "adj.", adv: "adv.", prep: "prep.", conj: "conj.", pron: "pron.", aux: "aux.", phr: "phr." };
  function list(e, dv) {
    var s = ((window.EIKEN_MPOS || {})[dv] || {})[e.w];
    if (s) { var t = s.split(","); if (t.length === e.means.length) return t; }
    if (e.pos.length === 1 && e.pos[0] !== "v") return e.means.map(function () { return e.pos[0]; });
    return null;
  }
  function head(e, dv) {
    var t = list(e, dv), seen = [];
    (t ? t.join("/").split("/") : e.pos).forEach(function (p) { if (seen.indexOf(p) < 0) seen.push(p); });
    return seen.map(function (p) { return L[p] || p; }).join("・");
  }
  function tag(e, dv, k) {
    var t = list(e, dv);
    return t && t[k] ? '<span class="mp">' + (L[t[k]] || t[k]) + "</span>" : "";
  }
  return { list: list, head: head, tag: tag, label: function (p) { return L[p] || p; } };
})();
"""
js = "// 意味ごとの品詞（english/pos-src/build.py が自動で作るファイル。直接書きかえないでください）\n// { データ名: { 単語: \"意味1の品詞,意味2の品詞,…\" } }。のっていない語は見出しの品詞を使う\nwindow.EIKEN_MPOS = " + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n" + HELPER
open(os.path.join(root, "eiken-mpos.js"), "w", encoding="utf8").write(js)
print("eiken-mpos.js: %d 語（意味ごとの品詞がまだない語: %d）" % (sum(len(v) for v in out.values()), left))
