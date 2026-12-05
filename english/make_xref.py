#!/usr/bin/env python3
# 英検 単語リスト・ゲームの解説の中の「2級・準1級・1級の単語」を押せるようにするためのデータを作る（使い方： python3 make_xref.py）
#   例文・場面の例文・英語での説明・類義語（見出しと例文）・意味ごとの例文の中の語を、2級・準1級・1級の見出し語と照らし合わせる（-s・-ed・-ing などの形もふくむ）
#   準2級（2026-12-05 追加）・2級・準1級・1級の見出し語すべて（はじめは2級をのぞいていたが、光さん 2026-12-04「2級の単語にも線引いて」）
#   書き出すもの：eiken-2-xref.js・eiken-pre1-xref.js・eiken-1-xref.js（window.EIKEN_XREF = {w: [[単語, 級, 意味], …], f: {文の中の形: w の番号}}）
#   ページ（eiken-*-quiz.html・eiken-*-list.html）の <script src="eiken-*-xref.js?v=…"> の ?v= も書きかえる。押したときの動きは eiken-links.js
#   Grade YSHK は eiken-yshk-src/build.py が同じしくみで eiken-yshk-xref.js を作る（forms・grade_words はここのものを使う）
import json, os, re, hashlib
here = os.path.dirname(os.path.abspath(__file__))
GRADES = (("p2", "p2", "eiken-p2-data.js"), ("g2", "2", "eiken-2-data.js"), ("pre1", "pre1", "eiken-pre1-data.js"), ("g1", "1", "eiken-1-data.js"))
SKIP = {"minute", "minutes"}   # minute（準1級は「ごく小さな」）など、意味がちがうことが多い語はつなげない

def load(f):
    t = open(os.path.join(here, f), encoding="utf8").read()
    return json.loads(t[t.index("{"):t.rstrip().rindex(";")])

def grade_words():
    G = {}
    for gid, _, f in GRADES:
        for r in load(f)["data"]:
            w = r[0]
            if " " in w or w.lower() in G: continue   # 低い級を優先
            G[w.lower()] = [w, gid, re.split("[；、]", r[2])[0]]
    return G

def forms(t):
    c = [t]
    if t.endswith("ies") or t.endswith("ied"): c.append(t[:-3] + "y")
    if t.endswith("es"): c.append(t[:-2])
    if t.endswith("s") and not t.endswith("ss"): c.append(t[:-1])
    for suf in ("ed", "ing", "er", "est"):
        if t.endswith(suf) and len(t) > len(suf) + 2:
            b = t[:-len(suf)]; c += [b, b + "e"]
            if len(b) > 2 and b[-1] == b[-2]: c.append(b[:-1])
            if b.endswith("i"): c.append(b[:-1] + "y")
    return c

def texts(r):
    out = [r[3], r[8]]
    if isinstance(r[11], list): out += [x[1] for x in r[11]]
    if isinstance(r[12], list) and r[12]: out += [r[12][0]] + [x[0] for x in r[12][1]] + [x[2] for x in r[12][1]]
    if isinstance(r[14], list) and r[14]: out += [x[1] for x in r[14][1]]
    return [x for x in out if isinstance(x, str)]

def build(rows, GW, own=()):
    own = set(w.lower() for w in own); idx, W, F = {}, [], {}
    for r in rows:
        for tx in texts(r):
            for tok in re.findall(r"[A-Za-z][A-Za-z'-]*", re.sub(r"\*[^*]+\*", " ", tx)):
                k = tok.lower()
                if k.endswith("'s"): k = k[:-2]
                if k in F or k in own or k in SKIP: continue
                for c in forms(k):
                    if c in GW and c not in own:
                        if GW[c] is None: break
                        if c not in idx: idx[c] = len(W); W.append(GW[c])
                        F[k] = idx[c]; break
    return {"w": W, "f": F}

def set_v(pages, name, out):
    v = hashlib.md5(out.encode("utf8")).hexdigest()[:8]
    for p in pages:
        fp = os.path.join(here, p)
        if not os.path.exists(fp): continue
        s = open(fp, encoding="utf8").read()
        s2 = re.sub(r'"' + re.escape(name) + r'(\?v=[0-9a-f]+)?"', '"' + name + "?v=" + v + '"', s)
        if s2 != s: open(fp, "w", encoding="utf8").write(s2)

if __name__ == "__main__":
    GW = grade_words()
    for gid, g, f in GRADES:
        X = build(load(f)["data"], GW)
        name = "eiken-" + g + "-xref.js"
        out = "// 英検" + {"p2": "準2級", "g2": "2級", "pre1": "準1級", "g1": "1級"}[gid] + "：解説の中の2級・準1級・1級の単語（make_xref.py が作ります。直接書きかえないでください）\n// w：[単語, 級, 意味]、f：{文の中の形: w の番号}\nwindow.EIKEN_XREF = " + json.dumps(X, ensure_ascii=False, separators=(",", ":")) + ";\n"
        open(os.path.join(here, name), "w", encoding="utf8").write(out)
        set_v(["eiken-" + g + "-quiz.html", "eiken-" + g + "-list.html", "eiken-all-list.html"], name, out)
        print("%s: %d 語（%d 形）" % (name, len(X["w"]), len(X["f"])))
