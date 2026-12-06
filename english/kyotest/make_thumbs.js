// 共テの大問のサムネ（テーマの自作イラスト＋紫のフクロウ、960×540）を作る：node english/kyotest/make_thumbs.js（playwright を使う）。フクロウは毎回テーマに合う表情・持ち物で入れる
const { chromium } = require('playwright');
const fs = require('fs');
// 各大問のテーマのイラスト（自作の SVG）。左にイラスト、右に大問名

// サイトのマスコット（紫のフクロウ、english/sfx/owl.svg と同じ形）。表情・帽子・持ち物をかえる
function owl(x, y, sc, o = {}) {
  const eyes = {
    normal: `<circle cx="38" cy="45" r="4.6" fill="#1d1a33"/><circle cx="62" cy="45" r="4.6" fill="#1d1a33"/><circle cx="39.6" cy="43.2" r="1.5" fill="#fff"/><circle cx="63.6" cy="43.2" r="1.5" fill="#fff"/>`,
    happy: `<path d="M31 47 q5 -7 10 0 M59 47 q5 -7 10 0" stroke="#1d1a33" stroke-width="3.2" fill="none" stroke-linecap="round"/>`,
    wide: `<circle cx="36" cy="44" r="6.5" fill="#1d1a33"/><circle cx="64" cy="44" r="6.5" fill="#1d1a33"/><circle cx="38.5" cy="41.5" r="2.2" fill="#fff"/><circle cx="66.5" cy="41.5" r="2.2" fill="#fff"/>`,
    sure: `<circle cx="38" cy="46" r="4.6" fill="#1d1a33"/><circle cx="62" cy="46" r="4.6" fill="#1d1a33"/><circle cx="39.6" cy="44.2" r="1.5" fill="#fff"/><circle cx="63.6" cy="44.2" r="1.5" fill="#fff"/><path d="M27 33 l17 6 M73 33 l-17 6" stroke="#1d1a33" stroke-width="3.2" stroke-linecap="round"/>`,
    think: `<circle cx="40" cy="42" r="4.6" fill="#1d1a33"/><circle cx="66" cy="42" r="4.6" fill="#1d1a33"/><circle cx="41.6" cy="40.2" r="1.5" fill="#fff"/><circle cx="67.6" cy="40.2" r="1.5" fill="#fff"/><path d="M56 28 q8 -5 16 0" stroke="#1d1a33" stroke-width="3" fill="none" stroke-linecap="round"/>`,
  }[o.eyes || "normal"];
  const beak = o.open ? `<path d="M44 55 L56 55 L50 60 Z" fill="#ff8a3d"/><path d="M45 60 Q50 70 55 60 Z" fill="#c2410c"/>` : `<path d="M45 56 L55 56 L50 64 Z" fill="#ff8a3d"/>`;
  const hat = o.hat === "none" ? "" : o.hat === "helmet"
    ? `<path d="M18 34 C18 4 82 4 82 34 Z" fill="#2563eb"/><rect x="16" y="32" width="68" height="6" rx="3" fill="#1e3a8a"/><path d="M60 12 q12 6 16 18" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>`
    : `<path d="M30 18 L50 9 L70 18 L50 27 Z" fill="#1d1a33"/><path d="M40 22 L40 28 Q50 33 60 28 L60 22 L50 27 Z" fill="#2c2850"/><path d="M68 18 L70 30" stroke="#ffc94a" stroke-width="2" stroke-linecap="round"/><circle cx="70" cy="31" r="2.4" fill="#ffc94a"/>`;
  const wingR = o.wingDown ? `<path d="M86 60 C96 70 94 86 82 90 C80 80 80 70 86 60 Z" fill="#4a3fb5"/>` : `<path d="M86 58 C98 50 100 36 94 28 C86 34 82 46 86 58 Z" fill="#4a3fb5"/>`;
  return `<g transform="translate(${x} ${y}) scale(${sc})${o.rot ? ` rotate(${o.rot} 50 56)` : ""}">
  ${o.behind || ""}
  <path d="M24 30 L18 8 L38 22 Z" fill="#4a3fb5"/><path d="M76 30 L82 8 L62 22 Z" fill="#4a3fb5"/>
  <path d="M50 16 C78 16 88 40 88 64 C88 90 72 104 50 104 C28 104 12 90 12 64 C12 40 22 16 50 16 Z" fill="#5b4fd6"/>
  <path d="M50 52 C68 52 74 70 72 84 C70 97 61 102 50 102 C39 102 30 97 28 84 C26 70 32 52 50 52 Z" fill="#e9e4ff"/>
  <path d="M38 74 q4 4 8 0 M46 74 q4 4 8 0 M54 74 q4 4 8 0 M42 84 q4 4 8 0 M50 84 q4 4 8 0" stroke="#b9b0f2" stroke-width="2" fill="none" stroke-linecap="round"/>
  <path d="M14 60 C4 70 6 86 18 90 C20 80 20 70 14 60 Z" fill="#4a3fb5"/>${wingR}
  <circle cx="36" cy="44" r="11" fill="#fff"/><circle cx="64" cy="44" r="11" fill="#fff"/>${eyes}
  <circle cx="36" cy="44" r="12.5" fill="none" stroke="#ffc94a" stroke-width="3"/><circle cx="64" cy="44" r="12.5" fill="none" stroke="#ffc94a" stroke-width="3"/><path d="M48.5 43 q1.5 -3 3 0" stroke="#ffc94a" stroke-width="3" fill="none"/>
  ${beak}<ellipse cx="24" cy="58" rx="4.5" ry="2.8" fill="#ff8fb4" opacity=".8"/><ellipse cx="76" cy="58" rx="4.5" ry="2.8" fill="#ff8fb4" opacity=".8"/>
  ${o.noFeet ? "" : `<path d="M40 103 l-4 6 M40 103 l0 7 M40 103 l4 6 M60 103 l-4 6 M60 103 l0 7 M60 103 l4 6" stroke="#ff8a3d" stroke-width="3" stroke-linecap="round"/>`}
  ${hat}${o.front || ""}</g>`;
}
const ART = {
1: { bg: ['#e0f2fe', '#fef3c7'], title: 'メッセージとファンクラブ', svg: `
  <rect x="60" y="40" width="170" height="320" rx="28" fill="#1e293b"/><rect x="72" y="62" width="146" height="270" rx="12" fill="#f8fafc"/>
  <rect x="84" y="80" width="110" height="38" rx="14" fill="#cbd5e1"/><text x="96" y="105" font-size="18" fill="#334155">Help!!!</text>
  <rect x="104" y="132" width="104" height="38" rx="14" fill="#60a5fa"/><text x="114" y="157" font-size="16" fill="#fff">I'll bring it</text>
  <rect x="84" y="184" width="118" height="38" rx="14" fill="#cbd5e1"/><text x="94" y="209" font-size="16" fill="#334155">What a relief!</text>
  <g transform="translate(110 250) rotate(-20)"><rect width="70" height="34" rx="6" fill="#f97316"/><rect x="70" y="8" width="22" height="18" rx="2" fill="#94a3b8"/><rect x="76" y="12" width="4" height="4" fill="#475569"/><rect x="84" y="12" width="4" height="4" fill="#475569"/></g>
  <g transform="translate(290 70)"><circle cx="70" cy="70" r="70" fill="#a78bfa"/><circle cx="70" cy="70" r="22" fill="#1e1b4b"/><circle cx="70" cy="70" r="6" fill="#a78bfa"/></g>
  <g fill="#f59e0b"><path d="M330 260 l10 -40 l4 0 l0 38 a14 12 0 1 1 -4 -6z"/><path d="M400 290 l0 -60 l40 -10 l0 55 a14 12 0 1 1 -4 -6 l0 -38 l-32 8 l0 46 a14 12 0 1 1 -4 -6z"/></g>
  <path d="M470 120 l8 20 l22 2 l-17 14 l6 22 l-19 -12 l-19 12 l6 -22 l-17 -14 l22 -2z" fill="#facc15"/>
  ${owl(440, 200, 1.6, { eyes: "happy", open: true, front: `<path d="M88 30 q6 -10 14 -4" stroke="#f43f5e" stroke-width="0"/><path d="M96 20 c-4 -8 -14 -4 -10 3 l10 9 l10 -9 c4 -7 -6 -11 -10 -3z" fill="#f43f5e"/>` })}` },
2: { bg: ['#fae8ff', '#e0e7ff'], title: 'バンドの審査と学校の新ルール', svg: `
  <g transform="translate(70 60)"><rect x="0" y="0" width="200" height="130" rx="16" fill="#fff" stroke="#c4b5fd" stroke-width="4"/>
  <text x="18" y="38" font-size="20" font-weight="700" fill="#6d28d9">Scores</text>
  <rect x="18" y="56" width="120" height="14" rx="7" fill="#c4b5fd"/><rect x="18" y="80" width="160" height="14" rx="7" fill="#a78bfa"/><rect x="18" y="104" width="140" height="14" rx="7" fill="#8b5cf6"/></g>
  <g transform="translate(40 250) rotate(-25) scale(.9)"><ellipse cx="40" cy="80" rx="48" ry="56" fill="#f97316"/><ellipse cx="40" cy="30" rx="34" ry="38" fill="#fb923c"/><circle cx="40" cy="62" r="14" fill="#7c2d12"/><rect x="34" y="-120" width="12" height="150" fill="#92400e"/><rect x="28" y="-140" width="24" height="26" rx="4" fill="#78350f"/></g>
  <g transform="translate(360 70) scale(.85)"><rect x="0" y="80" width="200" height="190" fill="#fde68a"/><polygon points="-14,84 100,10 214,84" fill="#dc2626"/><rect x="80" y="190" width="40" height="80" fill="#92400e"/>
  <rect x="24" y="110" width="40" height="40" fill="#bae6fd"/><rect x="136" y="110" width="40" height="40" fill="#bae6fd"/><circle cx="100" cy="60" r="16" fill="#fff"/><path d="M100 50 l0 10 l7 5" stroke="#1e293b" stroke-width="3" fill="none"/></g>
  ${owl(220, 190, 1.55, { eyes: "think", front: `<g transform="translate(78 62) rotate(12)"><rect width="34" height="44" rx="4" fill="#fff" stroke="#a78bfa" stroke-width="3"/><path d="M7 14 l20 0 M7 24 l20 0 M7 34 l12 0" stroke="#8b5cf6" stroke-width="3"/></g><text x="96" y="10" font-size="30" font-weight="900" fill="#7c3aed">?</text>` })}` },
3: { bg: ['#dcfce7', '#fef9c3'], title: 'ホテルへの行き方とボランティア募集', svg: `
  <g transform="translate(60 40)"><rect x="0" y="40" width="150" height="250" fill="#64748b"/><rect x="20" y="0" width="110" height="44" rx="6" fill="#334155"/><text x="34" y="30" font-size="20" font-weight="700" fill="#fde68a">HOTEL</text>
  ${[0,1,2,3,4].map(r=>[0,1,2].map(c=>`<rect x="${16+c*44}" y="${60+r*42}" width="28" height="26" fill="#fde68a"/>`).join('')).join('')}</g>
  <g transform="translate(230 220)"><rect x="0" y="0" width="190" height="80" rx="16" fill="#ef4444"/><rect x="0" y="0" width="190" height="36" rx="14" fill="#fca5a5"/>
  ${[0,1,2,3].map(i=>`<rect x="${12+i*44}" y="8" width="34" height="22" rx="4" fill="#e0f2fe"/>`).join('')}<circle cx="40" cy="84" r="16" fill="#1e293b"/><circle cx="150" cy="84" r="16" fill="#1e293b"/></g>
  <g transform="translate(440 80)"><rect x="0" y="70" width="110" height="100" rx="10" fill="#38bdf8"/><rect x="30" y="66" width="50" height="10" rx="5" fill="#0c4a6e"/>
  <path d="M55 40 c-10 -22 -40 -10 -28 10 l28 28 l28 -28 c12 -20 -18 -32 -28 -10z" fill="#f43f5e"/><circle cx="35" cy="40" r="0"/></g>
  ${owl(420, 250, 1.3, { eyes: "normal", open: true, wingDown: true, front: `<g transform="translate(78 78)"><rect width="40" height="30" rx="5" fill="#f59e0b"/><path d="M12 0 q8 -10 16 0" stroke="#92400e" stroke-width="4" fill="none"/></g>` })}` },
4: { bg: ['#cffafe', '#dcfce7'], title: '姉妹校の生徒を案内する予定づくり', svg: `
  <g transform="translate(50 170)"><rect x="0" y="0" width="230" height="100" rx="24" fill="#22c55e"/><rect x="0" y="0" width="230" height="40" rx="20" fill="#86efac"/>
  ${[0,1,2,3].map(i=>`<rect x="${18+i*52}" y="12" width="40" height="34" rx="6" fill="#ecfeff"/>`).join('')}<circle cx="50" cy="104" r="16" fill="#1e293b"/><circle cx="180" cy="104" r="16" fill="#1e293b"/><rect x="-20" y="118" width="280" height="8" fill="#64748b"/></g>
  <g transform="translate(320 50)"><ellipse cx="70" cy="70" rx="70" ry="44" fill="#0ea5e9"/><polygon points="130,70 180,30 180,110" fill="#0ea5e9"/><circle cx="36" cy="60" r="9" fill="#fff"/><circle cx="36" cy="60" r="4" fill="#0f172a"/>
  <circle cx="200" cy="20" r="8" fill="none" stroke="#7dd3fc" stroke-width="3"/><circle cx="220" cy="-6" r="5" fill="none" stroke="#7dd3fc" stroke-width="3"/></g>
  <g transform="translate(400 200)"><rect x="56" y="40" width="8" height="100" fill="#15803d"/><ellipse cx="30" cy="60" rx="34" ry="16" fill="#22c55e" transform="rotate(-30 30 60)"/><ellipse cx="92" cy="40" rx="34" ry="16" fill="#4ade80" transform="rotate(25 92 40)"/>
  <path d="M60 0 l-14 30 l12 0 l-8 26 l24 -34 l-12 0 l10 -22z" fill="#facc15"/></g>
  ${owl(90, 20, 1.25, { eyes: "happy", open: true, front: `<path d="M94 30 l0 -40" stroke="#475569" stroke-width="4"/><path d="M94 -10 l34 8 l-34 10z" fill="#ef4444"/>` })}` },
5: { bg: ['#fef3c7', '#dcfce7'], title: '馬のようにふるまう牛', svg: `
  <rect x="0" y="330" width="600" height="80" fill="#86efac"/>
  <g transform="translate(330 300)"><rect x="0" y="0" width="12" height="60" fill="#b45309"/><rect x="150" y="0" width="12" height="60" fill="#b45309"/><rect x="0" y="6" width="162" height="12" fill="#ef4444"/><rect x="0" y="30" width="162" height="12" fill="#fff"/></g>
  <g transform="translate(250 90) rotate(-14)">
    <ellipse cx="160" cy="140" rx="120" ry="66" fill="#fff" stroke="#1e293b" stroke-width="5"/>
    <ellipse cx="120" cy="120" rx="34" ry="24" fill="#1e293b"/><ellipse cx="200" cy="160" rx="26" ry="20" fill="#1e293b"/>
    <path d="M60 170 l-50 40" stroke="#1e293b" stroke-width="16" stroke-linecap="round"/><path d="M100 190 l-30 50" stroke="#1e293b" stroke-width="16" stroke-linecap="round"/>
    <path d="M230 185 l50 30" stroke="#1e293b" stroke-width="16" stroke-linecap="round"/><path d="M250 170 l60 0" stroke="#1e293b" stroke-width="16" stroke-linecap="round"/>
    <ellipse cx="300" cy="100" rx="52" ry="42" fill="#fff" stroke="#1e293b" stroke-width="5"/><ellipse cx="336" cy="118" rx="26" ry="20" fill="#fda4af" stroke="#1e293b" stroke-width="4"/>
    <circle cx="300" cy="88" r="7" fill="#1e293b"/><path d="M270 66 q-14 -30 6 -40" stroke="#e7e5e4" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M320 62 q10 -32 -8 -42" stroke="#e7e5e4" stroke-width="10" fill="none" stroke-linecap="round"/>
    <path d="M40 120 q-30 -10 -34 20" stroke="#1e293b" stroke-width="6" fill="none"/>
    <path d="M110 76 q40 -26 90 -6 l-10 30 q-36 -16 -70 4z" fill="#7c3aed"/>${owl(110, -60, 0.95, { eyes: "wide", open: true, noFeet: true })}
  </g>
  <g fill="#facc15"><path d="M120 120 l6 14 l15 2 l-12 10 l4 15 l-13 -8 l-13 8 l4 -15 l-12 -10 l15 -2z"/><path d="M60 40 l5 11 l12 1 l-9 8 l3 12 l-11 -7 l-11 7 l3 -12 l-9 -8 l12 -1z"/></g>` },
6: { bg: ['#e0f2fe', '#fce7f3'], title: 'アイスホッケーの安全と甘味料', svg: `
  <ellipse cx="190" cy="350" rx="200" ry="34" fill="#bae6fd"/>
    ${owl(70, 110, 1.6, { eyes: "sure", hat: "helmet" })}<g transform="translate(200 160) rotate(20)"><rect x="0" y="0" width="14" height="150" rx="4" fill="#a16207"/><path d="M0 150 l70 0 a10 10 0 0 1 0 20 l-70 0z" fill="#1e293b"/></g>
  <ellipse cx="250" cy="340" rx="36" ry="12" fill="#0f172a"/><rect x="214" y="328" width="72" height="12" fill="#0f172a"/>
  <g transform="translate(370 130)">${[[0,80],[70,80],[35,20],[105,20],[140,80]].map(([x,y])=>`<g transform="translate(${x} ${y})"><rect width="60" height="60" rx="8" fill="#fff" stroke="#cbd5e1" stroke-width="3"/><path d="M8 8 l44 0 l0 44" stroke="#e2e8f0" stroke-width="3" fill="none"/></g>`).join('')}
  <g transform="translate(40 170)"><rect x="0" y="16" width="110" height="40" rx="20" fill="#f472b6"/><polygon points="0,36 -26,16 -26,56" fill="#f9a8d4"/><polygon points="110,36 136,16 136,56" fill="#f9a8d4"/><path d="M30 16 l14 40 M60 16 l14 40" stroke="#fff" stroke-width="6"/></g></g>` },
};
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 960, height: 540 } });
  for (const n of Object.keys(ART)) {
    const a = ART[n];
    const html = `<!DOCTYPE html><html><body style="margin:0">
    <div style="width:960px;height:540px;position:relative;overflow:hidden;background:linear-gradient(120deg,${a.bg[0]},${a.bg[1]})">
      <svg width="960" height="540" viewBox="-20 -40 640 470" preserveAspectRatio="xMidYMid meet" style="position:absolute;inset:0" font-family="Inter,sans-serif">${a.svg}</svg>
    </div></body></html>`;
    await p.setContent(html);
    await p.screenshot({ path: `${__dirname}/2021-${n}.png` });
  }
  await b.close();
})();
