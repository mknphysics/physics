#!/usr/bin/env python3
# 英検 単語ゲームのトップ（index.html）の「今日の単語（Duo選別）」のデータを作る（使い方： python3 make_today.py）
#   準2級・2級・準1級・1級から、Duo が出てくる例文のある語を1日1語ずつ（日本時間の日付で）決める
#   順番は級ごとに決まった並べかえ（同じ語は一周するまで出ない）。2026-12-01 を0日目として数える
#   書き出すもの：today/YYYY-MM.js（その月の分だけ。window.EIKEN_TODAY = {"2026-12-14": {"p2": [単語, 品詞, 意味, 例文, 訳], …}, …}）
#   ページは今月のファイルだけを読む。単語データを大きく変えたら、また実行する
import json, os, re, random, datetime
here = os.path.dirname(os.path.abspath(__file__))
GRADES = (("p2", "eiken-p2-data.js"), ("g2", "eiken-2-data.js"), ("pre1", "eiken-pre1-data.js"), ("g1", "eiken-1-data.js"))
START = datetime.date(2026, 12, 1)
END = datetime.date(2028, 12, 31)   # ここまで作る（足りなくなったら END をのばして実行）
DUO = re.compile(r"\bDuo\b")

def load(f):
    t = open(os.path.join(here, f), encoding="utf8").read()
    return json.loads(t[t.index("{"):t.rstrip().rindex(";")])

def meaning(m):
    p = [x for x in m.split("；") if x.strip()]
    return "；".join(p[:2])   # 長すぎないように、はじめの2つまで

pools = {}
for gid, f in GRADES:
    pool = []
    for r in load(f)["data"]:
        for i, j in ((3, 4), (8, 9)):
            if len(r) > j and isinstance(r[i], str) and DUO.search(r[i]) and r[j]:
                pool.append([r[0], r[1], meaning(r[2]), r[i], r[j]])
                break
    random.Random("duo-" + gid).shuffle(pool)
    pools[gid] = pool
    print(gid, len(pool), "語")

out = os.path.join(here, "today")
os.makedirs(out, exist_ok=True)
months = {}
d, n = START, 0
while d <= END:
    months.setdefault(d.strftime("%Y-%m"), {})[d.isoformat()] = {g: p[n % len(p)] for g, p in pools.items()}
    d += datetime.timedelta(days=1); n += 1
for ym, days in months.items():
    with open(os.path.join(out, ym + ".js"), "w", encoding="utf8") as fp:
        fp.write("// 今日の単語（Duo選別）" + ym + "（make_today.py が自動で作るファイル）\nwindow.EIKEN_TODAY = " + json.dumps(days, ensure_ascii=False, separators=(",", ":")) + ";\n")
print(len(months), "か月分")
