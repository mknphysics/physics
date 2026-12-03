# 英検単語ゲームの「テーマ」（花畑のかわり）の言葉を、準1級のページから作った2級・1級のページで置きかえる共通の部品
#   2級（フクロウの巣）・1級（星空）の make_pages.py が使う。準1級（花畑）はそのまま
#   fixes：先に置きかえる [元, 新] のならび（決まった文など）。fin_ja：残った「花」を何にするか。en_map：英語の単語の置きかえ
import re

def apply(s, name, fixes, fin_ja, en_map, an=None):
    for a, b in fixes:
        if a not in s and name.endswith("quiz.html"): print("注意: " + name + " に見つからない: " + a[:50])
        s = s.replace(a, b)
    s = re.sub(r"花(?!火|びら)", fin_ja, s)
    # 英語：" … " の中の文だけ（コードの名前 round.bloom・pooField・EikenGarden などは変えない）
    words = sorted(en_map, key=len, reverse=True)
    out = []
    for line in s.split("\n"):
        res, i, q, start = [], 0, None, 0
        while i < len(line):
            c = line[i]
            if q is None:
                if c in "\"'": q, start = c, i
                elif line.startswith("//", i) and not line[max(0, i - 1)] == ":": res.append(line[i:]); i = len(line); continue
                else: res.append(c)
            else:
                if c == "\\": i += 2; continue
                if c == q:
                    lit = line[start:i + 1]
                    if q == '"' and (" " in lit or re.search(r"[A-Z]", lit[1:2] or "")):
                        lit = re.sub(r"(?<![\w.\-])(" + "|".join(map(re.escape, words)) + r")(?![\w\-]|\.\w)", lambda m: en_map[m.group(1)], lit)
                        if an: lit = re.sub(r"\b([Aa]) (" + an + r")", r"\1n \2", lit)
                    res.append(lit); q = None
            i += 1
        if q is not None: res.append(line[start:])
        out.append("".join(res))
    return "\n".join(out)
