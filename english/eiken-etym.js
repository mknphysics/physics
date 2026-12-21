// 語源フローチャート（1級・準1級の単語カード）。データは etym/<頭文字>.json（etym-src/build.py が作る）。
// ページ側は EikenEtym.slot(単語) を「語源」の文のすぐ下に入れるだけ。カードが画面に出たら自動で中身を読み込む。
(function () {
  var V = "2"; // データを作り直したら上げる
  var cache = {}, wait = {};
  var css = ".ef{display:flex;flex-wrap:wrap;align-items:center;gap:6px 0;margin:6px 0 6px}" +
    ".ef .efu{display:flex;align-items:center;max-width:100%}" +
    ".ef .efg{display:flex;flex-direction:column;align-items:center;min-width:0;max-width:100%}" +
    ".ef .efr{display:flex;align-items:center;gap:2px;max-width:100%}.ef .efr .pl{color:var(--sub);font-size:.75rem}" +
    ".ef .efn{border:1px solid var(--line);border-radius:10px;padding:2px 8px 3px;text-align:center;min-width:0;max-width:11em}" +
    ".ef .efn .l{display:block;font-size:.58rem;color:var(--sub);line-height:1.35}" +
    ".ef .efn .fm{display:block;font-size:.92rem;font-weight:800;line-height:1.3;font-family:Inter,\"Noto Sans JP\",sans-serif;word-break:break-word}" +
    ".ef .efn .m{display:block;font-size:.68rem;line-height:1.35}" +
    ".ef .efn.est{border-style:dashed}.ef .efn.est .fm{font-weight:700;opacity:.85}" +
    ".ef .efn .tag{display:inline-block;font-size:.52rem;border:1px solid var(--sub);color:var(--sub);border-radius:999px;padding:0 4px;margin-left:3px;vertical-align:1px}" +
    ".ef .efn.en{border:2px solid var(--accent)}.ef .efn.en .fm{color:var(--accent);font-size:1.02rem}" +
    ".ef .efa{display:flex;flex-direction:column;align-items:center;color:var(--sub);font-size:.56rem;line-height:1.2;padding:0 3px;text-align:center;max-width:7.4em;flex:none}" +
    ".ef .efa i{font-style:normal;font-size:.95rem;line-height:1}" +
    ".efb{display:flex;align-items:center;gap:3px 4px;margin:0 0 4px;font-size:.64rem;color:var(--sub);flex-wrap:wrap;line-height:1.35}" +
    ".efb b{color:var(--text);font-family:Inter,\"Noto Sans JP\",sans-serif}" +
    ".efb .c{border:1px solid var(--line);border-radius:999px;padding:0 6px}" +
    ".efp{display:flex;align-items:stretch;justify-content:center;gap:4px;margin:2px 0;flex-wrap:wrap}" +
    ".efp .p{border:1px solid var(--line);border-radius:9px;padding:2px 8px;text-align:center}" +
    ".efp .p b{display:block;font-size:.9rem;line-height:1.3;font-family:Inter,\"Noto Sans JP\",sans-serif}.efp .p span{font-size:.62rem;color:var(--sub)}" +
    ".efp .p.k{border-color:var(--accent)}.efp .p.k b{color:var(--accent)}.efp .plus{align-self:center;color:var(--sub);font-size:.75rem}" +
    ".efs{text-align:center;margin:4px 0 0;font-size:.8rem}.efnote{margin:6px 0 8px;font-size:.68rem;color:var(--sub);line-height:1.5}" +
    ".efsub{margin:6px 0 0;font-size:.62rem;font-weight:700;color:var(--sub);text-align:center}";
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function key(w) { var k = (w || "").charAt(0).toLowerCase(); return k >= "a" && k <= "z" ? k : "other"; }
  function en() { return document.documentElement.lang === "en" || (window.T && T("a", "b") === "b"); }
  function node(x) {
    return '<div class="efn' + (x[3] ? " " + x[3] : "") + '"><span class="l">' + esc(x[0]) + (x[3] === "est" ? '<span class="tag">' + (en() ? "reconstructed" : "推定") + "</span>" : "") +
      '</span><span class="fm" lang="en">' + esc(x[1]) + '</span><span class="m">' + esc(x[2]) + "</span></div>";
  }
  function html(e) {
    var h = '<div class="ef">', br = "";
    e.flow.forEach(function (s, i) {
      var g = '<div class="efr">' + s.n.map(node).join('<span class="pl">＋</span>') + "</div>";
      if (s.br) br += '<div class="efb"><span>' + esc(s.br[0]) + "</span>" + s.br.slice(1).map(function (b) { return '<span class="c"><b lang="en">' + esc(b[0]) + "</b> " + esc(b[1] || "") + "</span>"; }).join("") + "</div>";
      var p = i ? e.flow[i - 1] : null;
      h += '<div class="efu">' + (p ? '<div class="efa"><i>→</i>' + (p.a ? "<span>" + esc(p.a) + "</span>" : "") + "</div>" : "") + g + "</div>";
    });
    h += "</div>" + br;
    if (e.parts) {
      h += '<p class="efsub">' + (en() ? "Parts" : "分けてみると") + '</p><div class="efp">' + e.parts.map(function (p, i) {
        return (i ? '<span class="plus">＋</span>' : "") + '<div class="p' + (p[2] ? " k" : "") + '"><b lang="en">' + esc(p[0]) + "</b><span>" + esc(p[1] || "") + "</span></div>";
      }).join("") + "</div>";
      if (e.sum) h += '<p class="efs">' + esc(e.sum).replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>") + "</p>";
    }
    if (e.note) h += '<p class="efnote">' + esc(e.note) + "</p>";
    return h;
  }
  function load(k, cb) {
    if (cache[k]) return cb(cache[k]);
    if (wait[k]) return wait[k].push(cb);
    wait[k] = [cb];
    fetch("etym/" + k + ".json?v=" + V).then(function (r) { return r.ok ? r.json() : {}; }).catch(function () { return {}; }).then(function (d) {
      cache[k] = d; var l = wait[k]; wait[k] = null; l.forEach(function (f) { f(d); });
    });
  }
  function fill(el) {
    if (el.getAttribute("data-done")) return;
    el.setAttribute("data-done", "1");
    var w = el.getAttribute("data-w");
    load(key(w), function (d) { if (d[w]) el.innerHTML = html(d[w]); });
  }
  function scan(root) {
    var list = (root || document).querySelectorAll(".ef-slot:not([data-done])");
    for (var i = 0; i < list.length; i++) {
      var el = list[i], d = el.closest("details");
      if (!d || d.open) fill(el);
    }
  }
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  document.addEventListener("toggle", function (ev) { if (ev.target.open) scan(ev.target); }, true);
  var q = 0;
  new MutationObserver(function () { if (!q) { q = 1; requestAnimationFrame(function () { q = 0; scan(); }); } }).observe(document.documentElement, { childList: true, subtree: true });
  window.EikenEtym = {
    slot: function (w) { return '<div class="ef-slot" data-w="' + esc(w) + '"></div>'; },
    render: html
  };
})();
