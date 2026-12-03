#!/usr/bin/env python3
# まちがえたときの動画（グリーンバックの素材）を、サイト用の小さい mp4 にするスクリプト
#   使い方： python3 make_clips.py 元の動画が入ったフォルダ [作り直す動画の名前 ...]
#   （名前を書かなければ全部作り直します。例： python3 make_clips.py 元のフォルダ marmot）
#   元の動画は kitten.mp4 / angry.mp4 / marmot.mp4 / dislike.mp4 / banana.mp4 という名前で置きます
#   やること：動物のまわりだけ切り出す → 背景をきれいな緑(0,255,0)にそろえる → 256px に縮める → 音の大きさをそろえる
#   緑をすかす処理は、ページ側（eiken-pre1-quiz.html の drawCat）で1コマずつやっています
#   動画を足すとき：下の CLIPS に名前を足して実行し、出てきた「幅・高さ」を eiken-pre1-quiz.html の CAT_CLIPS に書きます
import subprocess, sys, os, json, re
import numpy as np
CLIPS = ["kitten", "angry", "marmot", "dislike", "banana", "lookup", "dog"]
BOX = 256        # 縦・横の大きいほうをこの px 数にする（画面では約100pxで出すので、その2.5倍）
LUFS = -16.0     # 音の大きさ（そろえる目標）
CUT = {"marmot": 2.79}   # はじめを切る秒数（マーモットは叫ぶまでのだまっている時間が長いので、叫ぶ約0.1秒前から始める。叫びはじめは元の動画の2.89秒）
MASK = {"lookup": (0.6, 880, 645, 942, 712)}   # 緑でぬりつぶす所（この秒数まで、x0, y0, x1, y1）。lookup は画面収録で、はじめに右下へ再生時間の表示が出る
END = {"lookup": 5.05, "dog": 9.8}   # ここで終わりにする秒数（lookup・dog は画面収録なので、そのあとは次の動画の案内画面や再生ボタン）
src, here = sys.argv[1], os.path.dirname(os.path.abspath(__file__))

def probe(f):
    s = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", f]))["streams"][0]
    return s["width"], s["height"], s["r_frame_rate"]
def frames(f, W, H):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
def greenness(f): return f[:, :, 1] - np.maximum(f[:, :, 0], f[:, :, 2])

for name in CLIPS:
    if sys.argv[2:] and name not in sys.argv[2:]: continue
    f = os.path.join(src, name + ".mp4")
    W, H, fps = probe(f)
    cut = CUT.get(name, 0)
    skip = int(round(cut * eval(fps)))   # はじめに飛ばすコマ数
    cut = skip / eval(fps)               # 音も、飛ばしたコマとぴったり同じ時間だけ切る
    last = int(round(END[name] * eval(fps))) if name in END else 10 ** 9   # このコマより前まで使う
    # 1回目：背景の緑の色と、動物が写っている範囲を調べる
    bg, x0, y0, x1, y1 = None, W, H, 0, 0
    mk = MASK.get(name); mkn = int(round(mk[0] * eval(fps))) if mk else 0
    def clean(i, fr):
        if mk and i < mkn: fr[mk[2]:mk[4], mk[1]:mk[3]] = (0, 255, 0)
        return fr
    for j, fr in enumerate(frames(f, W, H)):
        if j < skip or j >= last: continue
        fr = clean(j, fr)
        if bg is None: bg = np.median(fr[:20, :20].reshape(-1, 3), axis=0); d0 = bg[1] - max(bg[0], bg[2])
        m = greenness(fr) < 0.5 * d0
        ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
        if len(ys): x0, x1, y0, y1 = min(x0, xs[0]), max(x1, xs[-1]), min(y0, ys[0]), max(y1, ys[-1])
    x0, y0, x1, y1 = max(0, x0 - 6), max(0, y0 - 6), min(W, x1 + 7), min(H, y1 + 7)
    cw, ch = x1 - x0, y1 - y0
    k = BOX / max(cw, ch)
    ow, oh = int(round(cw * k / 2)) * 2, int(round(ch * k / 2)) * 2
    # 音の大きさを調べる
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128", "-f", "null", "-"], stderr=subprocess.PIPE, text=True).stderr
    gain = LUFS - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    # 2回目：背景をきれいな緑にそろえて書き出す
    out = os.path.join(here, name + ".mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (cw, ch), "-r", fps, "-i", "-", "-ss", "%.3f" % cut] + (["-t", "%.3f" % ((last - skip) / eval(fps))] if name in END else []) + ["-i", f,
        "-map", "0:v", "-map", "1:a", "-vf", "scale=%d:%d:flags=area:out_color_matrix=bt709:out_range=tv,format=yuv420p" % (ow, oh),
        "-c:v", "libx264", "-profile:v", "main", "-preset", "veryslow", "-crf", "24", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
        "-af", "volume=%.2fdB,alimiter=limit=0.84:level=false" % gain, "-c:a", "aac", "-b:a", "72k", "-ac", "2", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    lo, hi = 0.3 * d0, 0.8 * d0
    n = 0
    for i, fr in enumerate(frames(f, W, H)):
        if i < skip: continue
        if i >= last: break
        fr = clean(i, fr)
        c = fr[y0:y1, x0:x1].copy()
        a = np.clip((hi - greenness(c)) / (hi - lo), 0, 1)[:, :, None]      # 1 = 動物、0 = 背景
        c[:, :, 1] = np.minimum(c[:, :, 1], np.maximum(c[:, :, 0], c[:, :, 2]))   # 動物にうつった緑をとる
        c = a * c + (1 - a) * np.array([0, 255, 0], np.float32)
        enc.stdin.write(np.clip(c + 0.5, 0, 255).astype(np.uint8).tobytes()); n += 1
    enc.stdin.close(); enc.wait()
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
    print('%s: 幅 %d 高さ %d / %d コマ / %.1f 秒 / %d KB / 音 %+.1f dB' % (name, ow, oh, n, dur, os.path.getsize(out) // 1024, gain))
