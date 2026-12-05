// 英検 単語ゲームの「レベルランキング」を記録する Apps Script（光さんのスプレッドシートにつなぐ）
//   ゲーム（eiken-level.js）が POST で { id, n: 名前, lv, xp, ic: アイコン } を送る → シート「ranking」の1行に上書き
//   ランキングのページ（eiken-ranking.html）が GET で一覧を読む（経験値の多い順）。端末IDはそのまま出さず、ハッシュにして返す
//   名前が空で送られたら、その人の行を消す
//   新しい Apps Script（script.google.com で「新しいプロジェクト」）に貼る。今あるスクリプト（質問箱など）とは別なので、そちらは変わらない
//   記録先：光さんのスプレッドシート（下の ID）の「ranking」タブ（無ければ自動で作る）
var SHEET = "ranking", SHEET_ID = "10ANijVY6ouzRMF809ZdbtbZpxjcl5uIbDaHA1iQ665A";

function sheet_() {
  var ss = SpreadsheetApp.openById(SHEET_ID);
  var sh = ss.getSheetByName(SHEET);
  if (!sh) { sh = ss.insertSheet(SHEET); sh.appendRow(["id", "name", "level", "xp", "icon", "updated"]); }
  return sh;
}
function hash_(s) {
  var b = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, s, Utilities.Charset.UTF_8);
  return b.slice(0, 8).map(function (x) { return ((x + 256) % 256).toString(16).padStart(2, "0"); }).join("");
}

function doPost(e) {
  var d; try { d = JSON.parse(e.postData.contents); } catch (er) { return out_({ ok: false }); }
  var id = String(d.id || "");
  if (!/^[a-z0-9]{10,16}$/.test(id)) return out_({ ok: false });
  var name = String(d.n || "").replace(/\s+/g, " ").trim().slice(0, 10);
  var lv = Math.max(1, Math.min(9999, Math.floor(Number(d.lv)) || 1));
  var xp = Math.max(0, Math.min(1e9, Math.floor(Number(d.xp)) || 0));
  var ic = String(d.ic || "");
  if (ic.length > 30000 || !/^data:image\/jpeg;base64,[A-Za-z0-9+\/=]+$/.test(ic)) ic = "";
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var sh = sheet_(), ids = sh.getRange(1, 1, sh.getLastRow(), 1).getValues(), row = 0;
    for (var i = 1; i < ids.length; i++) if (String(ids[i][0]) === id) { row = i + 1; break; }
    if (!name) { if (row) sh.deleteRow(row); return out_({ ok: true }); }
    var vals = [[id, name, lv, xp, ic, new Date()]];
    if (row) sh.getRange(row, 1, 1, 6).setValues(vals); else sh.appendRow(vals[0]);
  } finally { lock.releaseLock(); }
  return out_({ ok: true });
}

function doGet() {
  var sh = sheet_(), v = sh.getDataRange().getValues().slice(1);
  var list = v.filter(function (r) { return r[0] && r[1]; }).map(function (r) {
    return { k: hash_(String(r[0])), n: String(r[1]), lv: Number(r[2]) || 1, xp: Number(r[3]) || 0, ic: String(r[4] || ""), t: r[5] instanceof Date ? r[5].getTime() : 0 };
  }).sort(function (a, b) { return b.xp - a.xp || a.t - b.t; });
  return out_({ ok: true, list: list });
}

function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
