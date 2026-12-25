// =============================================
//  サイトの動き（ふだんは触らなくてOK）
// =============================================

// スプレッドシートの見出し名 → プログラム内の名前
const COLUMNS = {
  title: ["タイトル", "title"],
  category: ["分野", "category"],
  type: ["種類", "type"],
  youtube: ["YouTube", "youtube", "動画", "動画URL"],
  university: ["大学", "university"],
  year: ["年", "年度", "year"],
  image: ["画像", "image"],
  pdf: ["PDF", "pdf"],
  description: ["説明", "description"],
  updated: ["更新日時", "更新日", "updated"],
  links: ["リンク", "link", "links"],
  tags: ["タグ", "tags"],
  solution: ["解答解説", "解答・解説", "solution"],
  similar: ["類題", "similar"],
};
// 英語表示のときに使う列（なくてもOK）：「タイトル_en」のように、見出しの後ろに _en をつけた列（「画像_en」＝英語のときのサムネ）
const EN_KEYS = ["title", "category", "type", "university", "description", "links", "tags", "image"];

// 分野の書き方のゆれをそろえる（「電磁気」と書いても「電磁気学」に入ります）
const CATEGORY_ALIAS = {
  "電磁気": "電磁気学", "電磁": "電磁気学", "電気": "電磁気学", "磁気": "電磁気学",
  "熱": "熱力学", "熱学": "熱力学",
  "波": "波動", "光": "波動", "音": "波動",
  "原子物理": "原子", "原子物理学": "原子", "量子": "原子", "原子核": "原子",
};

// 分野ごとの色とアイコン
const ICONS = {
  "力学": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 40 C 14 8, 30 8, 42 40" stroke-dasharray="1 6"/><circle cx="31" cy="17" r="5" fill="currentColor" stroke="none"/><path d="M4 42h40"/></svg>`,
  "電磁気学": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"><path d="M27 4 12 27h11l-3 17 16-24H25z" fill="currentColor" fill-opacity=".15"/></svg>`,
  "熱力学": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M24 44c-8 0-13-6-13-13 0-9 9-12 9-24 6 4 9 9 9 15 2-2 3-4 3-7 5 4 6 10 6 16 0 7-6 13-14 13z" fill="currentColor" fill-opacity=".15"/></svg>`,
  "波動": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M3 24c4-12 8-12 12 0s8 12 12 0 8-12 12 0 6 8 6 8"/><path d="M3 36c4-6 8-6 12 0s8 6 12 0 8-6 12 0" opacity=".4"/></svg>`,
  "原子": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5"><ellipse cx="24" cy="24" rx="20" ry="8"/><ellipse cx="24" cy="24" rx="20" ry="8" transform="rotate(60 24 24)"/><ellipse cx="24" cy="24" rx="20" ry="8" transform="rotate(-60 24 24)"/><circle cx="24" cy="24" r="4" fill="currentColor"/></svg>`,
  "other": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3"><circle cx="24" cy="24" r="16"/><path d="M24 14v20M14 24h20" stroke-linecap="round"/></svg>`,
  // 「その他」（物理以外の教科）
  "英語": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8h36v27H23l-10 8v-8H6z" fill="currentColor" fill-opacity=".12"/><path d="M17 29l7-16 7 16M19.6 23.5h8.8"/></svg>`,
  "数学": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M8 14h12M14 8v12M28 14h12M9.5 29.5l9 9M18.5 29.5l-9 9M28 34h12"/><circle cx="34" cy="28.5" r="1.6" fill="currentColor" stroke="none"/><circle cx="34" cy="39.5" r="1.6" fill="currentColor" stroke="none"/></svg>`,
  "化学": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6h12M20.5 6v13L9.5 38.5A3.5 3.5 0 0 0 12.6 43.5h22.8a3.5 3.5 0 0 0 3.1-5L27.5 19V6"/><path d="M14.5 30h19L38.5 38.5a3.5 3.5 0 0 1-3.1 5H12.6a3.5 3.5 0 0 1-3.1-5z" fill="currentColor" fill-opacity=".18" stroke="none"/><path d="M15 30h18"/></svg>`,
  "大学の物理": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18 24 9l20 9-20 9z" fill="currentColor" fill-opacity=".14"/><path d="M12 22v9.5c0 3 5.4 6 12 6s12-3 12-6V22M44 18v11"/></svg>`,
  "S2026": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 13a3 3 0 0 1 3-3h10l4 5h18a3 3 0 0 1 3 3v19a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z" fill="currentColor" fill-opacity=".14"/><path d="M5 20h38"/></svg>`,
  // 大学の物理の分野（力学・電磁気学・熱力学は上のものを使う）
  "量子力学": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M24 7v34M11 11v8a13 13 0 0 0 26 0v-8"/></svg>`,
  "統計力学": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 40h38"/><path d="M7 38c9 0 10-27 17-27s8 27 17 27" fill="currentColor" fill-opacity=".14"/></svg>`,
  "解析力学": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M12 6h24M24 6 15 22l12 13"/><circle cx="15" cy="22" r="4" fill="currentColor" stroke="none"/><circle cx="28" cy="36" r="5.5" fill="currentColor" stroke="none"/></svg>`,
  "素粒子物理学": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8l9 16-9 16M42 8l-9 16 9 16"/><path d="M15 24c1.5-4.5 3-4.5 4.5 0s3 4.5 4.5 0 3-4.5 4.5 0 3 4.5 4.5 0" stroke-width="2.5"/></svg>`,
  "相対論": `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 9 39 39M39 9 9 39"/><ellipse cx="24" cy="9" rx="15" ry="4" fill="currentColor" fill-opacity=".14"/><ellipse cx="24" cy="39" rx="15" ry="4" fill="currentColor" fill-opacity=".14"/></svg>`,
};
const COLORS = { "力学": "#3b82f6", "電磁気学": "#8b5cf6", "熱力学": "#f97316", "波動": "#14b8a6", "原子": "#ec4899",
  "英語": "#0ea5e9", "数学": "#eab308", "化学": "#22c55e", "大学の物理": "#7c3aed", "S2026": "#f43f5e",
  "量子力学": "#ec4899", "統計力学": "#14b8a6", "解析力学": "#0ea5e9", "素粒子物理学": "#f43f5e", "相対論": "#6366f1" };
const EXTRA_COLORS = ["#0ea5e9", "#84cc16", "#eab308", "#f43f5e", "#6366f1"];

const ENTRY_ICONS = {
  exams: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h11l5 5v11H4z"/><path d="M14 4v6h6M8 13h8M8 17h5"/></svg>`,
  anime: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10 9 5 3-5 3z" fill="currentColor"/></svg>`,
  ask: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M9.5 10a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .8-1 1.5M12 16.5h.01"/></svg>`,
  diary: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="17" rx="3"/><path d="M3 9h18M8 2v4M16 2v4M8 13h3M8 17h6"/></svg>`,
};
const PLAY = `<svg viewBox="0 0 16 16" fill="currentColor"><path d="M3 1.5v13L14 8z"/></svg>`;

const data = { items: [], loaded: false, error: false, commitTime: null, changelog: [] };
// 質問の返信内容について（送るのは日本語のほう）
const REPLY_CHOICES = [
  ["匿名という形で公開してよい", "OK to publish anonymously"],
  ["ニックネームをつけて公開してよい", "OK to publish with a nickname"],
  ["実名で公開してよい", "OK to publish with my real name"],
  ["直接またはメールで自分にだけ返してほしい", "Reply only to me (in person or by email)"],
];
let answersCache = null; // 質問への回答（loadAnswers）
const $ = (id) => document.getElementById(id);
// 保存場所の名前など（最初のページ表示より前に決めておく）
const WORD_KEY = "physics-hp-word";
const DIARY_KEY = "physics-hp-diary";
const ADMIN_KEY = "physics-hp-admin";
const MAX_IMGS = 10;
const SEEN_KEY = "physics-hp-diary-seen"; // この端末で最後に見た日記の更新時刻
const GLOW_HOURS = 6; // 日記を更新してから何時間「日記」を光らせるか
const diaryCal = { y: new Date().getFullYear(), m: new Date().getMonth(), sel: "" }; // 日記のカレンダー（表示中の月・選んだ日）
const diaryOpen = new Set(); // 中身を開いている日記のID（タイトルを押すと開く・閉じる）
// 日記のコメント
const COMMENTS_KEY = "physics-hp-diary-comments";
const COMMENT_NAME_KEY = "physics-hp-comment-name"; // この端末で前に書いた名前（次に書くときに入れておく）
const COMMENT_SENT_KEY = "physics-hp-comment-sent"; // この端末で最後にコメントを送った時刻
const COMMENT_NAME_MAX = 20, COMMENT_TEXT_MAX = 500; // 文字数の上限（Apps Script 側でも同じ数で切ります）
const COMMENT_WAIT_SEC = 20; // 続けて送るときに待つ秒数
const commentDraft = {}; // 書きかけのコメントと返信 { 日記のID（返信は「日記のID::コメントのID」）: { open, name, text, done } }

// ---------- 言語（日本語 / English） ----------
const LANG_KEY = "physics-hp-lang";
let lang = "ja";
try { if (localStorage.getItem(LANG_KEY) === "en") lang = "en"; } catch (e) {}
// 大学の物理は、サイトの言語とは別に英語と日本語を切りかえる。ふだんは英語（光さん 2026-12-16）。
// 2026-12-24 光さん「英語だけでいい、日本語に切り替わるのは隠し要素に」→ ボタンは出さない。
// 大学の物理のページの見出し（h1）を続けて5回タップすると日本語、もう5回で英語（bindUnivLangTap）
// forceLang は withLang() の中だけ入る（"en" か "ja"）
let forceLang = "";
const en = () => (forceLang || lang) === "en";
const L = (ja, english) => (en() ? english : ja); // 日本語と英語のどちらかを返す
function withLang(l, fn) { const was = forceLang; forceLang = l; try { return fn(); } finally { forceLang = was; } }
const ENGLISH_SUBJECT = "大学の物理";
const UNIV_LANG_KEY = "physics-hp-univ-lang2"; // univ/ex.js でも同じ名前で書く（2026-12-24 に名前を変えて、前に日本語を選んだ人も英語から）
function univLang() { try { return localStorage.getItem(UNIV_LANG_KEY) === "ja" ? "ja" : "en"; } catch (e) { return "en"; } }
// 英語版と日本語版のページがある行（シートの リンク と リンク_en のページがちがう）は、大学の物理の切りかえにしたがう。
// それ以外（素粒子物理学の Ex 1 など日本語のページだけのもの）は、ふつうにサイトの言語にしたがう
function langOfItem(item) {
  const bi = !!item && item.isOther && item.category === ENGLISH_SUBJECT && item.linkList.length && item.en.linkList.length && item.linkList[0].url !== item.en.linkList[0].url;
  return bi ? univLang() : lang;
}
// 見出しを続けて5回タップ（間が0.7秒以内）で、英語 ⇔ 日本語
function bindUnivLangTap(el, onToggle) {
  if (!el) return;
  el.style.touchAction = "manipulation";
  let n = 0, last = 0;
  el.addEventListener("click", () => {
    const now = Date.now();
    n = now - last < 700 ? n + 1 : 1;
    last = now;
    if (n < 5) return;
    n = 0;
    try { localStorage.setItem(UNIV_LANG_KEY, univLang() === "ja" ? "en" : "ja"); } catch (e) {}
    onToggle();
  });
}

const NAV_TEXT = {
  exams: ["過去問研究", "Past Exams"], anime: ["アニメーション集", "Animations"],
  ask: ["質問箱", "Q&A"], updates: ["更新内容", "Updates"], links: ["リンク集", "Links"], diary: ["日記", "Diary"],
  other: ["その他", "Other"], admin: ["管理", "Admin"],
};
const CATEGORY_EN = { "力学": "Mechanics", "電磁気学": "Electromagnetism", "熱力学": "Thermodynamics", "波動": "Waves", "原子": "Atomic Physics", "その他": "Other",
  "英語": "English", "数学": "Mathematics", "化学": "Chemistry", "大学の物理": "University Physics", "S2026": "S2026",
  "量子力学": "Quantum Mechanics", "統計力学": "Statistical Mechanics", "解析力学": "Analytical Mechanics", "素粒子物理学": "Particle Physics", "相対論": "Relativity", "国語": "Japanese", "現代文": "Modern Japanese", "古文": "Classical Japanese", "漢文": "Classical Chinese",
  "序章": "Prologue", "第Ⅰ章 力学Ⅰ": "I. Mechanics I", "第Ⅱ章 力学Ⅱ": "II. Mechanics II", "第Ⅲ章 熱力学": "III. Thermodynamics", "第Ⅳ章 波動": "IV. Waves",
  "第Ⅴ章 電気": "V. Electricity", "第Ⅵ章 磁気": "VI. Magnetism", "第Ⅶ章 原子": "VII. Atomic Physics", "巻末": "Appendix",
  "生物": "Biology", "地学": "Earth Science", "情報": "Informatics", "日本史": "Japanese History", "世界史": "World History", "地理": "Geography",
  "公民": "Civics", "倫理": "Ethics", "政治・経済": "Politics & Economics", "政治経済": "Politics & Economics" };
// 「その他」の教科の中のタブ（config.js の otherTabs）の英語名。最初のページ表示で使うので、ここ（上のほう）に置く
const TAB_EN = { "共通テスト": "Common Test", "2次・私大": "Second-stage & private univ. exams", "単語": "Vocabulary", "熟語": "Idioms", "英検": "Eiken", "その他": "Other",
  "文法": "Grammar", "長文": "Reading", "リスニング": "Listening", "英作文": "Writing",
  "量子力学": "Quantum Mechanics", "力学": "Mechanics", "電磁気学": "Electromagnetism", "熱力学": "Thermodynamics", "統計力学": "Statistical Mechanics",
  "解析力学": "Analytical Mechanics", "素粒子物理学": "Particle Physics", "相対論": "Relativity",
  "基礎知識": "Basics", "問題": "Problems" };
const GRADE_EN = { "中1": "Junior high 1", "中2": "Junior high 2", "中3": "Junior high 3", "高1": "High school 1", "高2": "High school 2", "高3": "High school 3", "浪人": "Gap year (rōnin)", "社会人": "Working adult", "その他": "Other" };

// 表示用の名前（データやURLは日本語のまま）
function catName(name) {
  if (!en()) return name;
  const it = data.items.find((i) => i.category === name && i.en.category);
  return CATEGORY_EN[name] || (it && it.en.category) || name;
}
function uniName(name) {
  if (!en()) return name;
  if (name === "その他") return "Other";
  const it = data.items.find((i) => i.university === name && i.en.university);
  return (it && it.en.university) || name;
}
function tagName(tag) {
  if (!en()) return tag;
  for (const i of data.items) { const k = i.tagList.indexOf(tag); if (k >= 0 && i.en.tagList[k]) return i.en.tagList[k]; }
  return (CONFIG.otherTagButtonsEn || {})[tag] || tag;
}
const yearName = (y) => (y === "年なし" ? L(y, "No year") : /^\d+$/.test(y) ? L(`${y}年`, y) : y);
const tx = (item, key) => (en() && item.en[key]) || item[key]; // 記事の文字：英語列があれば英語
const TYPE_EN = { "問題": "Problem", "他教科": "Other subject", "入試問題": "Entrance exam", "過去問": "Past exam", "解説": "Explanation", "動画": "Video", "演習": "Practice" };
const typeName = (item) => (en() && (item.en.type || TYPE_EN[item.type])) || item.type;

function setLang(next) {
  lang = next;
  try { localStorage.setItem(LANG_KEY, lang); } catch (e) {}
  applyLang();
  route();
}

function applyLang() {
  document.documentElement.lang = lang;
  document.title = L(CONFIG.siteTitle, CONFIG.siteTitleEn || CONFIG.siteTitle);
  $("logo-text").textContent = document.title;
  $("footer-text").textContent = L(CONFIG.footerText, CONFIG.footerTextEn || CONFIG.footerText);
  document.querySelectorAll("[data-t]").forEach((el) => { el.textContent = L(...NAV_TEXT[el.dataset.t]); });
  const btn = $("lang-btn");
  btn.textContent = L("EN", "日本語");
  btn.title = L("Switch to English", "日本語に切りかえる");
  $("modal-close").setAttribute("aria-label", L("閉じる", "Close"));
  showVisitors();
}

// アニメーション集の「数学」：数学は「その他」の教科なので、シートの分野が「数学」で種類に「アニメ」がある行をここにも出す
// （下の最初の route() より前に置く。後ろに置くと、アニメーション集を直接開いたときに真っ白になる）
const ANIME_EXTRA_SUBJECTS = ["数学"];

// ---------- 起動 ----------
$("lang-btn").addEventListener("click", () => setLang(en() ? "ja" : "en"));
applyLang();
window.addEventListener("hashchange", route);
route();
load();
loadTodayWord();
loadCommitTime();
setupCounter();

async function load() {
  loadChangelog();
  const url = (CONFIG.sheetCsvUrl || "").trim() || "sample-data.csv";
  try {
    const res = await fetch(url, { cache: "no-store" });
    if (!res.ok) throw new Error(res.status);
    const text = await res.text();
    if (text.trim().startsWith("<")) throw new Error("HTML instead of CSV");
    data.items = toItems(parseCSV(text));
  } catch (e) {
    console.error(e);
    data.error = true;
  }
  data.loaded = true;
  route();
}

// ---------- CSVを読む ----------
function parseCSV(text) {
  const rows = [];
  let row = [], field = "", inQuotes = false;
  text = text.replace(/^﻿/, "");
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (inQuotes) {
      if (c === '"' && text[i + 1] === '"') { field += '"'; i++; }
      else if (c === '"') inQuotes = false;
      else field += c;
    } else if (c === '"') inQuotes = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(field); rows.push(row); row = []; field = "";
    } else field += c;
  }
  if (field !== "" || row.length) { row.push(field); rows.push(row); }
  return rows.filter((r) => r.some((v) => v.trim() !== ""));
}

function toItems(rows) {
  const header = rows[0].map((h) => h.trim());
  const index = {};
  for (const [key, names] of Object.entries(COLUMNS)) {
    index[key] = header.findIndex((h) => names.some((n) => n.toLowerCase() === h.toLowerCase()));
  }
  const enIndex = {};
  for (const key of EN_KEYS) {
    enIndex[key] = header.findIndex((h) => COLUMNS[key].some((n) => [n + "_en", n + "（英語）", n + "(英語)"].includes(h.toLowerCase())));
  }
  return rows.slice(1)
    .map((r, n) => {
      const item = { order: n };
      for (const key in index) item[key] = index[key] >= 0 ? (r[index[key]] || "").trim() : "";
      item.en = {};
      for (const key in enIndex) item.en[key] = enIndex[key] >= 0 ? (r[enIndex[key]] || "").trim() : "";
      item.category = CATEGORY_ALIAS[item.category] || item.category;
      item.videoId = youtubeId(item.youtube);
      // 大学名が入っている、または種類に「入試」「過去問」がある行 → 過去問研究
      item.updatedAt = parseDate(item.updated);
      item.isExam = !!item.university || /入試|過去問/.test(item.type);
      // 種類が「アニメーション」なら、大学名があってもアニメーション集にも出す
      item.isAnime = /アニメ/.test(item.type) || !item.isExam;
      // 物理以外の教科（config.js の otherSubjects にある分野、または種類に「他教科」）→ メニューの「その他」だけに出す
      item.isOther = /他教科/.test(item.type) || (CONFIG.otherSubjects || []).includes(item.category);
      if (item.isOther) item.isExam = item.isAnime = false;
      item.linkList = parseLinks(item.links);
      // 「タグ」列：「中２、理科１」のように区切って書く（分野と同じタグは省く）
      // 英語のタグ（タグ_en）は日本語のタグと同じ順番で書く（英語はカンマ区切り）
      const jaTags = String(item.tags || "").split(/[、,，\s]+/).map((t) => t.trim());
      const enTags = String(item.en.tags || "").split(/[、,，]+/).map((t) => t.trim());
      item.tagList = []; item.en.tagList = [];
      jaTags.forEach((t, k) => {
        if (!t || t === item.category || item.tagList.includes(t)) return;
        item.tagList.push(t); item.en.tagList.push(enTags[k] || "");
      });
      item.en.linkList = parseLinks(item.en.links);
      // 「類題」列：類題にする問題のタイトルを1行に1つ（管理ページの「類題」から選べます）
      item.similarNames = splitSimilar(item.similar);
      return item;
    })
    .filter((item) => item.title);
}

function splitSimilar(text) {
  return String(text || "").split(/\n/).map((t) => t.trim()).filter(Boolean);
}
// 類題のタイトル → 問題（手で「、」区切りで書いた場合も読めるように）
function findByTitle(name) {
  return data.items.find((i) => i.title === name);
}
function similarOf(item) {
  // 管理ページで読んだシートの最新の中身があればそちら、なければ公開CSVの「類題」列
  const names = data.similar ? data.similar[item.title] || [] : item.similarNames;
  const out = [];
  for (const n of names || []) {
    const hit = findByTitle(n);
    const list = hit ? [hit] : n.split(/[、,，]/).map((t) => findByTitle(t.trim())).filter(Boolean);
    for (const it of list) if (it !== item && !out.includes(it)) out.push(it);
  }
  return out;
}
// 「東京大学 2018年 第2問」のような短い呼び名
function probLabel(item) {
  const parts = [];
  if (item.university) parts.push(tx(item, "university"));
  if (item.year) parts.push(yearName(item.year));
  const q = item.tagList.findIndex((t) => /^第\s*\d+\s*問$/.test(t));
  if (q >= 0) parts.push((en() && item.en.tagList[q]) || item.tagList[q]);
  return parts.join(" ") || (item.category ? catName(item.category) : "");
}

// 「リンク」列を読む：1行に1つ「表示名 URL」（セル内改行は Alt+Enter）。「、」「;」区切りもOK
function parseLinks(text) {
  return String(text || "").split(/\n|、|;/).map((part, n) => {
    const m = part.match(/(https?:\/\/\S+|[^\s]+\.html?(?:[?#]\S*)?)/);
    if (!m) return null;
    const label = part.replace(m[0], "").replace(/[|｜:：]/g, " ").trim();
    return { url: m[0], label, n: n + 1 };
  }).filter(Boolean);
}

// YouTubeのURLから動画IDを取り出す（watch?v= / youtu.be / shorts / embed / live / IDだけ、どれでもOK）
function youtubeId(text) {
  if (!text) return "";
  if (/^[\w-]{11}$/.test(text)) return text;
  const m = text.match(/(?:v=|youtu\.be\/|\/shorts\/|\/embed\/|\/live\/|\/v\/)([\w-]{11})/);
  return m ? m[1] : "";
}

// Googleドライブの共有リンクを、画像として表示できる形に変える
// 動くサムネ：同じ名前の .webp（アニメーション）があるものはそちらを出す
const ANIMATED_THUMBS = { "english/eiken-1-quiz.png": "english/eiken-1-quiz.webp?v=2", "english/eiken-yshk-quiz.png": "english/eiken-yshk-quiz.webp?v=1" };
function imageUrl(url) {
  for (const k in ANIMATED_THUMBS) if (url.split("?")[0].endsWith(k)) return url.split("?")[0].slice(0, -k.length) + ANIMATED_THUMBS[k];
  const m = url.match(/drive\.google\.com\/(?:file\/d\/|open\?id=|uc\?.*id=)([\w-]+)/);
  return m ? `https://drive.google.com/thumbnail?id=${m[1]}&sz=w1200` : url;
}

// ---------- ページの切りかえ ----------
// #home / #exams / #exams/大学名 / #anime / #anime/分野 / #ask / #other / #other/教科
function route() {
  const [page, ...rest] = decodeURIComponent(location.hash.slice(1)).split("/");
  const arg = rest.join("/");
  if (!$("modal").hidden) closeModal();
  document.querySelectorAll("[data-nav]").forEach((a) => a.classList.toggle("active", a.dataset.nav === (page === "past" ? "exams" : page)));
  const view = $("view");
  if (page === "exams") view.innerHTML = examsPage(arg);
  else if (page === "past" && rest[0]) view.innerHTML = examsPage(rest.slice(1).join("/"), rest[0]);
  else if (page === "anime" && arg) { view.innerHTML = animeCategoryPage(arg); bindAnimeFilters(view); }
  else if (page === "anime") view.innerHTML = animePage();
  else if (page === "ask" && arg === "answers") { view.innerHTML = answersPage(); loadAnswers(); }
  else if (page === "ask") { view.innerHTML = askPage(); bindAsk(); }
  else if (page === "updates") view.innerHTML = updatesPage();
  else if (page === "links") view.innerHTML = linksPage(rest[0], rest[1]);
  else if (page === "other") view.innerHTML = arg ? otherSubjectPage(arg) : otherPage();
  else if (page === "diary") { view.innerHTML = diaryPage(); loadDiary(); }
  else if (page === "admin") { view.innerHTML = adminPage(); bindAdmin(); }
  else view.innerHTML = homePage();
  bindCards(view);
  if (page === "other" && rest[0] === ENGLISH_SUBJECT) bindUnivLangTap(view.querySelector(".page-head h1"), () => { route.keep = true; route(); });
  if ($("ov-body")) loadOverview($("ov-body"));
  const heroAnim = view.querySelector(".hero-anim");
  if (heroAnim && typeof HeroAnim !== "undefined") HeroAnim.mount(heroAnim);
  // 大学のタブが横にはみ出しているとき、選んだ大学が見えるところまで送る
  const tabOn = view.querySelector('.tabs .tab[aria-selected="true"]');
  if (tabOn && tabOn.parentElement.scrollWidth > tabOn.parentElement.clientWidth) {
    const bar = tabOn.parentElement;
    const a = tabOn.getBoundingClientRect(), b = bar.getBoundingClientRect();
    bar.scrollLeft += (a.left + a.width / 2) - (b.left + b.width / 2);
  }
  const ys = $("year-select");
  if (ys) ys.addEventListener("change", () => {
    const u = ys.dataset.uni, y = ys.value, b = ys.dataset.base || "#exams";
    location.hash = y ? `${b}/${encodeURIComponent(u)}/${encodeURIComponent(y)}` : u ? `${b}/${encodeURIComponent(u)}` : b;
  });
  showLastUpdated();
  applyDiaryGlow();
  // 絞りこみのボタンを押したときは、その場の位置のまま（上まで戻さない）
  if (!route.first) route.first = true; else if (route.keep) route.keep = false; else window.scrollTo({ top: 0 });
}

function loadingOr(html) {
  if (!data.loaded) return `<p class="status">${L("読み込み中…", "Loading…")}</p>`;
  if (data.error) return errorHtml();
  return html;
}

function errorHtml() {
  return `<p class="notice ng">${L("データを読み込めませんでした。config.js のURLが「CSV形式でウェブに公開」したものか確認してください。",
    "Could not load the data. Please try again later.")}</p>`;
}

// ---------- トップ ----------
function homePage() {
  const animes = data.items.filter((i) => i.isAnime);
  const exams = data.items.filter((i) => i.isExam);
  // 新着：更新日時があれば新しい順、なければシートの下の行から
  const latest = data.items.filter((i) => !i.isOther).sort((a, b) => (b.updatedAt || 0) - (a.updatedAt || 0) || b.order - a.order).slice(0, 6);
  const unis = new Set(exams.map((i) => i.university).filter(Boolean));
  // *…* ではさんだところに色をつける（なければ最初の「物理」/ physics）
  const grad = (t, word) => t.includes("*") ? t.replace(/\*([^*]+)\*/g, '<span class="grad">$1</span>').replace(/\*/g, "")
    : t.replace(word, '<span class="grad">$&</span>');
  const heroTitle = en() ? grad(esc(CONFIG.heroTitleEn || CONFIG.heroTitle), /physics/i) : grad(esc(CONFIG.heroTitle), /物理/);
  return `
  <section class="hero">
    <div class="wrap">
      ${todayWordHtml()}
      <span class="eyebrow">Physics Lab</span>
      <h1>${heroTitle}</h1>
      <p>${esc(L(CONFIG.heroText, CONFIG.heroTextEn || CONFIG.heroText))}</p>
      ${lastUpdatedHtml()}
      <span class="online-now" id="online-now" hidden></span>
    </div>
    <div class="hero-anim">
      <canvas tabindex="0" role="button" aria-label="${L("アニメーションを切りかえる", "Switch animation")}"></canvas>
    </div>
  </section>
  <div class="wrap">
    <div class="entries">
      <a class="entry" href="#exams">
        <span class="entry-icon">${ENTRY_ICONS.exams}</span>
        <h2>${L(...NAV_TEXT.exams)}</h2>
        <p>${L("大学ごとに入試問題を研究。年の新しい順に並んでいます。", "Entrance exam problems by university, newest year first.")}</p>
        <span class="more">${data.loaded ? L(`${unis.size}大学・${exams.length}問`, `${unis.size} universities · ${exams.length} problems`) : L("見る", "View")} →</span>
      </a>
      <a class="entry" href="#anime">
        <span class="entry-icon">${ENTRY_ICONS.anime}</span>
        <h2>${L(...NAV_TEXT.anime)}</h2>
        <p>${L("力学・電磁気学・熱力学・波動・原子の5分野から選べます。", "Choose from five fields: mechanics, electromagnetism, thermodynamics, waves and atomic physics.")}</p>
        <span class="more">${data.loaded ? L(`${animes.length}本`, `${animes.length} animations`) : L("見る", "View")} →</span>
      </a>
      <a class="entry" href="#ask">
        <span class="entry-icon">${ENTRY_ICONS.ask}</span>
        <h2>${L(...NAV_TEXT.ask)}</h2>
        <p>${L("わからないところを気軽に質問してください。", "Feel free to ask about anything you don't understand.")}</p>
        <span class="more">${L("質問する", "Ask a question")} →</span>
      </a>
      <a class="entry" href="#diary">
        <span class="entry-icon">${ENTRY_ICONS.diary}</span>
        <h2>${L(...NAV_TEXT.diary)}</h2>
        <p>${L("日々のできごとや、サイトづくりのメモ。カレンダーから日付で探せます。", "Everyday notes and notes on building this site. Find entries by date on the calendar.")}</p>
        <span class="more">${(diaryEntries() || []).length ? L(`${diaryEntries().length}件`, `${diaryEntries().length} entries`) : L("読む", "Read")} →</span>
      </a>
    </div>
  </div>
  <section class="section">
    <div class="wrap">
      <div class="section-title"><h2>${L("新着", "Latest")}</h2></div>
      ${loadingOr(latest.length ? `<div class="grid">${latest.map((i) => card(i)).join("")}</div>` : `<p class="empty">${L("まだ記事がありません。", "Nothing here yet.")}</p>`)}
    </div>
  </section>`;
}

// 日記が更新されてから6時間は、メニューとトップの「日記」を光らせる（日記ページを一度見たら消える）
function applyDiaryGlow() {
  const t = data.diaryUpdated || 0;
  let seen = 0;
  try { seen = +localStorage.getItem(SEEN_KEY) || 0; } catch (e) {}
  if (t && location.hash.slice(1).split("/")[0] === "diary" && seen < t) {
    seen = t;
    try { localStorage.setItem(SEEN_KEY, String(t)); } catch (e) {}
  }
  const left = t + GLOW_HOURS * 3600e3 - Date.now(), on = !!t && left > 0 && seen < t;
  document.querySelectorAll('[data-nav="diary"], .entry[href="#diary"]').forEach((el) => el.classList.toggle("glow", on));
  clearTimeout(applyDiaryGlow.timer);
  if (on) applyDiaryGlow.timer = setTimeout(applyDiaryGlow, Math.min(left + 1000, 2 ** 31 - 1));
}

// 今日の一言：管理ページで書いたもの（Apps Script に保存）→ なければ config.js の todayWord
function currentWord() {
  let w = data.todayWord;
  if (!w) { try { w = JSON.parse(localStorage.getItem(WORD_KEY) || "null"); } catch (e) { w = null; } }
  if (!w || typeof w.word !== "string") w = { word: CONFIG.todayWord || "", wordEn: CONFIG.todayWordEn || "" };
  return w;
}
async function loadTodayWord() {
  const url = (CONFIG.questionUrl || "").trim();
  if (!url) return;
  try {
    // gate.js がもう読みに行っていれば、それを使い回す
    const j = (window.SITE_INFO && await window.SITE_INFO) || await (await fetch(url, { cache: "no-store" })).json();
    if (j && j.diaryUpdated) { data.diaryUpdated = +j.diaryUpdated; applyDiaryGlow(); }
    if (!j || typeof j.word !== "string") return; // まだ一度も書いていない → config.js のまま
    setTodayWord({ word: j.word, wordEn: j.wordEn || "" });
  } catch (e) { /* 読めなければ config.js のまま */ }
}
function setTodayWord(w) {
  data.todayWord = w;
  try { localStorage.setItem(WORD_KEY, JSON.stringify(w)); } catch (e) {}
  const el = document.querySelector(".hero .today-word"), html = todayWordHtml();
  if (el) { if (html) el.outerHTML = html; else el.remove(); }
  else if (html) { const eb = document.querySelector(".hero .eyebrow"); if (eb) eb.insertAdjacentHTML("beforebegin", html); }
}

function todayWordHtml() {
  const cw = currentWord();
  const w = String(L(cw.word || "", cw.wordEn || cw.word || "")).trim();
  return w ? `<p class="today-word"><button type="button" class="today-label" data-word-log>${L("今日の一言", "Today's note")}</button><span>${esc(w)}</span></p>` : "";
}

// （隠し要素）「今日の一言」を押すと、これまでの一言が新しい順に出る
document.addEventListener("click", (e) => { if (e.target.closest("[data-word-log]")) openWordLog(); });
function wordTime(t) {
  const m = String(t || "").match(/^(\d{4})\D(\d{1,2})\D(\d{1,2})(?:\D+(\d{1,2}):(\d{2}))?/);
  if (!m) return esc(t || "");
  const d = new Date(Date.UTC(+m[1], m[2] - 1, +m[3], (+m[4] || 0) - 9, +m[5] || 0)); // 日本時間として読む
  const min = Math.floor((Date.now() - d) / 60000);
  if (m[4] && min >= 0 && min < 60) return L(`${Math.max(1, min)}分前`, `${Math.max(1, min)}m`);
  if (m[4] && min >= 0 && min < 1440) return L(`${Math.floor(min / 60)}時間前`, `${Math.floor(min / 60)}h`);
  const time = m[4] ? ` ${m[4].padStart(2, "0")}:${m[5]}` : "";
  return L(`${+m[1]}年${+m[2]}月${+m[3]}日${time}`, `${MONTHS[m[2] - 1]} ${+m[3]}, ${m[1]}${time}`);
}
async function openWordLog() {
  let box = $("word-log");
  if (!box) {
    box = document.createElement("div");
    box.id = "word-log"; box.className = "word-log"; box.hidden = true;
    box.innerHTML = `<div class="word-log-bg" data-wl-close></div><div class="word-log-box" role="dialog" aria-modal="true" aria-labelledby="word-log-h">
      <div class="word-log-head"><h2 id="word-log-h"></h2><button type="button" class="word-log-x" data-wl-close>×</button></div>
      <div class="word-log-list"></div></div>`;
    document.body.appendChild(box);
    box.addEventListener("click", (e) => { if (e.target.closest("[data-wl-close]")) close(); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !box.hidden) close(); });
    function close() { box.hidden = true; document.body.style.overflow = ""; }
  }
  box.querySelector("h2").textContent = L("これまでの一言", "Past notes");
  box.querySelector(".word-log-x").setAttribute("aria-label", L("閉じる", "Close"));
  const list = box.querySelector(".word-log-list");
  list.innerHTML = `<p class="status">${L("読み込み中…", "Loading…")}</p>`;
  box.hidden = false; document.body.style.overflow = "hidden";
  let words = null;
  try {
    const url = CONFIG.questionUrl.trim();
    const j = await (await fetch(url + (url.includes("?") ? "&" : "?") + "words=1", { cache: "no-store" })).json();
    if (Array.isArray(j.words)) words = j.words;
    else if (typeof j.word === "string" && j.word) words = [{ time: j.updated || "", word: j.word, wordEn: j.wordEn || "" }]; // 記録がまだない古い Apps Script
  } catch (e) {}
  if (!words) { const cw = currentWord(); words = cw.word ? [{ time: "", word: cw.word, wordEn: cw.wordEn || "" }] : []; }
  const name = esc(L(CONFIG.siteTitle, CONFIG.siteTitleEn || CONFIG.siteTitle));
  list.innerHTML = words.length ? words.map((w, i) => `<article class="word-post${i === 0 ? " now" : ""}">
      <span class="word-ava" aria-hidden="true">Φ</span>
      <div class="word-main"><div class="word-meta"><b>${name}</b>${w.time ? `<span>· <time>${wordTime(w.time)}</time></span>` : ""}${i === 0 ? `<span class="word-now">${L("いまの一言", "Current")}</span>` : ""}</div>
        <p>${esc(L(w.word, w.wordEn || w.word))}</p></div></article>`).join("")
    : `<p class="empty">${L("まだ一言がありません。", "No notes yet.")}</p>`;
}

function pageHead(eyebrow, title, text, crumb, side, titleExtra) {
  const main = `${crumb ? `<a class="crumb" href="${crumb.href}">← ${esc(crumb.label)}</a><br>` : ""}
    <span class="eyebrow">${eyebrow}</span>
    ${titleExtra ? `<div class="title-row"><h1>${esc(title)}</h1>${titleExtra}</div>` : `<h1>${esc(title)}</h1>`}
    ${text ? `<p>${esc(text)}</p>` : ""}`;
  return `<header class="page-head"><div class="wrap${side ? " has-side" : ""}">
    ${side ? `<div>${main}</div><div class="head-side">${side}</div>` : main}
  </div></header>`;
}

// ---------- 過去問研究 ----------
// 大学ごとの出題一覧表：年度（新しい年が上）× 分野。マスには大問番号・題名・図。
// サイトにまだない年度は「まだ」。後期のある大学は前期・後期で表を分ける。
// 年度の範囲は config.js の examTable（ふだんは 2015年〜いちばん新しい年。それより古い年はある年だけ）
function examTables(uni, inUni, exams, stageSel, subject, base, tab, sub) {
  const cfg = CONFIG.examTable || {};
  const r = (cfg.ranges || {})[uni] || {};
  const nums = (list) => list.map((i) => parseInt(i.year)).filter((n) => n > 0);
  const latest = Math.max(...nums(exams), ...nums(data.items.filter((i) => i.university)), 0);
  // いちばん古い年：2015 か、この大学でサイトにあるいちばん古い年の、古いほう（あいだの年もすべて「まだ」で出す）
  const to = r.to || latest, from = Math.min(r.from || cfg.from || 2015, ...nums(inUni));
  const qOf = (i) => { const t = i.tagList.find((x) => /^第\s*\d+\s*問$/.test(x)); return t ? +t.replace(/\D/g, "") : 0; };
  // 列：物理は分野、ほかの教科は大問（第1問・第2問…）
  let cols, colOf, colName, colColor;
  const byQ = !subject && (cfg.byQuestion || []).includes(uni); // 共テ・センター：列は大問、分野は色
  if (subject || byQ) {
    const qs = [...new Set(inUni.map(qOf).filter(Boolean))].sort((a, b) => a - b);
    cols = qs.map(String);
    if (!qs.length || inUni.some((i) => !qOf(i))) cols.push("");
    colOf = (i) => (qOf(i) ? String(qOf(i)) : "");
    colName = (c) => (c ? L(`第${c}問`, `Q${c}`) : qs.length ? L("その他", "Other") : L("問題", "Problems"));
    colColor = () => (byQ ? "" : COLORS[subject] || "#64748b");
  } else {
    cols = [...CONFIG.categories];
    for (const i of inUni) if (i.category && !cols.includes(i.category)) cols.push(i.category);
    colOf = (i) => i.category; colName = catName; colColor = (c) => COLORS[c] || "#64748b";
  }
  // 本試・追試のある試験（config.js の examTable.retake）は、タグ「追試」で分けて「本試」「追試」ボタンにする
  const retake = !subject && (cfg.retake || []).includes(uni);
  const lateTag = retake ? "追試" : "後期";
  const stageNames = retake ? [["本試", "Main exam"], ["追試", "Make-up exam"]] : [["前期", "First round"], ["後期", "Second round"]];
  const isLate = (i) => i.tagList.includes(lateTag);
  const st = (!subject && (cfg.stages || {})[uni]) || null; // 後期が廃止された大学など（config.js の examTable.stages）
  const hasLate = inUni.some(isLate) || !!st;
  const late = hasLate && stageSel === lateTag;
  const lateTo = late && st && st.lateTo ? st.lateTo : null;
  // 学部などで分ける大学（config.js の examTable.groups）：タグに学部名。タグがない問題は最初の学部に入る
  const groups = (!subject && (cfg.groups || {})[uni]) || null;
  const gNames = groups ? groups.map((g) => g[0]) : [];
  const gSel = gNames.includes(stageSel) ? stageSel : gNames[0];
  const gOf = (i) => gNames.find((g) => i.tagList.includes(g)) || gNames[0];
  const stages = [["", "", (i) => (!hasLate || isLate(i) === late) && (!groups || gOf(i) === gSel)]];
  // 前期・後期のある大学は、ボタンで切りかえる（#exams/大学名/後期、センターは #exams/共テ・センター/センター試験/追試）
  base = `${base || "#exams"}/${encodeURIComponent(tab || uni)}`;
  const sbase = sub ? base + "/" + encodeURIComponent(sub) : base;
  const stageBtns = hasLate ? `<div class="tag-filter xt-stage">${[[...stageNames[0], sbase], [...stageNames[1], sbase + "/" + encodeURIComponent(lateTag)]].map(([ja, en, h]) =>
    `<button class="subtab" aria-pressed="${(ja === lateTag) === late}" data-href="${h}">${L(ja, en)}</button>`).join("")}${st && st.note ? `<span class="xt-note">${esc(L(st.note, st.noteEn || st.note))}</span>` : ""}</div>` : "";
  const groupBtns = groups ? `<div class="tag-filter xt-stage">${groups.map(([ja, en], k) =>
    `<button class="subtab" aria-pressed="${ja === gSel}" data-href="${k ? base + "/" + encodeURIComponent(ja) : base}">${L(ja, en || ja)}</button>`).join("")}</div>` : "";
  const short = (i) => { const t = tx(i, "title"); const k = t.search(/[：:]/); return k > 0 ? t.slice(0, k) : t; };
  const cell = (i) => {
    const link = i.linkList[0] && linksOf(i)[0];
    const q = qOf(i);
    const inner = `<span class="xt-head">${q && !byQ ? `<b class="xt-q">${q}</b>` : ""}<span class="xt-name">${esc(short(i))}</span></span>
      ${i.image ? `<img loading="lazy" alt="" src="${esc(imageUrl(i.image))}">` : ""}`;
    const title = esc(tx(i, "title"));
    const sty = byQ ? ` style="--c:${COLORS[i.category] || "#64748b"}"` : "";
    return link
      ? `<a class="xt-item${byQ ? " xt-cat" : ""}"${sty} href="${esc(link.url)}" title="${title}">${inner}</a>`
      : `<button class="xt-item${byQ ? " xt-cat" : ""}"${sty} type="button" data-item="${i.order}" title="${title}">${inner}</button>`;
  };
  const yrHref = (y) => `${base}/${encodeURIComponent(y)}`;
  const legend = byQ ? `<div class="xt-legend">${[...new Set([...CONFIG.categories, ...inUni.map((i) => i.category)])].filter(Boolean).map((c) =>
    `<span style="--c:${COLORS[c] || "#64748b"}">${esc(catName(c))}</span>`).join("")}</div>` : "";
  return stageBtns + groupBtns + legend + stages.map(([st, stEn, pick]) => {
    const list = inUni.filter(pick);
    const have = nums(list);
    const years = [];
    for (let y = lateTo || to; y >= from; y--) years.push(y);
    for (const y of [...new Set(have)].sort((a, b) => b - a)) if (!years.includes(y)) years.push(y);
    years.sort((a, b) => b - a);
    const rows = years.map((y) => {
      const inYear = list.filter((i) => parseInt(i.year) === y);
      if (!inYear.length) return `<tr class="xt-none"><th scope="row">${y}</th><td colspan="${cols.length}">${L("まだ", "Not yet")}</td></tr>`;
      return `<tr><th scope="row"><a href="${yrHref(y)}">${y}</a></th>${cols.map((c) =>
        `<td${colColor(c) ? ` style="--c:${colColor(c)}"` : ""}>${inYear.filter((i) => colOf(i) === c).sort((a, b) => qOf(a) - qOf(b)).map(cell).join("")}</td>`).join("")}</tr>`;
    }).join("");
    return `<div class="xt-block">
      ${st ? `<h3 class="year-label">${L(st, stEn)}</h3>` : ""}
      <div class="xt-scroll"><table class="xt"${subject || byQ ? ` style="min-width:${Math.min(860, 64 + cols.length * 170)}px"` : ""}>
        <thead><tr><th scope="col">${L("年度", "Year")}</th>${cols.map((c) => `<th scope="col"${colColor(c) ? ` style="--c:${colColor(c)}"` : ""}>${esc(colName(c))}</th>`).join("")}</tr></thead>
        <tbody>${rows}</tbody>
      </table></div>
    </div>`;
  }).join("");
}

// 大学ごとの「概要」（出題傾向の文章）。config.js の examOverview に 大学名: "ファイル" を書くと、
// 一覧表の画面（表示年のプルダウンの横）に「概要」ボタンが出る（#exams/大学名/概要）。
// 文章のファイル（overview/*.md）の書き方：
//   # 題名　## 見出し（目次に出る）　### 小見出し　- 箇条書き　| 表 |　> 囲み　**太字**
//   {2020-1} … その大学の 2020年 第1問 の解説ページへのリンク（シートの行から自動で作る）
function overviewSrc(uni) {
  const v = (CONFIG.examOverview || {})[uni];
  if (!v) return "";
  return typeof v === "string" ? v : (en() && v.en) || v.ja || "";
}
function overviewHtml(text, uni) {
  const qOf = (i) => { const t = i.tagList.find((x) => /^第\s*\d+\s*問$/.test(x)); return t ? +t.replace(/\D/g, "") : 0; };
  // {大学名:2017-3} … ほかの大学・試験の問題（ラベルの頭に短い名前。共テ・センターのボタンの名前があればそれ）
  const shortOf = (u) => { for (const m of Object.values((CONFIG.examTable || {}).merge || {})) { const x = m.find((x) => x[0] === u); if (x) return L(x[1], x[2]); } return uniName(u); };
  // {センター試験:2005追-5} … 追試の問題（年のうしろに「追」）
  const ref = (y, q, u2, re) => {
    const u = u2 || uni;
    const it = data.items.find((i) => i.isExam && i.university === u && parseInt(i.year) === +y && qOf(i) === +q && !i.tagList.includes("後期") && i.tagList.includes("追試") === !!re);
    const label = (u2 ? shortOf(u2) + " " : "") + L(`${y}${re ? " 追試" : ""} 第${q}問`, `${y}${re ? " make-up" : ""} Q${q}`);
    if (!it) return `<span class="ov-ref">${label}</span>`;
    const link = it.linkList[0] && linksOf(it)[0];
    const attr = `class="ov-ref" style="--c:${COLORS[it.category] || "#64748b"}" title="${esc(tx(it, "title"))}"`;
    return link ? `<a ${attr} href="${esc(link.url)}">${label}</a>` : `<button ${attr} type="button" data-item="${it.order}">${label}</button>`;
  };
  // [[テーマ {…} {…}; テーマ {…}]] … 表のマスの中の「似たテーマ」の問題へのボタン（; で区切ったまとまりごとに行を分ける）
  const inline = (t) => esc(t).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>")
    .replace(/\[\[(.+?)\]\]/g, (m, x) => `<span class="ov-sim"><span class="ov-sim-h">${"cf."}</span>${x.split(/\s*;\s*/).map((g) => `<span class="ov-sim-g">${g}</span>`).join("")}</span>`)
    .replace(/\{(?:([^{}:]+):)?(\d{4})(追)?-(\d+)\}/g, (m, u2, y, re, q) => ref(y, q, u2, re));
  const lines = text.replace(/\r/g, "").split("\n");
  const toc = [];
  let head = "", body = "", k = 0;
  const put = (h) => { if (toc.length) body += h; else head += h; };
  const take = (re) => { const out = []; while (k < lines.length && re.test(lines[k])) out.push(lines[k++].replace(re, "")); return out; };
  while (k < lines.length) {
    const ln = lines[k];
    if (!ln.trim()) { k++; continue; }
    const m = /^(#{1,3})\s+(.*)$/.exec(ln);
    if (m) {
      k++;
      if (m[1].length === 2) { toc.push(m[2]); body += `<h3 id="ov-s${toc.length}">${inline(m[2])}</h3>`; }
      else put(m[1].length === 1 ? `<h2>${inline(m[2])}</h2>` : `<h4>${inline(m[2])}</h4>`);
    } else if (/^- /.test(ln)) {
      put(`<ul>${take(/^- /).map((x) => `<li>${inline(x)}</li>`).join("")}</ul>`);
    } else if (/^>/.test(ln)) {
      put(`<div class="ov-box">${take(/^> ?/).map((x) => `<p>${inline(x)}</p>`).join("")}</div>`);
    } else if (/^\|/.test(ln)) {
      const rows = take(/^\|/).map((x) => x.replace(/\|\s*$/, "").split("|").map((c) => c.trim()));
      const hasHead = rows.length > 1 && rows[1].every((c) => /^:?-+:?$/.test(c));
      const tr = (r, tag) => `<tr>${r.map((c) => `<${tag}>${inline(c)}</${tag}>`).join("")}</tr>`;
      put(`<div class="ov-table"><table>${hasHead ? `<thead>${tr(rows[0], "th")}</thead>` : ""}<tbody>${(hasHead ? rows.slice(2) : rows).map((r) => tr(r, "td")).join("")}</tbody></table></div>`);
    } else {
      const para = [];
      while (k < lines.length && lines[k].trim() && !/^(#{1,3}\s|- |>|\|)/.test(lines[k])) para.push(lines[k++]);
      put(`<p>${inline(para.join(""))}</p>`);
    }
  }
  const nav = toc.length > 1 ? `<nav class="ov-toc">${toc.map((t, n) => `<button type="button" class="subtab mini" data-ov-jump="ov-s${n + 1}">${esc(t)}</button>`).join("")}</nav>` : "";
  return head + nav + body;
}
async function loadOverview(el) {
  const cache = loadOverview.cache || (loadOverview.cache = {});
  const src = el.dataset.src;
  try {
    if (!(src in cache)) {
      const res = await fetch(src, { cache: "no-store" });
      if (!res.ok) throw new Error(res.status);
      cache[src] = await res.text();
    }
    if (!el.isConnected) return;
    el.innerHTML = overviewHtml(cache[src], el.dataset.uni);
    bindCards(el);
    el.onclick = (e) => {
      const b = e.target.closest("[data-ov-jump]");
      const to = b && document.getElementById(b.dataset.ovJump);
      if (to) to.scrollIntoView({ behavior: "smooth", block: "start" });
    };
  } catch (e) {
    if (el.isConnected) el.innerHTML = `<p class="empty">${L("読みこめませんでした。", "Could not load.")}</p>`;
  }
}

// 過去問研究の見出しの右の小さいボタン：物理（#exams）と ほかの教科（#past/教科）。教科は config.js の examSubjects
function examSubjectButtons(subject) {
  const subs = Object.keys(CONFIG.examSubjects || {});
  if (!subs.length) return "";
  const list = subject ? ["物理", ...subs] : subs;
  return `<div class="subj-btns">${list.map((s) => {
    const on = s === (subject || "物理");
    const h = s === "物理" ? "#exams" : `#past/${encodeURIComponent(s)}`;
    return `<a class="subj-btn${on ? " on" : ""}" href="${h}" style="--c:${COLORS[s] || "var(--accent)"}"${on ? ' aria-current="page"' : ""}>${esc(s === "物理" ? L("物理", "Physics") : catName(s))}</a>`;
  }).join("")}</div>`;
}

// #exams / #exams/大学名（出題一覧表） / #exams/大学名/年
// ほかの教科：#past/教科 / #past/教科/大学名 / #past/教科/大学名/年（シートの「分野」が教科名で「大学」がある行）
function examsPage(arg, subject) {
  const exams = subject
    ? data.items.filter((i) => i.isOther && subjectOf(i) === subject && i.university)
    : data.items.filter((i) => i.isExam);
  const base = subject ? `#past/${encodeURIComponent(subject)}` : "#exams";
  // 1つのタブにまとめる試験（config.js の examTable.merge：共テ・センター など）
  const merge = (!subject && (CONFIG.examTable || {}).merge) || {};
  const mergedOf = (u) => Object.keys(merge).find((m) => merge[m].some((x) => x[0] === u));
  const uniOf = (i) => { const u = i.university || "その他"; return mergedOf(u) || u; };
  const yearOf = (i) => i.year || "年なし";
  let [selUni = "", selYear = "", selStage = ""] = (arg || "").split("/");
  if (mergedOf(selUni) && !merge[selUni]) { selYear = selYear || selUni; selUni = mergedOf(selUni); } // 古いリンク #exams/センター試験
  const fixedUnis = subject ? (CONFIG.examSubjects || {})[subject] || [] : [];
  const unis = [...new Set([...fixedUnis, ...exams.map(uniOf)])];
  const uni = unis.includes(selUni) ? selUni : "";
  const inUni = exams.filter((i) => !uni || uniOf(i) === uni);
  const years = [...new Set(inUni.map(yearOf))].sort((a, b) => (parseInt(b) || -1) - (parseInt(a) || -1));
  const year = years.includes(selYear) ? selYear : "";
  const list = inUni.filter((i) => !year || yearOf(i) === year);
  const ovSrc = uni && !subject ? overviewSrc(uni) : ""; // この大学の「概要」の文章（config.js の examOverview）
  const ovOn = !!ovSrc && selYear === "概要";
  const href = (u, y) => (y ? `${base}/${encodeURIComponent(u)}/${encodeURIComponent(y)}` : u ? `${base}/${encodeURIComponent(u)}` : base);
  const head = pageHead("Past Exams", L(...NAV_TEXT.exams), "", null, "", examSubjectButtons(subject));

  // 大学のタブ
  const uniTabs = ["", ...unis].map((u) => {
    const n = u ? exams.filter((i) => uniOf(i) === u).length : exams.length;
    const name = merge[u] ? L(u, ((CONFIG.examTable || {}).mergeEn || {})[u] || u) : uniName(u);
    return `<button class="tab" role="tab" aria-selected="${u === uni}" data-href="${href(u)}">${esc(u ? name : L("すべて", "All"))}<span class="count">${n}</span></button>`;
  }).join("");

  // 年のプルダウン（ドロップダウン）
  const yearTabs = years.length ? `<div class="year-picker">
    <label for="year-select">${L("表示年：", "Year:")}</label>
    <select id="year-select" data-uni="${esc(uni)}" data-base="${base}">
      <option value="">${uni ? L("一覧表", "Overview") : L("すべて", "All")}</option>
      ${ovOn ? `<option value="概要" selected hidden>${L("概要", "Trends")}</option>` : ""}
      ${years.map((y) => `<option value="${esc(y)}"${y === year ? " selected" : ""}>${esc(y === "年なし" ? yearName(y) : y)}</option>`).join("")}
    </select>
    ${year || !uni ? L("<span>年</span>", "") : ""}
    <span class="count">${L(`${list.length} 問`, `${list.length} problem${list.length === 1 ? "" : "s"}`)}</span>
    ${uni && !subject && (CONFIG.examNotes || {})[uni] ? `<span class="xt-note">${esc(L(CONFIG.examNotes[uni].ja, CONFIG.examNotes[uni].en))}</span>` : ""}
    ${ovSrc ? `<button class="subtab ov-btn" aria-pressed="${ovOn}" data-href="${ovOn ? href(uni) : href(uni, "概要")}">${L("概要", "Trends")}</button>` : ""}
    ${uni && !subject ? ((CONFIG.examLinks || {})[uni] || []).map((x) => `<a class="subtab ov-btn ext-btn" href="${esc(x.url)}" target="_blank" rel="noopener">${esc(L(x.label, x.labelEn || x.label))}</a>`).join("") : ""}
  </div>` : "";

  // 「概要」を押したとき → その大学の出題傾向の文章
  if (ovOn) {
    return head + `
  <section class="section"><div class="wrap">
    ${loadingOr(`<div class="tabs" role="tablist">${uniTabs}</div>${yearTabs}<article class="ov" id="ov-body" data-src="${esc(ovSrc)}" data-uni="${esc(uni)}"><p class="status">${L("読み込み中…", "Loading…")}</p></article>`)}
  </div></section>`;
  }

  // 大学を選んで年を選んでいないとき → 出題一覧表（年度 × 分野）
  if (uni && !year) {
    let tables;
    if (merge[uni]) {
      // 共テ・センター：ボタンで切りかえ（#exams/共テ・センター/センター試験）
      // 予想のページ（config.js の examTable.predict：「2027年予想」など）もボタンで出す
      const m = merge[uni], pr = ((CONFIG.examTable || {}).predict || {})[uni];
      // 別のページへのボタン（config.js の examTable.links：「自動採点」など）
      const hb = ((CONFIG.examTable || {}).links || {})[uni];
      const prOn = !!pr && selYear === pr.key;
      const sub = prOn ? "" : (m.find((x) => x[0] === selYear) || m[0])[0];
      const btns = `<div class="tag-filter xt-stage">${m.map(([u, ja, en], k) =>
        `<button class="subtab" aria-pressed="${u === sub}" data-href="${k ? href(uni, u) : href(uni)}">${L(ja, en)}</button>`).join("")}${pr
        ? `<button class="subtab" aria-pressed="${prOn}" data-href="${href(uni, pr.key)}">${L(pr.key, pr.en || pr.key)}</button>` : ""}${hb
        ? `<a class="subtab xt-link" href="${esc(hb.href)}">${L(hb.key, hb.en || hb.key)}</a>` : ""}</div>`;
      tables = btns + (prOn
        ? `<article class="ov" id="ov-body" data-src="${esc(pr.src)}" data-uni="${esc(pr.uni || m[0][0])}"><p class="status">${L("読み込み中…", "Loading…")}</p></article>`
        : examTables(sub, inUni.filter((i) => i.university === sub), exams, selStage, subject, base, uni, sub));
    } else tables = examTables(uni, inUni, exams, selYear, subject, base);
    return head + `
  <section class="section"><div class="wrap">
    ${loadingOr(`<div class="tabs" role="tablist">${uniTabs}</div>${yearTabs}${tables}`)}
  </div></section>`;
  }

  // 年ごとにまとめる（新しい年が上）
  const groups = years.filter((y) => !year || y === year).map((y) => `
    <div class="year-group">
      <h3 class="year-label">${esc(yearName(y))}</h3>
      <div class="grid">${list.filter((i) => yearOf(i) === y).map((i) => card(i, !!uni)).join("")}</div>
    </div>`).join("");

  return head + `
  <section class="section"><div class="wrap">
    ${loadingOr(unis.length
      ? `<div class="tabs" role="tablist">${uniTabs}</div>${yearTabs}${groups || `<p class="empty">${L("まだありません。", "Nothing yet.")}</p>`}`
      : `<p class="empty">${L("まだありません。", "Nothing yet.")}</p>`)}
  </div></section>`;
}

// ---------- アニメーション集 ----------
function animeCategories() {
  const animes = data.items.filter((i) => i.isAnime);
  const cats = [...CONFIG.categories];
  for (const i of animes) if (i.category && !cats.includes(i.category)) cats.push(i.category);
  for (const s of ANIME_EXTRA_SUBJECTS) if (!cats.includes(s)) cats.push(s);
  return cats.map((name, n) => ({
    name,
    color: COLORS[name] || EXTRA_COLORS[n % EXTRA_COLORS.length],
    icon: ICONS[name] || ICONS.other,
    items: ANIME_EXTRA_SUBJECTS.includes(name)
      ? data.items.filter((i) => i.category === name && (i.isAnime || /アニメ/.test(i.type)))
      : animes.filter((i) => i.category === name),
  }));
}

function catTile(c, small, base = "#anime", unit = "本") {
  if (c.name === ENGLISH_SUBJECT && (forceLang || lang) !== univLang()) return withLang(univLang(), () => catTile(c, small, base, unit));
  return `<a class="cat${small ? " small" : ""}" style="--c:${c.color}" href="${base}/${encodeURIComponent(c.name)}">
    <span class="cat-icon">${c.icon}</span>
    <h3>${esc(catName(c.name))}</h3>
    ${small ? "" : `<span class="num">${data.loaded ? L(`${c.items.length} ${unit}`, `${c.items.length} item${c.items.length === 1 ? "" : "s"}`) : ""}</span>`}
  </a>`;
}

function animePage() {
  return pageHead("Animations", L(...NAV_TEXT.anime)) + `
  <section class="section"><div class="wrap">
    ${data.error ? errorHtml() : ""}
    ${((cs) => `<div class="cats${cs.length === 6 ? " six" : ""}">${cs.map((c) => catTile(c)).join("")}</div>`)(animeCategories())}
  </div></section>`;
}

// #anime/分野 / #anime/分野/タグ/タグ/…（学年・大学・年度・内容のタグを1つずつまで組み合わせる）
// タグは名前で4つの組に分ける。第○問・後期・学部などは絞りこみに出さない（カードには出る）
// （ページを開いてすぐ route() が動くので、ここは const/let にしない）
var animeMoreOpen = false;
function animeTagGroup(t) {
  if (/^第\s*\d+\s*問$|^(前期|中期|後期|本試|追試)$|学部$/.test(t)) return "";
  if (/^(中|高)\s*[0-9０-９一二三]$|^物理(基礎)?$|^理科\s*[0-9０-９]$/.test(t)) return "grade";
  if (/^\d{4}\s*年(度)?$/.test(t)) return "year";
  if (/大学$|大学校$|センター試験|共通テスト/.test(t)) return "uni";
  return "topic";
}
function animeFacetTags(i) {
  const t = [...i.tagList];
  if (i.university && !t.some((x) => animeTagGroup(x) === "uni")) t.push(i.university);
  if (i.year && !t.some((x) => animeTagGroup(x) === "year")) t.push(String(i.year).replace(/年?$/, "年"));
  return t;
}
function animeCategoryPage(arg) {
  const [name, ...selTags] = arg.split("/");
  const cats = animeCategories();
  const c = cats.find((x) => x.name === name) || { name, color: "#64748b", icon: ICONS.other, items: [] };
  const GROUPS = ["grade", "uni", "year", "topic"];
  const facet = new Map(c.items.map((i) => [i, animeFacetTags(i)]));
  const all = [...new Set(c.items.flatMap((i) => facet.get(i)))];
  const sel = {};
  for (const t of selTags) { const g = animeTagGroup(t); if (g && all.includes(t) && !sel[g]) sel[g] = t; }
  const base = "#anime/" + encodeURIComponent(c.name);
  const href = (s) => base + GROUPS.filter((g) => s[g]).map((g) => "/" + encodeURIComponent(s[g])).join("");
  const with_ = (g, t) => { const s = { ...sel }; if (t) s[g] = t; else delete s[g]; return href(s); };
  const pass = (i, skip) => GROUPS.every((g) => g === skip || !sel[g] || facet.get(i).includes(sel[g]));
  const list = c.items.filter((i) => pass(i));
  // その組だけ外したときの数（ほかの組の選択はそのまま）
  const countIn = (g, t) => c.items.filter((i) => pass(i, g) && facet.get(i).includes(t)).length;
  const firstSeen = (t) => all.indexOf(t);
  const groupTags = (g) => all.filter((t) => animeTagGroup(t) === g)
    .map((t) => ({ t, n: countIn(g, t) })).filter((x) => x.n || x.t === sel[g]);
  const chip = (g, x, cls = "") => `<button class="subtab${cls}" aria-pressed="${x.t === sel[g]}" data-keep data-href="${x.t === sel[g] ? with_(g, "") : with_(g, x.t)}">${esc(tagName(x.t))}<span class="count">${x.n}</span></button>`;

  const fields = `<nav class="field-bar" aria-label="${L("分野", "Fields")}">${cats.map((x) =>
    `<a class="field-btn" style="--c:${x.color}" href="#anime/${encodeURIComponent(x.name)}"${x.name === c.name ? ' aria-current="page"' : ""}><span class="field-icon">${x.icon}</span>${esc(catName(x.name))}<span class="count">${x.items.length}</span></a>`
  ).join("")}</nav>`;

  const grades = groupTags("grade");
  const unis = groupTags("uni").sort((a, b) => b.n - a.n || firstSeen(a.t) - firstSeen(b.t));
  const years = groupTags("year").sort((a, b) => parseInt(b.t) - parseInt(a.t));
  const select = (g, items, allLabel) => items.length ? `<select class="anime-select" data-group="${g}" aria-label="${esc(allLabel)}"${sel[g] ? ' data-on' : ""}>
      <option value="${esc(with_(g, ""))}">${esc(allLabel)}</option>
      ${items.map((x) => `<option value="${esc(with_(g, x.t))}"${x.t === sel[g] ? " selected" : ""}>${esc(tagName(x.t))}（${x.n}）</option>`).join("")}
    </select>` : "";
  const small = grades.length || unis.length || years.length ? `<div class="anime-small">
      ${grades.map((x) => chip("grade", x, " mini")).join("")}
      <span class="anime-selects">${select("uni", unis, L("すべての大学", "All universities"))}${select("year", years, L("すべての年度", "All years"))}</span>
    </div>` : "";

  const topics = groupTags("topic").sort((a, b) => b.n - a.n || firstSeen(a.t) - firstSeen(b.t));
  const MORE_N = 14, MORE_N_SM = 8;   // 内容のタグは、多いものからこの数だけ先に見せて、残りは「もっと見る」（スマホは8）
  const shown = topics.slice(0, MORE_N);
  const hidden = topics.slice(MORE_N);
  // 選んでいるタグが「もっと見る」の中なら、前に出しておく
  const selHidden = hidden.find((x) => x.t === sel.topic);
  if (selHidden) { shown.push(selHidden); hidden.splice(hidden.indexOf(selHidden), 1); }
  const topicRow = topics.length ? `<div class="tag-filter anime-topics${animeMoreOpen ? " open" : ""}">
      <button class="subtab" aria-pressed="${!sel.topic}" data-keep data-href="${with_("topic", "")}">${L("すべて", "All")}<span class="count">${c.items.filter((i) => pass(i, "topic")).length}</span></button>
      ${shown.map((x, k) => chip("topic", x, k >= MORE_N_SM ? " more-sm" : "")).join("")}
      ${hidden.map((x) => chip("topic", x, " more-tag")).join("")}
      ${shown.length > MORE_N_SM || hidden.length ? `<button class="subtab more-btn${hidden.length ? "" : " sm-only"}" type="button" aria-expanded="${animeMoreOpen}" data-more-open="${L("閉じる", "Less")}" data-more-closed="${L("もっと見る", "More")}">${animeMoreOpen ? L("閉じる", "Less") : L("もっと見る", "More")}</button>` : ""}
    </div>` : "";

  return pageHead("Animations", catName(c.name), "", { href: "#anime", label: L(...NAV_TEXT.anime) }) + `
  <section class="section"><div class="wrap">
    ${fields}
    ${loadingOr(c.items.length
      ? `<div class="anime-filters">${small}${topicRow}</div>
         ${list.length ? `<div class="grid">${list.map((i) => card(i)).join("")}</div>`
           : `<p class="empty">${L("あてはまるアニメーションがありません。", "No matching animations.")}</p>`}`
      : `<p class="empty">${L(`「${esc(c.name)}」のアニメーションはまだありません。`, `No animations in ${esc(catName(c.name))} yet.`)}</p>`)}
  </div></section>`;
}
function bindAnimeFilters(root) {
  root.querySelectorAll(".anime-select").forEach((s) => {
    s.onchange = () => { route.keep = true; location.hash = s.value; };
  });
  const more = root.querySelector(".anime-topics .more-btn");
  if (more) more.onclick = () => {
    animeMoreOpen = !animeMoreOpen;
    more.closest(".anime-topics").classList.toggle("open", animeMoreOpen);
    more.setAttribute("aria-expanded", animeMoreOpen);
    more.textContent = animeMoreOpen ? more.dataset.moreOpen : more.dataset.moreClosed;
  };
}

// ---------- その他（物理以外の教科のストック） ----------
// 教科は config.js の otherSubjects の順。シートの「分野」に教科名を書いた行がここに入ります
// （otherSubjects にない教科は、「種類」に「他教科」と書くと自動でタイルが増えます）
function subjectOf(i) { return i.category || "その他"; }
function otherSubjects() {
  const items = data.items.filter((i) => i.isOther);
  const names = [...(CONFIG.otherSubjects || [])];
  for (const i of items) if (!names.includes(subjectOf(i))) names.push(subjectOf(i));
  return names.map((name, n) => ({
    name,
    color: COLORS[name] || EXTRA_COLORS[n % EXTRA_COLORS.length],
    icon: ICONS[name] || ICONS.other,
    items: items.filter((i) => subjectOf(i) === name),
  }));
}

function otherPage() {
  const subs = otherSubjects();
  return pageHead("Other Subjects", L(...NAV_TEXT.other)) + `
  <section class="section"><div class="wrap">
    ${data.error ? errorHtml() : ""}
    ${subs.length ? `<div class="cats">${subs.map((c) => catTile(c, false, "#other", "件")).join("")}</div>`
      : `<p class="empty">${L("まだ教科がありません。", "No subjects yet.")}</p>`}
  </div></section>`;
}

// #other/教科 / #other/教科/タグ
// タブのある教科（config.js の otherTabs）は #other/教科/タブ / #other/教科/タブ/タグ
// 分野ボタンのある教科（config.js の otherFields）は otherFieldsPage を見てください
// どのタブに入るかは、シートの「タグ」にタブ名を書いて決めます（どのタブ名も書いていない行は「その他」）
// 全角・半角や「・」のちがいを気にせずくらべる（「２次・私大」「2次私大」「二次・私大」はどれも同じ）
function tabKey(t) { return String(t).normalize("NFKC").replace(/[\s・･\/／]/g, "").replace(/二次/g, "2次"); }
function tabName(t) { return en() ? TAB_EN[t.normalize("NFKC")] || tagName(t) : t; }
// タグがタブ名と同じ、またはタブ名を「・」で分けた片方と同じ（「２次・私大」のタブには、タグ「私大」だけでも入る）
function tabHas(t, tag) { return tabKey(tag) === tabKey(t) || String(t).split(/[・･]/).some((x) => tabKey(x) === tabKey(tag)); }
// 分野ボタンのある教科（config.js の otherFields）で、その行がどの分野か（タグに書いた分野名。なければ ""）
function fieldOfItem(item) {
  if (!item.isOther) return "";
  const f = (CONFIG.otherFields || {})[subjectOf(item)];
  return (f && (f.fields || []).find((x) => fieldHas(x, item.tagList))) || "";
}

// タグにその分野があるか。「第Ⅰ章 力学Ⅰ」のように空白のある名前は、先頭の「第Ⅰ章」だけでも入る（タグは空白でも区切られるため）
function fieldHas(name, tags) { return tags.some((t) => [name, name.split(/\s/)[0]].some((x) => tabKey(x) === tabKey(t))); }
// 分野ボタンの絵と色に使う名前（config.js の otherFields の looks。書いていない分野は分野名のまま）
function fieldLook(subject, field) {
  return (((CONFIG.otherFields || {})[subject] || {}).looks || {})[field] || field;
}

// タブとタグのしぼりこみがついた一覧。base はこのページの #…、parts はその後ろ（タブ/タグ）、
// name は空のときに出す名前、hide はしぼりこみボタンに出さないタグ（分野名など）
function otherListHtml(items, tabs, base, parts, name, hide = []) {
  const rest = tabs.find((t) => t === "その他") || "";
  const isTabTag = (tag) => tabs.some((t) => tabHas(t, tag)) || hide.some((t) => tabKey(t) === tabKey(tag));
  const tabsOf = (i) => { const hit = tabs.filter((t) => i.tagList.some((tag) => tabHas(t, tag))); return hit.length ? hit : rest ? [rest] : []; };
  const tab = tabs.length ? tabs.find((t) => t === parts[0]) || "" : "";
  const inTab = items.filter((i) => !tab || tabsOf(i).includes(tab));
  const tabBase = tab ? base + "/" + encodeURIComponent(tab) : base;
  const tabBar = tabs.length ? `<div class="tabs" role="tablist">${["", ...tabs].map((t) =>
    `<button class="tab" role="tab" aria-selected="${t === tab}" data-href="${t ? base + "/" + encodeURIComponent(t) : base}">${esc(t ? tabName(t) : L("すべて", "All"))}<span class="count">${t ? items.filter((i) => tabsOf(i).includes(t)).length : items.length}</span></button>`
  ).join("")}</div>` : "";
  // タグでしぼりこむ（タブ名と同じタグは、タブがあるのでここには出さない）
  const selTag = parts.slice(tab ? 1 : 0).join("/");
  // config.js の otherTagButtons にあるボタンは、中身がまだなくても先に（その順で）出す
  const fixed = tab ? ((CONFIG.otherTagButtons || {})[name + "/" + tab] || []) : [];
  const tags = [...new Set([...fixed, ...inTab.flatMap((i) => i.tagList)])].filter((t) => !isTabTag(t));
  const tag = tags.includes(selTag) ? selTag : "";
  const list = inTab.filter((i) => !tag || i.tagList.includes(tag));
  // タブのあるページで「すべて」を選んでいるときにタグを選ぶと、タブ名と区別できないので、タグのボタンはタブを選んだときだけ出す
  const chips = tags.length && (!tabs.length || tab) ? `<div class="tag-filter">${["", ...tags].map((t) =>
    `<button class="subtab" aria-pressed="${t === tag}" data-href="${t ? tabBase + "/" + encodeURIComponent(t) : tabBase}">${esc(t ? tagName(t) : L("すべて", "All"))}<span class="count">${t ? inTab.filter((i) => i.tagList.includes(t)).length : inTab.length}</span></button>`
  ).join("")}</div>` : "";
  return `${tabBar}${inTab.length
    ? `${chips}${list.length ? `<div class="grid">${list.map((i) => card(i)).join("")}</div>`
      : `<p class="empty">${L(`「${esc(tag)}」は準備中です。`, `${esc(tagName(tag))} is coming soon.`)}</p>`}`
    : `<p class="empty">${L(`「${esc(tab || name)}」にはまだ何もありません。`, `Nothing in ${esc(tab ? tabName(tab) : catName(name))} yet.`)}</p>`}`;
}

function otherSubjectPage(arg) {
  const parts = arg.split("/");
  const name = parts[0];
  const subs = otherSubjects();
  const c = subs.find((x) => x.name === name) || { name, color: "#64748b", icon: ICONS.other, items: [] };
  const others = subs.filter((x) => x.name !== name);
  const base = "#other/" + encodeURIComponent(c.name);
  const otherSubs = others.length ? `<div class="section-title" style="margin-top:56px"><h2>${L("ほかの教科", "Other subjects")}</h2></div>
    <div class="cats">${others.map((x) => catTile(x, true, "#other")).join("")}</div>` : "";
  const fcfg = (CONFIG.otherFields || {})[c.name];
  if (fcfg && (fcfg.fields || []).length) {
    const page = () => otherFieldsPage(c, fcfg, base, parts.slice(1), otherSubs);
    return c.name === ENGLISH_SUBJECT ? withLang(univLang(), page) : page();
  }
  // 英語の見出しの横に、英単語ゲームのトップへの小さなボタン
  const titleExtra = c.name === "英語" ? `<div class="subj-btns"><a class="subj-btn" href="english/">${L("英単語ゲーム →", "Vocab Game →")}</a></div>` : "";
  return pageHead("Other Subjects", catName(c.name), "", { href: "#other", label: L(...NAV_TEXT.other) }, "", titleExtra) + `
  <section class="section"><div class="wrap">
    ${loadingOr(otherListHtml(c.items, (CONFIG.otherTabs || {})[c.name] || [], base, parts.slice(1), c.name))}
    ${otherSubs}
  </div></section>`;
}

// 分野ボタンのある教科（config.js の otherFields。例：大学の物理）
// #other/教科 … 分野のボタン / #other/教科/分野 … その分野の一覧 / #other/教科/分野/タブ（基礎知識・問題）/タグ
// どの分野・どのタブに入るかは、シートの「タグ」に分野名とタブ名を書いて決めます（例：「量子力学、基礎知識」）
function otherFieldsPage(c, fcfg, base, parts, otherSubs) {
  const eyebrow = CATEGORY_EN[c.name] || "Other Subjects";
  const unit = fcfg.unit || ["分野", "field"];
  const fields = fcfg.fields.map((name, n) => ({
    name,
    color: COLORS[fieldLook(c.name, name)] || EXTRA_COLORS[n % EXTRA_COLORS.length],
    icon: ICONS[fieldLook(c.name, name)] || ICONS.other,
    items: c.items.filter((i) => fieldHas(name, i.tagList)),
  }));
  const f = fields.find((x) => x.name === parts[0]);
  const sw = "";
  if (!f) {
    // 分野のボタン。分野名のタグがない行は、下にまとめて出す
    const loose = c.items.filter((i) => !fieldOfItem(i));
    return pageHead(eyebrow === c.name ? "Other Subjects" : eyebrow, catName(c.name), "", { href: "#other", label: L(...NAV_TEXT.other) }, "", sw) + `
  <section class="section"><div class="wrap">
    ${data.error ? errorHtml() : ""}
    <div class="cats${fields.length > 8 ? "" : " four"}">${fields.map((x) => catTile(x, false, base, "件")).join("")}</div>
    ${loose.length ? `<div class="section-title" style="margin-top:56px"><h2>${L(`${unit[0]}が決まっていないもの`, `Not in a ${unit[1]} yet`)}</h2></div>
    <div class="grid">${loose.map((i) => card(i)).join("")}</div>` : ""}
    ${otherSubs}
  </div></section>`;
  }
  const fbase = base + "/" + encodeURIComponent(f.name);
  const rest = fields.filter((x) => x !== f);
  // 分野の中のボタン（config.js の groups。例：相対論 →「LC」→ 章ごと）。タグにボタン名を書いた行が入る
  const groups = ((fcfg.groups || {})[f.name] || []).map((g) => ({ ...g, items: f.items.filter((i) => i.tagList.some((t) => tabKey(t) === tabKey(g.name))) }));
  const g = groups.find((x) => x.name === parts[1]);
  if (g) return otherGroupPage(f, g, fbase, parts.slice(2), eyebrow);
  const loose = groups.length ? f.items.filter((i) => !groups.some((x) => x.items.includes(i))) : f.items;
  const groupTiles = groups.length ? `<div class="cats four"${loose.length ? ` style="margin-bottom:32px"` : ""}>${groups.map((x) => `<a class="cat" style="--c:${f.color}" href="${fbase}/${encodeURIComponent(x.name)}">
      <span class="cat-icon">${f.icon}</span><h3>${esc(x.name)}</h3>
      <span class="num">${data.loaded ? L(`${x.items.length} 件`, `${x.items.length} item${x.items.length === 1 ? "" : "s"}`) : ""}</span></a>`).join("")}</div>` : "";
  return pageHead(eyebrow, catName(f.name), "", { href: base, label: catName(c.name) }, "", sw) + `
  <section class="section"><div class="wrap">
    ${groupTiles}
    ${groups.length && !loose.length ? (data.error ? errorHtml() : "") : loadingOr(otherListHtml(loose, fcfg.tabs || [], fbase, parts.slice(1), f.name, [...fcfg.fields.flatMap((x) => [x, ...x.split(/\s/)]), ...groups.map((x) => x.name), ...groups.flatMap((x) => (x.chapters || []).map((ch) => ch[0]))]))}
    <div class="section-title" style="margin-top:56px"><h2>${L(`ほかの${unit[0]}`, `Other ${unit[1]}s`)}</h2></div>
    <div class="cats four">${rest.map((x) => catTile(x, true, base)).join("")}</div>
  </div></section>`;
}

// 分野の中のボタンのページ（例：#other/大学の物理/相対論/LC … 章のボタン、…/LC/第2章 … その章の一覧）
// どの章に入るかは、シートの「タグ」に章（config.js の chapters の 1 つ目。例：第2章）を書いて決めます
function otherGroupPage(f, g, fbase, parts, eyebrow) {
  const gbase = fbase + "/" + encodeURIComponent(g.name);
  const chapters = (g.chapters || []).map(([tag, ja, english]) => ({
    tag, no: (tag.match(/\d+/) || [""])[0], name: L(ja, english),
    items: g.items.filter((i) => i.tagList.some((t) => tabKey(t) === tabKey(tag)))
      .sort((a, b) => a.title.localeCompare(b.title, "ja", { numeric: true })),
  }));
  const ch = chapters.find((x) => x.tag === parts[0]);
  if (!ch) {
    return pageHead(eyebrow, g.name, "", { href: fbase, label: catName(f.name) }) + `
  <section class="section"><div class="wrap">
    ${data.error ? errorHtml() : ""}
    <div class="cats chaps">${chapters.map((x) => `<a class="cat small" style="--c:${f.color}" href="${gbase}/${encodeURIComponent(x.tag)}">
      <span class="chap-no">${esc(x.no)}</span><h3>${esc(x.name)}</h3>
      <span class="num">${data.loaded ? x.items.length : ""}</span></a>`).join("")}</div>
  </div></section>`;
  }
  return pageHead(eyebrow, L(`${ch.tag}　${ch.name}`, `${ch.no}  ${ch.name}`), "", { href: gbase, label: g.name }) + `
  <section class="section"><div class="wrap">
    ${loadingOr(ch.items.length ? `<div class="grid">${ch.items.map((i) => card(i)).join("")}</div>`
      : `<p class="empty">${L("まだ何もありません。", "Nothing here yet.")}</p>`)}
  </div></section>`;
}

// ---------- 質問箱 ----------
function askPage() {
  const GRADES = ["中1", "中2", "中3", "高1", "高2", "高3", "浪人", "社会人", "その他"];
  const cats = [...CONFIG.categories, "その他"];
  const ready = !!(CONFIG.questionUrl || "").trim();
  // data-label：スプレッドシートとメールに使う項目名（英語表示でも日本語のまま送ります）
  const lab = (id, ja, english, extra = "") => `<label for="${id}">${L(ja, english)}${extra}</label>`;
  const req = `<span class="req">${L("必須", "Required")}</span>`;
  const opt = (ja, english) => `<span class="opt">${L(ja, english)}</span>`;
  const none = `<option value="なし" selected>${L("なし", "None")}</option>`;
  return pageHead("Q &amp; A", L(...NAV_TEXT.ask), L("お気軽に何でもどうぞ。", "Feel free to ask anything."), null,
    `<a class="btn ghost head-btn" href="#ask/answers">${L("質問への回答", "Answers")} →</a>`) + `
  <section class="section"><div class="wrap ask-grid">
    <div class="ask-info">
      <h2>${L("質問について", "About questions")}</h2>
      <ul>${L([
        "どの問題か（大学・年・問題番号など）を書いてください。",
        "どこまでわかって、どこでつまずいたかを書くと、答えやすくなります。",
        "返信がほしい場合はメールアドレスを入れてください。",
        "メアドは学校のアカウントだとブロックされるので使わないでください。",
        "大学入試以外の質問でもOKです。",
      ], [
        "Say which problem it is (university, year, problem number, etc.).",
        "Tell us how far you got and where you got stuck. That makes it easier to answer.",
        "If you would like a reply, enter your email address.",
        "Please don't use a school email account. Replies to it get blocked.",
        "Questions that are not about entrance exams are welcome too.",
      ]).map((t) => `<li>${t}</li>`).join("")}</ul>
    </div>
    <form class="form" id="ask-form" novalidate>
      ${ready ? "" : `<p class="notice info">${L("質問箱は準備中です。", "The Q&A box is not ready yet.")}</p>`}
      <div class="field">${lab("q-name", "お名前", "Name", req + opt("フルネームで", "Full name"))}<input id="q-name" name="name" data-label="お名前" autocomplete="name" required></div>
      <div class="field">${lab("q-grade", "学年", "Grade", req)}<select id="q-grade" name="grade" data-label="学年" required>
        <option value="">${L("選んでください", "Choose")}</option>${GRADES.map((g) => `<option value="${g}">${L(g, GRADE_EN[g])}</option>`).join("")}
      </select></div>
      <div class="field">${lab("q-klass", "組", "Class")}<select id="q-klass" name="klass" data-label="組">
        ${[...Array(10)].map((_, i) => `<option>${i + 1}</option>`).join("")}${none}
      </select></div>
      <div class="field">${lab("q-number", "番号", "Student number")}<select id="q-number" name="number" data-label="番号">
        ${[...Array(45)].map((_, i) => `<option>${i + 1}</option>`).join("")}${none}
      </select></div>
      <div class="field">${lab("q-email", "メールアドレス", "Email", opt("返信がほしい場合", "If you want a reply"))}<input id="q-email" name="email" data-label="メールアドレス" type="email" autocomplete="email"></div>
      <div class="field">${lab("q-cat", "分野", "Field")}<select id="q-cat" name="category" data-label="分野">${cats.map((c) => `<option value="${esc(c)}">${esc(catName(c))}</option>`).join("")}</select></div>
      <div class="field">${lab("q-body", "質問内容", "Question", req)}<textarea id="q-body" name="question" data-label="質問内容" required></textarea></div>
      <fieldset class="field reply-choice"><legend>${L("質問の返信内容について", "How should we reply?")}${req}</legend>
        ${REPLY_CHOICES.map(([ja, english], i) => `<label class="radio"><input type="radio" name="reply" value="${ja}" data-label="質問の返信内容について"${i === 1 ? ' data-nick="1"' : ""}><span>${L(ja, english)}</span></label>`).join("")}
      </fieldset>
      <div class="field" id="q-nick-wrap" hidden>${lab("q-nick", "ニックネーム", "Nickname", req)}<input id="q-nick" name="nickname" data-label="ニックネーム" autocomplete="nickname"></div>
      <input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div id="ask-result"></div>
      <div><button class="btn" type="submit" ${ready ? "" : "disabled"}>${L("送信する", "Send")}</button></div>
    </form>
  </div></section>`;
}

// 質問への回答のページ（#ask/answers）
function answersPage() {
  return pageHead("Q &amp; A", L("質問への回答", "Answers"), "", { href: "#ask", label: L(...NAV_TEXT.ask) }) + `
  <section class="section"><div class="wrap">
    <div class="answers" id="answer-list"><p class="status">${L("読み込み中…", "Loading…")}</p></div>
  </div></section>`;
}

// 質問への回答：スプレッドシートの「回答」タブ（日付・分野・質問・回答・名前）
async function loadAnswers() {
  const url = (CONFIG.answersCsvUrl || "").trim();
  let failed = false;
  // まず Apps Script から（すぐ反映される）。だめなら「ウェブに公開」した CSV から
  if (!answersCache && (CONFIG.questionUrl || "").trim()) {
    const r = await adminCall({ _action: "askPublic" }, 15000).catch(() => null);
    if (r && r.ok && Array.isArray(r.answers)) {
      answersCache = r.answers.map((x) => ({ date: parseDate(x.date), dateText: x.date, cat: x.cat, q: x.q, a: x.a, name: x.name }))
        .sort((x, y) => (y.date || 0) - (x.date || 0));
      try { localStorage.setItem("answersLast", JSON.stringify(r.answers)); } catch (e) {}
    }
  }
  if (!url && !answersCache) answersCache = [];
  try {
    if (!answersCache) {
      const res = await fetch(url, { cache: "no-store" });
      if (!res.ok) throw new Error(res.status);
      const text = await res.text();
      if (text.trim().startsWith("<")) throw new Error("not published");
      const [head = [], ...rows] = parseCSV(text);
      const col = (name) => head.findIndex((h) => h.trim() === name);
      const c = { date: col("日付"), cat: col("分野"), q: col("質問"), a: col("回答"), name: col("名前") };
      const v = (r, k) => (c[k] >= 0 ? String(r[c[k]] || "").trim() : "");
      answersCache = rows.map((r) => ({ date: parseDate(v(r, "date")), dateText: v(r, "date"), cat: v(r, "cat"), q: v(r, "q"), a: v(r, "a"), name: v(r, "name") }))
        .filter((x) => x.q && x.a)
        .sort((x, y) => (y.date || 0) - (x.date || 0));
    }
  } catch (e) {
    console.warn("回答を読めませんでした", e);
    // 読めなかったときは、この端末で前に読めた回答を出す（なければ「読み込めませんでした」）
    let last = null;
    try { last = JSON.parse(localStorage.getItem("answersLast") || "null"); } catch (e2) {}
    answersCache = Array.isArray(last) ? last.map((x) => ({ date: parseDate(x.date), dateText: x.date, cat: x.cat, q: x.q, a: x.a, name: x.name }))
      .sort((x, y) => (y.date || 0) - (x.date || 0)) : null;
    failed = !answersCache;
  }
  const list = $("answer-list");
  if (!list) return;
  if (failed) { list.innerHTML = `<p class="empty">${L("読み込めませんでした。少ししてからもう一度開いてください。", "Couldn't load. Please try again later.")}</p>`; return; }
  if (!answersCache.length) { list.innerHTML = `<p class="empty">${L("まだありません。", "None yet.")}</p>`; return; }
  const day = (x) => (x.date ? `${x.date.getFullYear()}/${x.date.getMonth() + 1}/${x.date.getDate()}` : x.dateText);
  list.innerHTML = answersCache.map((x) => `<details class="answer">
      <summary><span class="answer-q">${richText(x.q)}</span>
        <span class="answer-meta">${[x.name || L("匿名", "Anonymous"), x.cat ? catName(x.cat) : "", day(x)].filter(Boolean).map(esc).join("　")}</span></summary>
      <div class="answer-a">${richText(x.a)}</div>
    </details>`).join("");
  renderMath(list);
}

// ---------- 数式（KaTeX）と写真つきの文 ----------
// $…$ は文中の式、$$…$$ は別の行の式。[画像:ID] はドライブの画像（管理で写真を入れると入る）
let katexLoading = null;
function loadKatex() {
  if (window.renderMathInElement) return Promise.resolve();
  if (katexLoading) return katexLoading;
  const base = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/";
  const css = document.createElement("link");
  css.rel = "stylesheet"; css.href = base + "katex.min.css";
  document.head.appendChild(css);
  const js = (src) => new Promise((ok, ng) => { const t = document.createElement("script"); t.src = src; t.onload = ok; t.onerror = ng; document.head.appendChild(t); });
  katexLoading = js(base + "katex.min.js").then(() => js(base + "contrib/auto-render.min.js")).catch((e) => { katexLoading = null; throw e; });
  return katexLoading;
}
function renderMath(el) {
  if (!el || !/\$|\\\(|\\\[/.test(el.textContent)) return;
  loadKatex().then(() => window.renderMathInElement(el, {
    delimiters: [{ left: "$$", right: "$$", display: true }, { left: "\\[", right: "\\]", display: true },
      { left: "$", right: "$", display: false }, { left: "\\(", right: "\\)", display: false }],
    throwOnError: false,
  })).catch(() => {});
}
function richText(text) {
  let n = 0; // 別行の式（$$…$$）のすぐ後ろの改行は、空いた行にならないように消す
  return String(text || "").replace(/\$\$\n?/g, (m) => (n++ % 2 ? "$$" : m)).split(/\[画像:([\w-]{10,})\]\n?/).map((part, i) =>
    i % 2 ? `<a class="rich-img" href="https://drive.google.com/file/d/${part}/view" target="_blank" rel="noopener">${photoImg(part, 1200)}</a>` : esc(part)).join("");
}

function bindAsk() {
  const form = $("ask-form");
  // ニックネームを選んだときだけ、ニックネームの欄を出す
  const nickWrap = $("q-nick-wrap");
  const wantsNick = () => !!form.querySelector('input[name="reply"][data-nick]:checked');
  const syncNick = () => { nickWrap.hidden = !wantsNick(); };
  form.addEventListener("change", (e) => { if (e.target.name === "reply") syncNick(); });
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const result = $("ask-result");
    const fd = new FormData(form);
    const missing = [];
    if (!String(fd.get("name") || "").trim()) missing.push(L("お名前", "Name"));
    if (!fd.get("grade")) missing.push(L("学年", "Grade"));
    if (!String(fd.get("question") || "").trim()) missing.push(L("質問内容", "Question"));
    if (!fd.get("reply")) missing.push(L("質問の返信内容について", "How should we reply?"));
    else if (wantsNick() && !String(fd.get("nickname") || "").trim()) missing.push(L("ニックネーム", "Nickname"));
    if (missing.length) {
      result.innerHTML = `<p class="notice ng">${L(`${missing.join("・")}を入力してください。`, `Please fill in: ${missing.join(", ")}.`)}</p>`;
      return;
    }
    const btn = form.querySelector("button");
    btn.disabled = true; btn.textContent = L("送信中…", "Sending…");
    try {
      // Apps Script へ送信（相手のサーバーの都合で返事は読めないので、送れたら成功とします）
      // 項目名（ラベル）とメールの件名も一緒に送る → Apps Script 側は項目が増えても書きかえ不要
      // （ラジオボタンは同じ name が並ぶので1つにまとめる。ニックネームは選んだときだけ）
      if (!wantsNick()) fd.delete("nickname");
      const fields = [...form.elements].filter((el) => el.name && el.name !== "website" && (el.id || el.type === "radio") && fd.has(el.name))
        .map((el) => [el.name, el.dataset.label || el.name])
        .filter(([name], i, a) => a.findIndex(([n]) => n === name) === i);
      fd.set("_fields", JSON.stringify(fields));
      const g = (k) => String(fd.get(k) || "").trim();
      const who = [g("grade"), g("klass") && g("klass") !== "なし" ? g("klass") + "組" : "", g("number") && g("number") !== "なし" ? g("number") + "番" : ""].filter(Boolean);
      fd.set("_subject", `${who.length ? who[0] + (who.length > 1 ? " " + who.slice(1).join("") : "") : ""}・${g("category")}：${g("question").replace(/\s+/g, " ").slice(0, 30)}`);
      await fetch(CONFIG.questionUrl, { method: "POST", mode: "no-cors", body: new URLSearchParams(fd) });
      form.reset();
      syncNick();
      result.innerHTML = `<p class="notice ok">${L("送信しました。ありがとうございます！", "Sent. Thank you!")}</p>`;
    } catch (err) {
      console.error(err);
      result.innerHTML = `<p class="notice ng">${L("送信できませんでした。時間をおいてもう一度お試しください。", "Could not send. Please try again later.")}</p>`;
    }
    btn.disabled = false; btn.textContent = L("送信する", "Send");
  });
}

// ---------- カード ----------
function colorOf(item) {
  const f = fieldLook(item.category, fieldOfItem(item));
  if (f && COLORS[f]) return COLORS[f];
  if (item.isOther && !COLORS[item.category]) { const s = otherSubjects().find((x) => x.name === subjectOf(item)); if (s) return s.color; }
  return COLORS[item.category] || "#64748b";
}

function tagsHtml(item, hideUni) {
  const t = [];
  if (item.category) t.push(`<span class="tag">${esc(catName(item.category))}</span>`);
  item.tagList.forEach((tag, k) => t.push(`<span class="tag grade">${esc((en() && item.en.tagList[k]) || tag)}</span>`));
  if (item.type && !/アニメ|他教科/.test(item.type)) t.push(`<span class="tag plain">${esc(typeName(item))}</span>`);
  if (item.isExam) {
    if (item.university && !hideUni && !item.tagList.includes(item.university)) t.push(`<span class="tag exam">${esc(tx(item, "university"))}</span>`);
    if (item.year && !item.tagList.includes(item.year + "年") && !item.tagList.includes(item.year)) t.push(`<span class="tag exam">${esc(yearName(item.year))}</span>`);
  }
  return t.join("");
}

// 「リンク」の表示名（英語表示で リンク_en があればそちら）
function linksOf(item) {
  const list = en() && item.en.linkList.length ? item.en.linkList : item.linkList;
  return list.map((l) => ({ url: l.url, label: l.label || L(`リンク${l.n}`, `Link ${l.n}`) }));
}

// 英単語ゲーム（どの級も）を全クリした印（ゲームの記録 localStorage「eiken-<級>-v1」の clear を読む。この端末で全クリしたときだけ出る）
function allClearOf(item) {
  const hit = item.linkList.map((l) => /eiken-([a-z0-9]+)-quiz\.html/.exec(l.url)).find(Boolean);
  if (!hit) return null;
  try {
    const cl = (JSON.parse(localStorage.getItem("eiken-" + hit[1] + "-v1") || "null") || {}).clear || {};
    const modes = [["w", "意味", "Meaning"], ["wc", "空所", "Blank"]].filter((m) => cl[m[0]]);
    return modes.length ? modes : null;
  } catch (e) { return null; }
}
const ACL_CROWN = '<svg viewBox="0 0 64 56" aria-hidden="true"><path d="M6 46 2 14l16 13L32 4l14 23 16-13-4 32z" fill="#ffd23f" stroke="#8a5a00" stroke-width="3" stroke-linejoin="round"/><rect x="6" y="45" width="52" height="8" rx="2" fill="#ffd23f" stroke="#8a5a00" stroke-width="3"/><circle cx="32" cy="34" r="5" fill="#e0457b"/></svg>';

// 「その他」の英語・大学の物理は、カードにも詳細画面にも小さい説明文を出さない（光さん 2026-12-11, 2026-12-16）
// 2026-12-21：すべてのカードと詳細画面で説明文を出さない（光さん「非表示にするだけでデータは残しておいて」）。
// シートの「説明」「説明_en」は消していない。また出したくなったら HIDE_ALL_DESC を false にする
function noDescOf(item) {
  const HIDE_ALL_DESC = true;
  return HIDE_ALL_DESC || (item.isOther && ["英語", "大学の物理"].some((c) => item.category === c || item.tagList.includes(c)));
}
function card(item, hideUni) {
  // 大学の物理の英語・日本語のある行は大学の物理の切りかえで、それ以外は今の表示の言語で（大学の物理のページの中でも Ex 1 はサイトの言語）
  const want = langOfItem(item);
  if (want !== (forceLang || lang)) return withLang(want, () => card(item, hideUni));
  let media;
  const ac = allClearOf(item);
  const noDesc = noDescOf(item);
  if (item.videoId) {
    media = `<img class="thumb" loading="lazy" alt="" onerror="this.style.visibility='hidden'" src="https://i.ytimg.com/vi/${item.videoId}/hqdefault.jpg"><span class="play">${PLAY}</span>`;
  } else if (item.image) {
    media = `<img class="thumb" loading="lazy" alt="" src="${esc(imageUrl(tx(item, "image")))}">`;
  } else {
    media = `<span class="placeholder">${ICONS[fieldLook(item.category, fieldOfItem(item))] || ICONS[item.category] || ICONS.other}</span>`;
  }
  if (item.linkList.length) {
    media += `<span class="badge">${linksOf(item).map((l) => esc(l.label)).join(" / ")}</span>`;
  }
  if (ac) {
    media += `<span class="acl-badge">${ACL_CROWN}<span><b>ALL CLEAR!!</b><small>${ac.map((m) => `${L(m[1], m[2])} ✓`).join("　")}</small></span><i class="acl-shine" aria-hidden="true"></i></span>`;
  }
  return `<button class="card${ac ? " allclear" : ""}" style="--c:${colorOf(item)}" data-item="${item.order}">
    <div class="thumb-wrap">${media}</div>
    <div class="card-body">
      <div class="tags">${tagsHtml(item, hideUni === true)}</div>
      <h3 class="card-title">${esc(tx(item, "title"))}</h3>
      ${noDesc ? "" : `<p class="card-desc">${esc(tx(item, "description"))}</p>`}
      ${item.updatedAt ? `<p class="card-time">${updatedText(item.updatedAt)}</p>` : ""}
    </div>
  </button>`;
}

function bindCards(root) {
  root.querySelectorAll("[data-item]").forEach((el) => {
    el.onclick = () => openModal(data.items.find((i) => i.order === +el.dataset.item));
  });
  root.querySelectorAll("[data-href]").forEach((el) => {
    el.onclick = () => {
      const h = el.dataset.href.replace(/\/$/, "");
      if ("keep" in el.dataset && location.hash !== h) route.keep = true;
      location.hash = h;
    };
  });
}

// ---------- 動画ウィンドウ ----------
let modalStack = []; // 類題から別の問題に移ったとき、「もどる」で元の問題に戻るため
function openModal(item, from) {
  const want = langOfItem(item);
  if (want !== (forceLang || lang)) return withLang(want, () => openModal(item, from));
  if (from) modalStack.push(from); else if (from !== false) modalStack = [];
  let media = "";
  if (item.videoId) {
    media = `<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/${item.videoId}?autoplay=1&rel=0"
      title="${esc(tx(item, "title"))}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div>`;
  } else if (item.image && !item.linkList.length) {
    media = `<img class="modal-img" alt="" src="${esc(imageUrl(tx(item, "image")))}">`;
  }
  // ボタン：アニメーションを開く（リンク列）＋ 解答解説（「解答解説」列。空なら準備中）
  const newTab = (u) => (/^https?:|\.pdf(?:[?#]|$)/i.test(u) ? ' target="_blank" rel="noopener"' : "");
  let tiles = linksOf(item).map((l) => `
      <a class="choice" href="${esc(l.url)}"${newTab(l.url)}>
        <span class="choice-label">${esc(l.label)}</span><span class="choice-go">${L("開く", "Open")} →</span>
      </a>`).join("");
  if (item.isAnime) {
    tiles += item.solution
      ? `<a class="choice sol" href="${esc(item.solution)}"${newTab(item.solution)}>
        <span class="choice-label">${L("解答解説", "Solution")}</span><span class="choice-go">${L("見る", "View")} →</span></a>`
      : `<div class="choice sol off" aria-disabled="true">
        <span class="choice-label">${L("解答解説", "Solution")}</span><span class="choice-go">${L("準備中", "Coming soon")}</span></div>`;
  }
  // 類題（管理ページで選んだ問題。なければボタンを出さない）
  const sims = similarOf(item);
  if (sims.length) {
    tiles += `<button class="choice sim" type="button" data-sim-open aria-expanded="false" aria-controls="modal-sim">
        <span class="choice-label">${L("類題", "Similar problems")}</span><span class="choice-go">${L(`${sims.length}問`, `${sims.length}`)} <span class="sim-arrow">↓</span></span></button>`;
  }
  if (tiles) media += `<div class="choices${item.videoId ? " below" : ""}">${tiles}</div>`;
  if (sims.length) {
    media += `<div class="sim-list" id="modal-sim" hidden>
      <p class="sim-head">${L("同じ考え方で解ける問題です。押すとその問題に移ります。", "Problems solved with the same ideas. Tap one to go there.")}</p>
      ${sims.map((s) => `<button class="sim-item" type="button" style="--c:${colorOf(s)}" data-sim-go="${s.order}">
        <span class="sim-text"><span class="sim-meta">${esc(probLabel(s))}${s.category ? `<span class="sim-cat">${esc(catName(s.category))}</span>` : ""}</span>
        <span class="sim-title">${esc(tx(s, "title"))}</span></span><span class="sim-go">→</span></button>`).join("")}
    </div>`;
  }
  if (modalStack.length) {
    const prev = modalStack[modalStack.length - 1];
    media += `<button class="modal-back" type="button" data-sim-back title="${esc(tx(prev, "title"))}">← ${L("もどる", "Back")}</button>`;
  }
  $("modal-media").innerHTML = media;
  $("modal-tags").innerHTML = tagsHtml(item);
  document.querySelector(".modal-box").style.setProperty("--c", colorOf(item));
  $("modal-title").textContent = tx(item, "title");
  $("modal").dataset.title = item.title;
  $("modal-desc").textContent = [noDescOf(item) ? "" : tx(item, "description"), item.updatedAt ? updatedText(item.updatedAt) : ""].filter(Boolean).join("\n\n");
  const links = [];
  if (item.pdf) links.push(`<a class="btn" href="${esc(item.pdf)}" target="_blank" rel="noopener">${item.isOther ? L("PDFを開く", "Open PDF") : L("問題・解答（PDF）を開く", "Open problem & solution (PDF)")}</a>`);
  if (item.image && item.videoId) links.push(`<a class="btn ghost" href="${esc(item.image)}" target="_blank" rel="noopener">${L("画像を開く", "Open image")}</a>`);
  if (item.videoId) links.push(`<a class="btn ghost" href="https://www.youtube.com/watch?v=${item.videoId}" target="_blank" rel="noopener">${L("YouTubeで見る", "Watch on YouTube")}</a>`);
  $("modal-links").innerHTML = links.join("");
  $("modal").hidden = false;
  document.querySelector(".modal-box").scrollTop = 0;
  document.body.style.overflow = "hidden";
}
$("modal-media").addEventListener("click", (e) => {
  const open = e.target.closest("[data-sim-open]"), go = e.target.closest("[data-sim-go]"), back = e.target.closest("[data-sim-back]");
  if (open) {
    const list = $("modal-sim");
    list.hidden = !list.hidden;
    open.setAttribute("aria-expanded", String(!list.hidden));
    open.querySelector(".sim-arrow").textContent = list.hidden ? "↓" : "↑";
    if (!list.hidden) list.scrollIntoView({ behavior: "smooth", block: "nearest" });
  } else if (go) {
    const cur = data.items.find((i) => i.title === $("modal").dataset.title);
    const next = data.items.find((i) => i.order === +go.dataset.simGo);
    if (next) openModal(next, cur || false);
  } else if (back && modalStack.length) {
    openModal(modalStack.pop(), false);
  }
});

function closeModal() {
  modalStack = [];
  $("modal").hidden = true;
  $("modal-media").innerHTML = ""; // 動画を止める
  document.body.style.overflow = "";
}
document.querySelectorAll("[data-close]").forEach((el) => el.addEventListener("click", closeModal));
document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !$("modal").hidden) closeModal(); });

// ---------- 更新日時 ----------
// 「2026/11/22 17:53:00」「2026-11-22 17:53」「2026年11月22日 17時53分」などを読む
function parseDate(text) {
  const m = String(text || "").match(/(\d{4})\D(\d{1,2})\D(\d{1,2})\D*(?:(\d{1,2})\D(\d{1,2}))?/);
  if (!m) return null;
  const d = new Date(+m[1], m[2] - 1, +m[3], +(m[4] || 0), +(m[5] || 0));
  return isNaN(d) ? null : d;
}

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
function formatDay(d) {
  return L(`${d.getFullYear()}年${d.getMonth() + 1}月${d.getDate()}日`, `${MONTHS[d.getMonth()]} ${d.getDate()}, ${d.getFullYear()}`);
}
function formatTime(d) {
  const p = (n) => String(n).padStart(2, "0");
  return `${p(d.getHours())}:${p(d.getMinutes())}`;
}
const formatDate = (d) => `${formatDay(d)} ${formatTime(d)}`;
const updatedText = (d) => L(`${formatDate(d)} 更新`, `Updated ${formatDate(d)}`);

// サイト全体の最終更新：スプレッドシートの更新日時と、GitHubに最後に反映した時刻の新しいほう
function lastUpdated() {
  const times = data.items.map((i) => i.updatedAt).filter(Boolean);
  if (data.commitTime) times.push(data.commitTime);
  for (const e of data.changelog) times.push(e.date);
  return times.length ? new Date(Math.max(...times)) : null;
}

const lastText = (d) => L(`最終更新：${formatDate(d)}`, `Last updated: ${formatDate(d)}`);

function lastUpdatedHtml() {
  const d = lastUpdated();
  return `<a class="last-updated" href="#updates" id="last-updated" ${d ? "" : "hidden"}>${d ? lastText(d) : ""}</a>`;
}

function showLastUpdated() {
  const d = lastUpdated();
  const text = d ? lastText(d) : "";
  const el = $("last-updated");
  if (el && d) { el.hidden = false; el.textContent = text; }
  $("footer-updated").textContent = text;
}

async function loadCommitTime() {
  const m = location.hostname.match(/^([\w-]+)\.github\.io$/);
  if (!m) return;
  const repo = location.pathname.split("/")[1] || `${m[1]}.github.io`;
  try {
    const res = await fetch(`https://api.github.com/repos/${m[1]}/${repo}/commits?per_page=1`);
    if (!res.ok) return;
    const [c] = await res.json();
    data.commitTime = new Date(c.commit.committer.date);
    showLastUpdated();
  } catch (e) { /* 取れなくても表示しないだけ */ }
}

// ---------- 更新内容 ----------
// changelog.csv（日時,内容,リンク）＋ スプレッドシートで「更新日時」が入っている記事
async function loadChangelog() {
  try {
    const res = await fetch("changelog.csv", { cache: "no-store" });
    if (!res.ok) return;
    const rows = parseCSV(await res.text()).slice(1);
    // 4列目「内容_en」があれば英語表示で使う。5列目「非表示」に何か入っている行は更新内容に出さない
    data.changelog = rows.map((r) => ({ date: parseDate(r[0]), text: (r[1] || "").trim(), href: (r[2] || "").trim(), textEn: (r[3] || "").trim(), hidden: !!(r[4] || "").trim() }))
      .filter((e) => e.date && e.text);
    if (location.hash.startsWith("#updates")) route();
    showLastUpdated();
  } catch (e) { /* なくても動く */ }
}

function updateEntries() {
  const list = data.changelog.filter((e) => !e.hidden).map((e) => ({ ...e, kind: "site" }));
  // 更新履歴に書かれていない記事は、更新日時から自動で載せる
  for (const i of data.items) {
    if (!i.updatedAt || list.some((e) => e.text.includes(i.title))) continue;
    const where = i.isOther ? `その他（${subjectOf(i)}）` : i.isAnime ? i.category || "アニメーション集" : "過去問研究";
    const whereEn = i.isOther ? `Other (${CATEGORY_EN[subjectOf(i)] || i.en.category || subjectOf(i)})` : i.isAnime ? (i.category ? catName(i.category) : "Animations") : "Past Exams";
    list.push({ date: i.updatedAt, text: `${where}の「${i.title}」を追加・更新しました。`,
      textEn: `Added or updated "${i.en.title || i.title}" in ${whereEn}.`, item: i.order, kind: "item" });
  }
  return dailyExamEntries(compactExamEntries(list)).sort((a, b) => b.date - a.date);
}

// 過去問の追加は「京都大学 2020年（第1〜3問）を追加しました。」のように、同じ日・同じ大学・同じ年度をまとめて1行にする
// （changelog.csv には今までどおり大問ごとに1行ずつ書いてよい。表示のときにまとめる）
const EXAM_LOG_JA = /」（((?:[^「」（）]|（旧 [^）]*）)+?) (\d{4})年(?: ([^\s「」（）]+学部))?(?: (前期|後期|追試))?(?: 第(\d+)問)?）を追加しました。$/;
const EXAM_LOG_EN = /\(([^()]+?) (\d{4})(?:, ([^,()]+?))?(?:, Question (\d+))?\) to [^()]+\.$/;
// 学部で分ける大学（config.js の examTable.groups）：問題のタグに学部名があれば、その学部
function examFacOf(i) {
  const g = i && ((CONFIG.examTable || {}).groups || {})[i.university];
  const f = g && g.find((x) => i.tagList.includes(x[0]));
  return f ? { fac: f[0], facEn: f[1] || f[0] } : { fac: "", facEn: "" };
}
function facNameEn(uni, fac) {
  const f = (((CONFIG.examTable || {}).groups || {})[uni] || []).find((x) => x[0] === fac);
  return (f && f[1]) || fac;
}
function examLogInfo(e) {
  if (e.kind === "item") {
    const i = data.items.find((x) => x.order === e.item);
    // 物理の過去問と、ほかの教科（英語など）の過去問（シートに「大学」がある行）をまとめる
    if (!i || !(i.isExam || i.isOther) || !i.university || !i.year) return null;
    const qt = i.tagList.find((t) => /^第\s*\d+\s*問$/.test(t));
    return { subj: i.isOther ? subjectOf(i) : "", part: i.tagList.includes("リーディング") ? "リーディング" : i.tagList.includes("リスニング") ? "リスニング" : "", uni: i.university, uniEn: uniNameEn(i.university), year: i.year, stage: i.tagList.includes("後期") ? "後期" : i.tagList.includes("追試") ? "追試" : "",
      stageEn: i.tagList.includes("後期") ? "second-round exam" : i.tagList.includes("追試") ? "make-up exam" : "", q: qt ? +qt.replace(/\D/g, "") : null, item: i , ...examFacOf(i) };
  }
  const m = e.text.match(EXAM_LOG_JA);
  if (!m) return null;
  const me = (e.textEn || "").match(EXAM_LOG_EN);
  // 学部は「早稲田大学 理工学部 2008年」「早稲田大学 2008年 理工学部」のどちらの書き方でもよい
  const [, name, facBefore] = m[1].match(/^(.+?)(?: (\S+学部))?$/);
  const facText = m[3] || facBefore || "", stage = m[4] === "前期" ? "" : m[4];
  // 「小問集合」のように同じ題名がいくつもあるので、大学・年度・学部も合う問題を先に探す
  const same = data.items.filter((x) => x.title && e.text.includes(`「${x.title}」`));
  const sameExam = same.filter((x) => (x.university || "").startsWith(name) && String(x.year).startsWith(m[2]));
  const item = sameExam.find((x) => !facText || x.tagList.includes(facText)) || sameExam[0];
  // 「東京科学大学」→ シートの「東京科学大学（旧 東京工業大学）」のように、シートの大学名にそろえる
  const sheetUni = data.items.find((x) => x.university && x.university.startsWith(name + "（"));
  const uni = item ? item.university : sheetUni ? sheetUni.university : name;
  const late = stage || (item && item.tagList.includes("後期") ? "後期" : item && item.tagList.includes("追試") ? "追試" : "");
  return { uni, uniEn: me ? me[1] : uniNameEn(uni), year: m[2], stage: late, stageEn: late ? (stage && !facText && me && me[3] ? me[3].toLowerCase() : late === "追試" ? "make-up exam" : "second-round exam") : "",
    q: m[5] ? +m[5] : null, item, ...(facText ? { fac: facText, facEn: facNameEn(uni, facText) } : examFacOf(item)) };
}
function uniNameEn(name) {
  const it = data.items.find((i) => i.university === name && i.en.university);
  return (it && it.en.university) || name;
}
function qRange(nums, enMode) {
  const n = [...new Set(nums)].sort((a, b) => a - b);
  const run = n.length >= 3 && n[n.length - 1] - n[0] === n.length - 1;
  if (enMode) return (n.length === 1 ? "Question " : "Questions ") + (run ? `${n[0]}–${n[n.length - 1]}` : n.length === 2 ? `${n[0]} and ${n[1]}` : n.join(", "));
  return "第" + (run ? `${n[0]}〜${n[n.length - 1]}` : n.join("・")) + "問";
}
function compactExamEntries(list) {
  const out = [], groups = new Map();
  for (const e of list) {
    const info = examLogInfo(e);
    if (!info) { out.push(e); continue; }
    const key = [formatDay(e.date), info.subj || "", info.uni, info.fac || "", info.year, info.stage].join("|");
    if (!groups.has(key)) groups.set(key, { date: e.date, infos: [] });
    const g = groups.get(key);
    if (e.date > g.date) g.date = e.date;
    g.infos.push(info);
  }
  for (const g of groups.values()) {
    const f = g.infos[0], nums = g.infos.map((x) => x.q).filter((q) => q != null);
    const n = g.infos.length;
    const qJa = nums.length === n ? `（${qRange(nums)}）` : n > 1 ? `（${n}問）` : "";
    const qEn = nums.length === n ? ` (${qRange(nums, true)})` : n > 1 ? ` (${n} problems)` : "";
    const withItem = g.infos.find((x) => x.item);
    const uni = f.uni, year = withItem ? withItem.item.year : f.year;
    const uniEn = withItem && withItem.item.en.university ? withItem.item.en.university : f.uniEn;
    // ほかの教科は短く：「2021年 共通テスト リーディングを追加しました。」
    const part = f.subj ? f.part || f.subj : "", partEn = { "リーディング": "Reading", "リスニング": "Listening" }[part] || CATEGORY_EN[part] || part;
    if (f.subj) { out.push({ date: g.date, kind: "site", text: `${f.year}年 ${uni} ${part}を追加しました。`, textEn: `Added ${uniEn} ${f.year} ${partEn}.`,
      href: `#past/${encodeURIComponent(f.subj)}/${encodeURIComponent(uni)}/${encodeURIComponent(year)}` }); continue; }
    out.push({ date: g.date, kind: "site", exam: { uni, uniEn, year, fac: f.fac || "", facEn: f.facEn || "", stage: f.stage || "", stageEn: f.stageEn || "" },
      text: `${uni}${f.fac ? " " + f.fac : ""} ${f.year}年${f.stage ? " " + f.stage : ""}${qJa}を追加しました。`,
      textEn: `Added ${uniEn}${f.facEn ? " (" + f.facEn + ")" : ""} ${f.year}${f.stageEn ? ", " + f.stageEn : ""}${qEn}.`,
      href: `#exams/${encodeURIComponent(uni)}/${encodeURIComponent(year)}` });
  }
  return out;
}

// 大学入試（共テ・センターも）は、1日ぶんを1枚にまとめる。押すと大学ごとの年度が開く
const openExamLogs = new Set(); // 開いているカードの日付（描き直しや「戻る」でも開いたままにする）
function dailyExamEntries(list) {
  const out = [], days = new Map();
  for (const e of list) {
    if (!e.exam) { out.push(e); continue; }
    const day = formatDay(e.date);
    if (!days.has(day)) days.set(day, { date: e.date, list: [] });
    const d = days.get(day);
    if (e.date > d.date) d.date = e.date;
    d.list.push(e);
  }
  const merge = Object.entries((CONFIG.examTable || {}).merge || {});
  for (const d of days.values()) {
    const unis = new Map();
    for (const e of d.list.sort((a, b) => b.date - a.date)) {
      const x = e.exam;
      if (!unis.has(x.uni)) unis.set(x.uni, { name: x.uni, nameEn: x.uniEn, years: new Map() });
      const ys = unis.get(x.uni).years;
      if (!ys.has(x.year)) ys.set(x.year, { year: x.year, href: e.href, parts: [] });
      ys.get(x.year).parts.push(x);
    }
    const groups = [...unis.values()].map((u) => ({ ...u, years: [...u.years.values()].sort((a, b) => (parseInt(b.year) || 0) - (parseInt(a.year) || 0)) }));
    const tests = merge.find(([, m]) => groups.some((u) => m.some((x) => x[0] === u.name)));
    const isTest = (u) => merge.some(([, m]) => m.some((x) => x[0] === u.name));
    const n = groups.filter((u) => !isTest(u)).length, y = groups.reduce((a, u) => a + u.years.length, 0);
    const yEn = `${y} year${y === 1 ? "" : "s"}`;
    const testEn = tests && (((CONFIG.examTable || {}).mergeEn || {})[tests[0]] || tests[0]);
    let text, textEn;
    if (groups.length === 1) {
      text = `${groups[0].name}の過去問を追加しました（${y}年度分）。`;
      textEn = `Added past exams from ${groups[0].nameEn} (${yEn}).`;
    } else if (!n) {
      text = `${tests[0]}の過去問を追加しました（${y}年度分）。`;
      textEn = `Added ${testEn} past exams (${yEn}).`;
    } else {
      text = `大学入試の過去問を追加しました（${tests ? tests[0] + "と" : ""}${n}大学・${y}年度分）。`;
      textEn = `Added university entrance exams (${tests ? testEn + " and " : ""}${n} ${n === 1 ? "university" : "universities"}, ${yEn}).`;
    }
    out.push({ date: d.date, kind: "exams", text, textEn, groups });
  }
  return out;
}
// 年度の文字：「2025年」「2013年 前期・後期」「2007年 理工学部・教育学部」
function examYearLabel(y, enMode) {
  const uniq = (a) => [...new Set(a)];
  const facs = uniq(y.parts.map((p) => (enMode ? p.facEn || p.fac : p.fac)).filter(Boolean));
  const stages = uniq(y.parts.map((p) => p.stage)).sort();
  const first = stages.includes("追試") ? ["本試", "main exam"] : ["前期", "first-round exam"];
  const names = stages.some(Boolean) ? stages.map((st) => (enMode ? (st ? y.parts.find((p) => p.stage === st).stageEn : first[1]) : st || first[0])) : [];
  return [enMode ? y.year : /^\d+$/.test(y.year) ? y.year + "年" : y.year, facs.join(enMode ? ", " : "・"), names.join(enMode ? ", " : "・")].filter(Boolean).join(" ");
}
function examLogCard(e) {
  const day = formatDay(e.date);
  return `<li><details class="log-exams" data-day="${esc(day)}"${openExamLogs.has(day) ? " open" : ""}>
    <summary class="log-link"><span class="log-time">${formatTime(e.date)}</span><span class="log-text">${esc(L(e.text, e.textEn))}</span><span class="log-go log-arrow" aria-hidden="true"></span></summary>
    <ul class="log-unis">${e.groups.map((u) => `<li><strong>${esc(L(u.name, u.nameEn))}</strong><span class="log-years">${
      u.years.map((y) => `<a href="${esc(y.href)}">${esc(examYearLabel(y, en()))}</a>`).join("")}</span></li>`).join("")}</ul>
  </details></li>`;
}
document.addEventListener("toggle", (ev) => {
  const d = ev.target;
  if (d.matches && d.matches("details.log-exams")) openExamLogs[d.open ? "add" : "delete"](d.dataset.day);
}, true);

function updatesPage() {
  const list = updateEntries();
  const days = [...new Set(list.map((e) => formatDay(e.date)))];
  const body = days.map((day) => `
    <div class="log-day">
      <h3 class="year-label">${esc(day)}</h3>
      <ul class="log">${list.filter((e) => formatDay(e.date) === day).map((e) => {
        const time = formatTime(e.date);
        const inner = `<span class="log-time">${time}</span><span class="log-text">${esc(L(e.text, e.textEn || e.text))}</span>`;
        if (e.kind === "exams") return examLogCard(e);
        if (e.item != null) return `<li><button class="log-link" data-item="${e.item}">${inner}<span class="log-go">${L("見る", "View")} →</span></button></li>`;
        if (e.href) return `<li><a class="log-link" href="${esc(e.href)}">${inner}<span class="log-go">${L("見る", "View")} →</span></a></li>`;
        return `<li><div class="log-link">${inner}</div></li>`;
      }).join("")}</ul>
    </div>`).join("");
  return pageHead("Updates", L(...NAV_TEXT.updates)) + `
  <section class="section"><div class="wrap">
    ${loadingOr(list.length ? body : `<p class="empty">${L("まだ更新履歴がありません。", "No updates yet.")}</p>`)}
  </div></section>`;
}

// ---------- リンク集 ----------
// 中身は config.js の links に書きます
// 教科タブ（物理・英語・数学・化学）。#links/英語 のように切りかえる。
// 教科ごとのページがある大学は config.js の各リンクに subjects: { "英語": "URL" } を書く。ない教科は url（全教科のページ）を開く。
function linksPage(subject, part) {
  const LINK_SUBJECTS = [["物理", "Physics"], ["英語", "English"], ["数学", "Math"], ["化学", "Chemistry"]];
  const sub = LINK_SUBJECTS.some(([j]) => j === subject) ? subject : "物理";
  const subTabs = `<div class="tabs link-subjects" role="tablist">${LINK_SUBJECTS.map(([j, e]) =>
    `<button class="tab" role="tab" aria-selected="${j === sub}" data-href="#links/${encodeURIComponent(j)}">${L(j, e)}</button>`).join("")}</div>`;
  const urlOf = (l) => (l.subjects && l.subjects[sub]) || l.url;
  // 教科だけのリンクがある教科は「便利サイト」「大学の過去問」の小タブで切りかえる（#links/英語/univ）
  const extra = (CONFIG.subjectLinks || {})[sub] || [];
  const univ = !extra.length || part === "univ";
  const base = "#links/" + encodeURIComponent(sub);
  const partTabs = extra.length ? `<div class="subtabs link-parts">${[["", "便利サイト", "Useful sites"], ["univ", "大学の過去問", "University exams"]].map(([k, ja, e]) =>
    `<button class="subtab" aria-pressed="${(k === "univ") === univ}" data-href="${k ? base + "/" + k : base}">${L(ja, e)}</button>`).join("")}</div>` : "";
  const groups = (univ ? CONFIG.links || [] : extra).map((g) => `
    <div class="log-day">
      <h3 class="year-label">${esc(L(g.group, g.groupEn || g.group))}</h3>
      <ul class="log">${(g.items || []).map((l) => `<li><a class="log-link" href="${esc(urlOf(l))}" target="_blank" rel="noopener">
        <span class="log-text"><strong class="link-name">${esc(L(l.name, l.nameEn || l.name))}${l.info ? `<span class="tag plain link-info">${L("入試情報", "Admission info")}</span>` : ""}</strong>${l.note ? `<span class="link-note">${esc(L(l.note, l.noteEn || l.note))}</span>` : ""}</span>
        <span class="log-go">${L("開く", "Open")} ↗</span></a></li>`).join("")}</ul>
    </div>`).join("");
  return pageHead("Links", L(...NAV_TEXT.links), "", null, null, subTabs) + `
  <section class="section"><div class="wrap">
    ${partTabs}
    ${univ ? `<p class="link-sub-note">${L(`いまは「${sub}」。教科ごとのページがない大学は、全教科のページを開きます。`, `Showing ${L(...LINK_SUBJECTS.find(([j]) => j === sub))}. Universities without a page for each subject open their all-subject page.`)}</p>` : ""}
    ${groups || `<p class="empty">${L("まだリンクがありません。", "No links yet.")}</p>`}
    <p class="link-foot">${L("※ 公開している年度や科目は大学によってちがいます。ページの場所が変わっていたら教えてください。なお、リンクが間違っている場合の責任は一切とれません。不安であれば必ず自分でしっかりと調べてください。",
      "Note: the years and subjects available differ by university. We cannot take any responsibility if a link is wrong. If you are unsure, please check for yourself.")}</p>
  </div></section>`;
}

// ---------- 日記 ----------
// 中身は Apps Script（スプレッドシートの「日記」シート）に保存。書く・直す・消すは「管理」から
function diaryEntries() {
  if (data.diary) return data.diary;
  try { const c = JSON.parse(localStorage.getItem(DIARY_KEY) || "null"); if (Array.isArray(c)) return c; } catch (e) {}
  return null;
}
async function fetchDiary() {
  const url = (CONFIG.questionUrl || "").trim();
  if (!url) return [];
  const res = await fetch(url + (url.includes("?") ? "&" : "?") + "diary=1", { cache: "no-store" });
  const j = await res.json();
  if (!Array.isArray(j.entries)) throw new Error("script");
  setComments(j.comments);
  return j.entries;
}
function setDiary(list) {
  data.diary = list;
  try { localStorage.setItem(DIARY_KEY, JSON.stringify(list)); } catch (e) {}
}
async function loadDiary() {
  // 前に見たときと中身が同じなら、書きかけのコメントを邪魔しないように描き直さない
  const before = JSON.stringify([diaryEntries(), diaryComments()]), hadError = !!data.diaryError;
  try { setDiary(await fetchDiary()); data.diaryError = false; }
  catch (e) { data.diaryError = true; }
  if (hadError !== data.diaryError || before !== JSON.stringify([diaryEntries(), diaryComments()]) || !diaryEntries()) renderDiary();
}
function diaryDate(d) {
  const m = String(d || "").match(/^(\d{4})-(\d{1,2})-(\d{1,2})/);
  if (!m) return String(d || "");
  if (en()) return new Date(+m[1], m[2] - 1, +m[3]).toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric", weekday: "short" });
  const wd = "日月火水木金土"[new Date(+m[1], m[2] - 1, +m[3]).getDay()];
  return `${+m[1]}年${+m[2]}月${+m[3]}日（${wd}）`;
}
// 本文：改行をそのまま出し、URLはリンクにする
function diaryText(text) {
  return esc(text).replace(/https?:\/\/[^\s<"']+/g, (u) => `<a href="${u}" target="_blank" rel="noopener">${u}</a>`);
}
// 日記の画像（Googleドライブに保存した画像のID → 表示用のURL）
function photoUrl(id, w) { return `https://drive.google.com/thumbnail?id=${id}&sz=w${w || 1600}`; }
function photoImg(id, w, cls) {
  // サムネイルが出ないときは別のURLでもう一度
  return `<img${cls ? ` class="${cls}"` : ""} loading="lazy" alt="" src="${photoUrl(id, w)}" referrerpolicy="no-referrer"
    onerror="if(!this.dataset.f){this.dataset.f=1;this.src='https://lh3.googleusercontent.com/d/${id}=w${w || 1600}'}">`;
}
function diaryImages(d) { return (d.images || []).filter((id) => /^[\w-]{10,}$/.test(id)); }
function diaryEntryHtml(d) {
  const title = L(d.title, d.titleEn || d.title), body = L(d.body, d.bodyEn || d.body), imgs = diaryImages(d);
  const open = diaryOpen.has(String(d.id));
  const head = `<button class="diary-head" type="button" data-diary-toggle aria-expanded="${open}">
      <span class="diary-meta"><time class="diary-date" datetime="${esc(d.date)}">${esc(diaryDate(d.date))}</time>${diaryCountHtml(d)}</span>
      <span class="diary-title">${esc(title || L("（タイトルなし）", "(No title)"))}</span>
    </button>`;
  if (!open) return `<article class="diary-entry closed" id="diary-${esc(d.id)}">${head}</article>`;
  return `<article class="diary-entry" id="diary-${esc(d.id)}">
      ${head}
      ${body ? `<div class="diary-body">${diaryText(body)}</div>` : ""}
      ${imgs.length ? `<div class="diary-imgs${imgs.length === 1 ? " one" : ""}">${imgs.map((id, i) =>
        `<button class="diary-img" type="button" data-photo="${i}" aria-label="${L("画像を大きく見る", "View larger")}">${photoImg(id, imgs.length === 1 ? 1600 : 800)}</button>`).join("")}</div>` : ""}
      ${commentsHtml(d)}
    </article>`;
}

// ---------- 日記のコメント ----------
// 書くのはだれでも（名前とコメント）。コメントには返信もつけられる（名前と返信）。消すのは「管理」から。
// 中身は Apps Script（「日記コメント」シート）に保存
// { 日記のID: [{ id, name, text, time, parent }, …] }。parent は返信のときだけ、もとのコメントのID
// Apps Script がまだ古いときは null（コメント欄を出さない）
function diaryComments() {
  if (data.diaryComments !== undefined) return data.diaryComments;
  try { const c = JSON.parse(localStorage.getItem(COMMENTS_KEY) || "null"); if (c && typeof c === "object" && !Array.isArray(c)) return c; } catch (e) {}
  return null;
}
function setComments(c) {
  data.diaryComments = c && typeof c === "object" && !Array.isArray(c) ? c : null;
  try {
    if (data.diaryComments) localStorage.setItem(COMMENTS_KEY, JSON.stringify(data.diaryComments));
    else localStorage.removeItem(COMMENTS_KEY);
  } catch (e) {}
}
function commentsOf(id) {
  const all = diaryComments(), list = all && all[id];
  return Array.isArray(list) ? list.filter((c) => c && c.id && typeof c.text === "string") : [];
}
// "2026/12/01 10:23" → 「2026年12月1日 10:23」
function commentTime(t) {
  const m = String(t || "").match(/^(\d{4})\/(\d{1,2})\/(\d{1,2})\s+(\d{1,2}):(\d{2})/);
  if (!m) return String(t || "");
  if (en()) return `${new Date(+m[1], m[2] - 1, +m[3]).toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric" })}, ${+m[4]}:${m[5]}`;
  return `${+m[1]}年${+m[2]}月${+m[3]}日 ${+m[4]}:${m[5]}`;
}
// 書きかけを覚えておく場所の名前（コメントは日記のID、返信は「日記のID::コメントのID」）
function draftKey(id, parent) { return parent ? `${id}::${parent}` : String(id); }
function commentMetaHtml(c) {
  return `<div class="dc-meta"><span class="dc-name">${esc(c.name || L("名前なし", "No name"))}</span><time class="dc-time">${esc(commentTime(c.time))}</time></div>
        <p class="dc-text">${esc(c.text)}</p>`;
}
// 書く欄（parent が空ならコメント、あれば そのコメントへの返信）
function commentFormHtml(id, parent, dr) {
  const uid = esc(parent ? `${id}-${parent}` : id), text = dr.text || "";
  let name = dr.name;
  if (name == null) { try { name = localStorage.getItem(COMMENT_NAME_KEY) || ""; } catch (e) { name = ""; } }
  return `<form class="dc-form${parent ? " reply" : ""}" data-comment-form data-parent="${esc(parent)}" novalidate>
        <div class="field"><label for="dc-name-${uid}">${L("名前", "Name")}<span class="opt">${L(`ニックネームでもOK・${COMMENT_NAME_MAX}文字まで`, `A nickname is fine. Up to ${COMMENT_NAME_MAX} characters`)}</span></label>
          <input id="dc-name-${uid}" name="name" maxlength="${COMMENT_NAME_MAX}" autocomplete="nickname" value="${esc(name)}"></div>
        <div class="field"><label for="dc-text-${uid}">${parent ? L("返信", "Reply") : L("コメント", "Comment")}<span class="opt dc-left">${[...text].length} / ${COMMENT_TEXT_MAX}</span></label>
          <textarea id="dc-text-${uid}" name="comment" maxlength="${COMMENT_TEXT_MAX}">${esc(text)}</textarea></div>
        <input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
        <p class="dc-note">${parent ? L("名前と返信は、このサイトを見られる人みんなに見えます。", "Your name and reply are visible to everyone who can view this site.")
          : L("名前とコメントは、このサイトを見られる人みんなに見えます。連絡先など、知られたくないことは書かないでください。",
            "Your name and comment are visible to everyone who can view this site. Do not write anything private.")}</p>
        <div class="dc-result" aria-live="polite"></div>
        <div class="dc-btns"><button class="btn small" type="submit">${parent ? L("返信を送る", "Post reply") : L("コメントを送る", "Post comment")}</button>
          <button class="btn ghost small" type="button" data-comment-cancel>${L("やめる", "Cancel")}</button></div>
      </form>`;
}
// 日記の見出しに出すコメント数（吹き出しマーク＋数字）
function diaryCountHtml(d) {
  if (!diaryComments()) return "";
  const n = commentsOf(d.id).length;
  return `<span class="diary-ccount${n ? "" : " zero"}" aria-label="${L(`コメント${n}件`, `${n} comments`)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3h11A2.5 2.5 0 0 1 20 5.5v8a2.5 2.5 0 0 1-2.5 2.5H10l-4.5 4v-4h0A1.5 1.5 0 0 1 4 14.5z"/></svg>${n}</span>`;
}
function commentsHtml(d) {
  if (!diaryComments()) return "";
  const list = commentsOf(d.id), dr = commentDraft[draftKey(d.id)] || {};
  const ids = list.map((c) => String(c.id)), kids = {};
  // 返信先が見つからない返信は、ふつうのコメントとして出す
  const up = (c) => (c.parent && String(c.parent) !== String(c.id) && ids.includes(String(c.parent)) ? String(c.parent) : "");
  list.forEach((c) => (kids[up(c)] = kids[up(c)] || []).push(c));
  const seen = new Set();
  // コメント1つと、その下の返信（返信への返信も）。深さ depth は字下げの段数
  const node = (c, depth) => {
    seen.add(String(c.id));
    const rd = commentDraft[draftKey(d.id, c.id)] || {}, sub = (kids[String(c.id)] || []).filter((x) => !seen.has(String(x.id)));
    return `<li class="${depth ? "dc-reply" : "dc-item"}" data-cid="${esc(c.id)}">
        ${commentMetaHtml(c)}
        ${rd.done ? `<p class="notice ok dc-done">${L("返信を送りました。", "Your reply was posted.")}</p>` : ""}
        ${rd.open ? commentFormHtml(d.id, String(c.id), rd) : `<button class="dc-reply-btn" type="button" data-reply-open>${L("返信する", "Reply")}</button>`}
        ${sub.length ? `<ul class="dc-replies${depth >= 2 ? " deep" : ""}">${sub.map((x) => node(x, depth + 1)).join("")}</ul>` : ""}</li>`;
  };
  const tops = kids[""] || [];
  return `<section class="diary-comments" data-comments="${esc(d.id)}">
      <h3 class="dc-head">${L("コメント", "Comments")}${list.length ? `<span class="dc-count">${list.length}</span>` : ""}</h3>
      ${tops.length ? `<ul class="dc-list">${tops.map((c) => node(c, 0)).join("")}</ul>` : ""}
      ${dr.done ? `<p class="notice ok dc-done">${L("コメントを送りました。ありがとうございます。", "Your comment was posted. Thank you!")}</p>` : ""}
      ${dr.open ? commentFormHtml(d.id, "", dr) : `<button class="btn ghost small dc-open" type="button" data-comment-open>${list.length || dr.done ? L("コメントを書く", "Write a comment") : L("最初のコメントを書く", "Be the first to comment")}</button>`}
    </section>`;
}
// 日記1つぶんのコメント欄だけを描き直す（focus：カーソルを置く欄。コメントなら ""、返信ならコメントのID）
function renderComments(id, focus) {
  const sel = `#view [data-comments="${CSS.escape(id)}"]`, sec = document.querySelector(sel);
  const d = (diaryEntries() || []).find((x) => String(x.id) === String(id));
  if (!sec || !d) return;
  sec.outerHTML = commentsHtml(d);
  const cnt = document.querySelector(`#view #diary-${CSS.escape(id)} .diary-ccount`);
  if (cnt) cnt.outerHTML = diaryCountHtml(d);
  if (focus != null) {
    const form = document.querySelector(`${sel} .dc-form[data-parent="${CSS.escape(focus)}"]`);
    if (form) (form.elements.name.value ? form.elements.comment : form.elements.name).focus();
  }
}
function commentError(r) {
  return r.error === "empty" ? L("名前とコメントを書いてください。", "Please write your name and a comment.")
    : r.error === "noparent" ? L("返信先のコメントが見つかりませんでした（消されたのかもしれません）。ページを読みこみ直してください。", "The comment you are replying to was not found. Please reload the page.")
    : r.error === "nodiary" ? L("この日記が見つかりませんでした。ページを読みこみ直してから、もう一度お試しください。", "This entry was not found. Please reload the page and try again.")
    : r.error === "full" ? L("この日記のコメントはいっぱいになりました。", "This entry cannot take any more comments.")
    : r.error === "busy" ? L("いまコメントが集中しています。少し時間をおいてから、もう一度お試しください。", "Too many comments right now. Please try again in a little while.")
    : r.error === "name" ? L("その名前は使えません。", "That name can't be used.")
    : r.error === "ng" ? L("使えない言葉が入っています。", "Your comment contains words that can't be used.")
    : L("送れませんでした。時間をおいてもう一度お試しください。", "Could not post. Please try again later.");
}
async function sendComment(form) {
  const id = form.closest("[data-comments]").dataset.comments, parent = form.dataset.parent || "", btn = form.querySelector('[type="submit"]');
  const name = form.elements.name.value.trim(), text = form.elements.comment.value.trim();
  const say = (msg) => { form.querySelector(".dc-result").innerHTML = msg ? `<p class="notice ng">${msg}</p>` : ""; };
  if (btn.disabled) return;
  if (!name) { say(L("名前を書いてください。", "Please write your name.")); return form.elements.name.focus(); }
  if (!text) { say(parent ? L("返信を書いてください。", "Please write a reply.") : L("コメントを書いてください。", "Please write a comment.")); return form.elements.comment.focus(); }
  let last = 0;
  try { last = +localStorage.getItem(COMMENT_SENT_KEY) || 0; } catch (e) {}
  const wait = Math.ceil((last + COMMENT_WAIT_SEC * 1000 - Date.now()) / 1000);
  if (wait > 0 && wait <= COMMENT_WAIT_SEC) return say(L(`続けて送ることはできません。あと${wait}秒ほど待ってから、もう一度押してください。`, `Please wait about ${wait} more second${wait > 1 ? "s" : ""} before posting again.`));
  say("");
  const old = btn.textContent;
  btn.disabled = true; btn.textContent = L("送信中…", "Posting…");
  let res;
  let adminPw = "";
  try { adminPw = sessionStorage.getItem(ADMIN_KEY) || ""; } catch (e) {}
  try { res = await adminCall({ _action: "commentAdd", _diary: id, _parent: parent, _name: name, _comment: text, website: form.elements.website.value, ...(adminPw ? { _password: adminPw } : {}) }); }
  catch (e) { res = { ok: false }; }
  if (res.ok) {
    try { localStorage.setItem(COMMENT_NAME_KEY, name); localStorage.setItem(COMMENT_SENT_KEY, String(Date.now())); } catch (e) {}
    if (res.comments) setComments(res.comments);
    commentDraft[draftKey(id, parent)] = { done: true };
    renderComments(id);
  } else {
    btn.disabled = false; btn.textContent = old;
    say(commentError(res));
    if (res.error === "noparent" && res.comments) setComments(res.comments);
  }
}
document.addEventListener("click", (e) => {
  const t = e.target.closest("[data-comment-open],[data-reply-open],[data-comment-cancel]");
  if (!t || !t.closest("#view")) return;
  const id = t.closest("[data-comments]").dataset.comments;
  if (t.dataset.commentCancel != null) { commentDraft[draftKey(id, t.closest(".dc-form").dataset.parent)] = {}; return renderComments(id); }
  const parent = t.dataset.replyOpen != null ? t.closest("[data-cid]").dataset.cid : "", key = draftKey(id, parent);
  commentDraft[key] = { ...commentDraft[key], open: true, done: false };
  renderComments(id, parent);
});
document.addEventListener("input", (e) => {
  const form = e.target.closest && e.target.closest(".dc-form");
  if (!form) return;
  const id = form.closest("[data-comments]").dataset.comments;
  commentDraft[draftKey(id, form.dataset.parent)] = { open: true, name: form.elements.name.value, text: form.elements.comment.value };
  form.querySelector(".dc-left").textContent = `${[...form.elements.comment.value].length} / ${COMMENT_TEXT_MAX}`;
});
document.addEventListener("submit", (e) => {
  const form = e.target.closest && e.target.closest(".dc-form");
  if (!form) return;
  e.preventDefault();
  sendComment(form);
});
function diaryListHtml() {
  const list = diaryEntries();
  if (!list) return data.diaryError ? `<p class="notice ng">${L("日記を読み込めませんでした。時間をおいてもう一度お試しください。", "Could not load the diary. Please try again later.")}</p>`
    : `<p class="status">${L("読み込み中…", "Loading…")}</p>`;
  if (!list.length) return `<p class="empty">${L("まだ日記がありません。", "No diary entries yet.")}</p>`;
  const sel = diaryCal.sel;
  if (sel) {
    const day = list.filter((d) => d.date === sel);
    return `<div class="diary-filter"><span>${L(`${esc(diaryDate(sel))}の日記`, `Entries on ${esc(diaryDate(sel))}`)}</span>
      <button class="btn ghost small" type="button" data-cal-all>${L("すべての日記を見る", "Show all entries")}</button></div>
      <div class="diary-list">${day.length ? day.map(diaryEntryHtml).join("") : `<p class="empty">${L("この日の日記はありません。", "No entries on this day.")}</p>`}</div>`;
  }
  return `<div class="diary-list">${list.map(diaryEntryHtml).join("")}</div>`;
}

// カレンダー：日記のある日に印。押すとその日の日記だけを表示（diaryCal はファイルの最初のほうにあります）
function isoOf(y, m, d) { return `${y}-${String(m + 1).padStart(2, "0")}-${String(d).padStart(2, "0")}`; }
function diaryCalHtml() {
  const list = diaryEntries() || [];
  const count = {};
  list.forEach((d) => { count[d.date] = (count[d.date] || 0) + 1; });
  const { y, m, sel } = diaryCal;
  const first = new Date(y, m, 1).getDay(), days = new Date(y, m + 1, 0).getDate(), today = todayIso();
  const week = en() ? ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"] : [..."日月火水木金土"];
  let cells = week.map((w, i) => `<span class="cal-wd${i === 0 ? " sun" : i === 6 ? " sat" : ""}">${w}</span>`).join("");
  for (let i = 0; i < first; i++) cells += `<span></span>`;
  for (let d = 1; d <= days; d++) {
    const iso = isoOf(y, m, d), n = count[iso] || 0, wd = (first + d - 1) % 7;
    const cls = ["cal-day", n ? "has" : "", iso === today ? "today" : "", iso === sel ? "sel" : "", wd === 0 ? "sun" : wd === 6 ? "sat" : ""].filter(Boolean).join(" ");
    cells += n ? `<button type="button" class="${cls}" data-day="${iso}" aria-pressed="${iso === sel}" title="${L(`日記 ${n}件`, `${n} entr${n > 1 ? "ies" : "y"}`)}">${d}</button>`
      : `<span class="${cls}">${d}</span>`;
  }
  const label = en() ? new Date(y, m, 1).toLocaleDateString("en-US", { year: "numeric", month: "long" }) : `${y}年${m + 1}月`;
  return `<div class="cal-head">
      <button type="button" class="cal-nav" data-cal-move="-1" aria-label="${L("前の月", "Previous month")}">‹</button>
      <span class="cal-title">${label}</span>
      <button type="button" class="cal-nav" data-cal-move="1" aria-label="${L("次の月", "Next month")}">›</button>
    </div>
    <div class="cal-grid">${cells}</div>
    ${y !== new Date().getFullYear() || m !== new Date().getMonth() ? `<button type="button" class="cal-today" data-cal-today>${L("今月にもどる", "Back to this month")}</button>` : ""}`;
}
function renderDiary(scroll) {
  const cal = $("diary-cal"), box = $("diary-list");
  // コメントを書いている途中なら、描き直したあとも同じ欄にカーソルをもどす
  const a = document.activeElement, f = a && a.closest && a.closest(".dc-form");
  const keep = f && a.name ? { id: f.closest("[data-comments]").dataset.comments, parent: f.dataset.parent || "", name: a.name, s: a.selectionStart, e: a.selectionEnd } : null;
  if (cal) cal.innerHTML = diaryCalHtml();
  if (box) box.innerHTML = diaryListHtml();
  if (keep && box) {
    const el = box.querySelector(`[data-comments="${CSS.escape(keep.id)}"] .dc-form[data-parent="${CSS.escape(keep.parent)}"] [name="${keep.name}"]`);
    if (el) { el.focus({ preventScroll: true }); try { el.setSelectionRange(keep.s, keep.e); } catch (e) {} }
  }
  if (scroll && box && window.innerWidth < 860) box.scrollIntoView({ behavior: "smooth", block: "start" });
}
function diaryPage() {
  return pageHead("Diary", L(...NAV_TEXT.diary), "") + `
  <section class="section"><div class="wrap diary-layout">
    <aside class="diary-cal" id="diary-cal">${diaryCalHtml()}</aside>
    <div id="diary-list">${diaryListHtml()}</div>
  </div></section>`;
}
// カレンダーと画像のクリック（日記ページ）
document.addEventListener("click", (e) => {
  const t = e.target.closest("[data-day],[data-cal-move],[data-cal-today],[data-cal-all],[data-photo],[data-diary-toggle]");
  if (!t || !t.closest("#view")) return;
  if (t.dataset.diaryToggle != null) {
    const id = t.closest(".diary-entry").id.slice(6);
    diaryOpen.has(id) ? diaryOpen.delete(id) : diaryOpen.add(id);
    return renderDiary();
  }
  if (t.dataset.photo != null) {
    const entry = (diaryEntries() || []).find((d) => `diary-${d.id}` === t.closest(".diary-entry").id);
    if (entry) openPhotos(diaryImages(entry), +t.dataset.photo);
    return;
  }
  if (t.dataset.day) { diaryCal.sel = diaryCal.sel === t.dataset.day ? "" : t.dataset.day; return renderDiary(!!diaryCal.sel); }
  if (t.dataset.calMove) {
    const d = new Date(diaryCal.y, diaryCal.m + +t.dataset.calMove, 1);
    diaryCal.y = d.getFullYear(); diaryCal.m = d.getMonth();
  } else if (t.dataset.calToday != null) { diaryCal.y = new Date().getFullYear(); diaryCal.m = new Date().getMonth(); }
  else if (t.dataset.calAll != null) diaryCal.sel = "";
  renderDiary();
});

// 画像を大きく表示（← → で前後の画像、Esc で閉じる）
function openPhotos(ids, i) {
  let box = $("photo-view");
  if (!box) {
    box = document.createElement("div");
    box.id = "photo-view"; box.className = "photo-view"; box.hidden = true;
    box.innerHTML = `<button class="photo-close" type="button" data-pv="x">×</button>
      <button class="photo-nav prev" type="button" data-pv="-1">‹</button><div class="photo-stage"></div>
      <button class="photo-nav next" type="button" data-pv="1">›</button><span class="photo-count"></span>`;
    document.body.appendChild(box);
    box.addEventListener("click", (e) => {
      const b = e.target.closest("[data-pv]");
      if (b && b.dataset.pv !== "x") return box.show(box.i + +b.dataset.pv);
      if (b || !e.target.closest("img")) box.close();
    });
    document.addEventListener("keydown", (e) => {
      if (box.hidden) return;
      if (e.key === "Escape") box.close();
      if (e.key === "ArrowLeft") box.show(box.i - 1);
      if (e.key === "ArrowRight") box.show(box.i + 1);
    });
    box.show = (n) => {
      box.i = (n + box.ids.length) % box.ids.length;
      box.querySelector(".photo-stage").innerHTML = photoImg(box.ids[box.i], 2400);
      box.querySelector(".photo-count").textContent = box.ids.length > 1 ? `${box.i + 1} / ${box.ids.length}` : "";
    };
    box.close = () => { box.hidden = true; document.body.style.overflow = ""; };
  }
  box.querySelector(".photo-close").setAttribute("aria-label", L("閉じる", "Close"));
  box.ids = ids;
  box.classList.toggle("single", ids.length < 2);
  box.show(i);
  box.hidden = false;
  document.body.style.overflow = "hidden";
}

// ---------- 管理（今日の一言・パスワード画面の一言・日記・サイトのパスワード） ----------
// 管理パスワードは Apps Script 側で確かめます（このファイルには書きません）
// 返事が来ないときは時間切れにして、ボタンが「確認中…」のまま止まらないようにする
// （ログインは何度送っても同じなので、時間切れなら1回だけ自動でやり直す）
async function adminCall(params, ms) {
  const act = params._action;
  ms = ms || (act === "diaryImage" ? 90000 : act === "login" ? 15000 : 30000);
  const once = async () => {
    const ctrl = typeof AbortController === "function" ? new AbortController() : null;
    let timer;
    const late = new Promise((resolve) => { timer = setTimeout(() => { if (ctrl) ctrl.abort(); resolve({ ok: false, error: "timeout" }); }, ms); });
    const call = (async () => {
      let res;
      try { res = await fetch(CONFIG.questionUrl, { method: "POST", body: new URLSearchParams(params), cache: "no-store", signal: ctrl ? ctrl.signal : undefined }); }
      catch (e) { return { ok: false, error: ctrl && ctrl.signal.aborted ? "timeout" : "network" }; }
      const text = await res.text();
      try { return JSON.parse(text); } catch (e) { return { ok: false, error: "script" }; }
    })();
    try { return await Promise.race([call, late]); } catch (e) { return { ok: false, error: "network" }; } finally { clearTimeout(timer); }
  };
  let r = await once();
  if (act === "login" && (r.error === "timeout" || r.error === "network")) r = await once();
  return r;
}
async function sha256Hex(text) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return Array.from(new Uint8Array(buf), (b) => b.toString(16).padStart(2, "0")).join("");
}
// 選んだ画像を、長い辺が1600pxまでのJPEGにして小さくする（送る時間とドライブの容量を節約）
function shrinkImage(file) {
  return new Promise((resolve, reject) => {
    if (!/^image\//.test(file.type) && !/\.(jpe?g|png|gif|webp|heic|heif)$/i.test(file.name)) return reject(new Error("type"));
    const url = URL.createObjectURL(file), img = new Image();
    img.onload = () => {
      const k = Math.min(1, 1600 / Math.max(img.naturalWidth, img.naturalHeight));
      const c = document.createElement("canvas");
      c.width = Math.max(1, Math.round(img.naturalWidth * k)); c.height = Math.max(1, Math.round(img.naturalHeight * k));
      const g = c.getContext("2d");
      g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); // 透明な部分は白に
      g.drawImage(img, 0, 0, c.width, c.height);
      URL.revokeObjectURL(url);
      const dataUrl = c.toDataURL("image/jpeg", 0.85);
      resolve({ url: dataUrl, data: dataUrl.split(",")[1], type: "image/jpeg" });
    };
    img.onerror = () => { URL.revokeObjectURL(url); reject(new Error("decode")); };
    img.src = url;
  });
}
function todayIso() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}
function adminPage() {
  return pageHead("Admin", L(...NAV_TEXT.admin), "") + `
  <section class="section"><div class="wrap" id="admin-box"></div></section>`;
}
function bindAdmin() {
  const box = $("admin-box");
  let pw = "";
  try { pw = sessionStorage.getItem(ADMIN_KEY) || ""; } catch (e) {}
  const errText = (r) => r.error === "password" ? L("パスワードがちがいます。", "Wrong password.")
    : r.error === "locked" ? L(`あと${r.wait || 30}分お待ちください。`, `Please wait ${r.wait || 30} min.`)
    : r.error === "share" ? L("画像を公開できませんでした。Googleドライブの共有の設定を確かめてください。", "Could not share the image on Google Drive.")
    : r.error === "type" || r.error === "size" || r.error === "data" ? L("この画像は保存できませんでした（JPEG・PNG などで、15MBまで）。", "This image could not be saved.")
    : r.error === "notfound" ? L("シートでこの問題が見つかりませんでした。タイトルが変わっていないか確かめてください。", "This problem was not found in the sheet.")
    : r.error === "private" ? L("「自分にだけ」の質問なので公開できません。", "This question asked for a private reply.")
    : r.error === "noemail" ? L("メールアドレスがありません。", "No email address.")
    : r.error === "empty" ? L("回答を書いてください。", "Write an answer.")
    : r.error === "drive" ? L("Googleドライブを使う許可がまだのようです（使い方ガイドの「B7」の setupDiaryImages を見てください）。", "Google Drive is not authorized yet.")
    : r.error === "timeout" ? L("サーバーから返事が来ませんでした（時間切れ）。電波のよいところで、もう一度押してください。", "No response from the server (timed out). Please try again.")
    : r.error === "network" ? L("つながりませんでした。インターネットにつながっているか確かめて、もう一度押してください。", "Could not connect. Check your connection and try again.")
    : r.error === "script" || r.error === "action" ? L("Apps Script の更新がまだのようです（使い方ガイドの「B7. 管理ページ」を見てください）。", "The Apps Script has not been updated yet.")
    : L("うまくいきませんでした。時間をおいてもう一度お試しください。", "Something went wrong. Please try again later.");
  const show = (id, ok, msg) => { $(id).innerHTML = `<p class="notice ${ok ? "ok" : "ng"}">${msg}</p>`; };
  const failed = (id, r) => {
    show(id, false, errText(r));
    if (r.error === "password") { try { sessionStorage.removeItem(ADMIN_KEY); } catch (e) {} }
  };
  // ボタンを押している間は「…中」にする
  async function busy(btn, label, fn) {
    const old = btn.textContent;
    btn.disabled = true; btn.textContent = label;
    try { return await fn(); } catch (e) { return { ok: false }; } finally { btn.disabled = false; btn.textContent = old; }
  }

  function login() {
    box.innerHTML = `<div class="form admin-box">
      <div class="field"><label for="ad-pw">${L("管理パスワード", "Admin password")}</label><input id="ad-pw" type="password" autocomplete="current-password"></div>
      <div id="ad-result"></div>
      <div><button class="btn" id="ad-login" type="button">${L("ログイン", "Log in")}</button></div></div>`;
    const go = async () => {
      const v = $("ad-pw").value;
      if (!v) return;
      const r = await busy($("ad-login"), L("確認中…", "Checking…"), () => adminCall({ _action: "login", _password: v }));
      if (r.ok) { pw = v; try { sessionStorage.setItem(ADMIN_KEY, v); } catch (e) {} editor(r); return; }
      show("ad-result", false, errText(r));
    };
    $("ad-login").onclick = go;
    $("ad-pw").onkeydown = (e) => { if (e.key === "Enter") go(); };
    $("ad-pw").focus();
  }

  function editor(r) {
    const cw = typeof r.word === "string" ? r : currentWord();
    // パスワード画面の一言：Apps Script から → なければ gate.js が覚えているもの（config.js の gateWord）
    const gw = typeof r.gateWord === "string" ? { word: r.gateWord, wordEn: r.gateWordEn || "" }
      : window.SiteGate && window.SiteGate.word ? window.SiteGate.word() : { word: CONFIG.gateWord || "", wordEn: CONFIG.gateWordEn || "" };
    box.innerHTML = `
      <nav class="admin-jump">
        <a href="#ad-ask-sec" data-jump>${L("質問箱", "Questions")}</a>
        <a href="#ad-word-sec" data-jump>${L("今日の一言", "Today's note")}</a>
        <a href="#ad-gate-sec" data-jump>${L("パスワード画面の一言", "Password screen note")}</a>
        <a href="#ad-diary-sec" data-jump>${L("日記", "Diary")}</a>
        <a href="#ad-sim-sec" data-jump>${L("類題", "Similar problems")}</a>
        <a href="#ad-rank-sec" data-jump>${L("英検ランキング", "Eiken ranking")}</a>
        <a href="#ad-pass-sec" data-jump>${L("サイトのパスワード", "Site password")}</a>
        <button class="btn ghost" id="ad-logout" type="button">${L("ログアウト", "Log out")}</button>
      </nav>
      <div class="form admin-box admin-sec" id="ad-ask-sec">
        <h2 class="admin-h">${L("質問箱", "Questions")}</h2>
        <div id="ad-ask-result"></div>
        <div id="ad-ask"><p class="status">${L("読み込み中…", "Loading…")}</p></div>
      </div>
      <div class="form admin-box admin-sec" id="ad-word-sec">
        <h2 class="admin-h">${L("今日の一言", "Today's note")}</h2>
        <div class="field"><label for="ad-word">${L("今日の一言", "Today's note")}<span class="opt">${L("空にすると表示しません", "Leave empty to hide")}</span></label>
          <textarea id="ad-word" maxlength="200" style="min-height:90px">${esc(cw.word || "")}</textarea></div>
        <div class="field"><label for="ad-word-en">${L("英語表示のときの一言", "Note in English")}<span class="opt">${L("空なら日本語のまま", "Optional")}</span></label>
          <input id="ad-word-en" maxlength="200" value="${esc(cw.wordEn || "")}"></div>
        <div id="ad-result"></div>
        <div class="admin-btns"><button class="btn" id="ad-save" type="button">${L("保存する", "Save")}</button></div>
      </div>
      <div class="form admin-box admin-sec" id="ad-gate-sec">
        <h2 class="admin-h">${L("パスワード画面の一言", "Note on the password screen")}</h2>
        <div class="field"><label for="ad-gate">${L("一言", "Note")}<span class="opt">${L("空にすると表示しません・改行もそのまま出ます", "Leave empty to hide")}</span></label>
          <textarea id="ad-gate" maxlength="200" style="min-height:90px">${esc(gw.word || "")}</textarea></div>
        <div class="field"><label for="ad-gate-en">${L("英語表示のときの一言", "Note in English")}<span class="opt">${L("空なら日本語のまま", "Optional")}</span></label>
          <input id="ad-gate-en" maxlength="200" value="${esc(gw.wordEn || "")}"></div>
        <p class="admin-sub">${L("プレビュー", "Preview")}</p>
        <div id="ad-gate-preview"></div>
        <div id="ad-gate-result"></div>
        <div class="admin-btns"><button class="btn" id="ad-gate-save" type="button">${L("保存する", "Save")}</button></div>
      </div>
      <div class="form admin-box admin-sec" id="ad-diary-sec">
        <h2 class="admin-h">${L("日記", "Diary")}</h2>
        <div id="ad-diary-form"></div>
        <div id="ad-diary-result"></div>
        <div id="ad-diary-list"><p class="status">${L("読み込み中…", "Loading…")}</p></div>
        <div id="ad-comment-result"></div>
        <div id="ad-comment-list"></div>
      </div>
      <div class="form admin-box admin-sec" id="ad-sim-sec">
        <h2 class="admin-h">${L("類題", "Similar problems")}</h2>
        <div id="ad-sim"></div>
        <div id="ad-sim-result"></div>
      </div>
      <div class="form admin-box admin-sec" id="ad-rank-sec">
        <h2 class="admin-h">${L("英検ランキング", "Eiken ranking")}</h2>
        <div id="ad-rank-result"></div>
        <div id="ad-rank"><p class="status">${L("読み込み中…", "Loading…")}</p></div>
      </div>
      <div class="form admin-box admin-sec" id="ad-pass-sec">
        <h2 class="admin-h">${L("サイトを見るためのパスワード", "Password to view the site")}</h2>
        <div class="field"><label for="ad-pass1">${L("新しいパスワード", "New password")}<span class="opt">${L("4文字以上", "4+ characters")}</span></label><input id="ad-pass1" type="password" autocomplete="new-password"></div>
        <div class="field"><label for="ad-pass2">${L("もう一度（確認）", "Again (to confirm)")}</label><input id="ad-pass2" type="password" autocomplete="new-password"></div>
        <label class="admin-check"><input type="checkbox" id="ad-pass-show"> ${L("入力した文字を見る", "Show what I typed")}</label>
        <div id="ad-pass-result"></div>
        <div class="admin-btns"><button class="btn" id="ad-pass-save" type="button">${L("パスワードを変える", "Change password")}</button></div>
      </div>`;
    // 項目ごとに見出しをタップでたたむ（閉じた項目は端末に覚える）
    const FOLD_KEY = "physics-hp-admin-fold";
    let folded = [];
    try { folded = JSON.parse(localStorage.getItem(FOLD_KEY) || "[]"); } catch (e) {}
    const setFold = (sec, close) => {
      sec.classList.toggle("is-closed", close);
      sec.querySelector(".admin-h").setAttribute("aria-expanded", String(!close));
      folded = folded.filter((id) => id !== sec.id).concat(close ? [sec.id] : []);
      try { localStorage.setItem(FOLD_KEY, JSON.stringify(folded)); } catch (e) {}
    };
    box.querySelectorAll(".admin-sec").forEach((sec) => {
      const h = sec.querySelector(".admin-h");
      h.tabIndex = 0; h.setAttribute("role", "button");
      sec.classList.toggle("is-closed", folded.includes(sec.id));
      h.setAttribute("aria-expanded", String(!folded.includes(sec.id)));
      h.onclick = () => setFold(sec, !sec.classList.contains("is-closed"));
      h.onkeydown = (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); h.onclick(); } };
    });
    box.querySelectorAll("[data-jump]").forEach((a) => { a.onclick = (e) => { e.preventDefault(); const sec = $(a.getAttribute("href").slice(1)); if (sec.classList.contains("is-closed")) setFold(sec, false); sec.scrollIntoView({ behavior: "smooth" }); }; });
    $("ad-logout").onclick = () => { pw = ""; try { sessionStorage.removeItem(ADMIN_KEY); } catch (e) {} login(); };

    // 英検ランキング：名前を変える・消す（消した人はランキングに出なくなる）・もどす
    function rankAdmin(list) {
      const el = $("ad-rank");
      if (!list.length) { el.innerHTML = `<p class="status">${L("まだだれもいません。", "No one yet.")}</p>`; return; }
      el.innerHTML = `<ul class="admin-diary">${list.map((r) => `
        <li data-id="${esc(r.id)}" style="flex-wrap:wrap${r.hidden ? ";opacity:.55" : ""}"><span class="ad-d-info"><span class="ad-d-date">Lv.${Number(r.lv) || 1}${r.hidden ? " ・ " + L("消した人", "Removed") : ""}</span>${r.warn ? `<button class="btn ghost small" data-warn type="button" aria-label="${L("怪しい点", "Suspicious")}">⚠</button>` : ""}
          <input class="ad-rank-name" maxlength="10" value="${esc(r.n)}" aria-label="${L("名前", "Name")}" style="width:9em"></span>
          <span class="ad-d-btns"><button class="btn ghost small" data-rename type="button">${L("名前を変える", "Rename")}</button>
            <button class="btn ghost small${r.hidden ? "" : " danger"}" data-hide="${r.hidden ? 0 : 1}" type="button">${r.hidden ? L("もどす", "Restore") : L("消す", "Remove")}</button>
            ${r.poo ? `<span class="ad-d-date">💩 ${L("うんち刑", "Poo")}</span>` : `<button class="btn ghost small" data-poo type="button" aria-label="${L("うんち刑", "Poo")}">💩</button>`}</span>${r.w ? `
          <span class="ad-d-info" style="flex-basis:100%">💬 ${esc(r.w)} <button class="btn ghost small" data-wclear type="button">${L("ひとことを消す", "Delete message")}</button></span>` : ""}${r.warn ? `
          <span class="ad-d-info ad-warn" hidden style="flex-basis:100%">⚠ ${esc(r.warn)}</span>` : ""}</li>`).join("")}</ul>`;
      el.querySelectorAll("li").forEach((li) => {
        const id = li.dataset.id;
        li.querySelector("[data-rename]").onclick = async (e) => {
          const name = li.querySelector(".ad-rank-name").value.trim();
          if (!name) return show("ad-rank-result", false, L("名前を入れてください。", "Enter a name."));
          const res = await busy(e.target, L("保存中…", "Saving…"), () => adminCall({ _action: "rankRename", _password: pw, _id: id, _name: name }));
          if (res.ok) { show("ad-rank-result", true, L("名前を変えました。", "Renamed.")); rankAdmin(res.list || []); } else failed("ad-rank-result", res);
        };
        const wb = li.querySelector("[data-warn]");
        if (wb) wb.onclick = () => { const w = li.querySelector(".ad-warn"); w.hidden = !w.hidden; };
        const wc = li.querySelector("[data-wclear]");
        if (wc) wc.onclick = async (e) => {
          if (!confirm(L("この人のひとことを消しますか？", "Delete this message?"))) return;
          const res = await busy(e.target, L("保存中…", "Saving…"), () => adminCall({ _action: "rankWordClear", _password: pw, _id: id }));
          if (res.ok) { show("ad-rank-result", true, L("ひとことを消しました。", "Deleted.")); rankAdmin(res.list || []); } else failed("ad-rank-result", res);
        };
        const pb = li.querySelector("[data-poo]");
        if (pb) pb.onclick = async (e) => {
          if (!confirm(L("この人をうんち刑にしますか？", "Sentence this person to poo?"))) return;
          const res = await busy(e.target, "…", () => adminCall({ _action: "rankPoo", _password: pw, _id: id }));
          if (res.ok) { show("ad-rank-result", true, L("うんち刑にしました。", "Done.")); rankAdmin(res.list || []); } else failed("ad-rank-result", res);
        };
        li.querySelector("[data-hide]").onclick = async (e) => {
          const hide = e.target.dataset.hide;
          if (hide === "1" && !confirm(L("この人をランキングから消しますか？", "Remove this person from the ranking?"))) return;
          const res = await busy(e.target, L("保存中…", "Saving…"), () => adminCall({ _action: "rankHide", _password: pw, _id: id, _hide: hide }));
          if (res.ok) { show("ad-rank-result", true, hide === "1" ? L("消しました。", "Removed.") : L("もどしました。", "Restored.")); rankAdmin(res.list || []); } else failed("ad-rank-result", res);
        };
      });
    }
    adminCall({ _action: "rankList", _password: pw }).then((res) => {
      if (res && res.ok) rankAdmin(res.list || []);
      else $("ad-rank").innerHTML = `<p class="status">${L("読みこめませんでした（Apps Script を新しくすると使えます）。", "Could not load.")}</p>`;
    }).catch(() => { $("ad-rank").innerHTML = `<p class="status">${L("読みこめませんでした。", "Could not load.")}</p>`; });

    // 今日の一言
    $("ad-save").onclick = async () => {
      const word = $("ad-word").value.trim(), wordEn = $("ad-word-en").value.trim();
      const res = await busy($("ad-save"), L("保存中…", "Saving…"), () => adminCall({ _action: "setWord", _password: pw, _word: word, _wordEn: wordEn }));
      if (res.ok) {
        setTodayWord({ word, wordEn });
        show("ad-result", true, `${L("保存しました。トップページに反映されています。", "Saved. It now shows on the top page.")} <a href="#home">${L("トップを見る →", "View top page →")}</a>`);
      } else failed("ad-result", res);
    };

    // パスワード画面の一言（入力するたびにプレビューも変わる）
    const gateNow = () => ({ word: $("ad-gate").value.trim(), wordEn: $("ad-gate-en").value.trim() });
    const pv = window.SiteGate && window.SiteGate.preview ? window.SiteGate.preview($("ad-gate-preview"), gateNow()) : null;
    if (pv) $("ad-gate").oninput = $("ad-gate-en").oninput = () => pv.update(gateNow());
    $("ad-gate-save").onclick = async () => {
      const w = gateNow();
      const res = await busy($("ad-gate-save"), L("保存中…", "Saving…"), () => adminCall({ _action: "setGateWord", _password: pw, _word: w.word, _wordEn: w.wordEn }));
      if (res.ok) {
        if (window.SiteGate && window.SiteGate.setWord) window.SiteGate.setWord(w);
        show("ad-gate-result", true, w.word ? L("保存しました。次にパスワード画面が出たときに、この一言が表示されます。", "Saved. It will show on the password screen.")
          : L("保存しました。パスワード画面に一言は出なくなります。", "Saved. No note will show on the password screen."));
      } else failed("ad-gate-result", res);
    };

    // サイトのパスワード
    $("ad-pass-show").onchange = (e) => { $("ad-pass1").type = $("ad-pass2").type = e.target.checked ? "text" : "password"; };
    $("ad-pass-save").onclick = async () => {
      const a = $("ad-pass1").value, b = $("ad-pass2").value;
      if (a.length < 4) return show("ad-pass-result", false, L("4文字以上にしてください。", "Use at least 4 characters."));
      if (a !== b) return show("ad-pass-result", false, L("2つの欄のパスワードが同じではありません。", "The two passwords do not match."));
      if (a.trim() !== a) return show("ad-pass-result", false, L("最初と最後にスペースは入れられません。", "No spaces at the start or end."));
      const hash = await sha256Hex(a); // パスワードそのものは送らず、変換した値だけ送る
      const res = await busy($("ad-pass-save"), L("変更中…", "Changing…"), () => adminCall({ _action: "setSiteHash", _password: pw, _hash: hash }));
      if (res.ok) {
        if (window.SiteGate) window.SiteGate.remember(hash); // この端末はそのまま見られる
        $("ad-pass1").value = $("ad-pass2").value = "";
        show("ad-pass-result", true, L("サイトのパスワードを変えました。忘れないようにメモしておいてください。", "Site password changed. Make a note of it."));
      } else failed("ad-pass-result", res);
    };

    // 日記
    let entries = [];
    function diaryForm(d) {
      d = d || { id: "", date: todayIso(), title: "", body: "", titleEn: "", bodyEn: "", images: [] };
      // 画像：{ id }＝保存ずみ、{ data, type, url }＝これから送る画像
      let imgs = diaryImages(d).map((id) => ({ id }));
      $("ad-diary-form").innerHTML = `
        <p class="admin-mode">${d.id ? L("日記を直しています", "Editing an entry") : L("新しい日記を書く", "Write a new entry")}</p>
        <div class="field"><label for="ad-d-date">${L("日付", "Date")}</label><input id="ad-d-date" type="date" value="${esc(d.date)}"></div>
        <div class="field"><label for="ad-d-title">${L("タイトル", "Title")}<span class="opt">${L("なくてもOK", "Optional")}</span></label><input id="ad-d-title" maxlength="100" value="${esc(d.title)}"></div>
        <div class="field"><label for="ad-d-body">${L("本文", "Text")}</label><textarea id="ad-d-body" maxlength="20000" style="min-height:180px">${esc(d.body)}</textarea></div>
        <div class="field"><span class="ad-label">${L("画像", "Images")}<span class="opt">${L(`なくてもOK・${MAX_IMGS}枚まで`, `Optional, up to ${MAX_IMGS}`)}</span></span>
          <div class="ad-imgs" id="ad-d-imgs"></div>
          <label class="btn ghost small ad-img-add" id="ad-d-add"><input type="file" id="ad-d-file" accept="image/*" multiple hidden>＋ ${L("画像を追加", "Add images")}</label>
          <input type="file" id="ad-d-swap" accept="image/*" hidden></div>
        <details class="admin-en"${d.titleEn || d.bodyEn ? " open" : ""}><summary>${L("英語表示のとき（なくてもOK）", "English version (optional)")}</summary>
          <div class="field"><label for="ad-d-title-en">${L("タイトル（英語）", "Title (English)")}</label><input id="ad-d-title-en" maxlength="100" value="${esc(d.titleEn)}"></div>
          <div class="field"><label for="ad-d-body-en">${L("本文（英語）", "Text (English)")}</label><textarea id="ad-d-body-en" maxlength="20000" style="min-height:120px">${esc(d.bodyEn)}</textarea></div>
        </details>
        <div class="admin-btns"><button class="btn" id="ad-d-save" type="button">${d.id ? L("直した内容を保存", "Save changes") : L("日記を公開する", "Publish")}</button>
          ${d.id ? `<button class="btn ghost" id="ad-d-cancel" type="button">${L("やめる（新しく書く）", "Cancel")}</button>` : ""}</div>`;
      if (d.id) $("ad-d-cancel").onclick = () => { diaryForm(); $("ad-diary-result").innerHTML = ""; };

      // 画像の並び（← → で順番、「差しかえ」で入れかえ、「外す」で削除）
      let swapAt = -1;
      function drawImgs() {
        $("ad-d-imgs").innerHTML = imgs.map((im, i) => `<figure class="ad-img">
            ${im.id ? photoImg(im.id, 400) : `<img alt="" src="${im.url}">`}
            ${im.id ? "" : `<span class="ad-img-new">${L("未保存", "Not saved")}</span>`}
            <figcaption>
              <button type="button" class="ad-img-b" data-mv="-1" data-i="${i}" ${i ? "" : "disabled"} aria-label="${L("前へ", "Move left")}">←</button>
              <button type="button" class="ad-img-b" data-mv="1" data-i="${i}" ${i < imgs.length - 1 ? "" : "disabled"} aria-label="${L("後ろへ", "Move right")}">→</button>
              <button type="button" class="ad-img-b" data-swap="${i}">${L("差しかえ", "Replace")}</button>
              <button type="button" class="ad-img-b danger" data-rm="${i}">${L("外す", "Remove")}</button>
            </figcaption></figure>`).join("");
        $("ad-d-add").hidden = imgs.length >= MAX_IMGS;
      }
      $("ad-d-imgs").onclick = (e) => {
        const b = e.target.closest("button");
        if (!b) return;
        if (b.dataset.mv) { const i = +b.dataset.i, j = i + +b.dataset.mv; [imgs[i], imgs[j]] = [imgs[j], imgs[i]]; }
        else if (b.dataset.rm) imgs.splice(+b.dataset.rm, 1);
        else if (b.dataset.swap) { swapAt = +b.dataset.swap; $("ad-d-swap").value = ""; $("ad-d-swap").click(); return; }
        drawImgs();
      };
      async function readFiles(files) {
        const out = [];
        for (const f of files) {
          try { out.push(await shrinkImage(f)); }
          catch (e) { show("ad-diary-result", false, L(`「${esc(f.name)}」は読みこめませんでした（JPEG・PNG などの画像にしてください）。`, `Could not read "${esc(f.name)}". Use a JPEG or PNG image.`)); }
        }
        return out;
      }
      $("ad-d-file").onchange = async (e) => {
        $("ad-diary-result").innerHTML = "";
        const add = await readFiles([...e.target.files].slice(0, MAX_IMGS - imgs.length));
        e.target.value = "";
        imgs = imgs.concat(add); drawImgs();
      };
      $("ad-d-swap").onchange = async (e) => {
        $("ad-diary-result").innerHTML = "";
        const [im] = await readFiles([...e.target.files].slice(0, 1));
        if (im && imgs[swapAt]) { imgs[swapAt] = im; drawImgs(); }
      };
      drawImgs();

      $("ad-d-save").onclick = async () => {
        const v = { date: $("ad-d-date").value || todayIso(), title: $("ad-d-title").value.trim(), body: $("ad-d-body").value.replace(/\s+$/, ""),
          titleEn: $("ad-d-title-en").value.trim(), bodyEn: $("ad-d-body-en").value.replace(/\s+$/, "") };
        if (!v.title && !v.body.trim() && !imgs.length) return show("ad-diary-result", false, L("タイトルか本文を書いてください。", "Write a title or some text."));
        const btn = $("ad-d-save");
        const res = await busy(btn, L("保存中…", "Saving…"), async () => {
          // まだ送っていない画像を1枚ずつ送る（送れた画像は覚えておくので、やり直しても二重になりません）
          const todo = imgs.filter((im) => !im.id);
          for (let k = 0; k < todo.length; k++) {
            btn.textContent = L(`画像を送信中（${k + 1}/${todo.length}）…`, `Uploading image ${k + 1}/${todo.length}…`);
            const r = await adminCall({ _action: "diaryImage", _password: pw, _data: todo[k].data, _type: todo[k].type });
            if (!r.ok) return r;
            todo[k].id = r.id; delete todo[k].data;
          }
          btn.textContent = L("保存中…", "Saving…");
          return adminCall({ _action: "diarySave", _password: pw, _id: d.id,
            _date: v.date, _title: v.title, _body: v.body, _titleEn: v.titleEn, _bodyEn: v.bodyEn, _images: imgs.map((im) => im.id).join(",") });
        });
        if (res.ok) {
          show("ad-diary-result", true, `${d.id ? L("直しました。", "Saved.") : L("公開しました。", "Published.")} <a href="#diary">${L("日記を見る →", "View diary →")}</a>`);
          diaryForm(); gotList(res.entries);
        } else failed("ad-diary-result", res);
      };
    }
    function gotList(list) {
      if (Array.isArray(list)) { entries = list; setDiary(list); }
      const el = $("ad-diary-list");
      if (!el) return;
      if (!entries.length) { el.innerHTML = `<p class="admin-note">${L("まだ日記はありません。", "No entries yet.")}</p>`; return; }
      el.innerHTML = `<h3 class="admin-sub">${L("これまでの日記", "Entries")}（${entries.length}）</h3><ul class="admin-diary">${entries.map((d) => `
        <li data-id="${esc(d.id)}"><span class="ad-d-info"><span class="ad-d-date">${esc(diaryDate(d.date))}</span>
          <span class="ad-d-title">${esc(d.title || String(d.body || "").slice(0, 40) || L("（画像のみ）", "(images only)"))}</span>
          ${diaryImages(d).length || commentsOf(d.id).length ? `<span class="ad-d-imgn">${[diaryImages(d).length ? L(`画像${diaryImages(d).length}枚`, `${diaryImages(d).length} image${diaryImages(d).length > 1 ? "s" : ""}`) : "",
            commentsOf(d.id).length ? L(`コメント${commentsOf(d.id).length}件`, `${commentsOf(d.id).length} comment${commentsOf(d.id).length > 1 ? "s" : ""}`) : ""].filter(Boolean).join(L("・", ", "))}</span>` : ""}</span>
          <span class="ad-d-btns"><button class="btn ghost small" data-edit type="button">${L("直す", "Edit")}</button>
          <button class="btn ghost small danger" data-del type="button">${L("消す", "Delete")}</button></span></li>`).join("")}</ul>`;
      el.querySelectorAll("li").forEach((li) => {
        const d = entries.find((x) => String(x.id) === li.dataset.id);
        li.querySelector("[data-edit]").onclick = () => { diaryForm(d); $("ad-diary-result").innerHTML = ""; $("ad-diary-sec").scrollIntoView({ behavior: "smooth" }); $("ad-d-body").focus({ preventScroll: true }); };
        const del = li.querySelector("[data-del]");
        del.onclick = async () => {
          // 1回目は確認、2回目で本当に消す
          if (!del.dataset.sure) { del.dataset.sure = "1"; del.textContent = L("本当に消す？", "Really delete?"); setTimeout(() => { if (del.isConnected) { delete del.dataset.sure; del.textContent = L("消す", "Delete"); } }, 4000); return; }
          const res = await busy(del, L("削除中…", "Deleting…"), () => adminCall({ _action: "diaryDelete", _password: pw, _id: d.id }));
          if (res.ok) { show("ad-diary-result", true, L("消しました。", "Deleted.")); if (res.comments) setComments(res.comments); gotList(res.entries); }
          else failed("ad-diary-result", res);
        };
      });
      gotComments();
    }
    // 日記についたコメントと返信（新しい順）。消すのはここからだけ。コメントを消すと、その返信も消える
    function gotComments() {
      const el = $("ad-comment-list");
      if (!el) return;
      if (!diaryComments()) {
        el.innerHTML = `<h3 class="admin-sub">${L("コメント", "Comments")}</h3><p class="admin-note">${L("コメント機能を使うには、Apps Script の更新が必要です（使い方ガイドの「B7. 管理ページ」を見てください）。", "Update the Apps Script to use comments.")}</p>`;
        return;
      }
      const all = [];
      entries.forEach((d) => commentsOf(d.id).forEach((c, i) => all.push({ c, d, i })));
      all.sort((x, y) => (x.c.time < y.c.time ? 1 : x.c.time > y.c.time ? -1 : y.i - x.i));
      // 返信なら、もとのコメント。コメントなら、ついている返信の数
      const topOf = (c, d) => (c.parent ? commentsOf(d.id).find((x) => String(x.id) === String(c.parent)) : null);
      const repliesOf = (c, d) => { const all = commentsOf(d.id), gone = [String(c.id)]; for (let i = 0; i < gone.length; i++) all.forEach((x) => { if (String(x.parent || "") === gone[i] && !gone.includes(String(x.id))) gone.push(String(x.id)); }); return gone.length - 1; };
      el.innerHTML = `<h3 class="admin-sub">${L("コメントと返信", "Comments and replies")}（${all.length}）</h3>` + (all.length ? `<ul class="admin-diary admin-comments">${all.map(({ c, d }) => `
        <li data-id="${esc(c.id)}" data-replies="${repliesOf(c, d)}"${topOf(c, d) ? ` class="is-reply"` : ""}><span class="ad-d-info"><span class="ad-d-date">${esc(commentTime(c.time))}・${esc(diaryDate(d.date))}${L("の日記", "")}${d.title ? `「${esc(d.title)}」` : ""}</span>
          ${topOf(c, d) ? `<span class="ad-c-to">↳ ${L(`${esc(topOf(c, d).name || "名前なし")} さんのコメント「${esc([...topOf(c, d).text].slice(0, 24).join(""))}${[...topOf(c, d).text].length > 24 ? "…" : ""}」への返信`,
            `Reply to ${esc(topOf(c, d).name || "No name")}: “${esc([...topOf(c, d).text].slice(0, 24).join(""))}${[...topOf(c, d).text].length > 24 ? "…" : ""}”`)}</span>`
            : repliesOf(c, d) ? `<span class="ad-c-to">${L(`返信${repliesOf(c, d)}件`, `${repliesOf(c, d)} repl${repliesOf(c, d) > 1 ? "ies" : "y"}`)}</span>` : ""}
          <span class="ad-c-name">${esc(c.name || L("名前なし", "No name"))}</span>
          <span class="ad-c-text">${esc(c.text)}</span></span>
          <span class="ad-d-btns"><button class="btn ghost small danger" data-del type="button">${L("消す", "Delete")}</button></span></li>`).join("")}</ul>`
        : `<p class="admin-note">${L("まだコメントはありません。", "No comments yet.")}</p>`);
      el.querySelectorAll("li").forEach((li) => {
        const del = li.querySelector("[data-del]");
        del.onclick = async () => {
          // 1回目は確認、2回目で本当に消す
          const n = +li.dataset.replies || 0, isReply = li.classList.contains("is-reply");
          if (!del.dataset.sure) { del.dataset.sure = "1"; del.textContent = n ? L(`返信${n}件も消えます。本当に消す？`, `Delete with ${n} repl${n > 1 ? "ies" : "y"}?`) : L("本当に消す？", "Really delete?"); setTimeout(() => { if (del.isConnected) { delete del.dataset.sure; del.textContent = L("消す", "Delete"); } }, 4000); return; }
          const res = await busy(del, L("削除中…", "Deleting…"), () => adminCall({ _action: "commentDelete", _password: pw, _id: li.dataset.id }));
          if (res.ok && res.comments) { setComments(res.comments); show("ad-comment-result", true, isReply && !n ? L("返信を消しました。", "Reply deleted.") : n ? L(`コメントと返信${n}件を消しました。`, "Comment and its replies deleted.") : L("コメントを消しました。", "Comment deleted.")); gotList(); }
          else failed("ad-comment-result", res);
        };
      });
    }
    askAdmin();
    // 類題
    if (r.similar && typeof r.similar === "object") data.similar = r.similar; // シートの最新の中身（公開CSVは反映に数分かかるため）
    similarAdmin(); bindSimilarBox();
    diaryForm();
    fetchDiary().then(gotList).catch(() => { $("ad-diary-list").innerHTML = `<p class="notice ng">${errText({ error: "script" })}</p>`; });
  }

  // ---- 質問箱：届いた質問に返信（公開 → 「質問への回答」、自分にだけ → メール） ----
  const ask = { list: [], all: false, open: "" };
  const ASK_DRAFT = "physics-hp-ask-draft:";
  // 数式ボタン：[表示, 前に入れる, 後ろに入れる]（選んだ文字があれば、それをはさむ）
  const TEX_BTNS = [["分数", "\\dfrac{", "}{}"], ["√", "\\sqrt{", "}"], ["二乗", "^2", ""], ["添字", "_{", "}"], ["×", "\\times ", ""],
    ["ベクトル", "\\vec{", "}"], ["Δ", "\\Delta ", ""], ["θ", "\\theta ", ""], ["ω", "\\omega ", ""], ["π", "\\pi ", ""],
    ["λ", "\\lambda ", ""], ["μ", "\\mu ", ""], ["ε₀", "\\varepsilon_0 ", ""], ["≦", "\\leqq ", ""], ["≧", "\\geqq ", ""]];
  const askName = (q) => (q.answer && q.answer.name) || (/ニックネーム/.test(q.reply) ? q.nick : /実名/.test(q.reply) ? q.name : "") || "匿名";
  const askWho = (q) => [q.grade ? q.grade + " " : "", q.klass && q.klass !== "なし" ? q.klass + L("組", "-") : "", q.number && q.number !== "なし" ? q.number + L("番", "") : ""].join("");
  const askState = (q) => (q.answer ? L("公開中", "Published") : q.done ? L("対応済み", "Done") : "");
  function askAdmin() {
    adminCall({ _action: "askList", _password: pw }).then((res) => {
      if (res && res.ok) { ask.list = res.list || []; askDraw(); }
      else if (res && res.error === "password") failed("ad-ask-result", res);
      else if ($("ad-ask")) $("ad-ask").innerHTML = `<p class="admin-note">${L("Apps Script を新しくすると使えます。", "Update the Apps Script to use this.")}</p>`;
    });
  }
  function askDraw() {
    const el = $("ad-ask");
    if (!el) return;
    const todo = ask.list.filter((q) => !q.done && !q.answer);
    const list = ask.all ? ask.list : todo;
    el.innerHTML = `<div class="ask-tabs">
        <button type="button" class="ask-tab${ask.all ? "" : " on"}" data-all="0">${L("未対応", "To do")} ${todo.length}</button>
        <button type="button" class="ask-tab${ask.all ? " on" : ""}" data-all="1">${L("すべて", "All")} ${ask.list.length}</button></div>` +
      (list.length ? `<ul class="admin-diary ad-ask-list">${list.map((q) => `
        <li data-id="${esc(q.id)}"${ask.open === q.id ? ' class="open"' : ""}>
          <span class="ad-d-info">
            <span class="ad-d-date">${esc(q.time)}・${esc(q.cat ? catName(q.cat) : "")}${askState(q) ? `<span class="ad-ask-state">${askState(q)}</span>` : ""}</span>
            <span class="ad-c-name">${esc(q.name || L("名前なし", "No name"))}<span class="ad-ask-who">${esc(askWho(q))}</span></span>
            <span class="ad-c-text">${esc(q.q)}</span>
            <span class="ad-c-to">${esc(q.reply || "")}${/ニックネーム/.test(q.reply) && q.nick ? `（${esc(q.nick)}）` : ""}${q.email ? `・${esc(q.email)}` : ""}</span>
          </span>
          <span class="ad-d-btns"><button class="btn ghost small" data-open type="button">${ask.open === q.id ? L("閉じる", "Close") : q.answer || q.sent ? L("回答を見る", "View") : L("返信を書く", "Reply")}</button></span>
          ${ask.open === q.id ? `<div class="ad-ask-edit" id="ad-ask-edit"></div>` : ""}
        </li>`).join("")}</ul>`
      : `<p class="admin-note">${ask.all ? L("まだ質問はありません。", "No questions yet.") : L("未対応の質問はありません。", "Nothing to do.")}</p>`);
    el.querySelectorAll("[data-all]").forEach((b) => { b.onclick = () => { ask.all = b.dataset.all === "1"; askDraw(); }; });
    el.querySelectorAll("li[data-id]").forEach((li) => {
      li.querySelector("[data-open]").onclick = () => { ask.open = ask.open === li.dataset.id ? "" : li.dataset.id; askDraw(); };
    });
    const q = ask.list.find((x) => x.id === ask.open);
    if (q && $("ad-ask-edit")) askEditor(q);
  }
  function askEditor(q) {
    const box = $("ad-ask-edit");
    let draft = "";
    try { draft = localStorage.getItem(ASK_DRAFT + q.id) || ""; } catch (e) {}
    const saved = (q.answer && q.answer.a) || q.sent || "";
    const pub = !q.private;
    box.innerHTML = `
      ${pub ? `<div class="field"><label for="ad-ask-q">${L("質問（公開する文）", "Question (as published)")}</label>
        <textarea id="ad-ask-q" style="min-height:70px">${esc((q.answer && q.answer.q) || q.q)}</textarea></div>
      <div class="field"><label for="ad-ask-name">${L("名前", "Name")}</label><input id="ad-ask-name" maxlength="40" value="${esc(askName(q))}"></div>` : ""}
      <div class="field"><label for="ad-ask-a">${L("回答", "Answer")}</label>
        <div class="tex-bar">${TEX_BTNS.map(([t], i) => `<button type="button" data-tex="${i}">${t}</button>`).join("")}
          <button type="button" data-wrap="$">${L("式", "Math")}</button><button type="button" data-wrap="$$">${L("別行の式", "Display")}</button>
          <label class="tex-photo">${L("写真", "Photo")}<input type="file" id="ad-ask-file" accept="image/*" hidden></label></div>
        <textarea id="ad-ask-a" style="min-height:160px">${esc(draft || saved)}</textarea></div>
      <div class="ad-ask-pv answer-a" id="ad-ask-pv"></div>
      <div id="ad-ask-msg"></div>
      <div class="admin-btns">
        ${pub ? `<button class="btn" id="ad-ask-pub" type="button">${q.answer ? L("直して公開", "Update") : L("公開する", "Publish")}</button>
          ${q.answer ? `<button class="btn ghost danger" id="ad-ask-unpub" type="button">${L("公開をやめる", "Unpublish")}</button>` : ""}`
        : q.email ? `<button class="btn" id="ad-ask-mail" type="button">${L("メールで送る", "Send by email")}</button>` : ""}
        <button class="btn ghost" id="ad-ask-done" type="button">${q.done ? L("未対応にもどす", "Mark as to do") : L("対応済みにする", "Mark as done")}</button>
      </div>`;
    const ta = $("ad-ask-a"), pv = $("ad-ask-pv");
    let timer = 0;
    const preview = () => {
      pv.innerHTML = ta.value.trim() ? richText(ta.value) : "";
      renderMath(pv);
      try { if (ta.value && ta.value !== saved) localStorage.setItem(ASK_DRAFT + q.id, ta.value); else localStorage.removeItem(ASK_DRAFT + q.id); } catch (e) {}
    };
    ta.oninput = () => { clearTimeout(timer); timer = setTimeout(preview, 200); };
    preview();
    // カーソルが式（$…$ か $$…$$）の中か
    const inMath = (t) => { let a = false, b = false; for (let i = 0; i < t.length; i++) { if (t[i] === "\\") { i++; continue; } if (t[i] !== "$") continue; if (t[i + 1] === "$") { b = !b; i++; } else if (!b) a = !a; } return a || b; };
    const put = (before, after) => {
      const s0 = ta.selectionStart, s1 = ta.selectionEnd, v = ta.value, sel = v.slice(s0, s1);
      const wrap = !inMath(v.slice(0, s0));
      const head = (wrap ? "$" : "") + before + sel, tail = after + (wrap ? "$" : "");
      ta.value = v.slice(0, s0) + head + tail + v.slice(s1);
      const at = s0 + head.length;
      ta.focus(); ta.setSelectionRange(at, at);
      preview();
    };
    box.querySelectorAll("[data-tex]").forEach((b) => { b.onclick = () => { const [, x, y] = TEX_BTNS[+b.dataset.tex]; put(x, y); }; });
    box.querySelectorAll("[data-wrap]").forEach((b) => {
      b.onclick = () => {
        const d = b.dataset.wrap, s0 = ta.selectionStart, s1 = ta.selectionEnd, v = ta.value;
        const nl = d === "$$" ? "\n" : "";
        const head = (nl && s0 && v[s0 - 1] !== "\n" ? "\n" : "") + d;
        ta.value = v.slice(0, s0) + head + v.slice(s0, s1) + d + nl + v.slice(s1);
        const at = s0 + head.length + (s1 - s0);
        ta.focus(); ta.setSelectionRange(at, at);
        preview();
      };
    });
    // 写真（手書きのノートなど）：小さくしてドライブに保存し、[画像:ID] を入れる
    $("ad-ask-file").onchange = async (e) => {
      const f = e.target.files[0];
      e.target.value = "";
      if (!f) return;
      const lab = box.querySelector(".tex-photo");
      lab.classList.add("busy");
      let res;
      try { const im = await shrinkImage(f); res = await adminCall({ _action: "diaryImage", _password: pw, _data: im.data, _type: im.type }); }
      catch (err) { res = { ok: false, error: "type" }; }
      lab.classList.remove("busy");
      if (!res.ok) return failed("ad-ask-msg", res);
      $("ad-ask-msg").innerHTML = "";
      const s0 = ta.selectionStart, v = ta.value;
      const tok = (s0 && v[s0 - 1] !== "\n" ? "\n" : "") + `[画像:${res.id}]\n`;
      ta.value = v.slice(0, s0) + tok + v.slice(ta.selectionEnd);
      ta.focus(); ta.setSelectionRange(s0 + tok.length, s0 + tok.length);
      preview();
    };
    const after = (res, msg) => {
      if (res.ok) {
        try { localStorage.removeItem(ASK_DRAFT + q.id); } catch (e) {}
        ask.list = res.list || ask.list; answersCache = null;
        askDraw();
        show("ad-ask-result", true, msg);
      } else failed("ad-ask-msg", res);
    };
    const twice = (btn, label) => {
      if (btn.dataset.sure) return true;
      const old = btn.textContent;
      btn.dataset.sure = "1"; btn.textContent = label;
      setTimeout(() => { if (btn.isConnected) { delete btn.dataset.sure; btn.textContent = old; } }, 4000);
      return false;
    };
    if ($("ad-ask-pub")) $("ad-ask-pub").onclick = async (e) => {
      const res = await busy(e.target, L("保存中…", "Saving…"), () => adminCall({ _action: "askSave", _password: pw, _id: q.id,
        _q: $("ad-ask-q").value.trim(), _name: $("ad-ask-name").value.trim(), _answer: ta.value }));
      after(res, `${L("公開しました。", "Published.")} <a href="#ask/answers">${L("回答を見る →", "View →")}</a>`);
    };
    if ($("ad-ask-unpub")) $("ad-ask-unpub").onclick = async (e) => {
      if (!twice(e.target, L("本当にやめる？", "Really?"))) return;
      const res = await busy(e.target, L("保存中…", "Saving…"), () => adminCall({ _action: "askUnpublish", _password: pw, _id: q.id }));
      after(res, L("公開をやめました。", "Unpublished."));
    };
    if ($("ad-ask-mail")) $("ad-ask-mail").onclick = async (e) => {
      if (!ta.value.trim()) return show("ad-ask-msg", false, L("回答を書いてください。", "Write an answer."));
      if (!twice(e.target, L(`${q.email} に送る？`, `Send to ${q.email}?`))) return;
      const res = await busy(e.target, L("送信中…", "Sending…"), () => adminCall({ _action: "askMail", _password: pw, _id: q.id, _answer: ta.value }));
      after(res, L("メールで送りました。", "Sent."));
    };
    $("ad-ask-done").onclick = async (e) => {
      const res = await busy(e.target, L("保存中…", "Saving…"), () => adminCall({ _action: "askDone", _password: pw, _id: q.id, _done: q.done ? "0" : "1" }));
      if (res.ok) { ask.open = ""; }
      after(res, q.done ? L("未対応にもどしました。", "Marked as to do.") : L("対応済みにしました。", "Marked as done."));
    };
  }

  // ---- 類題の選定 ----
  // 選んでいる問題（タイトル）と、チェック中の類題（タイトルの並び）
  const sim = { target: "", picks: [], mutual: true, q: "", uni: "", cat: "", q1: "", uni1: "", cat1: "" };
  function simFilterHtml(k) {
    const unis = [...new Set(data.items.filter((i) => !i.isOther).map((i) => i.university).filter(Boolean))];
    const cats = [...new Set(data.items.filter((i) => !i.isOther).map((i) => i.category).filter(Boolean))];
    const q = sim["q" + k], u = sim["uni" + k], c = sim["cat" + k];
    return `<div class="sim-filter">
      <input type="search" data-sf="q${k}" value="${esc(q)}" placeholder="${L("タイトル・大学・年・タグで探す", "Search title, university, year, tags")}" aria-label="${L("さがす", "Search")}">
      <select data-sf="uni${k}" aria-label="${L("大学", "University")}"><option value="">${L("すべての大学", "All universities")}</option>${unis.map((x) => `<option value="${esc(x)}"${x === u ? " selected" : ""}>${esc(uniName(x))}</option>`).join("")}
        <option value="-"${u === "-" ? " selected" : ""}>${L("大学なし", "No university")}</option></select>
      <select data-sf="cat${k}" aria-label="${L("分野", "Field")}"><option value="">${L("すべての分野", "All fields")}</option>${cats.map((x) => `<option value="${esc(x)}"${x === c ? " selected" : ""}>${esc(catName(x))}</option>`).join("")}</select>
    </div>`;
  }
  function simMatch(i, k) {
    const q = sim["q" + k].trim().toLowerCase(), u = sim["uni" + k], c = sim["cat" + k];
    if (u === "-" ? i.university : u && i.university !== u) return false;
    if (c && i.category !== c) return false;
    if (!q) return true;
    const hay = [i.title, i.en.title, i.university, i.en.university, i.year, i.year && i.year + "年", i.category, i.tags, i.en.tags, probLabel(i)].join(" ").toLowerCase();
    return q.split(/\s+/).every((w) => hay.includes(w));
  }
  const simNames = (item) => similarOf(item).map((x) => x.title);
  function simRow(i, extra) {
    return `<span class="sim-text"><span class="sim-meta">${esc(probLabel(i))}${i.category ? `<span class="sim-cat">${esc(catName(i.category))}</span>` : ""}</span>
      <span class="sim-title">${esc(tx(i, "title"))}</span></span>${extra || ""}`;
  }
  function similarAdmin() {
    const el = $("ad-sim");
    if (!el) return;
    if (!data.loaded) { el.innerHTML = `<p class="status">${L("読み込み中…", "Loading…")}</p>`; return; }
    if (!data.items.length) { el.innerHTML = `<p class="admin-note">${L("問題がまだありません。", "No problems yet.")}</p>`; return; }
    const target = findByTitle(sim.target);
    if (!target) {
      // ① 問題を選ぶ
      const list = data.items.filter((i) => !i.isOther && simMatch(i, "1"));
      el.innerHTML = `<p class="admin-mode">${L("① 類題を決めたい問題を選んでください", "1) Choose a problem")}</p>
        ${simFilterHtml("1")}
        <ul class="sim-pick">${list.map((i) => { const n = similarOf(i).length;
          return `<li><button type="button" class="sim-item" style="--c:${colorOf(i)}" data-target="${i.order}">${simRow(i,
            `<span class="sim-count${n ? "" : " none"}">${n ? L(`類題${n}`, `${n} set`) : L("未設定", "None")}</span>`)}</button></li>`; }).join("")
          || `<li class="admin-note">${L("当てはまる問題がありません。", "No matching problems.")}</li>`}</ul>`;
    } else {
      // ② 類題にチェック
      const list = data.items.filter((i) => !i.isOther && i !== target && simMatch(i, ""));
      const picked = sim.picks.map(findByTitle).filter(Boolean);
      el.innerHTML = `<div class="sim-target" style="--c:${colorOf(target)}">
          <span class="admin-mode">${L("この問題の類題を選んでいます", "Choosing similar problems for")}</span>
          ${simRow(target)}
          <button type="button" class="btn ghost small" data-sim-change>${L("← 問題を選びなおす", "← Choose another")}</button></div>
        <div><p class="admin-sub">${L(`選んでいる類題（${picked.length}問）`, `Selected (${picked.length})`)}</p>
          ${picked.length ? `<ul class="sim-chips">${picked.map((i, k) => `<li style="--c:${colorOf(i)}"><span>${esc(probLabel(i) || tx(i, "title"))}<small>${esc(tx(i, "title"))}</small></span>
            <span class="sim-chip-btns"><button type="button" data-up="${k}" ${k ? "" : "disabled"} aria-label="${L("上へ", "Move up")}">↑</button><button type="button" data-unpick="${esc(i.title)}" aria-label="${L("外す", "Remove")}">×</button></span></li>`).join("")}</ul>`
            : `<p class="admin-note">${L("まだありません。下の一覧からチェックしてください（1〜3問くらいがおすすめです）。", "None yet. Tick some below (1–3 is a good number).")}</p>`}</div>
        <p class="admin-mode">${L("② 類題にする問題にチェック", "2) Tick similar problems")}</p>
        ${simFilterHtml("")}
        <ul class="sim-pick">${list.map((i) => `<li><label class="sim-item check" style="--c:${colorOf(i)}"><input type="checkbox" data-pick="${esc(i.title)}"${sim.picks.includes(i.title) ? " checked" : ""}>${simRow(i)}</label></li>`).join("")
          || `<li class="admin-note">${L("当てはまる問題がありません。", "No matching problems.")}</li>`}</ul>
        <label class="admin-check"><input type="checkbox" id="ad-sim-mutual"${sim.mutual ? " checked" : ""}> ${L("お互いに類題にする（選んだ問題の類題にも、この問題を入れる）", "Make it mutual (also add this problem to theirs)")}</label>
        <div class="admin-btns"><button class="btn" id="ad-sim-save" type="button">${L("③ 保存する", "3) Save")}</button>
          <button class="btn ghost" type="button" data-sim-change>${L("やめる", "Cancel")}</button></div>`;
      $("ad-sim-save").onclick = saveSimilar;
    }
  }
  // 一覧の操作（検索・絞りこみ・選ぶ・チェック）
  function bindSimilarBox() {
    const el = $("ad-sim");
    if (!el) return;
    el.addEventListener("input", (e) => {
      const f = e.target.dataset.sf;
      if (!f) return;
      sim[f] = e.target.value;
      // 検索欄は入力中のカーソルを保ったまま一覧だけ描きなおす
      const pos = e.target.selectionStart;
      similarAdmin();
      const again = el.querySelector(`[data-sf="${f}"]`);
      if (again && again.tagName === "INPUT") { again.focus(); try { again.setSelectionRange(pos, pos); } catch (err) {} }
    });
    el.addEventListener("change", (e) => {
      if (e.target.dataset.pick != null) {
        const t = e.target.dataset.pick;
        sim.picks = e.target.checked ? sim.picks.concat(sim.picks.includes(t) ? [] : [t]) : sim.picks.filter((x) => x !== t);
        const y = window.scrollY; similarAdmin(); window.scrollTo(0, y);
      } else if (e.target.id === "ad-sim-mutual") sim.mutual = e.target.checked;
    });
    el.addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b) return;
      if (b.dataset.target != null) {
        const t = data.items.find((i) => i.order === +b.dataset.target);
        sim.target = t.title; sim.picks = simNames(t);
        sim.q = ""; sim.uni = ""; sim.cat = t.category || ""; // はじめは同じ分野だけ表示（「すべての分野」に変えられます）
        $("ad-sim-result").innerHTML = "";
        similarAdmin(); $("ad-sim-sec").scrollIntoView({ behavior: "smooth" });
      } else if (b.dataset.simChange != null) {
        sim.target = ""; $("ad-sim-result").innerHTML = ""; similarAdmin();
      } else if (b.dataset.unpick != null) {
        sim.picks = sim.picks.filter((x) => x !== b.dataset.unpick); similarAdmin();
      } else if (b.dataset.up != null) {
        const k = +b.dataset.up; [sim.picks[k - 1], sim.picks[k]] = [sim.picks[k], sim.picks[k - 1]]; similarAdmin();
      }
    });
  }
  async function saveSimilar() {
    const btn = $("ad-sim-save");
    const res = await busy(btn, L("保存中…", "Saving…"), () => adminCall({ _action: "similarSave", _password: pw,
      _title: sim.target, _list: JSON.stringify(sim.picks), _mutual: sim.mutual ? "1" : "" }));
    if (res.ok && res.similar) {
      data.similar = res.similar;
      const t = findByTitle(sim.target);
      sim.target = "";
      similarAdmin();
      show("ad-sim-result", true, L(`「${esc(t ? t.title : "")}」の類題を保存しました（${t ? similarOf(t).length : 0}問）。ほかの人の画面に出るまで数分かかることがあります。`,
        `Saved (${t ? similarOf(t).length : 0}). It may take a few minutes to show for everyone.`)
        + (t ? ` <button type="button" class="linklike" data-sim-view="${t.order}">${L("確かめる →", "Check →")}</button>` : ""));
      const v = $("ad-sim-result").querySelector("[data-sim-view]");
      if (v) v.onclick = () => openModal(t);
    } else failed("ad-sim-result", res.ok ? { error: "script" } : res);
  }

  if (!(CONFIG.questionUrl || "").trim()) { box.innerHTML = `<p class="notice info">${L("Apps Script のURLが設定されていません。", "Apps Script URL is not set.")}</p>`; return; }
  if (pw) {
    box.innerHTML = `<p class="status">${L("読み込み中…", "Loading…")}</p>`;
    adminCall({ _action: "login", _password: pw }).then((r) => r.ok ? editor(r) : login()).catch(login);
  } else login();
}

// ---------- 訪問者数（GoatCounter） ----------
// config.js の goatcounterCode を入れると、公開中のサイト（github.io）でだけ数えます。
function setupCounter() {
  const code = String(CONFIG.goatcounterCode || "").trim();
  if (!code || !/\.github\.io$/.test(location.hostname)) return;
  const count = () => window.goatcounter && window.goatcounter.count &&
    window.goatcounter.count({ path: location.pathname + (location.hash || "#home"), title: document.title });
  window.goatcounter = { no_onload: true };
  const s = document.createElement("script");
  s.async = true;
  s.src = "https://gc.zgo.at/count.js";
  s.dataset.goatcounter = `https://${code}.goatcounter.com/count`;
  s.onload = count;
  document.head.appendChild(s);
  window.addEventListener("hashchange", count);
  // 累計の訪問者数をページ下に表示
  fetch(`https://${code}.goatcounter.com/counter/TOTAL.json`)
    .then((r) => (r.ok ? r.json() : null))
    .then((j) => { if (j && j.count) { data.visitors = j.count; showVisitors(); } })
    .catch(() => {});
}

function showVisitors() {
  if (data.visitors) $("footer-visitors").textContent = L(`訪問者数（累計）：${data.visitors}人`, `Visitors (total): ${data.visitors}`);
}

function esc(s) {
  return String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
