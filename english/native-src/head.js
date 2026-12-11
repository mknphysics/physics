// =====================================================================
//  英検 単語ゲーム・単語リスト（全級共通）：「ネイティブの使用頻度」10段階の目安
//  元データ：wordfreq（英語の本・ニュース・字幕・SNSなどでの出やすさ）から計算した推定。実測ではない。
//  作り直し：python3 english/native-src/build.py（このファイルは自動生成。上の説明は native-src/head.js）
//  使い方：EikenNative.html(単語, T) → 「使われる場面」のバーの下に入れる1行
// =====================================================================
window.EIKEN_NATIVE = /*DATA*/{};
window.EikenNative = {
  score: function (w) { return window.EIKEN_NATIVE[w] || 0; },
  html: function (w, T) {
    var n = this.score(w); if (!n) return "";
    var bar = "";
    for (var k = 1; k <= 10; k++) bar += '<i class="' + (k <= n ? "on" : "") + '"></i>';
    return '<div class="nf"><span class="nl">' + T("ネイティブの使用頻度", "How often natives use it") + "<small>" + T("目安", "estimate") + '</small></span><b>' + n + '/10</b><span class="bar" aria-hidden="true">' + bar + "</span></div>";
  }
};
(function () {
  if (document.getElementById("nf-css")) return;
  var s = document.createElement("style"); s.id = "nf-css";
  s.textContent = ".use .nf{display:grid;grid-template-columns:1fr auto;align-items:end;gap:4px 8px;margin-top:10px;font-size:.78rem;color:var(--sub);max-width:420px}" +
    ".use .nf small{margin-left:6px;font-size:.68rem;opacity:.75}.use .nf b{color:var(--text,inherit);font-size:.86rem}" +
    ".use .nf .bar{grid-column:1/-1;display:flex;gap:3px}.use .nf .bar i{flex:1;height:8px;border-radius:4px;background:rgba(127,127,127,.22)}" +
    ".use .nf .bar i.on{background:var(--accent)}";
  document.head.appendChild(s);
})();
