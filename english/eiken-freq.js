// =====================================================================
//  英検 単語ゲーム・単語リスト（全級共通）：「頻度のめやす」
//  always / often / frequently / rarely など「どのくらいの頻度か」を表す語の答えカードに、
//  だいたい何％くらいかの横棒の図と、似た語とのちがいを出す。
//  ％は「100回のうち何回くらいか」の目安（教科書などでよく使われる目安。きっちり決まった数字ではない）。
//  使い方：EikenFreq.html(単語, T, "div")（T は日本語・英語の切りかえ関数）。頻度の語でなければ ""。
// =====================================================================
(function () {
"use strict";
// [語, 目安の下限, 上限, 日本語]（上から多い順）
var SCALE = [
  ["always", 100, 100, "いつも"],
  ["almost always", 95, 99, "ほとんどいつも"],
  ["usually", 80, 90, "たいてい"],
  ["generally", 75, 90, "一般に、たいてい"],
  ["often", 60, 70, "よく"],
  ["frequently", 60, 70, "しばしば"],
  ["sometimes", 30, 50, "ときどき"],
  ["occasionally", 15, 25, "たまに"],
  ["rarely", 5, 10, "めったに〜ない"],
  ["seldom", 5, 10, "めったに〜ない"],
  ["hardly ever", 2, 5, "ほとんど〜ない"],
  ["almost never", 1, 2, "まず〜ない"],
  ["never", 0, 0, "一度も〜ない"]
];
// 帯の色：いつも〜よく＝青、ときどき〜たまに＝黄、めったに〜ない＝赤
function band(lo) { return lo >= 60 ? "b1" : lo >= 15 ? "b2" : "b3"; }
// 見出し語 → [図で光らせる語, 似た語とのちがい [[語, 説明], …]]
var NOTE = {
  frequently: ["frequently", [
    ["often", "frequently とほぼ同じ頻度。会話でも文章でもいちばんふつうに使う。"],
    ["frequently", "少しかたい語。文章・ニュース・説明書きでよく使う（frequently asked questions＝よくある質問）。"],
    ["usually", "「ふだんはそう」という習慣。often より多く、そうでないほうがめずらしい。"]
  ]],
  often: ["often", [
    ["often", "会話でも文章でもいちばんふつうの「よく」。"],
    ["frequently", "often とほぼ同じ頻度。少しかたく、書き言葉で多い。"],
    ["sometimes", "「ときどき」。often より少ない。"]
  ]],
  rarely: ["rarely", [
    ["rarely", "「めったに〜ない」。この語だけで否定の意味になるので not はいらない。会話でも文章でも使う。"],
    ["seldom", "rarely とほぼ同じ頻度。少しかたく古風で、会話では rarely のほうが多い。"],
    ["hardly ever", "rarely よりさらに少ない「ほとんど〜ない」。会話でよく使う。"],
    ["occasionally", "「たまに」。rarely より多く、ふつうに「することがある」という肯定の言い方。"]
  ]],
  seldom: ["seldom", [
    ["seldom", "「めったに〜ない」。少しかたく古風な語。"],
    ["rarely", "seldom とほぼ同じ頻度。会話ではこちらがふつう。"]
  ]],
  occasionally: ["occasionally", [
    ["occasionally", "「たまに」。sometimes より少なく、rarely より多い。"],
    ["sometimes", "「ときどき」。occasionally より回数が多い感じ。"],
    ["rarely", "「めったに〜ない」。否定の意味になる。"]
  ]],
  sometimes: ["sometimes", [
    ["sometimes", "「ときどき」。半分くらいか、それより少し少ないくらい。"],
    ["occasionally", "「たまに」。sometimes より少ない。"],
    ["often", "「よく」。sometimes より多い。"]
  ]],
  generally: ["generally", [
    ["generally", "「一般に、たいてい」。多くの場合・多くの人にあてはまることを言う。usually より少しかたい。"],
    ["usually", "「たいてい」。ある人のふだんの習慣を言うときにいちばんふつう。"],
    ["always", "「いつも」。例外がない。"]
  ]],
  normally: ["normally", [
    ["normally", "「ふだんは、ふつうは」。「いつもとちがう今回」と比べて言うことが多い（Normally I walk, but today I took a taxi.）。"],
    ["usually", "normally とほぼ同じ頻度。いちばんふつうの言い方。"],
    ["generally", "「一般に」。多くの場合・多くの人にあてはまることを言う。"]
  ]],
  invariably: ["invariably", [
    ["invariably", "「いつも決まって、例外なく」。always よりかたい語で、「毎回必ずそうなる」ことを強める。"],
    ["always", "「いつも」。会話でも文章でもいちばんふつう。"],
    ["usually", "「たいてい」。ときどき例外がある。"]
  ]],
  usually: ["usually", [
    ["usually", "「たいてい」。ふだんの習慣。"],
    ["always", "「いつも」。例外がない。"],
    ["often", "「よく」。usually ほど多くない。"]
  ]]
};
// 図にふだんは出さない語：その語のカードのときだけ、[語, 下限, 上限, 日本語] を「どの語のすぐ下か」に足す
var EXTRA = { normally: [["normally", 80, 90, "ふだんは"], "usually"], invariably: [["invariably", 100, 100, "例外なく"], "always"] };
var css = false;
function addCss() {
  if (css) return; css = true;
  var s = document.createElement("style");
  s.textContent =
    ".frq{margin:2px 0 12px;padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:var(--surface)}" +
    ".frq ul{list-style:none;margin:0;padding:0;display:grid;gap:3px}" +
    ".frq li{display:grid;grid-template-columns:7.2em 1fr 4.6em;align-items:center;gap:8px;font-size:.8rem;color:var(--sub);line-height:1.3}" +
    ".frq li b{font-family:Inter,sans-serif;font-weight:600;color:var(--text);white-space:nowrap}" +
    ".frq li i{display:block;height:10px;border-radius:6px;background:rgba(127,140,170,.16);position:relative;overflow:hidden}" +
    ".frq li i s{position:absolute;left:0;top:0;bottom:0;border-radius:6px;background:var(--fb);opacity:.5}" +
    ".frq li i u{position:absolute;top:0;bottom:0;background:repeating-linear-gradient(90deg,var(--fb) 0 3px,transparent 3px 6px);opacity:.4}" +
    ".frq li.b1{--fb:#4f8df7}.frq li.b2{--fb:#e0a630}.frq li.b3{--fb:#e0606a}" +
    ".frq li.b1+li.b2,.frq li.b2+li.b3{margin-top:6px}" +
    ".frq li em{font-style:normal;text-align:right;font-family:Inter,sans-serif;font-size:.74rem;white-space:nowrap}" +
    ".frq li.me{background:rgba(127,140,170,.13);border-radius:8px;margin:0 -6px;padding:2px 6px}" +
    ".frq li.me b{color:var(--fb);font-weight:800}" +
    ".frq li.me i s{opacity:1;box-shadow:0 0 8px var(--fb)}.frq li.me i u{opacity:.9}" +
    ".frq li.me em{color:var(--fb);font-weight:700}" +
    ".frq .fq{margin:4px 0 0;font-size:.7rem;color:var(--sub)}" +
    ".frq dl{margin:10px 0 0;padding:8px 0 0;border-top:1px dashed var(--line);display:grid;gap:5px}" +
    ".frq dt{font-family:Inter,sans-serif;font-weight:700;font-size:.86rem}.frq dt.me{color:var(--accent)}" +
    ".frq dd{margin:-3px 0 0;font-size:.84rem;line-height:1.55}";
  document.head.appendChild(s);
}
function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
function html(w, T, tag) {
  var n = NOTE[w]; if (!n) return "";
  addCss(); T = T || function (a) { return a; }; tag = tag || "div";
  var sc = SCALE.slice();
  if (EXTRA[w]) { for (var k = 0; k < sc.length; k++) if (sc[k][0] === EXTRA[w][1]) { sc.splice(k + 1, 0, EXTRA[w][0]); break; } }
  var rows = sc.map(function (s) {
    var lo = s[1], hi = s[2], pct = lo === hi ? lo + "%" : lo + "〜" + hi + "%";
    return '<li class="' + band(lo) + (s[0] === n[0] ? " me" : "") + '"><b lang="en">' + esc(s[0]) + '</b><i><s style="width:' + lo + '%"></s><u style="left:' + lo + "%;width:" + (hi - lo) + '%"></u></i><em>' + pct + "</em></li>";
  }).join("");
  var notes = n[1].map(function (x) { return '<dt lang="en"' + (x[0] === n[0] ? ' class="me"' : "") + ">" + esc(x[0]) + "</dt><dd>" + esc(x[1]) + "</dd>"; }).join("");
  return "<" + tag + ' class="lab">' + T("頻度のめやす", "HOW OFTEN") + "</" + tag + '><div class="frq"><ul>' + rows + '</ul><p class="fq">' + T("100回のうち何回くらいか（だいたいの目安）", "Roughly how many times out of 100") + "</p><dl>" + notes + "</dl></div>";
}
window.EikenFreq = { html: html, has: function (w) { return !!NOTE[w]; } };
})();
