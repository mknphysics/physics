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

  const PATTERNS = [electron, field, planets, waves, packet, sheet, beam, doubleWell,
    hydrogen, carpet, slits, pendulum, figure8, dipole, drum, ising, bloch, lorenz];
  let current = Math.floor(Math.random() * PATTERNS.length); // ページを開くたびにランダム
  let running = null;

  function mount(box) {
    if (running) running.stop();
    const c = box.querySelector("canvas"), dpr = Math.min(window.devicePixelRatio || 1, 2);
    c.width = S * dpr; c.height = S * dpr;
    const g = c.getContext("2d");
    let anim = PATTERNS[current](g), last = performance.now(), stopped = false, down = null;
    const toCanvas = (e) => { const r = c.getBoundingClientRect(); return { x: (e.clientX - r.left) * S / r.width, y: (e.clientY - r.top) * S / r.height }; };
    function next() {
      let n; do n = Math.floor(Math.random() * PATTERNS.length); while (n === current);
      current = n; anim = PATTERNS[current](g);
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
      stopped = true;
      hero.removeEventListener("pointermove", onMove); hero.removeEventListener("pointerleave", onLeave);
    }
    requestAnimationFrame(frame);
    running = { stop };
  }
  return { mount };
})();
