// 自分のレベル（全級まとめて1つ）：各級ゲームの正解数（記録の cnt）から経験値を出す
//   1問正解の経験値は級ごとにちがう（XP）。次のレベルまでに必要な経験値は「今のレベル × STEP」で、上がるほど多くなる
//   ゲームのホームに小さく出し、正解でレベルが上がったら「レベルアップ！」を出す
(function () {
  var XP = { "eiken-2-v1": 3, "eiken-pre1-v1": 6, "eiken-1-v1": 10, "eiken-yshk-v1": 15 };
  var STEP = 15;   // Lv.1→2 は 15、Lv.2→3 は 30 …
  function total() {
    var sum = 0;
    Object.keys(XP).forEach(function (k) {
      var s = null; try { s = JSON.parse(localStorage.getItem(k) || "null"); } catch (e) {}
      var c = (s && s.cnt) || {};
      Object.keys(c).forEach(function (w) { sum += (c[w][0] || 0) * XP[k]; });
    });
    return sum;
  }
  // レベル L になるまでの合計 = STEP × (1 + 2 + … + (L-1))
  function info() {
    var x = total(), L = 1;
    while (x >= STEP * L * (L + 1) / 2) L++;
    var base = STEP * L * (L - 1) / 2, need = STEP * L;
    return { lv: L, xp: x, cur: x - base, need: need };
  }
  var css = false;
  function addCss() {
    if (css) return; css = true;
    var st = document.createElement("style");
    st.textContent = ".mylv{display:flex;align-items:center;gap:8px;margin:2px 0 10px;font-size:.78rem;color:var(--sub);font-family:\"Noto Sans JP\",sans-serif}" +
      ".mylv b{font-size:.95rem;color:var(--text);white-space:nowrap}.mylv .lvbar{flex:1;max-width:180px;height:6px;border-radius:3px;background:var(--line);overflow:hidden}" +
      ".mylv .lvbar i{display:block;height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2))}.mylv small{white-space:nowrap}" +
      ".mylv .myic,.icopt .myic{width:30px;height:30px;border-radius:50%;object-fit:cover;flex:none;background:var(--line);border:2px solid var(--surface);box-shadow:0 0 0 1px var(--line)}" +
      ".icopt{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.icopt .myic{width:40px;height:40px}.icopt label,.icopt button{font:inherit;font-size:.8rem;padding:4px 10px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--text);cursor:pointer}" +
      ".lvup{position:fixed;left:50%;top:18%;transform:translate(-50%,0) scale(.6);opacity:0;z-index:9999;padding:12px 22px;border-radius:16px;font:800 1.15rem \"Noto Sans JP\",sans-serif;color:#fff;background:linear-gradient(135deg,var(--accent,#4f7cff),var(--accent2,#9b5cff));box-shadow:0 8px 30px rgba(0,0,0,.3);pointer-events:none;transition:transform .35s cubic-bezier(.2,1.6,.4,1),opacity .35s;white-space:nowrap}" +
      ".lvup.on{opacity:1;transform:translate(-50%,0) scale(1)}";
    document.head.appendChild(st);
  }
  function html(T, key) {
    addCss();
    var i = info(), p = Math.floor(100 * i.cur / i.need);
    return '<div class="mylv" title="' + T("正解すると経験値がたまります（この級は1問 " + (XP[key] || 3) + "）", "Correct answers give EXP (" + (XP[key] || 3) + " per word here)") + '">' + icImg() + '<b>Lv.' + i.lv + '</b><span class="lvbar"><i style="width:' + p + '%"></i></span><small>' + T("次まで " + (i.need - i.cur) + " EXP", (i.need - i.cur) + " EXP to next") + "</small></div>";
  }
  // 自分のアイコン：設定から画像を選ぶと、丸く切って小さくしてこの端末に保存（IKEY）。未設定はフクロウ
  var IKEY = "eiken-my-icon", DEF = "sfx/owl.svg";
  function icon() { try { return localStorage.getItem(IKEY) || ""; } catch (e) { return ""; } }
  function icImg() { return '<img class="myic" src="' + (icon() || DEF) + '" alt="" style="' + (icon() ? "" : "object-fit:contain;padding:3px") + '">'; }
  function refresh() { [].forEach.call(document.querySelectorAll(".myic"), function (im) { var v = icon(); im.src = v || DEF; im.style.objectFit = v ? "" : "contain"; im.style.padding = v ? "" : "3px"; }); var d = document.getElementById("myicon-del"); if (d) d.hidden = !icon(); }
  function iconOpt(T) {
    addCss();
    return '<div class="opt"><span>' + T("アイコン", "Icon") + '</span><span class="icopt">' + icImg() + '<label>' + T("画像を選ぶ", "Choose image") + '<input id="myicon" type="file" accept="image/*" hidden></label><button type="button" id="myicon-del"' + (icon() ? "" : " hidden") + ">" + T("もとにもどす", "Reset") + "</button></span></div>";
  }
  document.addEventListener("change", function (ev) {
    var f = ev.target && ev.target.id === "myicon" && ev.target.files && ev.target.files[0]; if (!f) return;
    var url = URL.createObjectURL(f), im = new Image();
    im.onload = function () {
      var N = 128, c = document.createElement("canvas"); c.width = c.height = N;
      var k = Math.min(im.width, im.height), x = c.getContext("2d");
      x.drawImage(im, (im.width - k) / 2, (im.height - k) / 2, k, k, 0, 0, N, N);   // まん中を正方形に切る
      URL.revokeObjectURL(url);
      try { localStorage.setItem(IKEY, c.toDataURL("image/jpeg", 0.85)); } catch (e) {}
      refresh();
    };
    im.onerror = function () { URL.revokeObjectURL(url); };
    im.src = url; ev.target.value = "";
  });
  document.addEventListener("click", function (ev) { if (ev.target && ev.target.id === "myicon-del") { try { localStorage.removeItem(IKEY); } catch (e) {} refresh(); } });
  window.addEventListener("storage", function (ev) { if (ev.key === IKEY) refresh(); });
  function up(lv, T) {
    addCss();
    var d = document.createElement("div"); d.className = "lvup"; d.textContent = T("レベルアップ！ Lv." + lv, "Level up! Lv." + lv);
    document.body.appendChild(d);
    requestAnimationFrame(function () { requestAnimationFrame(function () { d.classList.add("on"); }); });
    setTimeout(function () { d.classList.remove("on"); }, 1800);
    setTimeout(function () { if (d.parentNode) d.parentNode.removeChild(d); }, 2300);
  }
  window.EikenLevel = { info: info, html: html, up: up, iconOpt: iconOpt, level: function () { return info().lv; } };
})();
