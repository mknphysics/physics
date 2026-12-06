#!/usr/bin/env python3
# じっくり読む例文（1級）をまとめる。raw/<単語>.json（2本目は <単語>.2.json）→ ../../eiken-1-deep/NN.json（ゲームの順で100語ずつ）と ../../eiken-1-deep.js（ある語の一覧）
import json, os, glob, hashlib
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, "..", "..")
s = open(os.path.join(root, "eiken-1-data.js"), encoding="utf8").read()
words = json.loads(s[s.index("{"):s.rindex("}") + 1])["words"]
# 理系の分野（f にこの字がふくまれる文を「理系」として、単語リストの絞り込み「理系の長文」に使う。心理・哲学は入れない）
SCI = "物理 宇宙 天文 化学 生物 医 脳 数学 地学 地球 地質 地震 地形 気象 気候 海洋 工学 技術 材料 遺伝 進化 生態 情報 計算 確率 統計 科学 動物 植物 薬 免疫 感染 AI 微生物 火山 光 量子 素粒子 細胞 人体 からだ 体 睡眠 生命 古生物 鉱物 金属 疫学 衛生 生理 昆虫 鳥 生き物 樹木 森林 氷河 エネルギー 電池 半導体 プログラミング ソフトウェア 暗号 ネットワーク 複雑系 栄養 毒 がん 認知 惑星 隕石 原子 核 熱 音と 振動 流体 重力 電気 電子 ガラス 土壌 外来種 絶滅 保全 霊長類 博物学 老化 時間生物".split()
def sci(f): return any(k in f for k in SCI)
N = 100; out = os.path.join(root, "eiken-1-deep"); os.makedirs(out, exist_ok=True)
chunks, have = {}, []
for i, w in enumerate(words):
    ps = [os.path.join(here, "raw", w + x + ".json") for x in ["", ".2", ".3"]]
    xs = [json.load(open(p, encoding="utf8")) for p in ps if os.path.exists(p)]
    if not xs: continue
    chunks.setdefault(i // N, {})[w] = xs; have.append(w)   # 1語に何本でも（並び：1本目、.2、.3）
for f in glob.glob(os.path.join(out, "*.json")): os.remove(f)
for k, d in chunks.items():
    json.dump(d, open(os.path.join(out, "%02d.json" % k), "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
v = hashlib.md5(json.dumps(chunks, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:8]
open(os.path.join(root, "eiken-1-deep.js"), "w", encoding="utf8").write(
    "// 英検1級「じっくり読む例文」がある語の一覧（eiken-1-src/deep/build.py が作るファイル。直接書きかえないでください）\n"
    "// 中身は eiken-1-deep/NN.json（ゲームの順で n 語ずつ）。単語リストで開いたときに読みこむ\n"
    "window.EIKEN_1_DEEP_IDX = " + json.dumps({"n": N, "v": v, "w": have, "sci": [w for k in sorted(chunks) for w, xs in chunks[k].items() if any(sci(x["f"]) for x in xs)]}, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("%d 語 / %d ファイル" % (len(have), len(chunks)))
