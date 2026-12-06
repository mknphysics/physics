// 共テ英語の大問ページを描く。データは各ページの window.KT
// KT = {year, q, title, lead, meta:[[名前,値]], parts:[{label, scene, paras:[{head, sum, role, mood, sig, g:[{id, en}]}], qs:[{no, ask, ans, why, g:[id]}]}]}
// role：起・承・転・結（または 導入・例・結論 など短く）。mood：+（ポジティブ）・-（ネガティブ）・0（ふつう）。sig：流れが変わる合図のことば（However など）
// 本文は全文を載せず、段落の要約（自作）と、答えの根拠になる文だけを短く引用する
(function () {
  const K = window.KT, root = document.getElementById("kt");
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const owner = {}; // 根拠の id → 問の番号
  K.parts.forEach((p) => p.qs.forEach((q) => q.g.forEach((id) => (owner[id] = owner[id] || q.no))));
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
  // 解説：正解・設問のねらい(aim)・解く手順(steps)・解答の根拠(why)・言いかえ(para)・選択肢について(ch：[記号, ワナの種類, 考察])・ひっかかる人の考え方(miss)・覚えておくべき単語(words)
  function ansHtml(q) {
    let h = `<p class="a">正解　${esc(q.ans)}</p>`;
    if (q.aim) h += `<h4>設問のねらい</h4><p>${esc(q.aim)}</p>`;
    if (q.steps && q.steps.length) h += `<h4>解く手順</h4><ol class="st">${q.steps.map((x) => `<li>${esc(x)}</li>`).join("")}</ol>`;
    h += `<h4>解答の根拠</h4><p>${esc(q.why)}</p>`;
    if (q.para && q.para.length) h += `<h4>言いかえ</h4><ul class="para2">${q.para.map(([a, b]) => `<li><span class="en">${esc(a)}</span><span class="ar">→</span><span class="en ok">${esc(b)}</span></li>`).join("")}</ul>`;
    if (q.ch && q.ch.length) h += `<h4>選択肢について</h4><ul class="ch">${q.ch.map(([m, t, c]) => `<li><b>${esc(m)}</b>${t ? `<span class="trap${t === "正解" ? " ok" : ""}">${esc(t)}</span>` : ""}${esc(c)}</li>`).join("")}</ul>`;
    if (q.miss) h += `<h4>ひっかかる人の考え方</h4><p>${esc(q.miss)}</p>`;
    if (q.words && q.words.length) h += `<h4>覚えておくべき単語</h4><ul class="wd">${q.words.map(([w, m]) => `<li><span class="en">${esc(w)}</span>${esc(m)}</li>`).join("")}</ul>`;
    return h;
  }
  document.title = `共テ ${K.year} 第${K.q}問 | 過去問研究`;
  root.innerHTML = `
    <a class="back" href="../../#past/%E8%8B%B1%E8%AA%9E/%E5%85%B1%E9%80%9A%E3%83%86%E3%82%B9%E3%83%88">← 共通テスト 英語</a>
    <p class="crumb">共通テスト ${K.year} リーディング</p>
    <h1>第${K.q}問　${esc(K.title)}</h1>
    <p class="lead">${esc(K.lead || "問いを押すと、答えの根拠が本文の中で光ります。")}</p>
    <div class="qbar">${K.parts.map((p) => p.qs.map((q) => `<button class="qb" type="button" data-q="${esc((p.label || "") + q.no)}">${esc(p.label || "")}問${q.no}</button>`).join("")).join("")}</div>
    <div class="meta">${(K.meta || []).map(([k, v]) => `<span>${esc(k)} <b>${esc(v)}</b></span>`).join("")}</div>
    ${K.parts.map((p) => `<section class="part">
      ${p.label ? `<h2><span class="pl">${esc(p.label)}</span>${esc(p.name || "")}</h2>` : ""}
      <p class="scene">${esc(p.scene)}</p>
      ${flow(p)}
      ${p.paras.map((a) => `<div class="para${a.mood ? " m" + moodCls(a.mood) : ""}">
        ${a.head || a.role ? `<p class="ph">${a.role ? `<span class="rl">${esc(a.role)}</span>` : ""}${a.mood ? `<span class="md">${moodIcon(a.mood)}</span>` : ""}${esc(a.head || "")}${a.sig ? `<span class="sig">${esc(a.sig)}</span>` : ""}</p>` : ""}
        <p class="sum">${esc(a.sum)}</p>
        ${(a.g || []).map((g) => `<span class="g" id="g-${g.id}"><span class="gh"></span><span class="gn">問${owner[g.id] || ""}</span><span class="ge">${esc(g.en)}</span></span>`).join("")}
      </div>`).join("")}
      <div class="qs">${p.qs.map((q) => `<div class="q" id="q-${esc((p.label || "") + q.no)}" data-g="${q.g.join(" ")}">
        <p class="qt"><b>問${q.no}</b>${esc(q.ask)}</p>
        <button class="btn" type="button">答えと根拠 ✨</button>
        <div class="ans">${ansHtml(q)}</div>
      </div>`).join("")}</div>
    </section>`).join("")}
    <p class="note">本文は要約と、根拠の文の引用だけです（全文は問題冊子で）。要約・解説は自作。</p>`;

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
  root.addEventListener("click", (e) => {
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
