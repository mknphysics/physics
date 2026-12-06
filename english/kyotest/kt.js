// 共テ英語の大問ページを描く。データは各ページの window.KT
// KT = {year, q, title, lead, meta:[[名前,値]], parts:[{label, scene, paras:[{head, sum, g:[{id, en}]}], qs:[{no, ask, ans, why, g:[id]}]}]}
// 本文は全文を載せず、段落の要約（自作）と、答えの根拠になる文だけを短く引用する
(function () {
  const K = window.KT, root = document.getElementById("kt");
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const owner = {}; // 根拠の id → 問の番号
  K.parts.forEach((p) => p.qs.forEach((q) => q.g.forEach((id) => (owner[id] = owner[id] || q.no))));
  document.title = `共テ ${K.year} 第${K.q}問 | 過去問研究`;
  root.innerHTML = `
    <a class="back" href="../../#past/%E8%8B%B1%E8%AA%9E/%E5%85%B1%E9%80%9A%E3%83%86%E3%82%B9%E3%83%88">← 共通テスト 英語</a>
    <p class="crumb">共通テスト ${K.year} リーディング</p>
    <h1>第${K.q}問　${esc(K.title)}</h1>
    <p class="lead">${esc(K.lead || "問いを押すと、答えの根拠が本文の中で光ります。")}</p>
    <div class="meta">${(K.meta || []).map(([k, v]) => `<span>${esc(k)} <b>${esc(v)}</b></span>`).join("")}</div>
    ${K.parts.map((p) => `<section class="part">
      ${p.label ? `<h2><span class="pl">${esc(p.label)}</span>${esc(p.name || "")}</h2>` : ""}
      <p class="scene">${esc(p.scene)}</p>
      ${p.paras.map((a) => `<div class="para">
        ${a.head ? `<p class="ph">${esc(a.head)}</p>` : ""}
        <p class="sum">${esc(a.sum)}</p>
        ${(a.g || []).map((g) => `<span class="g" id="g-${g.id}"><span class="gh"></span><span class="gn">問${owner[g.id] || ""}</span><span class="ge">${esc(g.en)}</span></span>`).join("")}
      </div>`).join("")}
      <div class="qs">${p.qs.map((q) => `<div class="q" data-g="${q.g.join(" ")}">
        <p class="qt"><b>問${q.no}</b>${esc(q.ask)}</p>
        <button class="btn" type="button">答えと根拠 ✨</button>
        <div class="ans"><p class="a" style="margin:0">${esc(q.ans)}</p><p style="margin:4px 0 0">${esc(q.why)}</p></div>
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
    const b = e.target.closest(".q .btn");
    if (!b) return;
    const q = b.closest(".q");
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
