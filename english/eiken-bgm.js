// 英単語ゲームのBGM（いまは Grade YSHK だけ）。上のバーに「♪ BGM」ボタンを出して、ON/OFF を覚えておく（さいしょは OFF）。
//   <script src="eiken-bgm.js?v=1" data-src="sfx/yshk_bgm.m4a" data-key="eiken-bgm-yshk"></script>
//   ・スマホは画面をさわらないと音が出せないので、ON のときは次にさわったときから流れる
//   ・猫の動画・どっきりの曲・焦るBGM が鳴っているあいだは止める。単語の読み上げのあいだは小さくする（iPhone は音量を変えられないので、曲そのものを小さめにしてある）
(function () {
"use strict";
var me = document.currentScript, SRC = me.getAttribute("data-src"), KEY = me.getAttribute("data-key") || "eiken-bgm";
var on = false, a = null, VOL = 0.55, LOW = 0.18;
try { on = localStorage.getItem(KEY) === "1"; } catch (e) {}
var css = document.createElement("style");
css.textContent = ".bgm-btn{border:1px solid rgba(255,255,255,.22);background:transparent;color:rgba(255,255,255,.55);border-radius:999px;padding:4px 11px;font-size:.78rem;font-weight:700;font-family:Inter,\"Noto Sans JP\",sans-serif;margin-left:auto;margin-right:-4px;cursor:pointer}" +
  ".bgm-btn.on{color:#fff;border-color:rgba(255,120,140,.7);background:rgba(160,20,50,.35)}";
document.head.appendChild(css);
var btn = document.createElement("button");
btn.type = "button"; btn.className = "bgm-btn";
var lang = document.getElementById("lang");
if (lang && lang.parentNode) lang.parentNode.insertBefore(btn, lang); else document.body.appendChild(btn);
function label() { btn.textContent = "♪ BGM " + (on ? "ON" : "OFF"); btn.classList.toggle("on", on); btn.setAttribute("aria-pressed", on ? "true" : "false"); }
label();
function load() { if (!a) try { a = new Audio(SRC); a.loop = true; a.preload = "auto"; a.volume = VOL; } catch (e) { a = null; } return a; }
function state() { var G = window.EikenGame; try { return G && G.bgmState ? G.bgmState() : {}; } catch (e) { return {}; } }
function play() { if (!load()) return; try { var p = a.play(); if (p && p.catch) p.catch(function () {}); } catch (e) {} }
function stop() { if (a) try { a.pause(); } catch (e) {} }
var touched = false;
function sync() {
  if (!on || document.hidden) return stop();
  var s = state();
  if (s.stop) return stop();
  if (a) try { a.volume = s.duck ? LOW : VOL; } catch (e) {}
  if (touched && (!a || a.paused)) play();
}
btn.addEventListener("click", function () {
  on = !on; touched = true;
  try { localStorage.setItem(KEY, on ? "1" : "0"); } catch (e) {}
  label(); if (on) play(); else stop();
});
// スマホ：さわった流れの中で再生を始める
document.addEventListener("pointerdown", function (ev) { touched = true; if (on && ev.target !== btn && !state().stop && (!a || a.paused) && !document.hidden) play(); }, true);
document.addEventListener("visibilitychange", sync);
setInterval(sync, 200);
})();
