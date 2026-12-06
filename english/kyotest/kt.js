// 共テ英語の大問ページを描く。データは各ページの window.KT
// KT = {year, q, title, lead, meta:[[名前,値]], parts:[{label, scene, paras:[{head, sum, role, mood, sig, g:[{id, en}]}], qs:[{no, ask, ans, why, g:[id]}]}]}
// role：起・承・転・結（または 導入・例・結論 など短く）。mood：+（ポジティブ）・-（ネガティブ）・0（ふつう）。sig：流れが変わる合図のことば（However など）
// 本文は全文を載せず、段落の要約（自作）と、答えの根拠になる文だけを短く引用する
(function () {
  const K = window.KT, root = document.getElementById("kt");
  const EN = window.KT_EN || {}; // 日本語 → やさしい英語。英語を出して、押すと日本語訳
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const gq = {}; // 根拠の id → 根拠（文の組み立て p を出すため）
  K.parts.forEach((p) => p.paras.forEach((a) => (a.g || []).forEach((g) => (gq[g.id] = g))));
  const owner = {}; // 根拠の id → 問の番号
  K.parts.forEach((p) => p.qs.forEach((q) => q.g.forEach((id) => (owner[id] = owner[id] || q.no))));
  const T = (s) => (s && EN[s] ? `<span class="tx" role="button" tabindex="0"><span class="e">${esc(EN[s])}</span><span class="j">${esc(s)}</span></span>` : esc(s || ""));
  // 見出し（英語＋小さく日本語）
  const H = (en, ja) => `<h4><span class="he">${en}</span><small>${ja}</small></h4>`;
  const TRAP = { "正解": "Correct", "すりかえ": "Switched", "本文にない": "Not in the text", "言いすぎ": "Says too much", "本文と逆": "Opposite", "数字ちがい": "Wrong number", "半分だけ": "Only half right",
    "列ちがい": "Wrong column", "人ちがい": "Wrong person", "流れちがい": "Wrong flow", "気持ちが逆": "Wrong feeling", "意見": "Opinion", "事実": "Fact", "＋だけ": "Only praise", "ルールちがい": "Wrong rule",
    "的はずれ": "Off the point", "条件見おとし": "Missed a condition", "計算ミスのワナ": "Calculation trap", "先走り": "Too early a step", "時期ちがい": "Wrong time", "一部だけ": "Only a part", "一部だけ・本文にない": "Only a part / Not in the text",
    "同一人物のワナ": "Same-person trap", "重みちがい": "Wrong importance", "比べすぎ": "Wrong comparison", "順番ちがい": "Wrong order", "目的ちがい": "Doesn't fit the goal", "かたよりすぎ": "Too one-sided",
    "時刻ちがい": "Wrong time", "早すぎ": "Too early", "遅すぎ": "Too late", "使う": "Used", "入らない": "Not included", "意見・本文にない": "Opinion / Not in the text",
    "1番目": "1st", "2番目": "2nd", "3番目": "3rd", "4番目": "4th" };
  const trap = (t) => `<span class="trap${t === "正解" ? " ok" : ""}"><span class="he">${esc(TRAP[t] || t)}</span><span class="hj">${esc(t)}</span></span>`;
  // 覚えておくべき単語：サイトの単語リストにある語は「級・品詞」を出し、押すと「単語リストへ」「☆お気に入り」（window.KT_W = {単語: [級id, 級, 品詞, 見出し語]}）
  const KW = window.KT_W || {};
  const GKEY = { p2: "eiken-p2-v1", g2: "eiken-2-v1", pre1: "eiken-pre1-v1", g1: "eiken-1-v1", yshk: "eiken-yshk-v1" };
  const POSJ = { v: "動", n: "名", adj: "形", adv: "副", prep: "前", conj: "接", phr: "句" };
  const posText = (g, p) => String(p || "").split("/").map((x) => (g === "g1" ? x + "." : POSJ[x] || x)).join(g === "g1" ? " " : "・");
  const listUrl = (g, w) => (g === "yshk" ? "../eiken-yshk-list.html" : `../eiken-all-list.html#${g}/${encodeURIComponent(w)}`);
  function favStore(g) { try { const r = JSON.parse(localStorage.getItem(GKEY[g]) || "null"); return r && r.w ? r : { w: {}, opt: {} }; } catch (e) { return { w: {}, opt: {} }; } }
  const isFav = (g, w) => !!(favStore(g).fav || {})[w];
  function toggleFav(g, w) { const st = favStore(g); st.fav = st.fav || {}; if (st.fav[w]) delete st.fav[w]; else st.fav[w] = Date.now(); try { localStorage.setItem(GKEY[g], JSON.stringify(st)); } catch (e) {} return !!st.fav[w]; }
  function wordLi(w, m) {
    const k = KW[w];
    if (!k) return `<li><span class="en">${esc(w)}</span>${esc(m)}</li>`;
    const [g, gname, pos, head] = k, on = isFav(g, head);
    return `<li class="wl" data-g="${g}" data-h="${esc(head)}"><span class="wtop"><span class="en">${esc(w)}</span>${esc(m)}<span class="gb">${esc(gname)}</span>${pos ? `<span class="ps">${esc(posText(g, pos))}</span>` : ""}</span>
      <span class="wact"><a class="wlist" href="${listUrl(g, head)}">単語リストへ →</a><button class="wfav" type="button" aria-pressed="${on}">${on ? "★ お気に入り" : "☆ お気に入り"}</button></span></li>`;
  }
  const moodCls = (m) => (m === "+" ? "p" : m === "-" ? "n" : "z");
  const moodIcon = (m) => (m === "+" ? "☀" : m === "-" ? "☁" : "・");
  // 段落の流れ（起承転結と気持ちの波）。はじめは隠しておき、自分で考えてから押して見る
  function flow(p) {
    const a = p.paras.filter((x) => x.role || x.mood);
    if (a.length < 2) return "";
    const n = a.length, W = 100 / n, y = (m) => (m === "+" ? 8 : m === "-" ? 32 : 20);
    const pts = a.map((x, i) => `${(i + 0.5) * W},${y(x.mood)}`).join(" ");
    return `<div class="flow"><button class="fbtn" type="button">${a.some((x) => x.role) ? "流れを見る（起承転結・＋−）" : "流れを見る（＋−）"}</button>
      <div class="fbody">
        <div class="wave"><svg viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true"><line x1="0" y1="20" x2="100" y2="20" class="mid"/><polyline points="${pts}"/></svg>
        ${a.map((x, i) => `<i class="dot c${moodCls(x.mood)}" style="left:${(i + 0.5) * W}%;top:${(y(x.mood) / 40) * 100}%"></i>`).join("")}</div>
        <div class="fchips" style="grid-template-columns:repeat(${n},1fr)">${a.map((x) => `<div class="fc m${moodCls(x.mood)}"><b>${esc(x.role || "")}</b><span>${esc(x.head || "")}</span>${x.sig ? `<i>${esc(x.sig)}</i>` : ""}</div>`).join("")}</div>
      </div></div>`;
  }
  // 解説：正解・設問のねらい(aim)・解く手順(steps)・根拠の見つけ方(find)・解答の根拠(why)・言いかえ(para)・選択肢について(ch：[記号, ワナの種類, 考察])・ひっかかる人の考え方(miss)・覚えておくべき単語(words)
  function ansHtml(q) {
    let h = `<p class="a"><span class="he">Answer</span><span class="hj">正解</span>　${T(q.ans)}</p>`;
    if (q.aim) h += `${H("What this question tests", "設問のねらい")}<p>${T(q.aim)}</p>`;
    if (q.steps && q.steps.length) h += `${H("Steps", "解く手順")}<ol class="st">${q.steps.map((x) => `<li>${T(x)}</li>`).join("")}</ol>`;
    if (q.find) h += `${H("How to find the evidence", "解答の根拠を見つけるためには")}<p>${T(q.find)}</p>`;
    h += `${H("Evidence", "解答の根拠")}<p>${T(q.why)}</p>`;
    const ps = q.g.map((id) => gq[id]).filter((g) => g && g.p);
    if (ps.length) h += `<div class="svoc">${H("Sentence structure", "文の組み立て")}${ps.map((g) => `<p class="parse">${g.p.split("|").map((t) => { const k = t.indexOf(":"); const r = t.slice(0, k), w = t.slice(k + 1); return `<span class="pr r${esc(r.replace(/[^A-Za-z]/g, ""))}"><i>${esc(r)}</i>${esc(w)}</span>`; }).join(" ")}</p>`).join("")}<p class="legend">S subject 主語 ・ V verb 動詞 ・ O object 目的語 ・ C complement 補語 ・ M modifier 修飾（いつ・どこ・なぜ） ・ X connector つなぎ ・ 真S real subject 本当の主語（it は形だけ）</p></div>`;
    if (q.para && q.para.length) h += `${H("Paraphrase", "言いかえ")}<ul class="para2">${q.para.map(([a, b]) => `<li><span class="en">${esc(a)}</span><span class="ar">→</span><span class="en ok">${esc(b)}</span></li>`).join("")}</ul>`;
    if (q.ch && q.ch.length) h += `${H("About the choices", "選択肢について")}<ul class="ch">${q.ch.map(([m, t, c]) => `<li><b>${esc(m)}</b>${t ? trap(t) : ""}${T(c)}</li>`).join("")}</ul>`;
    if (q.miss) h += `${H("Why people get it wrong", "ひっかかる人の考え方")}<p>${T(q.miss)}</p>`;
    if (q.words && q.words.length) h += `${H("Words to remember", "覚えておくべき単語")}<ul class="wd">${q.words.map(([w, m]) => wordLi(w, m)).join("")}</ul>`;
    return h;
  }
  document.title = `共テ ${K.year} 第${K.q}問 | 過去問研究`;
  root.innerHTML = `
    <a class="back" href="../../#past/%E8%8B%B1%E8%AA%9E/%E5%85%B1%E9%80%9A%E3%83%86%E3%82%B9%E3%83%88">← 共通テスト 英語</a>
    <p class="crumb">共通テスト ${K.year} リーディング</p>
    <h1>第${K.q}問　${esc(K.title)}</h1>
    <p class="lead"><span class="he">Tap a question, and the evidence will shine in the text.<br></span><span class="sub he">英文を押すと日本語訳が出ます。</span> <button class="jaall" type="button">日本語訳をぜんぶ出す</button> <button class="jaonly" type="button">解説を日本語だけにする</button> <button class="svbtn" type="button">SVOCを消す</button></p>
    <div class="qbar">${K.parts.map((p) => p.qs.map((q) => `<button class="qb" type="button" data-q="${esc((p.label || "") + q.no)}">${esc(p.label || "")} Q${q.no}</button>`).join("")).join("")}</div>
    <div class="meta">${(K.meta || []).map(([k, v]) => `<span>${esc(k)} <b>${esc(v)}</b></span>`).join("")}</div>
    ${K.parts.map((p) => `<section class="part">
      ${p.label ? `<h2><span class="pl">${esc(p.label)}</span>${esc(p.name || "")}</h2>` : ""}
      <p class="scene">${T(p.scene)}</p>
      ${p.pre && p.pre.length ? `<div class="pre"><p class="pt"><span class="he">Before you read </span><small>読む前に</small></p><ul>${p.pre.map((x) => `<li>${T(x)}</li>`).join("")}</ul></div>` : ""}
      ${flow(p)}
      ${p.paras.map((a) => `<div class="para${a.mood ? " m" + moodCls(a.mood) : ""}">
        ${a.head || a.role ? `<p class="ph">${a.role ? `<span class="rl">${esc(a.role)}</span>` : ""}${a.mood ? `<span class="md">${moodIcon(a.mood)}</span>` : ""}${esc(a.head || "")}${a.sig ? `<span class="sig">${esc(a.sig)}</span>` : ""}</p>` : ""}
        <p class="sum">${T(a.sum)}</p>
        ${a.tip ? `<p class="tip"><b><span class="he">How to read</span><span class="hj">読み方</span></b>${T(a.tip)}</p>` : ""}
        ${(a.g || []).map((g) => `<span class="g" id="g-${g.id}"><span class="gh"></span><span class="gn">問${owner[g.id] || ""}</span><span class="ge">${esc(g.en)}</span></span>`).join("")}
      </div>`).join("")}
      <div class="qs">${p.qs.map((q) => `<div class="q" id="q-${esc((p.label || "") + q.no)}" data-g="${q.g.join(" ")}">
        <p class="qt"><b>Q${q.no}</b>${T(q.ask)}</p>
        ${q.hint ? `<p class="hint">🔍 ${T(q.hint)}</p>` : ""}
        <button class="btn" type="button"><span class="he">Answer &amp; evidence</span><span class="hj">答えと根拠</span> ✨</button>
        <div class="ans">${ansHtml(q)}</div>
      </div>`).join("")}</div>
    </section>`).join("")}
    <p class="note">Source 出典：${esc(K.source || "")}。英文は答えの根拠になる文だけを引用しています（全文は問題冊子で）。要約・解説は自作です。</p>`;

  function sparkle(el) {
    const r = el.getBoundingClientRect(), box = el;
    for (let i = 0; i < 22; i++) {
      const s = document.createElement("span");
      s.className = "spark";
      s.style.left = Math.random() * r.width + "px";
      s.style.top = Math.random() * r.height + "px";
      s.style.setProperty("--dx", (Math.random() - 0.5) * 80 + "px");
      s.style.setProperty("--dy", (Math.random() - 0.5) * 60 - 10 + "px");
      s.style.animationDelay = Math.random() * 0.35 + "s";
      box.appendChild(s);
      setTimeout(() => s.remove(), 1400);
    }
  }
  // 「解説を日本語だけにする」：英語が苦手な人向け。この端末に覚えておく
  const ONLY_KEY = "kyotest-ja-only";
  function setOnly(on) {
    document.body.classList.toggle("ja-only", on);
    const b = root.querySelector(".jaonly"); if (b) b.textContent = on ? "解説を英語にもどす" : "解説を日本語だけにする";
    try { on ? localStorage.setItem(ONLY_KEY, "1") : localStorage.removeItem(ONLY_KEY); } catch (e) {}
  }
  try { if (localStorage.getItem(ONLY_KEY)) setOnly(true); } catch (e) {}
  // SVOC を出す・消すときの効果音（Web Audio で作る。出す＝キラッと上がる音、消す＝シュッと下がる音）
  let AC = null;
  function sfx(show) {
    try {
      AC = AC || new (window.AudioContext || window.webkitAudioContext)();
      if (AC.state === "suspended") AC.resume();
      const t = AC.currentTime, out = AC.createGain(); out.gain.value = 0.18; out.connect(AC.destination);
      if (show) {
        [880, 1320, 1760, 2640].forEach((f, i) => {
          const o = AC.createOscillator(), g = AC.createGain(), t0 = t + i * 0.055;
          o.type = "triangle"; o.frequency.setValueAtTime(f, t0);
          g.gain.setValueAtTime(0, t0); g.gain.linearRampToValueAtTime(0.9, t0 + 0.01); g.gain.exponentialRampToValueAtTime(0.001, t0 + 0.35);
          o.connect(g); g.connect(out); o.start(t0); o.stop(t0 + 0.4);
        });
      } else {
        const len = 0.28, buf = AC.createBuffer(1, Math.floor(AC.sampleRate * len), AC.sampleRate), d = buf.getChannelData(0);
        for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length);
        const n = AC.createBufferSource(), bp = AC.createBiquadFilter(), g = AC.createGain();
        n.buffer = buf; bp.type = "bandpass"; bp.Q.value = 1.2;
        bp.frequency.setValueAtTime(4000, t); bp.frequency.exponentialRampToValueAtTime(500, t + len);
        g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(1.4, t + 0.04); g.gain.exponentialRampToValueAtTime(0.001, t + len);
        n.connect(bp); bp.connect(g); g.connect(out); n.start(t); n.stop(t + len);
      }
    } catch (e) {}
  }
  // 「SVOCを消す」：文の組み立て（色分け）を隠す。これも端末に覚える
  const SV_KEY = "kyotest-no-svoc";
  function setNoSv(on) {
    document.body.classList.toggle("no-svoc", on);
    const b = root.querySelector(".svbtn"); if (b) b.textContent = on ? "SVOCを出す" : "SVOCを消す";
    try { on ? localStorage.setItem(SV_KEY, "1") : localStorage.removeItem(SV_KEY); } catch (e) {}
  }
  try { if (localStorage.getItem(SV_KEY)) setNoSv(true); } catch (e) {}
  root.addEventListener("click", (e) => {
    const pa = e.target.closest(".parse");
    if (pa && document.body.classList.contains("no-svoc")) { const on = pa.classList.toggle("on"); sfx(on); if (on) { pa.classList.remove("pop"); void pa.offsetWidth; pa.classList.add("pop"); } return; }
    const wf = e.target.closest(".wfav");
    if (wf) { const li = wf.closest(".wl"); const on = toggleFav(li.dataset.g, li.dataset.h); wf.setAttribute("aria-pressed", on); wf.textContent = on ? "★ お気に入り" : "☆ お気に入り"; return; }
    const wl = e.target.closest(".wl");
    if (wl && !e.target.closest("a")) { wl.classList.toggle("open"); return; }
    const sv = e.target.closest(".svbtn");
    if (sv) { const hide = !document.body.classList.contains("no-svoc"); setNoSv(hide); sfx(!hide); if (!hide) document.querySelectorAll(".parse").forEach((x) => { x.classList.remove("pop"); void x.offsetWidth; x.classList.add("pop"); }); return; }
    const only = e.target.closest(".jaonly");
    if (only) { setOnly(!document.body.classList.contains("ja-only")); return; }
    const all = e.target.closest(".jaall");
    if (all) { const on = document.body.classList.toggle("showja"); all.textContent = on ? "日本語訳をしまう" : "日本語訳をぜんぶ出す"; return; }
    const tx = e.target.closest(".tx");
    if (tx && !e.target.closest("button")) { tx.classList.toggle("show"); return; }
    const f = e.target.closest(".fbtn");
    if (f) { f.parentNode.classList.toggle("open"); return; }
    const qb = e.target.closest(".qb");
    const b = qb ? document.querySelector(`#q-${qb.dataset.q} .btn`) : e.target.closest(".q .btn");
    if (!b) return;
    const q = b.closest(".q");
    document.querySelectorAll(".qb").forEach((x) => x.classList.toggle("on", x === qb));
    q.classList.add("open");
    const gs = q.dataset.g.split(" ").map((id) => document.getElementById("g-" + id)).filter(Boolean);
    if (!gs.length) return;
    gs[0].scrollIntoView({ behavior: "smooth", block: "center" });
    setTimeout(() => gs.forEach((g, k) => setTimeout(() => {
      g.classList.add("on");
      g.classList.remove("flash"); void g.offsetWidth; g.classList.add("flash");
      sparkle(g);
    }, k * 350)), 450);
  });
})();
