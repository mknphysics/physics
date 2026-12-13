// =============================================
//  トップページのアニメーション（8パターン、タップで切りかえ）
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
  // 円の外側に向かってうすくする
  function roundFade(g) {
    g.globalCompositeOperation = "destination-in";
    const gr = g.createRadialGradient(S / 2, S / 2, S * .3, S / 2, S / 2, S * .5);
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

  const PATTERNS = [electron, field, planets, waves, packet, sheet, beam, doubleWell];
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
