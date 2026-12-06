#!/usr/bin/env python3
# タイピングバトル（english/eiken-<級>-typing.html）を template.html から全級ぶん作る。使い方： python3 english/typing-src/make.py
#   級ごとにちがうのは：データ・色（テーマ）・敵だけ。遊び方を直すときは template.html を直してから、これを動かす
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); EN = os.path.dirname(HERE)

# 敵の顔のパーツ（スペルバトルの敵と同じ絵）
EYE_ROUND = '<circle cx="44" cy="52" r="9" fill="#fff"/><circle cx="76" cy="52" r="9" fill="#fff"/><circle cx="46" cy="53" r="4.6" fill="#22203a"/><circle cx="74" cy="53" r="4.6" fill="#22203a"/><circle cx="47.5" cy="51" r="1.5" fill="#fff"/><circle cx="75.5" cy="51" r="1.5" fill="#fff"/>'
EYE_SLEEP = '<path d="M36 54q8 6 16 0M68 54q8 6 16 0" stroke="#2a2440" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
EYE_HALF = '<circle cx="44" cy="54" r="8" fill="#fff"/><circle cx="76" cy="54" r="8" fill="#fff"/><circle cx="45" cy="56" r="4" fill="#22203a"/><circle cx="75" cy="56" r="4" fill="#22203a"/><path d="M35 50h18M67 50h18" stroke="#6d5bd0" stroke-width="7" stroke-linecap="round"/>'
EYE_HEART = '<path d="M44 60c-9-6-11-12-7-15 3-2 6 0 7 2 1-2 4-4 7-2 4 3 2 9-7 15z" fill="#ff4f8b"/><path d="M76 60c-9-6-11-12-7-15 3-2 6 0 7 2 1-2 4-4 7-2 4 3 2 9-7 15z" fill="#ff4f8b"/>'
EYE_BOSS = '<path d="M34 46l20 6M86 46l-20 6" stroke="#1a1030" stroke-width="4" stroke-linecap="round"/><circle cx="45" cy="57" r="8" fill="#fff"/><circle cx="75" cy="57" r="8" fill="#fff"/><circle cx="46" cy="58" r="4.4" fill="#d1004b"/><circle cx="74" cy="58" r="4.4" fill="#d1004b"/>'
BODY = "M60 22C92 22 104 52 104 78C104 100 86 110 60 110C34 110 16 100 16 78C16 52 28 22 60 22Z"
DUO_BODY = "M60 14C86 14 98 44 98 76C98 100 82 110 60 110C38 110 22 100 22 76C22 44 34 14 60 14Z"
FAT_BODY = "M60 24C96 24 112 56 112 82C112 102 92 112 60 112C28 112 8 102 8 82C8 56 24 24 60 24Z"

FOES = {
  "fat": ("食べすぎヨッシー", {"c": "#ffb26b", "belly": "#fff1dc", "body": FAT_BODY, "face": EYE_ROUND + '<path d="M48 72q12 12 24 0z" fill="#7a2e2e"/>',
          "front": '<path d="M88 84l14-8 6 12-14 8z" fill="#fff"/><path d="M90 86l10-5 3 6-10 5z" fill="#1f3b2a"/><circle cx="24" cy="92" r="9" fill="#d9534f"/><path d="M24 83q2-5 6-6" stroke="#3b7a2a" stroke-width="2.4" fill="none"/>'}),
  "sleepy": ("ねぼすけデュオ", {"c": "#7c6fe0", "belly": "#e7e2ff", "body": DUO_BODY, "face": EYE_SLEEP + '<ellipse cx="60" cy="74" rx="4" ry="5" fill="#3a2a5a"/>',
          "front": '<text x="88" y="30" font-size="20" font-weight="800" fill="#cfe1ff" font-family="Inter,sans-serif">z</text><text x="100" y="16" font-size="14" font-weight="800" fill="#cfe1ff" font-family="Inter,sans-serif">z</text><path d="M30 26q30-24 60 0l-4 6q-26-16-52 0z" fill="#f2f2ff"/><circle cx="92" cy="22" r="5" fill="#fff"/>'}),
  "slacker": ("サボりデュオ", {"c": "#5aa9e6", "belly": "#e3f3ff", "body": DUO_BODY, "face": EYE_HALF + '<path d="M50 74h20" stroke="#26324a" stroke-width="3.4" stroke-linecap="round"/>',
          "front": '<path d="M14 40h30l-4 10H18z" fill="#ffd34d"/><path d="M10 40h38" stroke="#e0a800" stroke-width="3" stroke-linecap="round"/><circle cx="98" cy="96" r="6" fill="#ff6fa3"/><circle cx="98" cy="96" r="2.4" fill="#ffd34d"/>'}),
  "cosmic": ("宇宙ヨッシー", {"c": "#3d2a8f", "belly": "#b9a8ff", "body": BODY, "face": EYE_BOSS + '<path d="M46 74l6 5 4-5 4 5 4-5 4 5 6-5" stroke="#fff" stroke-width="2.6" fill="none" stroke-linejoin="round"/>',
          "back": '<circle cx="60" cy="64" r="56" fill="none" stroke="#8ee0ff" stroke-width="2.4" opacity=".7"/><ellipse cx="60" cy="40" rx="62" ry="10" fill="none" stroke="#ffd54a" stroke-width="3" opacity=".8"/>',
          "front": '<path d="M38 24l6-14 8 10 8-14 8 14 8-10 6 14z" fill="#ffd54a" stroke="#b8860b" stroke-width="1.6"/><circle cx="60" cy="16" r="3" fill="#ff4f8b"/><text x="96" y="104" font-size="14" fill="#fff">✦</text><text x="8" y="40" font-size="12" fill="#fff">✦</text>'}),
  "teased": ("いじられヨッシー", {"c": "#ff8fb4", "belly": "#fff0f6", "body": BODY, "face": EYE_HEART + '<path d="M48 72q12 12 24 0" stroke="#7a2e4a" stroke-width="3.4" fill="#fff" stroke-linecap="round"/>',
          "front": '<path d="M60 22l4-12 4 12" stroke="#7a2e4a" stroke-width="3" fill="none" stroke-linecap="round"/><text x="88" y="30" font-size="20" fill="#ff4f8b">♥</text><text x="14" y="34" font-size="14" fill="#ff4f8b">♥</text>'}),
}

def light(bg, line, a1, a2, top):
    return (":root{--bg:%s;--surface:#fff;--text:#0f1729;--sub:#5d6880;--line:%s;--accent:%s;--accent2:%s;--ok:#0e9f6e;--ng:#e5484d;--top:%s}\n" % (bg, line, a1, a2, top) +
            "@media (prefers-color-scheme:dark){:root{--bg:#0b1020;--surface:#131a2e;--text:#e9edf7;--sub:#9aa5bf;--line:#232c45}}")
def dark(bg, surf, line, a1, a2, top):
    return ":root{--bg:%s;--surface:%s;--text:#eef0fa;--sub:#a3a9c4;--line:%s;--accent:%s;--accent2:%s;--ok:#34d399;--ng:#ff6b70;--top:%s}" % (bg, surf, line, a1, a2, top)

# [級, データの変数, 級の名前, 題名, 色, 敵]。テーマ：準2級=にわとり小屋(水色)、2級=フクロウの巣、準1級=花畑、1級=星空、YSHK=黒×深紅
GRADES = [
  ("p2", "EIKEN_P2", "準2級", "英検準2級", light("#eef8fd", "#d6e8f2", "#1fa2d8", "#4fd1c5", "#06202e"), "fat"),
  ("2", "EIKEN_2", "2級", "英検2級", light("#faf4ea", "#ecdfca", "#b7791f", "#e0a43a", "#2a1d0e"), "sleepy"),
  ("pre1", "EIKEN_PRE1", "準1級", "英検準1級", light("#fdf2f6", "#f3d9e4", "#e0569a", "#f08c4a", "#2a0f1d"), "slacker"),
  ("1", "EIKEN_1", "1級", "英検1級", dark("#060a1c", "#0f1533", "#232c5a", "#6f86ff", "#b88cff", "#03050f"), "cosmic"),
  ("yshk", "EIKEN_YSHK", "Grade YSHK", "Grade YSHK", dark("#0a0607", "#170b0e", "#3a161d", "#c8102e", "#ff4d6d", "#000"), "teased"),
]
tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
for g, var, gname, title, vars_, foe in GRADES:
    name, art = FOES[foe]
    s = (tpl.replace("{{G}}", g).replace("{{VAR}}", var).replace("{{GNAME}}", gname).replace("{{TITLE}}", title)
            .replace("{{VARS}}", vars_).replace("{{FOE_NAME}}", name).replace("{{FOE}}", json.dumps(art, ensure_ascii=False)))
    assert "{{" not in s
    open(os.path.join(EN, "eiken-%s-typing.html" % g), "w", encoding="utf-8").write(s)
    print("OK: eiken-%s-typing.html" % g)
