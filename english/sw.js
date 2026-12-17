// =============================================
//  英語のアプリ（english/）のオフライン用の保存（サービスワーカー）
//  ・ページ（HTML）：ネットから読む。つながらない／4秒で来ないときは保存したものを出す
//  ・ほかのファイル（js・画像・音・フォント）：保存したものをすぐ出し、裏で新しいものに入れかえる
//  ・音声の <audio>（Range つき）、Apps Script への送受信は保存しない
//  中身を大きく変えて、古い保存を全部捨てたいときは VERSION を1つ上げる
// =============================================
var VERSION = "eiken-app-v2";
var CORE = ["./", "index.html", "student.js", "manifest.webmanifest", "app/icon-192.png", "app/icon-512.png", "sfx/owl.svg", "../config.js"];

self.addEventListener("install", function (ev) {
  ev.waitUntil(caches.open(VERSION).then(function (c) { return c.addAll(CORE).catch(function () {}); }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener("activate", function (ev) {
  ev.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k.indexOf("eiken-app-") === 0 && k !== VERSION; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function keep(req, res) {
  if (!res || !(res.status === 200) || (res.type !== "basic" && res.type !== "cors")) return res;
  var copy = res.clone();
  caches.open(VERSION).then(function (c) { c.put(req, copy); });
  return res;
}

self.addEventListener("fetch", function (ev) {
  var req = ev.request;
  if (req.method !== "GET" || req.headers.has("range")) return;
  var url = new URL(req.url);
  var same = url.origin === self.location.origin;
  var font = /(^|\.)fonts\.(googleapis|gstatic)\.com$/.test(url.hostname) || url.hostname === "cdn.jsdelivr.net";
  if (!same && !font) return;                       // Apps Script などはそのまま

  if (same && /\/gate\.js$/.test(url.pathname)) {  // gate.js（メンテナンスの切りかえ）はいつもネットから
    ev.respondWith(fetch(req).catch(function () { return caches.match(req); }));
    return;
  }

  if (req.mode === "navigate") {
    ev.respondWith(new Promise(function (resolve) {
      var done = false;
      function fallback() {
        caches.match(req, { ignoreSearch: true }).then(function (hit) {
          if (done) return;
          if (hit) { done = true; resolve(hit); }
        });
      }
      var timer = setTimeout(fallback, 4000);
      fetch(req).then(function (res) {
        clearTimeout(timer);
        keep(req, res);
        if (!done) { done = true; resolve(res); }
      }, function () {
        clearTimeout(timer);
        caches.match(req, { ignoreSearch: true }).then(function (hit) {
          if (done) return;
          done = true;
          resolve(hit || caches.match("./") .then(function (h) { return h || Response.error(); }));
        });
      });
    }));
    return;
  }

  ev.respondWith(caches.match(req).then(function (hit) {
    var net = fetch(req).then(function (res) { return keep(req, res); }, function () { return hit || Response.error(); });
    if (hit) { ev.waitUntil(net.catch(function () {})); return hit; }
    return net;
  }));
});
