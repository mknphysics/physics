// =============================================
//  トップページのアニメーション（18パターン、タップで切りかえ）
//  HeroAnim.mount(要素) で、その中の canvas に描きます。
// =============================================
const HeroAnim = (function () {
  const S = 340; // 描く大きさ
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const lerp = (a, b, t) => a + (b - a) * t;
  const ease = (t) => (t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
  function gradStroke(g) {
    const gr = g.createLinearGradient(0, 0, S, S); gr.addColorStop(0, "#8fb0ff"); gr.addColorStop(1, "#c9a6ff"); return gr;
  }
  function glowDot(g, x, y, r, color, glow) {
    const gr = g.createRadialGradient(x, y, 0, x, y, glow);
    gr.addColorStop(0, color); gr.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, glow, 0, 7); g.fill();
    if (r) { g.fillStyle = "#fff"; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
  }

  // ---------- 1. 電子のジャンプと光 ----------
  function electron(g) {
    const cx = S / 2, cy = S / 2, R = [52, 96, 140];
    const COL = { "2-1": "#7aa2ff", "1-0": "#b48cff", "2-0": "#e07cff" };
    let level = 2, from = 2, to = 2, t = 1, ang = 0, wait = 1.2;
    const photons = [];
    return {
      draw(dt) {
        const stroke = gradStroke(g);
        R.forEach((r, k) => {
          g.strokeStyle = stroke; g.globalAlpha = k === level || (t < 1 && (k === from || k === to)) ? .75 : .35;
          g.lineWidth = 1.3; g.setLineDash(k === level ? [] : [3, 5]);
          g.beginPath(); g.arc(cx, cy, r, 0, 7); g.stroke();
        });
        g.setLineDash([]); g.globalAlpha = 1;
        const ng = g.createRadialGradient(cx, cy, 0, cx, cy, 26);
        ng.addColorStop(0, "rgba(201,166,255,.9)"); ng.addColorStop(.45, "rgba(143,176,255,.5)"); ng.addColorStop(1, "rgba(143,176,255,0)");
        g.fillStyle = ng; g.beginPath(); g.arc(cx, cy, 26, 0, 7); g.fill();
        g.fillStyle = stroke; g.beginPath(); g.arc(cx, cy, 9, 0, 7); g.fill();
        const r = t >= 1 ? R[level] : lerp(R[from], R[to], ease(t));
        ang += dt * 95 / Math.pow(r, 1.2) * 1.6;
        if (t < 1) { t += dt / .45; if (t >= 1) { t = 1; level = to; } }
        else if ((wait -= dt) <= 0) {
          from = level; to = [0, 1, 2].filter((k) => k !== level)[Math.random() < .5 ? 0 : 1];
          const key = Math.max(from, to) + "-" + Math.min(from, to);
          const ex = cx + Math.cos(ang) * R[from], ey = cy + Math.sin(ang) * R[from];
          const dir = ang + (Math.random() - .5) * 1.2;
          if (to < from) photons.push({ x: ex, y: ey, dir, d: 0, color: COL[key], out: true });
          else photons.push({ x: ex + Math.cos(dir) * 170, y: ey + Math.sin(dir) * 170, dir: dir + Math.PI, d: 0, color: COL[key], out: false });
          t = 0; wait = 1.4 + Math.random() * 1.4;
        }
        for (let i = photons.length - 1; i >= 0; i--) {
          const p = photons[i]; p.d += dt * 210;
          const L = 46, k = 2 * Math.PI / 11, cs = Math.cos(p.dir), sn = Math.sin(p.dir);
          g.strokeStyle = p.color; g.lineWidth = 2; g.globalAlpha = p.out ? Math.max(0, 1 - p.d / 190) : Math.min(1, p.d / 60);
          g.shadowColor = p.color; g.shadowBlur = 10;
          g.beginPath();
          for (let s = 0; s <= L; s += 1.5) {
            const along = p.d - s, w = Math.sin(k * along - p.d * .25) * 5 * Math.sin(Math.PI * s / L);
            const x = p.x + cs * along - sn * w, y = p.y + sn * along + cs * w;
            s ? g.lineTo(x, y) : g.moveTo(x, y);
          }
          g.stroke(); g.shadowBlur = 0; g.globalAlpha = 1;
          if (p.d > (p.out ? 200 : 170)) photons.splice(i, 1);
        }
        const flash = t < 1 ? Math.sin(Math.PI * t) : 0;
        glowDot(g, cx + Math.cos(ang) * r, cy + Math.sin(ang) * r, 4.5, `rgba(201,166,255,${.35 + .5 * flash})`, 16 + 14 * flash);
      },
    };
  }

  // ---------- 2. 電場の矢印（−の電荷が指やマウスについてくる） ----------
  function field(g) {
    const pos = { x: S * .32, y: S * .5 }, neg = { x: S * .7, y: S * .5 }, step = 22;
    let target = null, idle = 0;
    function E(x, y) {
      let ex = 0, ey = 0;
      for (const [q, p] of [[1, pos], [-1, neg]]) {
        const dx = x - p.x, dy = y - p.y, r2 = dx * dx + dy * dy + 40, r = Math.sqrt(r2);
        ex += q * dx / (r2 * r); ey += q * dy / (r2 * r);
      }
      return { x: ex, y: ey };
    }
    function charge(x, y, col, sign) {
      glowDot(g, x, y, 0, col, 24);
      g.fillStyle = col; g.beginPath(); g.arc(x, y, 10, 0, 7); g.fill();
      g.fillStyle = "#0a0f1f"; g.font = "800 15px Inter, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
      g.fillText(sign, x, y + 1);
    }
    return {
      point(p) { target = p; idle = 0; },
      leave() { target = null; },
      draw(dt, time) {
        idle += dt;
        const auto = { x: S / 2 + Math.cos(time * .6) * 105, y: S / 2 + Math.sin(time * .9) * 95 };
        const tg = target && idle < 3 ? { x: Math.max(14, Math.min(S - 14, target.x)), y: Math.max(14, Math.min(S - 14, target.y)) } : auto;
        neg.x = lerp(neg.x, tg.x, 1 - Math.exp(-dt * 6)); neg.y = lerp(neg.y, tg.y, 1 - Math.exp(-dt * 6));
        const stroke = gradStroke(g);
        g.strokeStyle = stroke; g.fillStyle = stroke; g.lineWidth = 1.4;
        for (let y = step / 2; y < S; y += step) for (let x = step / 2; x < S; x += step) {
          const f = E(x, y), m = Math.hypot(f.x, f.y);
          if (!m) continue;
          const edge = Math.max(0, 1 - Math.pow(Math.hypot(x - S / 2, y - S / 2) / (S * .52), 4));
          if (Math.min(Math.hypot(x - pos.x, y - pos.y), Math.hypot(x - neg.x, y - neg.y)) < 12) continue;
          const s = Math.max(0, Math.min(1, Math.log10(m * 1e5) / 2.6));
          const len = 7 + 9 * s, ux = f.x / m, uy = f.y / m;
          g.globalAlpha = (.3 + .7 * s) * edge;
          const x2 = x + ux * len / 2, y2 = y + uy * len / 2;
          g.beginPath(); g.moveTo(x - ux * len / 2, y - uy * len / 2); g.lineTo(x2, y2); g.stroke();
          g.beginPath(); g.moveTo(x2 + ux * 2, y2 + uy * 2);
          g.lineTo(x2 - ux * 3.5 - uy * 3, y2 - uy * 3.5 + ux * 3); g.lineTo(x2 - ux * 3.5 + uy * 3, y2 - uy * 3.5 - ux * 3); g.fill();
        }
        g.globalAlpha = 1;
        charge(pos.x, pos.y, "#ff8fb1", "+");
        charge(neg.x, neg.y, "#7fb2ff", "−");
      },
    };
  }

  // ---------- 3. 惑星の軌道 ----------
  function planets(g) {
    const cx = S / 2, cy = S / 2, GM = 1.3e5;
    const list = [
      { r: 48, e: 1.08, size: 3.5, col: "143,176,255" },
      { r: 82, e: 1.16, size: 4.5, col: "201,166,255" },
      { r: 118, e: 1.06, size: 5.5, col: "255,170,210" },
    ].map((p, k) => {
      const a0 = k * 2.1 + Math.random(), v = Math.sqrt(GM / p.r) * p.e;
      return { ...p, x: cx + Math.cos(a0) * p.r, y: cy + Math.sin(a0) * p.r, vx: -Math.sin(a0) * v, vy: Math.cos(a0) * v, trail: [] };
    });
    return {
      draw(dt) {
        const n = 12, h = dt / n;
        for (const p of list) {
          for (let i = 0; i < n; i++) {
            const dx = cx - p.x, dy = cy - p.y, r2 = dx * dx + dy * dy, r = Math.sqrt(r2), a = GM / r2;
            p.vx += a * dx / r * h; p.vy += a * dy / r * h; p.x += p.vx * h; p.y += p.vy * h;
          }
          p.trail.push([p.x, p.y]); if (p.trail.length > 240) p.trail.shift();
        }
        const sg = g.createRadialGradient(cx, cy, 0, cx, cy, 40);
        sg.addColorStop(0, "rgba(255,236,200,1)"); sg.addColorStop(.25, "rgba(255,200,150,.7)"); sg.addColorStop(1, "rgba(255,170,120,0)");
        g.fillStyle = sg; g.beginPath(); g.arc(cx, cy, 40, 0, 7); g.fill();
        g.fillStyle = "#fff6e6"; g.beginPath(); g.arc(cx, cy, 10, 0, 7); g.fill();
        g.lineCap = "round";
        for (const p of list) {
          for (let i = 1; i < p.trail.length; i++) {
            const a = i / p.trail.length;
            g.strokeStyle = `rgba(${p.col},${a * a * .85})`; g.lineWidth = p.size * .8 * a + .4;
            g.beginPath(); g.moveTo(...p.trail[i - 1]); g.lineTo(...p.trail[i]); g.stroke();
          }
          glowDot(g, p.x, p.y, p.size, `rgba(${p.col},.6)`, p.size * 4);
        }
      },
    };
  }

  // ---------- 4. 2つの波源の干渉 ----------
  function waves(g) {
    const N = 120, cell = S / N;
    const off = document.createElement("canvas"); off.width = off.height = N;
    const og = off.getContext("2d"), img = og.createImageData(N, N);
    const src = [{ x: S / 2 - 34, y: S / 2 }, { x: S / 2 + 34, y: S / 2 }], k = 2 * Math.PI / 30;
    const dist = src.map((s) => {
      const a = new Float32Array(N * N);
      for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) a[j * N + i] = Math.hypot((i + .5) * cell - s.x, (j + .5) * cell - s.y);
      return a;
    });
    const edge = new Float32Array(N * N);
    for (let p = 0; p < N * N; p++) edge[p] = Math.max(0, 1 - Math.pow(Math.hypot(p % N - N / 2 + .5, ((p / N) | 0) - N / 2 + .5) / (N / 2), 3));
    return {
      draw(dt, time) {
        const w = time * 3.2, d = img.data;
        for (let p = 0; p < N * N; p++) {
          const r1 = dist[0][p], r2 = dist[1][p];
          const v = Math.sin(k * r1 - w) / Math.sqrt(1 + r1 / 40) + Math.sin(k * r2 - w) / Math.sqrt(1 + r2 / 40);
          const t = (v + 2) / 4;
          d[p * 4] = lerp(70, 220, t); d[p * 4 + 1] = lerp(90, 190, t); d[p * 4 + 2] = 255;
          d[p * 4 + 3] = 255 * edge[p] * Math.min(1, Math.abs(v) * .55) * (v > 0 ? 1 : .55);
        }
        og.putImageData(img, 0, 0);
        g.imageSmoothingEnabled = true; g.drawImage(off, 0, 0, S, S);
        for (const s of src) glowDot(g, s.x, s.y, 3.5, "rgba(201,166,255,.8)", 14);
      },
    };
  }

  // ---------- 5〜8. トンネル効果 ----------
  // 円の外側に向かってうすくする（a = うすくなり始める半径の割合）
  function roundFade(g, a = .3) {
    g.globalCompositeOperation = "destination-in";
    const gr = g.createRadialGradient(S / 2, S / 2, S * a, S / 2, S / 2, S * .5);
    gr.addColorStop(0, "#000"); gr.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = gr; g.fillRect(0, 0, S, S);
    g.globalCompositeOperation = "source-over";
  }
  // 高速フーリエ変換（長さは2のべき）
  function fft(re, im, inv) {
    const n = re.length;
    for (let i = 1, j = 0; i < n; i++) {
      let bit = n >> 1;
      for (; j & bit; bit >>= 1) j ^= bit;
      j ^= bit;
      if (i < j) { let t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; }
    }
    for (let len = 2; len <= n; len <<= 1) {
      const ang = 2 * Math.PI / len * (inv ? 1 : -1), wr = Math.cos(ang), wi = Math.sin(ang), h = len >> 1;
      for (let i = 0; i < n; i += len) {
        let cr = 1, ci = 0;
        for (let j = 0; j < h; j++) {
          const a = i + j, b = a + h;
          const tr = re[b] * cr - im[b] * ci, ti = re[b] * ci + im[b] * cr;
          re[b] = re[a] - tr; im[b] = im[a] - ti; re[a] += tr; im[a] += ti;
          const nc = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = nc;
        }
      }
    }
    if (inv) for (let i = 0; i < n; i++) { re[i] /= n; im[i] /= n; }
  }
  // 1次元のシュレディンガー方程式（ħ = m = 1、スプリット・ステップ法）
  function solver1D(N, L, V, dt) {
    const dx = L / N, re = new Float64Array(N), im = new Float64Array(N);
    const vc = new Float64Array(N), vs = new Float64Array(N), kc = new Float64Array(N), ks = new Float64Array(N), mask = new Float64Array(N);
    for (let j = 0; j < N; j++) {
      const x = -L / 2 + j * dx, k = 2 * Math.PI / L * (j < N / 2 ? j : j - N);
      vc[j] = Math.cos(-V(x) * dt / 2); vs[j] = Math.sin(-V(x) * dt / 2);
      kc[j] = Math.cos(-k * k / 2 * dt); ks[j] = Math.sin(-k * k / 2 * dt);
      const e = Math.min(j, N - 1 - j) / (N * .08); // 両端で吸収（反対側から出てこないように）
      mask[j] = e >= 1 ? 1 : Math.pow(Math.sin(Math.PI / 2 * e), .12);
    }
    const mul = (c, s) => { for (let j = 0; j < N; j++) { const r = re[j] * c[j] - im[j] * s[j]; im[j] = re[j] * s[j] + im[j] * c[j]; re[j] = r; } };
    return {
      re, im, dx,
      x: (j) => -L / 2 + j * dx,
      step() { mul(vc, vs); fft(re, im, false); mul(kc, ks); fft(re, im, true); mul(vc, vs); for (let j = 0; j < N; j++) { re[j] *= mask[j]; im[j] *= mask[j]; } },
    };
  }

  // ---------- A. 波束がかべに当たって、一部がすりぬける（横から見た図） ----------
  function packet(g) {
    const N = 512, L = 90, a = .6, V0 = 4, k0 = 2, sig = 3, E = k0 * k0 / 2;
    const sol = solver1D(N, L, (x) => (Math.abs(x) < a / 2 ? V0 : 0), .02);
    const X = 20, px = (x) => S / 2 + x * S / (2 * X); // 画面に出す範囲 −X〜X
    const base = S * .74, vh = 130, ye = base - vh * E / V0;
    let simT = 0, acc = 0, fade = 0;
    function reset() {
      for (let j = 0; j < N; j++) {
        const x = sol.x(j), env = Math.exp(-Math.pow((x + 12) / sig, 2) / 2);
        sol.re[j] = env * Math.cos(k0 * x); sol.im[j] = env * Math.sin(k0 * x);
      }
      simT = 0;
    }
    reset();
    return {
      draw(dt) {
        acc += dt * 3.2;
        let n = 0;
        while (acc > .02 && n < 10) { sol.step(); acc -= .02; simT += .02; n++; }
        if (simT > 17) { fade += dt * 2; if (fade >= 1) { reset(); fade = -1; } }
        else if (fade < 0) fade = Math.min(0, fade + dt * 2);
        const alpha = 1 - Math.abs(fade);
        // かべ（ポテンシャル）
        const bx0 = px(-a / 2), bx1 = px(a / 2);
        const bg = g.createLinearGradient(0, base - vh, 0, base);
        bg.addColorStop(0, "rgba(255,143,177,.55)"); bg.addColorStop(1, "rgba(255,143,177,.12)");
        g.fillStyle = bg; g.fillRect(bx0, base - vh, bx1 - bx0, vh);
        g.shadowColor = "#ff8fb1"; g.shadowBlur = 14; g.strokeStyle = "rgba(255,170,200,.9)"; g.lineWidth = 1.5;
        g.beginPath(); g.moveTo(0, base); g.lineTo(bx0, base); g.lineTo(bx0, base - vh); g.lineTo(bx1, base - vh); g.lineTo(bx1, base); g.lineTo(S, base); g.stroke();
        g.shadowBlur = 0;
        // エネルギーの高さ（かべより低い）
        g.setLineDash([4, 6]); g.strokeStyle = "rgba(159,180,255,.35)"; g.lineWidth = 1;
        g.beginPath(); g.moveTo(0, ye); g.lineTo(S, ye); g.stroke(); g.setLineDash([]);
        g.globalAlpha = alpha;
        // |ψ|² の山
        const j0 = Math.max(0, Math.floor((N / 2) + (-X) / sol.dx)), j1 = Math.min(N - 1, Math.ceil(N / 2 + X / sol.dx));
        const fill = g.createLinearGradient(0, ye - 110, 0, ye);
        fill.addColorStop(0, "rgba(201,166,255,.85)"); fill.addColorStop(1, "rgba(143,176,255,.15)");
        g.fillStyle = fill; g.beginPath(); g.moveTo(px(sol.x(j0)), ye);
        for (let j = j0; j <= j1; j++) g.lineTo(px(sol.x(j)), ye - 100 * (sol.re[j] * sol.re[j] + sol.im[j] * sol.im[j]));
        g.lineTo(px(sol.x(j1)), ye); g.closePath(); g.fill();
        g.shadowColor = "#b48cff"; g.shadowBlur = 12; g.strokeStyle = "#d9c4ff"; g.lineWidth = 1.6;
        g.beginPath();
        for (let j = j0; j <= j1; j++) { const y = ye - 100 * (sol.re[j] * sol.re[j] + sol.im[j] * sol.im[j]); j === j0 ? g.moveTo(px(sol.x(j)), y) : g.lineTo(px(sol.x(j)), y); }
        g.stroke(); g.shadowBlur = 0;
        // Re ψ（波のゆれ）
        g.strokeStyle = "rgba(143,176,255,.75)"; g.lineWidth = 1.2;
        g.beginPath();
        for (let j = j0; j <= j1; j++) { const y = ye - 34 * sol.re[j]; j === j0 ? g.moveTo(px(sol.x(j)), y) : g.lineTo(px(sol.x(j)), y); }
        g.stroke();
        g.globalAlpha = 1;
        roundFade(g);
      },
    };
  }

  // ---------- B. 上から見た2次元の波がかべをすりぬける ----------
  function sheet(g) {
    // スマホでは格子を 64×64 にして軽くする（長さ×q、時間×q²、エネルギー÷q² で同じ動きになる）
    const sc = matchMedia("(max-width: 860px)").matches || (navigator.hardwareConcurrency || 8) <= 4 ? 2 : 1;
    const N = 128 / sc, L = 64 * sc, dx = L / N, dt = .1 * sc * sc, k0 = 1.25 / sc, V0 = 1.1 / (sc * sc), sig = 5 * sc;
    const isWall = (x) => x >= 0 && x < 1.5 * sc;
    const re = new Float64Array(N * N), im = new Float64Array(N * N);
    const vc = new Float64Array(N), vs = new Float64Array(N), kc = new Float64Array(N * N), ks = new Float64Array(N * N), mask = new Float64Array(N * N);
    const kk = (j) => 2 * Math.PI / L * (j < N / 2 ? j : j - N);
    const m1 = new Float64Array(N);
    for (let j = 0; j < N; j++) {
      const v = isWall(-L / 2 + j * dx) ? V0 : 0; vc[j] = Math.cos(-v * dt / 2); vs[j] = Math.sin(-v * dt / 2);
      const e = Math.min(j, N - 1 - j) / (N * .1); m1[j] = e >= 1 ? 1 : Math.pow(Math.sin(Math.PI / 2 * e), .15);
    }
    for (let q = 0; q < N; q++) for (let p = 0; p < N; p++) {
      const k2 = kk(p) ** 2 + kk(q) ** 2, i = q * N + p;
      kc[i] = Math.cos(-k2 / 2 * dt); ks[i] = Math.sin(-k2 / 2 * dt); mask[i] = m1[p] * m1[q];
    }
    const tr = new Float64Array(N), ti = new Float64Array(N);
    function fft2(inv) {
      for (let q = 0; q < N; q++) {
        const o = q * N; for (let p = 0; p < N; p++) { tr[p] = re[o + p]; ti[p] = im[o + p]; }
        fft(tr, ti, inv); for (let p = 0; p < N; p++) { re[o + p] = tr[p]; im[o + p] = ti[p]; }
      }
      for (let p = 0; p < N; p++) {
        for (let q = 0; q < N; q++) { tr[q] = re[q * N + p]; ti[q] = im[q * N + p]; }
        fft(tr, ti, inv); for (let q = 0; q < N; q++) { re[q * N + p] = tr[q]; im[q * N + p] = ti[q]; }
      }
    }
    function halfV() {
      for (let i = 0; i < N * N; i++) { const c = vc[i % N], s = vs[i % N], r = re[i] * c - im[i] * s; im[i] = re[i] * s + im[i] * c; re[i] = r; }
    }
    function step() {
      halfV(); fft2(false);
      for (let i = 0; i < N * N; i++) { const r = re[i] * kc[i] - im[i] * ks[i]; im[i] = re[i] * ks[i] + im[i] * kc[i]; re[i] = r; }
      fft2(true); halfV();
      for (let i = 0; i < N * N; i++) { re[i] *= mask[i]; im[i] *= mask[i]; }
    }
    let simT = 0, acc = 0, fade = 0;
    function reset() {
      const ang = (Math.random() - .5) * .5, kx = k0 * Math.cos(ang), ky = k0 * Math.sin(ang), y0 = -Math.tan(ang) * 14 * sc;
      for (let q = 0; q < N; q++) for (let p = 0; p < N; p++) {
        const x = -L / 2 + p * dx, y = -L / 2 + q * dx, env = Math.exp(-((x + 14 * sc) ** 2 + (y - y0) ** 2) / (2 * sig * sig));
        re[q * N + p] = env * Math.cos(kx * x + ky * y); im[q * N + p] = env * Math.sin(kx * x + ky * y);
      }
      simT = 0;
    }
    reset();
    const off = document.createElement("canvas"); off.width = off.height = N;
    const og = off.getContext("2d"), img = og.createImageData(N, N);
    const X = 25 * sc, c0 = Math.round((L / 2 - X) / dx), cw = Math.round(2 * X / dx); // 見せる範囲
    return {
      draw(dt) {
        acc += dt * 4.5 * sc * sc;
        let n = 0;
        while (acc > .1 * sc * sc && n < 3) { step(); acc -= .1 * sc * sc; simT += .1 * sc * sc; n++; }
        if (n === 3) acc = 0;
        if (simT > 25 * sc * sc) { fade += dt * 2; if (fade >= 1) { reset(); fade = -1; } }
        else if (fade < 0) fade = Math.min(0, fade + dt * 2);
        const d = img.data;
        for (let i = 0; i < N * N; i++) {
          const a = Math.hypot(re[i], im[i]), t = a > 1e-6 ? (re[i] / a + 1) / 2 : .5;
          d[i * 4] = lerp(70, 225, t); d[i * 4 + 1] = lerp(90, 195, t); d[i * 4 + 2] = 255;
          d[i * 4 + 3] = 255 * Math.min(1, a * 1.5) * (.35 + .65 * t);
        }
        og.putImageData(img, 0, 0);
        // かべ
        const wx = S / 2, ww = 1.5 * sc * S / (2 * X);
        const wg = g.createLinearGradient(wx - 10, 0, wx + ww + 10, 0);
        wg.addColorStop(0, "rgba(255,143,177,0)"); wg.addColorStop(.5, "rgba(255,143,177,.35)"); wg.addColorStop(1, "rgba(255,143,177,0)");
        g.fillStyle = wg; g.fillRect(wx - 10, 0, ww + 20, S);
        g.fillStyle = "rgba(255,170,200,.4)"; g.fillRect(wx, 0, ww, S);
        g.globalAlpha = 1 - Math.abs(fade);
        g.imageSmoothingEnabled = true; g.drawImage(off, c0, c0, cw, cw, 0, 0, S, S);
        g.globalAlpha = 1;
        roundFade(g);
      },
    };
  }

  // ---------- C. 粒子を1こずつ打ちこむ（ほとんどはね返り、ときどきすりぬける） ----------
  function beam(g) {
    const wx = S / 2 - 7, ww = 14, P = .3, list = [];
    let wait = 0;
    const hits = []; // かべで光るところ
    return {
      draw(dt, time) {
        if ((wait -= dt) <= 0) {
          list.push({ x: -10, y: S / 2 + (Math.random() - .5) * 150, vx: 150 + Math.random() * 30, st: 0, ph: Math.random() * 6 });
          wait = .32 + Math.random() * .3;
        }
        // かべ
        const wg = g.createLinearGradient(wx - 12, 0, wx + ww + 12, 0);
        wg.addColorStop(0, "rgba(255,143,177,0)"); wg.addColorStop(.5, "rgba(255,143,177,.4)"); wg.addColorStop(1, "rgba(255,143,177,0)");
        g.fillStyle = wg; g.fillRect(wx - 12, 0, ww + 24, S);
        g.fillStyle = "rgba(255,170,200,.22)"; g.fillRect(wx, 0, ww, S);
        for (let i = hits.length - 1; i >= 0; i--) {
          const h = hits[i]; h.t += dt;
          glowDot(g, h.x, h.y, 0, `rgba(255,190,220,${.7 * (1 - h.t / .5)})`, 10 + 30 * h.t);
          if (h.t > .5) hits.splice(i, 1);
        }
        for (let i = list.length - 1; i >= 0; i--) {
          const p = list[i];
          p.x += p.vx * dt; p.ph += dt * 14;
          if (p.st === 0 && p.x > wx - 4) {
            hits.push({ x: wx, y: p.y, t: 0 });
            if (Math.random() < P) { p.st = 2; } else { p.st = 1; p.vx = -p.vx; p.x = wx - 4; }
          }
          if (p.st === 2 && p.x < wx + ww + 4) continue; // かべの中を通る「道すじ」は描かない（見えるのはかべの向こうに現れること）
          const inWall = false;
          const col = p.st === 2 ? "255,170,220" : "160,185,255";
          const dir = Math.sign(p.vx), Lw = 30;
          g.strokeStyle = `rgba(${col},${inWall ? .35 : .8})`; g.lineWidth = 1.6; g.shadowColor = `rgb(${col})`; g.shadowBlur = 8;
          g.beginPath();
          for (let s = 0; s <= Lw; s += 1.5) {
            const x = p.x - dir * s, y = p.y + Math.sin(s * .55 - p.ph) * 4 * Math.sin(Math.PI * s / Lw);
            s ? g.lineTo(x, y) : g.moveTo(x, y);
          }
          g.stroke(); g.shadowBlur = 0;
          glowDot(g, p.x, p.y, inWall ? 1.5 : 2.8, `rgba(${col},.75)`, inWall ? 8 : 13);
          if (p.x < -40 || p.x > S + 40) list.splice(i, 1);
        }
        roundFade(g);
      },
    };
  }

  // ---------- D. 二重井戸：山をこえられないのに、左右を行ったり来たりする ----------
  function doubleWell(g) {
    const N = 256, L = 16, dx = L / N, b = 2, V0 = 4;
    const V = (x) => V0 * Math.pow((x / b) * (x / b) - 1, 2);
    // 虚時間発展で、いちばん低い状態（対称）と2番目（反対称）を求める
    function eigen(odd) {
      const re = new Float64Array(N), im = new Float64Array(N), ev = new Float64Array(N), ek = new Float64Array(N), dtau = .01;
      for (let j = 0; j < N; j++) {
        const x = -L / 2 + j * dx, k = 2 * Math.PI / L * (j < N / 2 ? j : j - N);
        ev[j] = Math.exp(-V(x) * dtau / 2); ek[j] = Math.exp(-k * k / 2 * dtau);
        re[j] = Math.exp(-((x - b) ** 2)) + (odd ? -1 : 1) * Math.exp(-((x + b) ** 2));
      }
      for (let it = 0; it < 1500; it++) {
        for (let j = 0; j < N; j++) { re[j] *= ev[j]; im[j] = 0; }
        fft(re, im, false); for (let j = 0; j < N; j++) { re[j] *= ek[j]; im[j] *= ek[j]; } fft(re, im, true);
        for (let j = 0; j < N; j++) re[j] *= ev[j];
        for (let j = 1; j < N / 2; j++) { const s = odd ? (re[j] - re[N - j]) / 2 : (re[j] + re[N - j]) / 2; re[j] = s; re[N - j] = odd ? -s : s; }
        if (odd) { re[0] = 0; re[N / 2] = 0; }
        let nn = 0; for (let j = 0; j < N; j++) nn += re[j] * re[j]; nn = Math.sqrt(nn * dx);
        for (let j = 0; j < N; j++) re[j] /= nn;
      }
      return re;
    }
    const cache = doubleWell.cache || (doubleWell.cache = [eigen(false), eigen(true)]);
    const f0 = cache[0].slice(), f1 = cache[1].slice();
    let s0 = 0, s1 = 0; for (let j = N / 2; j < N; j++) { s0 += f0[j]; s1 += f1[j]; }
    if (s1 * s0 < 0) for (let j = 0; j < N; j++) f1[j] = -f1[j]; // 右に寄った状態から始める
    // 描くエネルギーの高さ＝この2つの状態の平均エネルギー（⟨H⟩ を差分で計算）
    const energy = (f) => { let e = 0; for (let j = 1; j < N - 1; j++) { const x = -L / 2 + j * dx; e += f[j] * (-(f[j + 1] - 2 * f[j] + f[j - 1]) / (2 * dx * dx) + V(x) * f[j]) * dx; } return e; };
    const E = (energy(f0) + energy(f1)) / 2;
    const X = 4.2, px = (x) => S / 2 + x * S / (2 * X), base = S * .76, vs = 34, py = (v) => base - v * vs;
    const ye = py(E), j0 = Math.floor((L / 2 - X) / dx), j1 = Math.ceil((L / 2 + X) / dx);
    return {
      draw(dt, time) {
        const c = Math.cos(time * Math.PI / 2.6); // 約5秒で左右を1往復
        // ポテンシャル
        const pg = g.createLinearGradient(0, 0, S, 0); pg.addColorStop(0, "#8fb0ff"); pg.addColorStop(.5, "#ff9fc4"); pg.addColorStop(1, "#c9a6ff");
        g.strokeStyle = pg; g.lineWidth = 2; g.shadowColor = "#c9a6ff"; g.shadowBlur = 10;
        g.beginPath();
        for (let j = j0; j <= j1; j++) { const x = -L / 2 + j * dx, y = py(Math.min(V(x), 7)); j === j0 ? g.moveTo(px(x), y) : g.lineTo(px(x), y); }
        g.stroke(); g.shadowBlur = 0;
        g.setLineDash([4, 6]); g.strokeStyle = "rgba(159,180,255,.35)"; g.lineWidth = 1;
        g.beginPath(); g.moveTo(px(-3.4), ye); g.lineTo(px(3.4), ye); g.stroke(); g.setLineDash([]);
        // |ψ|²
        const fill = g.createLinearGradient(0, ye - 120, 0, ye);
        fill.addColorStop(0, "rgba(201,166,255,.85)"); fill.addColorStop(1, "rgba(143,176,255,.12)");
        g.fillStyle = fill; g.beginPath(); g.moveTo(px(-L / 2 + j0 * dx), ye);
        const P = (j) => (f0[j] * f0[j] + f1[j] * f1[j] + 2 * f0[j] * f1[j] * c) / 2;
        for (let j = j0; j <= j1; j++) g.lineTo(px(-L / 2 + j * dx), ye - 170 * P(j));
        g.lineTo(px(-L / 2 + j1 * dx), ye); g.closePath(); g.fill();
        g.shadowColor = "#b48cff"; g.shadowBlur = 12; g.strokeStyle = "#d9c4ff"; g.lineWidth = 1.6;
        g.beginPath();
        for (let j = j0; j <= j1; j++) { const y = ye - 170 * P(j); j === j0 ? g.moveTo(px(-L / 2 + j * dx), y) : g.lineTo(px(-L / 2 + j * dx), y); }
        g.stroke(); g.shadowBlur = 0;
        roundFade(g);
      },
    };
  }

  // ---------- 9〜18. 大学の物理 ----------
  const TAU = Math.PI * 2;
  // 小さな画像（N×N）を作って拡大して描く道具
  function pixels(N) {
    const off = document.createElement("canvas"); off.width = off.height = N;
    const og = off.getContext("2d"), img = og.createImageData(N, N);
    return { d: img.data, put(g, x = 0, y = 0, w = S, h = S) { og.putImageData(img, 0, 0); g.imageSmoothingEnabled = true; g.drawImage(off, x, y, w, h); } };
  }
  // 青→紫→白っぽい色（0〜1）
  function shade(t) {
    t = Math.max(0, Math.min(1, t));
    return t < .5 ? [lerp(40, 110, t * 2), lerp(60, 140, t * 2), lerp(150, 255, t * 2)]
      : [lerp(110, 240, t * 2 - 1), lerp(140, 215, t * 2 - 1), 255];
  }

  // ---------- 1. 水素原子：2p と 3d の重ね合わせ（電子の存在確率が上下にゆれる） ----------
  function hydrogen(g) {
    const N = 140, X = 15, P = pixels(N); // 範囲 −15a₀〜15a₀（x–z 断面）
    const A = new Float32Array(N * N), B = new Float32Array(N * N);
    let max = 0;
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const x = ((i + .5) / N * 2 - 1) * X, z = -((j + .5) / N * 2 - 1) * X, r = Math.hypot(x, z) + 1e-9, c = z / r;
      A[j * N + i] = r * Math.exp(-r / 2) * c / (4 * Math.sqrt(2 * Math.PI));                       // ψ210
      B[j * N + i] = r * r * Math.exp(-r / 3) * (3 * c * c - 1) / (81 * Math.sqrt(6 * Math.PI));      // ψ320
      max = Math.max(max, A[j * N + i] ** 2, B[j * N + i] ** 2);
    }
    const w = TAU / 3.2; // E₃−E₂ に比例する角振動数（1周期 3.2 秒に見せる）
    return {
      draw(dt, time) {
        const cs = Math.cos(w * time), d = P.d;
        for (let p = 0; p < N * N; p++) {
          const rho = (A[p] * A[p] + B[p] * B[p] + 2 * A[p] * B[p] * cs) / 2, t = Math.sqrt(rho / max);
          const [r, gg, b] = shade(t * 1.15);
          d[p * 4] = r; d[p * 4 + 1] = gg; d[p * 4 + 2] = b; d[p * 4 + 3] = Math.min(255, 380 * t);
        }
        P.put(g);
        glowDot(g, S / 2, S / 2, 1.6, "rgba(255,200,170,.9)", 6);
        roundFade(g, .32);
      },
    };
  }

  // ---------- 2. 量子カーペット：箱の中の波束の |ψ(x,t)|²（横 x、下へ時間） ----------
  function carpet(g) {
    const W = 170, M = 64, P = pixels(W), Trev = 4 / Math.PI; // ħ = m = L = 1、Eₙ = n²π²/2
    // 初めの波束：x₀ = 0.3、幅 0.06、運動量 k₀ = 30（ψ₀ = e^{−(x−x₀)²/2σ²} e^{ik₀x}）
    const sn = [], cr0 = new Float64Array(M + 1), ci0 = new Float64Array(M + 1);
    for (let n = 1; n <= M; n++) {
      const row = new Float32Array(W); for (let i = 0; i < W; i++) row[i] = Math.SQRT2 * Math.sin(n * Math.PI * (i + .5) / W); sn[n] = row;
      let a = 0, b = 0; const K = 800;
      for (let k = 0; k < K; k++) { const x = (k + .5) / K, e = Math.exp(-((x - .3) ** 2) / (2 * .06 ** 2)) * Math.SQRT2 * Math.sin(n * Math.PI * x) / K; a += e * Math.cos(30 * x); b += e * Math.sin(30 * x); }
      cr0[n] = a; ci0[n] = b;
    }
    let nn = 0; for (let n = 1; n <= M; n++) nn += cr0[n] ** 2 + ci0[n] ** 2; nn = Math.sqrt(nn);
    for (let n = 1; n <= M; n++) { cr0[n] /= nn; ci0[n] /= nn; }
    const Tw = Trev / 2, SUB = 6; // 見せる時間は 0〜T_rev/2（1行は SUB 回の時刻の平均）
    let row = 0, acc = 0, fade = 0, peak = 0;
    const cur = new Float32Array(W), avg = new Float32Array(W), re = new Float64Array(W), im = new Float64Array(W);
    function compute(t) {
      re.fill(0); im.fill(0);
      for (let n = 1; n <= M; n++) {
        const ph = -n * n * Math.PI * Math.PI / 2 * t, c = Math.cos(ph), s = Math.sin(ph), cr = cr0[n] * c - ci0[n] * s, ci = cr0[n] * s + ci0[n] * c, v = sn[n];
        for (let i = 0; i < W; i++) { re[i] += cr * v[i]; im[i] += ci * v[i]; }
      }
      for (let i = 0; i < W; i++) cur[i] = re[i] * re[i] + im[i] * im[i];
    }
    compute(0); for (let i = 0; i < W; i++) peak = Math.max(peak, cur[i]);
    return {
      draw(dt) {
        acc += dt * 30;
        while (acc >= 1 && row < W) {
          acc -= 1; avg.fill(0);
          for (let k = 0; k < SUB; k++) { compute((row + (k + .5) / SUB) / W * Tw); for (let i = 0; i < W; i++) avg[i] += cur[i] / SUB; }
          for (let i = 0; i < W; i++) {
            const t = Math.min(1, Math.sqrt(avg[i] / peak) * 1.6), [r, gg, b] = shade(t), p = (row * W + i) * 4;
            P.d[p] = r; P.d[p + 1] = gg; P.d[p + 2] = b; P.d[p + 3] = Math.min(255, 300 * t);
          }
          row++;
        }
        if (row >= W) { fade += dt / 1.5; if (fade >= 1) { P.d.fill(0); row = 0; fade = 0; } }
        g.globalAlpha = 1 - fade; P.put(g, 40, 30, S - 80, S - 60);
        // いまの |ψ|²
        const y = 30 + (S - 60) * row / W;
        g.strokeStyle = "rgba(255,190,220,.9)"; g.lineWidth = 1.4; g.shadowColor = "#ff9fc4"; g.shadowBlur = 8; g.beginPath();
        for (let i = 0; i < W; i++) { const x = 40 + (S - 80) * (i + .5) / W, yy = y - 26 * cur[i] / peak; i ? g.lineTo(x, yy) : g.moveTo(x, yy); }
        g.stroke(); g.shadowBlur = 0;
        g.strokeStyle = "rgba(159,180,255,.6)"; g.lineWidth = 1.5;
        g.beginPath(); g.moveTo(40, 20); g.lineTo(40, S - 20); g.moveTo(S - 40, 20); g.lineTo(S - 40, S - 20); g.stroke();
        g.globalAlpha = 1;
        roundFade(g, .34);
      },
    };
  }

  // ---------- 3. 電子の二重スリット：1個ずつ当たって、しま模様ができる ----------
  function slits(g) {
    const off = document.createElement("canvas"); off.width = off.height = S; const og = off.getContext("2d");
    // スクリーン上の強度 I(x) = cos²(πdx/λL)·sinc²(πax/λL)（d = 4a）
    const fr = 30, I = (x) => { const b = Math.PI * x / fr, a = b / 4; const s = a ? Math.sin(a) / a : 1; return Math.cos(b) ** 2 * s * s; };
    let n = 0, fade = 0, rate = 4;
    return {
      draw(dt) {
        if (n < 14000) {
          rate = Math.min(rate * (1 + dt * .9), 2500);
          let k = Math.round(rate * dt);
          og.fillStyle = "rgba(210,200,255,.7)";
          while (k-- > 0) {
            let x; do x = (Math.random() - .5) * S; while (Math.random() > I(x));
            const y = S / 2 + (Math.random() - .5) * S * .8;
            og.fillRect(S / 2 + x - .8, y - .8, 1.6, 1.6); n++;
          }
        } else { fade += dt / 1.5; if (fade >= 1) { og.clearRect(0, 0, S, S); n = 0; rate = 4; fade = 0; } }
        g.globalAlpha = 1 - fade; g.drawImage(off, 0, 0); g.globalAlpha = 1;
        roundFade(g, .3);
      },
    };
  }

  // ---------- 4. 二重振り子（はじめの角度が 0.001 rad だけちがう3つ） ----------
  function pendulum(g) {
    const gr = 9.8, l = 1, sc = 70, ox = S / 2, oy = S * .5;
    const COL = ["143,176,255", "201,166,255", "255,160,200"];
    let ps, t;
    function reset() { t = 0; ps = COL.map((c, k) => ({ s: [2.2 + k * 1e-3, 2.6, 0, 0], trail: [], c })); }
    reset();
    function f(s) {
      const [a1, a2, w1, w2] = s, d = a2 - a1, den = 2 - Math.cos(d) ** 2; // m₁ = m₂、l₁ = l₂
      const A1 = (w1 * w1 * Math.sin(d) * Math.cos(d) + gr / l * Math.sin(a2) * Math.cos(d) + w2 * w2 * Math.sin(d) - 2 * gr / l * Math.sin(a1)) / den;
      const A2 = (-w2 * w2 * Math.sin(d) * Math.cos(d) + 2 * (gr / l * Math.sin(a1) * Math.cos(d) - w1 * w1 * Math.sin(d) - gr / l * Math.sin(a2))) / den;
      return [w1, w2, A1, A2];
    }
    function rk(s, h) {
      const k1 = f(s), k2 = f(s.map((v, i) => v + k1[i] * h / 2)), k3 = f(s.map((v, i) => v + k2[i] * h / 2)), k4 = f(s.map((v, i) => v + k3[i] * h));
      return s.map((v, i) => v + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
    }
    return {
      draw(dt) {
        const n = 10, h = dt / n; t += dt;
        if (t > 30) reset();
        for (const p of ps) {
          for (let i = 0; i < n; i++) p.s = rk(p.s, h);
          const [a1, a2] = p.s, x1 = ox + sc * Math.sin(a1), y1 = oy + sc * Math.cos(a1), x2 = x1 + sc * Math.sin(a2), y2 = y1 + sc * Math.cos(a2);
          p.x1 = x1; p.y1 = y1; p.x2 = x2; p.y2 = y2; p.trail.push([x2, y2]); if (p.trail.length > 110) p.trail.shift();
        }
        g.lineCap = "round";
        for (const p of ps) for (let i = 1; i < p.trail.length; i++) {
          const a = i / p.trail.length; g.strokeStyle = `rgba(${p.c},${a * .8})`; g.lineWidth = 2 * a + .3;
          g.beginPath(); g.moveTo(...p.trail[i - 1]); g.lineTo(...p.trail[i]); g.stroke();
        }
        for (const p of ps) {
          g.strokeStyle = `rgba(${p.c},.55)`; g.lineWidth = 1.5;
          g.beginPath(); g.moveTo(ox, oy); g.lineTo(p.x1, p.y1); g.lineTo(p.x2, p.y2); g.stroke();
          glowDot(g, p.x1, p.y1, 2.5, `rgba(${p.c},.6)`, 9); glowDot(g, p.x2, p.y2, 3.5, `rgba(${p.c},.7)`, 13);
        }
        glowDot(g, ox, oy, 2, "rgba(255,255,255,.5)", 6);
        roundFade(g, .36);
      },
    };
  }

  // ---------- 5. 三体問題の「8の字」解（同じ質量の3つの星） ----------
  function figure8(g) {
    const sc = 135, COL = ["143,176,255", "201,166,255", "255,180,140"];
    let b;
    function reset() {
      const x = .97000436, y = -.24308753, vx = -.93240737, vy = -.86473146;
      b = [{ x, y, vx: -vx / 2, vy: -vy / 2 }, { x: -x, y: -y, vx: -vx / 2, vy: -vy / 2 }, { x: 0, y: 0, vx, vy }].map((o, k) => ({ ...o, c: COL[k], trail: [] }));
    }
    reset();
    let t = 0;
    function acc() {
      for (const p of b) { p.ax = 0; p.ay = 0; }
      for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
        const dx = b[j].x - b[i].x, dy = b[j].y - b[i].y, r2 = dx * dx + dy * dy, f = 1 / (r2 * Math.sqrt(r2));
        b[i].ax += dx * f; b[i].ay += dy * f; b[j].ax -= dx * f; b[j].ay -= dy * f;
      }
    }
    acc();
    return {
      draw(dt) {
        const T = dt * 1.1, n = 40, h = T / n; // G = m = 1（1周期 約 6.33 → 約 5.8 秒）
        for (let i = 0; i < n; i++) { // 速度ベルレ法
          for (const p of b) { p.vx += p.ax * h / 2; p.vy += p.ay * h / 2; p.x += p.vx * h; p.y += p.vy * h; }
          acc(); for (const p of b) { p.vx += p.ax * h / 2; p.vy += p.ay * h / 2; }
        }
        if ((t += T) > 6.3259 * 6) { t = 0; reset(); acc(); }
        g.lineCap = "round";
        for (const p of b) {
          const X = S / 2 + p.x * sc, Y = S / 2 - p.y * sc; p.trail.push([X, Y]); if (p.trail.length > 150) p.trail.shift();
          for (let i = 1; i < p.trail.length; i++) {
            const a = i / p.trail.length; g.strokeStyle = `rgba(${p.c},${a * a * .9})`; g.lineWidth = 3 * a + .3;
            g.beginPath(); g.moveTo(...p.trail[i - 1]); g.lineTo(...p.trail[i]); g.stroke();
          }
          glowDot(g, X, Y, 4, `rgba(${p.c},.7)`, 18);
        }
        roundFade(g, .38);
      },
    };
  }

  // ---------- 6. 振動する電気双極子から出る電磁波（電気力線） ----------
  function dipole(g) {
    const G = 110, R = 2.3; // 範囲 ±2.3λ
    const F = new Float32Array((G + 1) * (G + 1)), k = TAU;
    const LV = [-.85, -.55, -.25, .25, .55, .85];
    const pos = (i) => (i / G * 2 - 1) * R;
    function seg(x1, y1, x2, y2) { g.moveTo(S / 2 + x1 * S / (2 * R), S / 2 - y1 * S / (2 * R)); g.lineTo(S / 2 + x2 * S / (2 * R), S / 2 - y2 * S / (2 * R)); }
    return {
      draw(dt, time) {
        const wt = time * TAU / 2.6;
        // 電気力線は F = sin²θ·{ sin(kr−ωt) + cos(kr−ωt)/(kr) } の等高線
        for (let j = 0; j <= G; j++) for (let i = 0; i <= G; i++) {
          const x = pos(i), z = pos(j), r = Math.hypot(x, z), s2 = r ? x * x / (r * r) : 0, tau = k * r - wt;
          F[j * (G + 1) + i] = r < .12 ? NaN : s2 * (Math.sin(tau) + Math.cos(tau) / (k * r));
        }
        g.lineWidth = 1.3;
        for (const L of LV) {
          g.strokeStyle = L > 0 ? "rgba(143,176,255,.85)" : "rgba(214,170,255,.85)";
          g.beginPath();
          for (let j = 0; j < G; j++) for (let i = 0; i < G; i++) {
            const a = F[j * (G + 1) + i], b = F[j * (G + 1) + i + 1], c = F[(j + 1) * (G + 1) + i + 1], d = F[(j + 1) * (G + 1) + i];
            if (a !== a || b !== b || c !== c || d !== d) continue;
            const idx = (a > L) | ((b > L) << 1) | ((c > L) << 2) | ((d > L) << 3);
            if (idx === 0 || idx === 15) continue;
            const x0 = pos(i), x1 = pos(i + 1), y0 = pos(j), y1 = pos(j + 1);
            const e = [[x0 + (x1 - x0) * (L - a) / (b - a), y0], [x1, y0 + (y1 - y0) * (L - b) / (c - b)], [x0 + (x1 - x0) * (L - d) / (c - d), y1], [x0, y0 + (y1 - y0) * (L - a) / (d - a)]];
            const T = { 1: [0, 3], 2: [0, 1], 3: [1, 3], 4: [1, 2], 6: [0, 2], 7: [2, 3], 8: [2, 3], 9: [0, 2], 11: [1, 2], 12: [1, 3], 13: [0, 1], 14: [0, 3] }[idx];
            if (T) seg(...e[T[0]], ...e[T[1]]);
            else { seg(...e[0], ...e[3]); seg(...e[1], ...e[2]); }
          }
          g.stroke();
        }
        // 双極子（向きと大きさが cos ωt で変わる）
        const p = Math.cos(wt) * 9;
        g.strokeStyle = "#fff"; g.lineWidth = 2.5; g.beginPath(); g.moveTo(S / 2, S / 2 + p); g.lineTo(S / 2, S / 2 - p); g.stroke();
        glowDot(g, S / 2, S / 2 - p, 2.5, "rgba(255,143,177,.8)", 9); glowDot(g, S / 2, S / 2 + p, 2.5, "rgba(127,178,255,.8)", 9);
        roundFade(g, .3);
      },
    };
  }

  // ---------- 7. 円形の膜（太鼓）の振動：ベッセル関数のモードの重ね合わせ ----------
  function drum(g) {
    const N = 120, P = pixels(N);
    const J = (m, x) => { let s = 0, t = Math.pow(x / 2, m); for (let i = 1; i <= m; i++) t /= i; for (let k = 0; k < 30; k++) { s += t; t *= -(x * x / 4) / ((k + 1) * (k + 1 + m)); } return s; };
    const MODES = [[0, 2, 5.5201, .7], [2, 1, 5.1356, .9], [3, 1, 6.3802, .8], [1, 2, 7.0156, .6]]; // m, n, j_mn, 振幅
    const tab = MODES.map(([m, , j]) => { const a = new Float32Array(N * N); for (let q = 0; q < N; q++) for (let p = 0; p < N; p++) { const x = (p + .5) / N * 2 - 1, y = (q + .5) / N * 2 - 1, r = Math.hypot(x, y); a[q * N + p] = r <= 1 ? J(m, j * r) : 0; } return a; });
    const phi = new Float32Array(N * N); for (let q = 0; q < N; q++) for (let p = 0; p < N; p++) phi[q * N + p] = Math.atan2((q + .5) / N * 2 - 1, (p + .5) / N * 2 - 1);
    const inside = new Uint8Array(N * N); for (let q = 0; q < N; q++) for (let p = 0; p < N; p++) inside[q * N + p] = Math.hypot((p + .5) / N * 2 - 1, (q + .5) / N * 2 - 1) <= 1;
    return {
      draw(dt, time) {
        const d = P.d, w0 = .9; // ω = c·j_mn/a（振動数の比はほんとうの比のまま）
        for (let i = 0; i < N * N; i++) {
          if (!inside[i]) { d[i * 4 + 3] = 0; continue; }
          let u = 0;
          for (let k = 0; k < MODES.length; k++) { const [m, , j, A] = MODES[k]; u += A * tab[k][i] * Math.cos(m * phi[i] - w0 * j * time); }
          const v = Math.max(-1, Math.min(1, u * 1.4)), [r, gg, b] = shade(.5 + v / 2);
          d[i * 4] = r; d[i * 4 + 1] = gg; d[i * 4 + 2] = b; d[i * 4 + 3] = 70 + 185 * Math.abs(v);
        }
        P.put(g, 30, 30, S - 60, S - 60);
        g.strokeStyle = "rgba(201,166,255,.7)"; g.lineWidth = 2; g.shadowColor = "#c9a6ff"; g.shadowBlur = 12;
        g.beginPath(); g.arc(S / 2, S / 2, (S - 60) / 2, 0, 7); g.stroke(); g.shadowBlur = 0;
      },
    };
  }

  // ---------- 8. イジング模型（臨界温度 T = 2.269 J/k の磁石のスピン） ----------
  function ising(g) {
    const N = 128, P = pixels(N), s = new Int8Array(N * N), T = 2 / Math.log(1 + Math.SQRT2);
    for (let i = 0; i < N * N; i++) s[i] = Math.random() < .5 ? 1 : -1;
    const W = [1, Math.exp(-4 / T), Math.exp(-8 / T)];
    function sweep() {
      for (let par = 0; par < 2; par++) for (let y = 0; y < N; y++) for (let x = (y + par) & 1; x < N; x += 2) {
        const i = y * N + x, nb = s[y * N + ((x + 1) % N)] + s[y * N + ((x + N - 1) % N)] + s[((y + 1) % N) * N + x] + s[((y + N - 1) % N) * N + x];
        const dE = 2 * s[i] * nb; // J = 1
        if (dE <= 0 || Math.random() < W[dE / 4]) s[i] = -s[i];
      }
    }
    for (let k = 0; k < 40; k++) sweep();
    return {
      draw() {
        sweep();
        const d = P.d;
        for (let i = 0; i < N * N; i++) {
          if (s[i] > 0) { d[i * 4] = 225; d[i * 4 + 1] = 170; d[i * 4 + 2] = 255; d[i * 4 + 3] = 200; }
          else { d[i * 4] = 70; d[i * 4 + 1] = 110; d[i * 4 + 2] = 255; d[i * 4 + 3] = 170; }
        }
        P.put(g);
        roundFade(g, .3);
      },
    };
  }

  // ---------- 9. 磁場の中のスピン：ラビ振動（ブロッホ球） ----------
  function bloch(g) {
    const R = 120, w0 = 9, Om = 1, de = .25, We = Math.hypot(Om, de); // ω₀・Ω・離調 δ（ħ = 1）
    const tilt = .38, trail = [];
    const proj = (x, y, z) => [S / 2 + R * x, S / 2 - R * (z * Math.cos(tilt) - y * Math.sin(tilt)), y * Math.cos(tilt) + z * Math.sin(tilt)];
    let t = 0;
    function spin(t) {
      // 回転座標系：有効磁場 (Ω, 0, δ) のまわりの歳差 → 実験室系へ ω t だけ回す
      const nx = Om / We, nz = de / We, c = Math.cos(We * t), sn = Math.sin(We * t);
      const v = [0, 0, 1], dot = nz; // 最初は上向き
      const cr = [0 * 0 - nz * 0, nz * 0 - nx * 1, nx * 0 - 0 * 0]; // n × v
      const r = v.map((vi, i) => vi * c + cr[i] * sn + [nx, 0, nz][i] * dot * (1 - c));
      const ph = (w0 - de) * t, cp = Math.cos(ph), sp = Math.sin(ph);
      return [r[0] * cp - r[1] * sp, r[0] * sp + r[1] * cp, r[2]];
    }
    return {
      draw(dt) {
        t += dt * .9;
        for (let k = 0; k < 6; k++) { trail.push(spin(t - dt * .9 * (5 - k) / 6)); if (trail.length > 700) trail.shift(); }
        // 球
        g.strokeStyle = "rgba(159,180,255,.35)"; g.lineWidth = 1;
        g.beginPath(); g.arc(S / 2, S / 2, R, 0, 7); g.stroke();
        g.beginPath(); g.ellipse(S / 2, S / 2, R, R * Math.sin(tilt), 0, 0, 7); g.stroke();
        g.setLineDash([3, 5]); g.beginPath(); g.moveTo(S / 2, S / 2 - R * Math.cos(tilt) - 14); g.lineTo(S / 2, S / 2 + R * Math.cos(tilt) + 14); g.stroke(); g.setLineDash([]); // 静磁場 B₀ の向き（z 軸）
        // 軌跡
        g.lineCap = "round";
        for (let i = 1; i < trail.length; i++) {
          const a = i / trail.length, p0 = proj(...trail[i - 1]), p1 = proj(...trail[i]), front = (p1[2] + 1) / 2;
          g.strokeStyle = `rgba(${Math.round(lerp(150, 255, trail[i][2] * -.5 + .5))},${Math.round(lerp(176, 150, trail[i][2] * -.5 + .5))},255,${a * (.35 + .65 * front)})`;
          g.lineWidth = 1.6 * a + .3; g.beginPath(); g.moveTo(p0[0], p0[1]); g.lineTo(p1[0], p1[1]); g.stroke();
        }
        const v = spin(t), p = proj(...v);
        g.strokeStyle = "rgba(255,255,255,.8)"; g.lineWidth = 2; g.beginPath(); g.moveTo(S / 2, S / 2); g.lineTo(p[0], p[1]); g.stroke();
        glowDot(g, p[0], p[1], 3.5, "rgba(255,170,210,.8)", 14);
        glowDot(g, S / 2, S / 2, 1.5, "rgba(255,255,255,.5)", 4);
        roundFade(g, .4);
      },
    };
  }

  // ---------- 10. ローレンツ方程式（はじめの差 10⁻⁴ の3本） ----------
  function lorenz(g) {
    const sg = 10, rh = 28, be = 8 / 3, COL = ["143,176,255", "201,166,255", "255,160,200"];
    let L, t;
    const f = ([x, y, z]) => [sg * (y - x), x * (rh - z) - y, x * y - be * z];
    function rk([x, y, z], h) {
      const k1 = f([x, y, z]), k2 = f([x + k1[0] * h / 2, y + k1[1] * h / 2, z + k1[2] * h / 2]), k3 = f([x + k2[0] * h / 2, y + k2[1] * h / 2, z + k2[2] * h / 2]), k4 = f([x + k3[0] * h, y + k3[1] * h, z + k3[2] * h]);
      return [x + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), y + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]), z + h / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])];
    }
    // アトラクターの上の点から始める（最初の 20 の時間は先に計算しておく）
    let p0 = [1, 1, 1]; for (let i = 0; i < 8000; i++) p0 = rk(p0, .0025);
    function reset() { t = 0; L = COL.map((c, k) => ({ p: [p0[0] + k * 1e-4, p0[1], p0[2]], trail: [], c })); }
    reset();
    return {
      draw(dt) {
        const T = dt * .8, n = 10; t += T;
        if (t > 40) reset();
        g.lineCap = "round";
        for (const o of L) {
          for (let i = 0; i < n; i++) { o.p = rk(o.p, T / n); }
          const X = S / 2 + o.p[0] * 5.6, Y = S / 2 - (o.p[2] - 24) * 5.6;
          o.trail.push([X, Y]); if (o.trail.length > 420) o.trail.shift();
          for (let i = 1; i < o.trail.length; i++) {
            const a = i / o.trail.length; g.strokeStyle = `rgba(${o.c},${a * .85})`; g.lineWidth = 1.8 * a + .2;
            g.beginPath(); g.moveTo(...o.trail[i - 1]); g.lineTo(...o.trail[i]); g.stroke();
          }
          glowDot(g, X, Y, 2.5, `rgba(${o.c},.7)`, 11);
        }
        roundFade(g, .38);
      },
    };
  }

  // ---------- 名前・ひとこと解説・計算のしかた（PATTERNS と同じ順） ----------
  // detail は $…$ / $$…$$ が KaTeX になる（app.js の renderMath）
  const R = String.raw;
  const INFO = [
    { name: "電子のジャンプと光", en: "Electron jumps and light",
      short: "電子がエネルギーの低い軌道へうつると光を出し、高い軌道へうつるときは光を吸収します。", shortEn: "An electron emits light when it drops to a lower orbit and absorbs light when it jumps to a higher one.",
      detail: R`<p>ボーア模型の<b>イメージ図</b>です。方程式を解いて動かしているものではありません。</p>
<ul><li>軌道の半径の比は、見やすさのために実際（$r_n\propto n^2$ なので $1:4:9$）とはちがえてあります。</li>
<li>出入りする光の色は、どの軌道のあいだの移りかわりかを見分けるためのもので、実際の光の色（波長）ではありません。実際の水素原子では、$E_n=-\dfrac{13.6\ \mathrm{eV}}{n^2}$ で、出る光の振動数は $h\nu=E_{n}-E_{m}$ で決まります。</li>
<li>電子が軌道の上を回る速さも見やすい値にしてあります。</li></ul>` },
    { name: "電場の向き", en: "Electric field",
      short: "＋と−の電荷がつくる電場の向きを矢印で表しています。−の電荷は指やマウスについてきます。", shortEn: "Arrows show the electric field of a + and a − charge. The − charge follows your finger or mouse.",
      detail: R`<p>2つの点電荷 $+q$ と $-q$ がつくる電場を、クーロンの法則の重ね合わせで格子の点ごとに計算しています。</p>
$$\vec E(\vec r)=\sum_{i} \frac{k q_i\,(\vec r-\vec r_i)}{|\vec r-\vec r_i|^3}$$
<ul><li>矢印の向きは $\vec E$ の向きそのままです。</li>
<li>電場の強さは電荷の近くで急に大きくなるので、矢印の長さと濃さは $|\vec E|$ の対数に比例させています（長さは強さに比例していません）。</li>
<li>電荷のすぐそばで値が無限大にならないよう、分母の $|\vec r-\vec r_i|^2$ に小さな数を足しています。</li></ul>` },
    { name: "惑星の軌道", en: "Planetary orbits",
      short: "太陽の万有引力だけで、3つの惑星がだ円の軌道を回ります。", shortEn: "Three planets move on ellipses under the Sun's gravity alone.",
      detail: R`<p>太陽（動かないとする）からの万有引力だけを受ける惑星の運動方程式を、数値的に解いています。</p>
$$m\frac{d^2\vec r}{dt^2}=-\frac{GMm}{r^3}\,\vec r$$
<ul><li>はじめの速さを、円軌道の速さ $\sqrt{GM/r}$ の 1.06〜1.16 倍にしているので、軌道はだ円になります（ケプラーの第1法則）。</li>
<li>計算は半陰的オイラー法（速度を先に、位置をあとに更新）で、1コマを12回に分けています。この方法はエネルギーがずれていきにくく、軌道が閉じたまま保たれます。</li>
<li>惑星どうしの引力は入れていません。尾は通ってきた道すじです。</li></ul>` },
    { name: "2つの波源の干渉", en: "Two-source interference",
      short: "同じ位相でゆれる2つの波源から出た波が重なり、強め合う所と弱め合う所が線のようにならびます。", shortEn: "Waves from two in-phase sources overlap, making lines where they reinforce and cancel.",
      detail: R`<p>2つの波源から出る円形波の変位を、各点で足し合わせて（重ね合わせの原理）色にしています。</p>
$$y=\sum_{i=1}^{2}\frac{A}{\sqrt{1+r_i/r_0}}\sin(k r_i-\omega t)$$
<p>（$r_i=|\vec r-\vec r_i|$ は波源 $i$ からの距離）</p>
<ul><li>平面に広がる波のエネルギーは円周に広がるので、振幅は遠くで $1/\sqrt{r}$ のように小さくなります。波源のすぐ近くで無限大にならないように $1+r_i/r_0$ にしています。</li>
<li>波源の間隔は波長の約2.3倍です。経路差 $|r_1-r_2|=m\lambda$ の所が強め合う線、$(m+\tfrac12)\lambda$ の所が弱め合う線になります。位相差で書くと $\dfrac{2\pi}{\lambda}\times(r_1-r_2)$ です。</li>
<li>明るい所が山、暗い所が谷です。</li></ul>` },
    { name: "トンネル効果（波束）", en: "Quantum tunneling (wave packet)",
      short: "かべより低いエネルギーの粒子の波でも、一部がかべの向こうへぬけます。点線は粒子のエネルギーの高さです。", shortEn: "Even with less energy than the barrier, part of the particle's wave gets through. The dotted line is the particle's energy.",
      detail: R`<p>1次元の時間に依存するシュレディンガー方程式を、その場で数値的に解いています（$\hbar=m=1$ の単位）。</p>
$$i\frac{\partial\psi}{\partial t}=-\frac12\frac{\partial^2\psi}{\partial x^2}+V(x)\,\psi$$
<ul><li>かべは高さ $V_0=4$、幅 $a=0.6$ の四角いポテンシャルです。はじめの波束は $\psi=e^{-(x-x_0)^2/2\sigma^2}e^{ik_0x}$（$k_0=2$, $\sigma=3$）で、エネルギーは約 $k_0^2/2=2$ とかべより低くなっています。</li>
<li>解き方はスプリット・ステップ・フーリエ法です。$V$ の部分は位置の空間で、運動エネルギーの部分は高速フーリエ変換で運動量の空間にうつしてかけます（格子 512 点、$\Delta t=0.02$）。</li>
<li>四角いかべの透過率 $T=\left[1+\dfrac{V_0^2\sinh^2\kappa a}{4E(V_0-E)}\right]^{-1}$（$\kappa=\sqrt{2(V_0-E)}$）は約 0.3 です。</li>
<li>ぬりつぶした山が $|\psi|^2$（見つかる確率）、細い線が $\mathrm{Re}\,\psi$ です。端まで行った波は、反対側から出てこないように吸収させています。</li></ul>` },
    { name: "トンネル効果（2次元）", en: "Quantum tunneling (2D)",
      short: "上から見た波がかべに当たり、一部ははね返り、一部はかべの向こうへぬけます。", shortEn: "Seen from above, a wave hits the barrier: part bounces back and part gets through.",
      detail: R`<p>2次元の時間に依存するシュレディンガー方程式を、その場で数値的に解いています（$\hbar=m=1$）。</p>
$$i\frac{\partial\psi}{\partial t}=-\frac12\nabla^2\psi+V(x)\,\psi$$
<ul><li>かべは高さ $V_0=1.1$、幅 1.5 の帯です。波束の運動量は $k_0=1.25$ で、エネルギー $k_0^2/2\approx0.78$ はかべより低くなっています。毎回、少しななめの向きから打ちます。</li>
<li>解き方は2次元のスプリット・ステップ・フーリエ法です（パソコンは 128×128、スマホは軽くするため 64×64 の格子。どちらも同じ方程式を長さと時間の目もりを変えて解いているだけで、動きは同じです）。</li>
<li>明るさが $|\psi|$、色あいが位相（$\mathrm{Re}\,\psi/|\psi|$）です。しまは波の山と谷です。</li></ul>` },
    { name: "トンネル効果（粒子）", en: "Quantum tunneling (particles)",
      short: "1個ずつ打った粒子は、ほとんどがはね返り、ときどきかべの向こう側に現れます（ピンク）。", shortEn: "Particles fired one at a time mostly bounce back, but now and then one turns up beyond the barrier (pink).",
      detail: R`<p>量子力学では、1個の粒子がかべをぬけるかどうかは前もって決まらず、確率だけが決まります。その様子を表した<b>イメージ図</b>です。</p>
<ul><li>粒子がかべに着くたびに乱数で決め、確率 $T=0.3$ でかべの向こうへ、残りの確率 $0.7$ ではね返します。$0.3$ は「トンネル効果（波束）」のかべで計算した透過率とほぼ同じ値です。</li>
<li>かべの中を粒子が走る「道すじ」は観測できないので、かべの中にいる間は描いていません。</li>
<li>粒子についている波は物質波のイメージです。かべの両側でポテンシャルは同じ 0 なので、ぬけた粒子もはね返った粒子も速さ（運動エネルギー）は変わりません。</li></ul>` },
    { name: "二重井戸のトンネル振動", en: "Double-well tunneling",
      short: "真ん中の山をこえるエネルギーがないのに、粒子の見つかる確率は左右の谷を行ったり来たりします。", shortEn: "Without enough energy to cross the middle hill, the particle's probability still sloshes between the two wells.",
      detail: R`<p>二重井戸 $V(x)=V_0\left[(x/b)^2-1\right]^2$（$V_0=4$, $b=2$, $\hbar=m=1$）の、いちばん低い2つの定常状態を数値的に求め、その重ね合わせの時間変化を描いています。</p>
<ul><li>定常状態 $\varphi_0$（左右対称）と $\varphi_1$（反対称）は、虚時間発展 $\psi\to e^{-H\tau}\psi$ をくり返して求めています（$\varphi_1$ は毎回、反対称にそろえる）。</li>
<li>はじめに右の谷にいる状態 $\psi=\frac{1}{\sqrt2}(\varphi_0+\varphi_1)$ は、
$$|\psi|^2=\tfrac12\left(\varphi_0^2+\varphi_1^2\right)+\varphi_0\varphi_1\cos\omega t$$
$$\omega=\frac{E_1-E_0}{\hbar}$$
となり、周期 $2\pi\hbar/(E_1-E_0)$ で左右を行き来します。</li>
<li>この周期は実際にはとても長いので、約5秒で1往復するように時間をはやめて見せています。</li>
<li>点線は2つの状態のエネルギーの平均 $\langle H\rangle$ で、山の高さ $V_0$ より低いことがわかります。</li></ul>` },
    { name: "水素原子の電子雲", en: "Hydrogen electron cloud",
      short: "2p と 3d の状態を重ね合わせた水素原子の電子です。見つかる確率の分布が上下にゆれます（光を出すときの状態です）。", shortEn: "A hydrogen electron in a mix of the 2p and 3d states. Its probability cloud sways up and down.",
      detail: R`<p>水素原子の厳密な波動関数（ボーア半径 $a_0=1$ の単位）を使っています。</p>
$$\psi_{210}=\frac{1}{4\sqrt{2\pi}}\,r e^{-r/2}\cos\theta$$
$$\psi_{320}=\frac{1}{81\sqrt{6\pi}}\,r^2e^{-r/3}(3\cos^2\theta-1)$$
<ul><li>2つの状態を同じ割合で重ね合わせると、確率密度は
$$|\psi|^2=\tfrac12\left(\psi_{210}^2+\psi_{320}^2\right)+\psi_{210}\psi_{320}\cos\omega t$$
$$\omega=\frac{E_3-E_2}{\hbar}$$
となります。これを、$z$ 軸をふくむ断面（$-15a_0\le x,z\le15a_0$）で描いています。</li>
<li>ほんとうの周期は $2\pi\hbar/(E_3-E_2)\approx2.2\times10^{-15}\ \mathrm{s}$ です。見えるように 3.2 秒に引きのばしています。</li>
<li>明るさは $\sqrt{|\psi|^2}$ に比例させています（うすい所も見えるようにするため）。</li></ul>` },
    { name: "量子カーペット", en: "Quantum carpet",
      short: "箱の中の粒子の波（横が位置、下へ時間）。ばらばらになった波が、決まった時間で元の形にもどります。", shortEn: "A particle's wave in a box (position across, time downward). The wave breaks up, then rebuilds itself on schedule.",
      detail: R`<p>幅 $L$ の無限に深い井戸（箱）の中の波束の $|\psi(x,t)|^2$ を、横に位置 $x$、下向きに時間 $t$ をとってならべた図です。</p>
<ul><li>はじめの波束 $\psi_0=e^{-(x-x_0)^2/2\sigma^2}e^{ik_0x}$（$x_0=0.3L$, $\sigma=0.06L$, $k_0=30/L$）を、箱の固有関数 $\sqrt{2/L}\sin(n\pi x/L)$（$n\le64$）で展開しています。</li>
<li>各固有状態は $E_n=\dfrac{n^2\pi^2\hbar^2}{2mL^2}$ の速さで位相が回るので、
$$\psi=\sum_{n}c_n\sqrt{\tfrac{2}{L}}\sin\frac{n\pi x}{L}\,e^{-iE_nt/\hbar}$$
を厳密に計算できます。</li>
<li>$E_n\propto n^2$ なので、時間 $T_\mathrm{rev}=\dfrac{4mL^2}{\pi\hbar}$ ですべての位相がそろい、波は元にもどります（量子リバイバル）。図は $0\le t\le T_\mathrm{rev}/2$ で、下の端では左右反対の位置に元の形が現れます。</li>
<li>1行は、その時間のはばの中の6つの時刻の平均です。明るさは $\sqrt{|\psi|^2}$ に比例させています。ピンクの線はいまの時刻の $|\psi|^2$ です。</li></ul>` },
    { name: "電子の二重スリット", en: "Electron double slit",
      short: "電子は1個ずつ点として当たりますが、数が増えるとしま模様（干渉じま）が見えてきます。", shortEn: "Each electron lands as a single dot, but as they pile up, interference fringes appear.",
      detail: R`<p>スクリーンに当たる電子の位置を、量子力学で決まる確率分布にしたがって1個ずつ乱数で決めています。</p>
$$P(x)\propto\cos^2\!\left(\frac{\pi d x}{\lambda L}\right)\left(\frac{\sin\alpha}{\alpha}\right)^2$$
$$\alpha=\frac{\pi a x}{\lambda L}$$
<ul><li>$d$ はスリットの間隔、$a$ はスリットの幅（ここでは $d=4a$）、$\lambda$ は電子のド・ブロイ波長、$L$ はスクリーンまでの距離です。$\cos^2$ が2つのスリットの干渉、$(\sin\alpha/\alpha)^2$ が1つのスリットの回折による包絡線です。</li>
<li>横の位置は棄却法で $P(x)$ どおりに選び、たての位置はスリットの長さの方向なので一様にしています。</li>
<li>はじめはゆっくり、だんだん速く打っています。</li></ul>` },
    { name: "二重振り子のカオス", en: "Chaotic double pendulum",
      short: "はじめの角度が 0.001 rad だけちがう3つの二重振り子。少しのちがいがどんどん大きくなります（カオス）。", shortEn: "Three double pendulums whose starting angles differ by only 0.001 rad. The tiny difference grows quickly (chaos).",
      detail: R`<p>二重振り子のラグランジュの運動方程式を数値的に解いています。2つのおもりの質量は同じ、棒の長さはどちらも $l=1\ \mathrm{m}$、$g=9.8\ \mathrm{m/s^2}$ で、時間は実際と同じ速さです。</p>
$$2\ddot\theta_1+\ddot\theta_2\cos\Delta+\dot\theta_2^{\,2}\sin\Delta+\frac{2g}{l}\sin\theta_1=0$$
$$\ddot\theta_2+\ddot\theta_1\cos\Delta-\dot\theta_1^{\,2}\sin\Delta+\frac{g}{l}\sin\theta_2=0$$
<p>（$\Delta=\theta_1-\theta_2$）</p>
<ul><li>4次のルンゲ＝クッタ法で、1コマを10回に分けて計算しています。</li>
<li>はじめの角度は $\theta_1=2.200,\ 2.201,\ 2.202\ \mathrm{rad}$、$\theta_2=2.6\ \mathrm{rad}$、静かにはなします。</li>
<li>30秒ごとに最初からやり直します。</li></ul>` },
    { name: "三体問題の8の字解", en: "Figure-eight three-body orbit",
      short: "同じ質量の3つの星が、万有引力だけで同じ8の字の道を追いかけ合って回り続けます。", shortEn: "Three equal-mass stars chase each other around the same figure-eight path under gravity alone.",
      detail: R`<p>万有引力でたがいに引き合う3つの星の運動方程式を数値的に解いています（$G=m=1$）。</p>
$$\frac{d^2\vec r_i}{dt^2}=\sum_{j\ne i}\frac{\vec r_j-\vec r_i}{|\vec r_j-\vec r_i|^3}$$
<ul><li>はじめの位置と速度は、シェンシネとモンゴメリーが2000年に示した8の字解の値です：$\vec r_1=-\vec r_2=(0.97000436,\,-0.24308753)$、$\vec r_3=\vec 0$、$\vec v_3=(-0.93240737,\,-0.86473146)$、$\vec v_1=\vec v_2=-\vec v_3/2$。</li>
<li>計算は速度ベルレ法です（エネルギーがずれにくい方法）。周期は約 6.33 で、約 5.8 秒で1周に見せています。</li>
<li>数値の誤差がたまらないよう、6周ごとに最初からやり直します。</li></ul>` },
    { name: "振動する双極子が出す電磁波", en: "Radiation from an oscillating dipole",
      short: "中心で＋と−が入れかわる電気双極子のまわりの電気力線です。輪になってちぎれ、光の速さで外へ広がります。", shortEn: "Electric field lines around an oscillating dipole. They pinch off into loops that travel outward at the speed of light.",
      detail: R`<p>双極子モーメントが $p(t)=p_0\cos\omega t$ で振動する電気双極子（ヘルツの双極子）がつくる電場を、マクスウェル方程式の厳密解から描いています。</p>
<ul><li>電場は双極子の軸をふくむ平面内にあり、その電気力線は次の量の等高線になります（$\tau=kr-\omega t$, $k=\omega/c$）。
$$F(r,\theta,t)=\sin^2\theta\left[\sin\tau+\frac{\cos\tau}{kr}\right]$$</li>
<li>中心の近く（$kr\ll1$）では $\cos\tau/(kr)$ が大きく、静電気の双極子の力線になります。遠く（$kr\gg1$）では $\sin\tau$ が残り、波長 $\lambda=2\pi/k$ ごとに輪が外へ進む放射の場になります。軸の方向（$\theta=0$）には放射が出ません。</li>
<li>範囲は $\pm2.3\lambda$ で、等高線の値は $\pm0.25,\pm0.55,\pm0.85$ です（青と紫で向きが逆）。等高線はマーチング・スクエア法で引いています。</li></ul>` },
    { name: "太鼓の膜の振動", en: "Vibrating drumhead",
      short: "ふちを止めた円い膜の固有振動（ベッセル関数）をいくつか重ね合わせたゆれ方です。", shortEn: "A circular membrane fixed at the rim, vibrating as a mix of its normal modes (Bessel functions).",
      detail: R`<p>半径 $a$ の円い膜の波動方程式 $\dfrac{\partial^2u}{\partial t^2}=c^2\nabla^2u$（ふちで $u=0$）の厳密な解を重ね合わせています。</p>
$$u=\sum A_{mn}\,J_m\!\left(\frac{j_{mn}r}{a}\right)\cos(m\varphi-\omega_{mn}t)$$
$$\omega_{mn}=\frac{c\,j_{mn}}{a}$$
<ul><li>$J_m$ はベッセル関数、$j_{mn}$ は $J_m$ の $n$ 番目の零点です。使ったモードは $(m,n)=(0,2),(2,1),(3,1),(1,2)$（$j_{mn}=5.520,\ 5.136,\ 6.380,\ 7.016$）です。</li>
<li>振動数の比 $\omega_{mn}$ は実際の比のままです。$\cos(m\varphi-\omega t)$ の形は、向きのちがう2つのモードを重ねた「回るモード」で、これも解です。</li>
<li>色は変位 $u$ で、明るい所が上、暗い青が下にへこんだ所です。</li></ul>` },
    { name: "イジング模型（臨界点）", en: "Ising model at the critical point",
      short: "磁石の中の小さな磁石（スピン）。臨界温度では、上向き・下向きの島がいろいろな大きさで現れては消えます。", shortEn: "Tiny magnets (spins) inside a magnet. At the critical temperature, up and down islands of every size come and go.",
      detail: R`<p>2次元イジング模型を、メトロポリス法のモンテカルロ・シミュレーションで計算しています。</p>
$$H=-J\sum_{\langle i,j\rangle}s_is_j\quad(s_i=\pm1)$$
<ul><li>格子は 128×128（上下・左右はつながっている周期境界）、温度はオンサーガーの厳密解による臨界温度 $k_BT_c=\dfrac{2J}{\ln(1+\sqrt2)}\approx2.269J$ です。</li>
<li>スピンを1つ反転させたときのエネルギー変化 $\Delta E$ が 0 以下なら反転、正なら確率 $e^{-\Delta E/k_BT}$ で反転させます。1コマに全スピンを1回ずつ（市松模様の順で）調べています。</li>
<li>紫が上向き、青が下向きのスピンです。臨界点では島の大きさに決まった目安がなくなり、大小さまざまな島が現れます。</li></ul>` },
    { name: "スピンのラビ振動", en: "Rabi oscillation of a spin",
      short: "強い磁場の中で回るスピンに、弱い回転磁場をかけると、らせんを描いて上向きから下向きへ変わっていきます。", shortEn: "A spin precessing in a strong field, nudged by a weak rotating field, spirals from up to down.",
      detail: R`<p>静磁場 $B_0\hat z$ と、$xy$ 面内を角振動数 $\omega$ で回る弱い磁場 $B_1$ の中のスピン（ブロッホ球の上の向き）の、厳密な運動です。</p>
<ul><li>磁場といっしょに回る座標系では、スピンは一定の有効磁場 $(\Omega,\,0,\,\delta)$ のまわりを角振動数 $\Omega'=\sqrt{\Omega^2+\delta^2}$ で歳差運動します。ここで $\Omega=\gamma B_1$（ラビ振動数）、$\delta=\omega_0-\omega$（離調）、$\omega_0=\gamma B_0$ です。これを回転の公式で計算し、角度 $\omega t$ だけもどして実験室から見た向きにしています。</li>
<li>値は $\omega_0=9$, $\Omega=1$, $\delta=0.25$ です。実際の NMR では $\omega_0/\Omega$ は 1 万倍くらいありますが、らせんが見えるように小さくしています。</li>
<li>下向きになる確率はラビの公式 $P=\dfrac{\Omega^2}{\Omega^2+\delta^2}\sin^2\dfrac{\Omega' t}{2}$ です。$\delta\ne0$ なので、真下（$P=1$）までは行きません（最大約 0.94）。</li></ul>` },
    { name: "ローレンツ・アトラクター", en: "Lorenz attractor",
      short: "大気の対流を簡単にした式の解。はじめの差がほんの少しの3本が、しばらくすると別々の道を進みます（カオス）。", shortEn: "Solutions of a simplified convection model. Three runs that start almost together soon go separate ways (chaos).",
      detail: R`<p>ローレンツ方程式を数値的に解き、$x$–$z$ 面に描いています。</p>
$$\dot x=\sigma(y-x)$$
$$\dot y=x(\rho-z)-y$$
$$\dot z=xy-\beta z$$
<ul><li>値はローレンツが使った $\sigma=10$, $\rho=28$, $\beta=8/3$ です。</li>
<li>4次のルンゲ＝クッタ法で解いています。はじめの点は、あらかじめ時間 20 だけ進めてアトラクターに乗った点にし、3本は $x$ を $10^{-4}$ ずつずらしています。</li>
<li>差は平均して $e^{0.9t}$ くらいの速さで広がる（リャプノフ指数 約 0.9）ので、しばらくすると3本は別々になります。時間の 40 ごとにやり直します。</li></ul>` },
  ];

  const PATTERNS = [electron, field, planets, waves, packet, sheet, beam, doubleWell,
    hydrogen, carpet, slits, pendulum, figure8, dipole, drum, ising, bloch, lorenz];
  let current = Math.floor(Math.random() * PATTERNS.length); // ページを開くたびにランダム
  let running = null;

  const isEn = () => typeof en === "function" && en();
  // アニメの下の「名前 ⓘ」。ⓘ でひとこと解説、その中のボタンで計算のしかた（別の窓）
  function caption(box) {
    let cap = box.querySelector(".hero-cap");
    if (!cap) {
      cap = document.createElement("div"); cap.className = "hero-cap";
      cap.innerHTML = `<div class="hero-info" hidden><p><span class="hero-short"></span><span class="hero-sp"></span></p><button type="button" class="hero-how">ii</button></div>
        <div class="hero-name-row"><span class="hero-name"></span><button type="button" class="hero-i" aria-expanded="false">i</button></div>`;
      box.appendChild(cap);
    }
    const info = cap.querySelector(".hero-info"), btn = cap.querySelector(".hero-i");
    btn.onclick = () => { info.hidden = !info.hidden; btn.setAttribute("aria-expanded", String(!info.hidden)); };
    cap.querySelector(".hero-how").onclick = () => openHow(current);
    return {
      el: cap,
      hide() { cap.classList.remove("show"); info.hidden = true; btn.setAttribute("aria-expanded", "false"); },
      set(k) {
        const d = INFO[k];
        cap.querySelector(".hero-name").textContent = isEn() ? d.en : d.name;
        cap.querySelector(".hero-short").textContent = isEn() ? d.shortEn : d.short;
        const how = cap.querySelector(".hero-how");
        how.textContent = "ii"; how.setAttribute("aria-label", isEn() ? "How it is computed" : "計算のしかた"); how.title = how.getAttribute("aria-label");
        btn.setAttribute("aria-label", isEn() ? "About this animation" : "このアニメの解説");
      },
    };
  }
  function openHow(k) {
    const d = INFO[k];
    let m = document.getElementById("hero-how");
    if (!m) {
      m = document.createElement("div"); m.id = "hero-how"; m.className = "hero-how-modal"; m.hidden = true;
      m.innerHTML = `<div class="hero-how-bg" data-close></div><div class="hero-how-box" role="dialog" aria-modal="true" aria-labelledby="hero-how-h">
        <div class="hero-how-head"><h2 id="hero-how-h"></h2><button type="button" class="hero-how-x" data-close>×</button></div><div class="hero-how-body"></div></div>`;
      document.body.appendChild(m);
      m.addEventListener("click", (e) => { if (e.target.closest("[data-close]")) m.hidden = true; });
      document.addEventListener("keydown", (e) => { if (e.key === "Escape") m.hidden = true; });
    }
    m.querySelector("h2").textContent = isEn() ? d.en : d.name;
    m.querySelector(".hero-how-x").setAttribute("aria-label", isEn() ? "Close" : "閉じる");
    const body = m.querySelector(".hero-how-body");
    body.innerHTML = (isEn() ? '<p class="hero-how-note">(The details are written in Japanese.)</p>' : "") + d.detail;
    m.hidden = false; body.scrollTop = 0;
    if (typeof renderMath === "function") renderMath(body);
  }

  function mount(box) {
    if (running) running.stop();
    const c = box.querySelector("canvas"), dpr = Math.min(window.devicePixelRatio || 1, 2);
    c.width = S * dpr; c.height = S * dpr;
    const g = c.getContext("2d");
    let anim = PATTERNS[current](g), last = performance.now(), stopped = false, down = null;
    const cap = caption(box); cap.set(current);
    // 名前は、同じアニメを10秒ながめていたら、ふわっと出てくる
    let capTimer = 0;
    const armCap = () => { cap.hide(); clearTimeout(capTimer); capTimer = setTimeout(() => cap.el.classList.add("show"), 10000); };
    armCap();
    const toCanvas = (e) => { const r = c.getBoundingClientRect(); return { x: (e.clientX - r.left) * S / r.width, y: (e.clientY - r.top) * S / r.height }; };
    function next() {
      let n; do n = Math.floor(Math.random() * PATTERNS.length); while (n === current);
      current = n; anim = PATTERNS[current](g); cap.set(current); armCap();
      box.classList.remove("swap"); void box.offsetWidth; box.classList.add("swap");
      if (reduce) requestAnimationFrame(frame);
    }
    // タップ（ほとんど動かさずに離した）なら切りかえ、ドラッグなら電荷が動くだけ
    const onDown = (e) => { down = { x: e.clientX, y: e.clientY, t: performance.now() }; anim.point && anim.point(toCanvas(e)); };
    const onUp = (e) => {
      if (down && Math.hypot(e.clientX - down.x, e.clientY - down.y) < 10 && performance.now() - down.t < 500) next();
      down = null;
    };
    const hero = box.closest(".hero") || box;
    const onMove = (e) => { anim.point && anim.point(toCanvas(e)); };
    const onLeave = () => { anim.leave && anim.leave(); };
    c.addEventListener("pointerdown", onDown);
    c.addEventListener("pointerup", onUp);
    c.addEventListener("pointercancel", () => { down = null; });
    c.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); next(); } });
    hero.addEventListener("pointermove", onMove);
    hero.addEventListener("pointerleave", onLeave);
    function frame(now) {
      if (stopped) return;
      if (!c.isConnected) { stop(); return; }
      const dt = Math.min((now - last) / 1000, .05); last = now;
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, S, S);
      anim.draw(dt, now / 1000);
      if (!reduce) requestAnimationFrame(frame);
    }
    function stop() {
      stopped = true; clearTimeout(capTimer);
      hero.removeEventListener("pointermove", onMove); hero.removeEventListener("pointerleave", onLeave);
    }
    requestAnimationFrame(frame);
    running = { stop };
  }
  return { mount };
})();
