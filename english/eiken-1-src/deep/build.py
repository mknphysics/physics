#!/usr/bin/env python3
# じっくり読む例文（1級）をまとめる。raw/<単語>.json → ../../eiken-1-deep/NN.json（ゲームの順で100語ずつ）と ../../eiken-1-deep.js（ある語の一覧）
import json, os, glob, hashlib
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, "..", "..")
s = open(os.path.join(root, "eiken-1-data.js"), encoding="utf8").read()
words = json.loads(s[s.index("{"):s.rindex("}") + 1])["words"]
N = 100; out = os.path.join(root, "eiken-1-deep"); os.makedirs(out, exist_ok=True)
chunks, have = {}, []
for i, w in enumerate(words):
    p = os.path.join(here, "raw", w + ".json")
    if not os.path.exists(p): continue
    chunks.setdefault(i // N, {})[w] = json.load(open(p, encoding="utf8")); have.append(w)
for f in glob.glob(os.path.join(out, "*.json")): os.remove(f)
for k, d in chunks.items():
    json.dump(d, open(os.path.join(out, "%02d.json" % k), "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
v = hashlib.md5(json.dumps(chunks, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:8]
open(os.path.join(root, "eiken-1-deep.js"), "w", encoding="utf8").write(
    "// 英検1級「じっくり読む例文」がある語の一覧（eiken-1-src/deep/build.py が作るファイル。直接書きかえないでください）\n"
    "// 中身は eiken-1-deep/NN.json（ゲームの順で n 語ずつ）。単語リストで開いたときに読みこむ\n"
    "window.EIKEN_1_DEEP_IDX = " + json.dumps({"n": N, "v": v, "w": have}, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("%d 語 / %d ファイル" % (len(have), len(chunks)))
