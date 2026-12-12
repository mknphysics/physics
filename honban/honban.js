// =============================================
//  共テ本番モード（honban.html）
//  年度をえらぶ → 60分タイマーで解く → マークする → 採点 → まちがえた設問の解説へ
//  正解データは honban/keys.js（tools/honban/keys.py で作る）。
//  解答と結果はこの端末（localStorage）だけに残る。
// =============================================
(function () {
  "use strict";
  var KEYS = window.HONBAN_KEYS || [];
  var SK = "physics-hp-honban";
  var LIMIT = 60 * 60 * 1000;
  var CIRC = "⓪①②③④⑤⑥⑦⑧⑨";
  var CHOICES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0];

  var lang = "ja";
  try { lang = localStorage.getItem("physics-hp-lang") === "en" ? "en" : "ja"; } catch (e) {}
  function L(ja, en) { return lang === "en" ? en : ja; }
  document.documentElement.lang = lang;

  var st = load();
  function load() {
    try { var s = JSON.parse(localStorage.getItem(SK) || "{}"); s.ex = s.ex || {}; s.hist = s.hist || {}; return s; }
    catch (e) { return { ex: {}, hist: {} }; }
  }
  function save() { try { localStorage.setItem(SK, JSON.stringify(st)); } catch (e) {} }

  function find(id) { for (var i = 0; i < KEYS.length; i++) if (KEYS[i].id === id) return KEYS[i]; return null; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function testName(e) { return e.test === "共通テスト" ? L("共テ", "Common Test") : L("センター", "Center Test"); }
  function kindName(e) {
    if (/追試/.test(e.kind)) return L("追試", "Make-up");
    if (/第1日程/.test(e.kind)) return L("本試（第1日程）", "Main (Day 1)");
    return L("本試", "Main");
  }
  function title(e) { return testName(e) + " " + e.year + " " + kindName(e); }
  function qName(no) { return L("第" + no + "問", "Q" + no); }
  function key(q, m) { return q.no + "-" + m.k; }

  // ---------- 時間 ----------
  function used(x) { return (x.used || 0) + (x.run ? Date.now() - x.start : 0); }
  function mmss(ms) {
    var neg = ms < 0; ms = Math.abs(ms);
    var s = Math.floor(ms / 1000), m = Math.floor(s / 60);
    return (neg ? "-" : "") + m + ":" + String(s % 60).padStart(2, "0");
  }
  function pause(x) { if (x.run) { x.used = used(x); x.run = false; } }
  function resume(x) { if (!x.run) { x.start = Date.now(); x.run = true; } }

  // ---------- 採点 ----------
  // 返り値：{ total, max, perQ: [{no, got, max}], rows: {key: {st, got, max, grp}} }
  function score(e, x) {
    var ans = x.ans || {}, sel = e.sel ? (x.sel || e.sel[0]) : 0;
    var res = { total: 0, max: 0, perQ: [], rows: {} };
    e.q.forEach(function (q) {
      if (e.sel && e.sel.indexOf(q.no) >= 0 && q.no !== sel) return;
      var got = 0, max = 0;
      q.m.forEach(function (m) {
        var a = ans[key(q, m)], r = { got: 0, max: m.p, st: a == null ? "none" : "ng" };
        var inSet = null;
        q.g.forEach(function (g) { if (g.t === "set" && g.k.indexOf(m.k) >= 0) inSet = g; });
        if (inSet) r.st = a == null ? "none" : (inSet.a.indexOf(a) >= 0 ? "ok" : "ng");
        else if (a === m.a) { r.st = "ok"; r.got = m.p; }
        else if (a != null && m.alt && m.alt[a] != null) { r.st = "part"; r.got = m.alt[a]; }
        got += r.got; max += m.p;
        res.rows[key(q, m)] = r;
      });
      q.g.forEach(function (g) {
        var last = res.rows[q.no + "-" + g.k[g.k.length - 1]];
        if (g.t === "all") {
          var all = g.k.every(function (k) { var m = q.m.filter(function (mm) { return mm.k === k; })[0]; return ans[q.no + "-" + k] === m.a; });
          var p = all ? g.p : 0;
          got += p; max += g.p; last.grp = { got: p, max: g.p };
        } else if (g.t === "set") {
          var seen = {}, n = 0;
          g.k.forEach(function (k) { var a = ans[q.no + "-" + k]; if (a != null && g.a.indexOf(a) >= 0 && !seen[a]) { seen[a] = 1; n++; } });
          got += n * g.p; max += g.k.length * g.p; last.grp = { got: n * g.p, max: g.k.length * g.p, set: true };
        }
      });
      res.perQ.push({ no: q.no, got: got, max: max });
      res.total += got; res.max += max;
    });
    return res;
  }

  // ---------- 画面 ----------
  var view = document.getElementById("view");
  var clock = document.getElementById("clock");
  var titleEl = document.getElementById("title");
  var timer = null;

  function route() {
    clearInterval(timer); timer = null;
    clock.hidden = true;
    var h = decodeURIComponent(location.hash.slice(1)).split("/");
    var e = h[1] && find(h[1]);
    if (h[0] === "e" && e) return exam(e);
    if (h[0] === "r" && e && st.ex[e.id] && st.ex[e.id].done) return result(e);
    list();
  }
  window.addEventListener("hashchange", route);

  // 年度の一覧
  function list() {
    titleEl.textContent = L("共テ本番モード", "Common Test exam mode");
    document.title = titleEl.textContent + " | " + L("物理のHP", "Physics HP");
    var groups = [["共通テスト", L("共通テスト", "Common Test")], ["センター試験", L("センター試験", "Center Test")]];
    view.innerHTML = groups.map(function (g) {
      var items = KEYS.filter(function (e) { return e.test === g[0]; });
      return '<section class="hb-sec"><h2>' + esc(g[1]) + '</h2><div class="hb-years">' + items.map(function (e) {
        var x = st.ex[e.id], hs = st.hist[e.id] || [], last = hs[hs.length - 1];
        var badge = x && !x.done && x.ans && Object.keys(x.ans).length ? '<span class="hb-badge go">' + L("とちゅう", "in progress") + "</span>"
          : last ? '<span class="hb-badge">' + last.s + L(" 点", " pts") + "</span>" : "";
        var sub = /追試|第1日程/.test(e.kind) ? '<span class="hb-kind">' + esc(kindName(e)) + "</span>" : "";
        return '<a class="hb-year" href="#' + (x && x.done ? "r/" : "e/") + e.id + '"><b>' + e.year + "</b>" + sub + badge + "</a>";
      }).join("") + "</div></section>";
    }).join("");
    window.scrollTo(0, 0);
  }

  // マークシート
  function exam(e) {
    var x = st.ex[e.id];
    if (!x || x.done) { x = st.ex[e.id] = { ans: {}, used: 0, run: false }; save(); }
    if (e.sel && !x.sel) x.sel = e.sel[0];
    titleEl.textContent = title(e);
    document.title = title(e) + " | " + L("共テ本番モード", "Exam mode");
    clock.hidden = false;
    var started = x.used > 0 || x.run;
    var html = '<div class="hb-bar">' +
      (e.official ? '<a class="hb-link" href="' + esc(e.official) + '" target="_blank" rel="noopener">' + L("問題（大学入試センター）", "Questions (DNC)") + "</a>" : "") +
      '<span style="flex:1"></span>' +
      '<button class="hb-btn" id="pz"' + (started ? "" : " hidden") + "></button>" +
      '<button class="hb-btn main" id="go"' + (started ? " hidden" : "") + ">" + L("スタート", "Start") + "</button>" +
      "</div>";
    html += e.q.map(function (q) {
      var isSel = e.sel && e.sel.indexOf(q.no) >= 0, off = isSel && q.no !== x.sel;
      var head = '<h3 class="hb-q">' + qName(q.no) +
        (isSel ? ' <span class="hb-pick">' + e.sel.map(function (n) {
          return '<button class="hb-chip" data-sel="' + n + '" aria-pressed="' + (n === x.sel) + '">' + qName(n) + "</button>";
        }).join("") + "</span>" : "") + "</h3>";
      return '<section class="hb-card' + (off ? " off" : "") + '" data-q="' + q.no + '">' + head + q.m.map(function (m) {
        var a = x.ans[key(q, m)];
        return '<div class="hb-row"><span class="hb-k">' + esc(m.k) + '</span><span class="hb-bubs">' +
          CHOICES.map(function (c) {
            return '<button class="hb-bub" data-k="' + key(q, m) + '" data-c="' + c + '" aria-pressed="' + (a === c) + '" aria-label="' + esc(m.k) + " - " + c + '">' + c + "</button>";
          }).join("") + "</span></div>";
      }).join("") + "</section>";
    }).join("");
    html += '<div class="hb-end"><button class="hb-btn main" id="mark">' + L("採点する", "Score") + "</button></div>";
    view.innerHTML = html;

    view.querySelectorAll(".hb-bub").forEach(function (b) {
      b.onclick = function () {
        var k = b.dataset.k, c = +b.dataset.c;
        if (x.ans[k] === c) delete x.ans[k]; else x.ans[k] = c;
        view.querySelectorAll('.hb-bub[data-k="' + k + '"]').forEach(function (o) { o.setAttribute("aria-pressed", String(x.ans[k] === +o.dataset.c)); });
        save();
      };
    });
    view.querySelectorAll(".hb-chip").forEach(function (b) {
      b.onclick = function () {
        x.sel = +b.dataset.sel; save();
        view.querySelectorAll(".hb-chip").forEach(function (o) { o.setAttribute("aria-pressed", String(+o.dataset.sel === x.sel)); });
        view.querySelectorAll(".hb-card").forEach(function (c) {
          var n = +c.dataset.q; c.classList.toggle("off", e.sel.indexOf(n) >= 0 && n !== x.sel);
        });
      };
    });
    var go = document.getElementById("go"), pz = document.getElementById("pz");
    function paintPause() { pz.textContent = x.run ? L("一時停止", "Pause") : L("再開", "Resume"); }
    paintPause();
    go.onclick = function () { resume(x); save(); go.hidden = true; pz.hidden = false; paintPause(); tick(); };
    pz.onclick = function () { if (x.run) pause(x); else resume(x); save(); paintPause(); tick(); };
    document.getElementById("mark").onclick = function () {
      pause(x); x.done = true;
      var r = score(e, x);
      x.result = { s: r.total, max: r.max, at: Date.now(), t: x.used };
      (st.hist[e.id] = st.hist[e.id] || []).push({ s: r.total, at: Date.now(), t: x.used });
      if (st.hist[e.id].length > 20) st.hist[e.id].shift();
      save();
      location.hash = "r/" + e.id;
    };
    function tick() {
      var left = LIMIT - used(x);
      clock.textContent = mmss(left);
      clock.classList.toggle("over", left <= 0);
      clock.classList.toggle("paused", !x.run);
    }
    tick(); timer = setInterval(tick, 500);
    window.scrollTo(0, 0);
  }

  // 結果
  var onlyNg = true;
  function result(e) {
    var x = st.ex[e.id], r = score(e, x);
    titleEl.textContent = title(e);
    document.title = title(e) + " | " + L("結果", "Result");
    var t = x.result ? x.result.t : x.used;
    var hs = st.hist[e.id] || [];
    var html = '<section class="hb-score"><div class="hb-big"><b>' + r.total + "</b><span> / " + r.max + "</span></div>" +
      '<div class="hb-meta">' + L("かかった時間 ", "Time ") + mmss(t) + (t > LIMIT ? ' <span class="hb-over">' + L("（時間オーバー）", "(over time)") + "</span>" : "") +
      (e.est ? "<br>" + L("配点は目安", "Points are estimates") : "") + "</div>" +
      '<div class="hb-perq">' + r.perQ.map(function (p) {
        return '<div class="hb-pq"><span>' + qName(p.no) + '</span><span class="hb-meter"><i style="width:' + (p.max ? 100 * p.got / p.max : 0) + '%"></i></span><span class="hb-pts">' + p.got + "/" + p.max + "</span></div>";
      }).join("") + "</div>" +
      (hs.length > 1 ? '<div class="hb-hist">' + L("これまで ", "History ") + hs.slice(-6).map(function (h) { return h.s; }).join(" → ") + "</div>" : "") +
      "</section>";
    html += '<div class="hb-bar"><button class="hb-chip" id="ngonly" aria-pressed="' + onlyNg + '">' + L("まちがえたところだけ", "Mistakes only") + "</button></div>";
    var sel = e.sel ? (x.sel || e.sel[0]) : 0;
    html += e.q.map(function (q) {
      if (e.sel && e.sel.indexOf(q.no) >= 0 && q.no !== sel) return "";
      var rows = q.m.map(function (m) {
        var rr = r.rows[key(q, m)], a = x.ans[key(q, m)];
        var setG = null; q.g.forEach(function (g) { if (g.t === "set" && g.k.indexOf(m.k) >= 0) setG = g; });
        var right = setG ? setG.a.map(function (v) { return CIRC[v]; }).join(L("・", ", ")) + L("（順不同）", " (any order)") : CIRC[m.a];
        var mark = { ok: "○", part: "△", ng: "×", none: "×" }[rr.st];
        var pts = rr.max ? rr.got + "/" + rr.max : "";
        if (rr.grp) pts += (pts ? " " : "") + '<span class="hb-grp">' + (rr.grp.set ? "" : L("完答 ", "all ")) + rr.grp.got + "/" + rr.grp.max + "</span>";
        var bad = rr.st !== "ok" || (rr.grp && rr.grp.got < rr.grp.max);
        return '<tr class="' + (bad ? "bad" : "good") + '"><td class="hb-k">' + esc(m.k) + '</td><td class="hb-mk ' + rr.st + '">' + mark +
          "</td><td>" + (a == null ? "—" : CIRC[a]) + "</td><td>" + right + '</td><td class="hb-pts">' + pts +
          '</td><td><a class="hb-go" href="animations/' + esc(q.slug) + ".html#d-" + m.d + '">' + L("解説", "Solution") + "</a></td></tr>";
      }).join("");
      return '<section class="hb-card"><h3 class="hb-q">' + qName(q.no) + '</h3><table class="hb-tab"><thead><tr><th></th><th></th><th>' +
        L("マーク", "Yours") + "</th><th>" + L("正解", "Answer") + "</th><th>" + L("点", "Pts") + "</th><th></th></tr></thead><tbody>" + rows + "</tbody></table></section>";
    }).join("");
    html += '<div class="hb-end"><button class="hb-btn" id="again">' + L("もう一度", "Try again") + '</button><a class="hb-btn" href="#">' + L("年度をえらぶ", "Choose a year") + "</a></div>";
    view.innerHTML = html;
    if (!view.querySelector("tr.bad")) { onlyNg = false; document.getElementById("ngonly").hidden = true; }
    view.classList.toggle("ngonly", onlyNg);
    document.getElementById("ngonly").onclick = function () {
      onlyNg = !onlyNg; this.setAttribute("aria-pressed", String(onlyNg)); view.classList.toggle("ngonly", onlyNg);
    };
    document.getElementById("again").onclick = function () {
      st.ex[e.id] = { ans: {}, used: 0, run: false }; save(); location.hash = "e/" + e.id;
    };
    window.scrollTo(0, 0);
  }

  route();
})();
