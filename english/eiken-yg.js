// 単語カードの「動画」：YouGlish の埋め込みで、その単語を実際に話している YouTube 動画を出す（全級）
// 使い方：カードの HTML に EikenYG.slot(単語) を入れる。ボタンを押したときだけ widget.js を読みこむ。
(function () {
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  var css = ".yg-slot{margin:4px 0 10px}.yg-btn{font:inherit;font-weight:700;font-size:14px;border:0;border-radius:12px;padding:9px 14px;min-height:40px;cursor:pointer;" +
    "background:var(--accent,#4f7cff);color:#fff}.yg-box{width:100%;max-width:640px}" +
    ".ew-link{display:inline-block;margin:2px 0 10px;font-weight:700;font-size:14px;color:var(--accent,#4f7cff);text-decoration:none}" +
    ".yg-nav{display:flex;align-items:center;justify-content:space-between;gap:8px;max-width:640px;margin-top:6px}.yg-nav button{font:inherit;font-weight:700;font-size:15px;border:0;border-radius:12px;padding:8px 16px;min-height:44px;cursor:pointer;background:var(--accent,#4f7cff);color:#fff}.yg-nav span{font-size:14px;opacity:.8}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  var ready = false, loading = false, want = null, open = null, n = 0;
  function make() {
    var slot = want; if (!slot || !document.body.contains(slot)) return;
    var id = "yg-box-" + (++n);
    slot.innerHTML = '<div class="yg-box" id="' + id + '"></div>';
    var w = Math.max(240, Math.min(640, slot.clientWidth || 320));
    var nav = document.createElement("div"); nav.className = "yg-nav";
    nav.innerHTML = '<button type="button" data-d="-1">◀ 前</button><span></span><button type="button" data-d="1">次 ▶</button>';
    slot.appendChild(nav);
    var cnt = nav.querySelector("span"), total = 0, base = null;
    var wg = new YG.Widget(id, { width: w, components: 77, autoStart: 1, events: {
      onFetchDone: function (e) { total = e.totalResult || 0; cnt.textContent = total ? "1 / " + total : "見つかりませんでした"; },
      onVideoChange: function (e) { var n = e.trackNumber || 0; if (base === null) base = n; if (total) cnt.textContent = Math.min(total, n - base + 1) + " / " + total; }
    } });
    nav.onclick = function (ev) { var d = ev.target.getAttribute("data-d"); if (!d) return; ev.stopPropagation(); d === "1" ? wg.next() : wg.previous(); };
    wg.fetch(slot.getAttribute("data-w"), "english");
  }
  function reset(slot) { slot.innerHTML = btn(); }
  function btn() { return '<button type="button" class="yg-btn">▶ 動画を見る</button>'; }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest(".yg-btn"); if (!b) return;
    ev.preventDefault(); ev.stopPropagation();
    var slot = b.closest(".yg-slot");
    if (open && open !== slot && document.body.contains(open)) reset(open);
    open = slot; want = slot;
    slot.innerHTML = '<div class="yg-box">…</div>';
    if (ready) return make();
    if (loading) return;
    loading = true;
    window.onYouglishAPIReady = function () { ready = true; make(); };
    var s = document.createElement("script"); s.src = "https://youglish.com/public/emb/widget.js"; s.async = true;
    s.onerror = function () { loading = false; if (want) reset(want); };
    document.head.appendChild(s);
  }, true);

  window.EikenYG = {
    slot: function (w) { return '<div class="yg-slot" data-w="' + esc(w) + '">' + btn() + "</div>"; }
  };
})();
