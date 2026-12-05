#!/usr/bin/env python3
# 例文に2級以上の単語が入っていないか調べる（光さん 2026-12-05「例文は準2か3級以下の単語で、2級以上の単語は使わないように」）
#   2級・準1級・1級の見出し語（と派生語）で、準2級の見出し語・関連語にない語が例文に出たら知らせる。
#   使い方： python3 vocab_check.py [pNNN.txt や more/xxx.txt …]（なしなら全部）
import json, re, os, sys, glob
from wordfreq import zipf_frequency as zf
COMMON = 4.4   # ネイティブがよく使う語（wordfreq の zipf がこれ以上）は2級以上の語でも使ってよい（光さん 2026-12-05「ネイティブがよく使うならちょっとだけ難しくても」）
here = os.path.dirname(os.path.abspath(__file__)); eng = os.path.join(here, "..")
def load(f):
    s = open(os.path.join(eng, f), encoding="utf8").read(); return json.loads(s[s.index("{"):s.rindex("}") + 1])
hard = set()
for f in ("eiken-2-data.js", "eiken-pre1-data.js", "eiken-1-data.js"):
    for d in load(f)["data"]: hard.add(d[0].lower())
ok = set()
h = json.load(open(os.path.join(here, "heads.json"), encoding="utf8"))
for w, _ in h["main"]: ok.add(w.lower())
for v in h["rel"].values(): ok |= {x.lower() for x in v}
ok |= {x.strip().lower() for x in open(os.path.join(here, "vocab_ok.txt"), encoding="utf8") if x.strip() and not x.startswith("#")} if os.path.exists(os.path.join(here, "vocab_ok.txt")) else set()
def lemmas(t):
    t = t.lower(); out = {t}
    for suf, rep in (("ies", "y"), ("ied", "y"), ("es", ""), ("s", ""), ("ed", ""), ("ed", "e"), ("d", ""), ("ing", ""), ("ing", "e"), ("ly", ""), ("er", ""), ("est", "")):
        if t.endswith(suf) and len(t) - len(suf) >= 3: out.add(t[:-len(suf)] + rep)
    m = re.match(r"(.+)([bdgmnprt])\2(ed|ing)$", t)
    if m: out.add(m.group(1) + m.group(2))
    return out
files = sys.argv[1:] or sorted(glob.glob(os.path.join(here, "p[0-9][0-9][0-9].txt")) + glob.glob(os.path.join(here, "more", "*.txt")))
bad = 0
for f in files:
    for n, line in enumerate(open(f, encoding="utf8"), 1):
        if line.startswith("#"): continue
        p = line.rstrip("\n").split("|")
        ens = []
        if line[:2] in ("e|", "f|"): ens = [p[1]]
        elif os.path.basename(f).startswith("syn"): ens = [p[2]] if len(p) > 2 and p[1] == "=" else ([re.sub(r"\*[^*]*\*", "", p[3])] if len(p) > 3 else [])
        elif os.path.basename(f).startswith(("ex2", "sx", "mex", "cloze")): ens = [x for x in p if re.search(r"[A-Za-z]+ [A-Za-z]+", x) and not re.search(r"[ぁ-んァ-ヶ一-龥]", x)]
        for en in ens:
            words = re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", en.replace("*", ""))
            hit = [w for w in words if w[0].islower() and any(l in hard for l in lemmas(w)) and not any(l in ok for l in lemmas(w)) and zf(w, "en") < COMMON]
            if hit: bad += 1; print("%s:%d %s" % (os.path.basename(f), n, ", ".join(sorted(set(hit)))))
print("2級以上の語が入った例文: %d" % bad)
