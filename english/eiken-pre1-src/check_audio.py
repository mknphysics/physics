#!/usr/bin/env python3
# 作った発音ファイルを音声認識（Whisper base.en / sherpa-onnx）で聞き取らせて確かめ、
# 聞き取れなかったものは作り直す（合成は毎回少しずつちがうので、何回か作って一番よいものを残す）
#   使い方： python3 check_audio.py <Piper の .onnx> <sherpa-onnx-whisper-base.en のフォルダー> [単語 …]
#   ※ 単語だけの音声は、同音語（heed/heat など）や文脈がないせいで認識が外れることが多いので、最後に残ったものは発音記号で確認する
import sys, os, re, glob, subprocess, difflib, wave
import numpy as np
import make_audio as M
from piper import PiperVoice, SynthesisConfig
import sherpa_onnx

model, wdir = sys.argv[1], sys.argv[2].rstrip("/") + "/"
only = set(sys.argv[3:])
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=wdir + "base.en-encoder.int8.onnx", decoder=wdir + "base.en-decoder.int8.onnx", tokens=wdir + "base.en-tokens.txt", num_threads=4)
voice = PiperVoice.load(model)
NUM = {"zero": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10", "twelve": "12", "thirty": "30", "forty": "40", "fifty": "50"}
# 同じ音・ほぼ同じ音に聞こえる語（認識がこう出たら合格とする）
SAME = {"heed": "heat he'd", "weary": "wary", "barren": "baron", "vain": "vane vein", "seize": "seas sees", "earnest": "ernest", "dock": "doc", "graze": "grays greys",
        "lease": "least", "stale": "stail", "accord": "a cord", "wholesale": "whole sale", "foresight": "for sight 4 site", "envelop": "envelope", "commend": "command", "heap": "heep", "biased": "biasd", "thaw": "thor", "foe": "faux"}
def norm(t):
    t = t.lower().replace("-", " ").replace("'s", " s")
    return [NUM.get(w, w) for w in re.sub(r"[^a-z0-9 ]", "", t).split()]
def asr(a, sr):
    s = rec.create_stream(); s.accept_waveform(sr, a); rec.decode_stream(s); return s.result.text.strip()
def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32), 16000
def synth(text, ls):
    ch = list(voice.synthesize(text, syn_config=SynthesisConfig(speaker_id=M.SPEAKER, length_scale=ls)))
    a = np.concatenate([c.audio_float_array for c in ch]).astype(np.float32); sr = ch[0].sample_rate
    a = a / max(1e-6, float(np.max(np.abs(a)))) * 0.85
    return np.concatenate([np.zeros(int(sr * 0.08), np.float32), a, np.zeros(int(sr * 0.12), np.float32)]), sr
def write(path, a, sr):
    tmp = path + ".wav"
    with wave.open(tmp, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((a * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-ac", "1", "-ar", "22050", "-b:a", "40k", "-map_metadata", "-1", path], check=True); os.remove(tmp)
def word_ok(w, hyp):
    h = norm(hyp); return h == [w] or " ".join(h) in SAME.get(w, "").split(" ") or " ".join(h) == SAME.get(w)
def sent_diff(ex, hyp):
    ref, h = norm(ex.replace("*", "")), norm(hyp)
    ops = difflib.SequenceMatcher(a=ref, b=h).get_opcodes()
    d = [(" ".join(ref[i1:i2]), " ".join(h[j1:j2])) for tag, i1, i2, j1, j2 in ops if tag != "equal"]
    return [x for x in d if not re.search(r"yoshida|duo", x[0])]

badw, bads, fixed = [], [], 0
for w, ex in M.entries():
    if only and w not in only: continue
    wt, st = M.texts(w, ex)
    p = os.path.join(M.OUT, "w", w + ".mp3"); hyp = asr(*load(p))
    if not word_ok(w, hyp):
        for _ in range(6):
            a, sr = synth(wt, M.LEN_WORD); h2 = asr(a, sr)
            if word_ok(w, h2): write(p, a, sr); fixed += 1; hyp = None; break
        if hyp is not None: badw.append("%s→%s" % (w, hyp))
    p = os.path.join(M.OUT, "s", w + ".mp3"); d = sent_diff(ex, asr(*load(p)))
    if d:
        best = d
        for _ in range(3):
            a, sr = synth(st, M.LEN_SENT); d2 = sent_diff(ex, asr(a, sr))
            if len(d2) < len(best): write(p, a, sr); best = d2; fixed += 1
            if not best: break
        if best: bads.append((w, best))
print("作り直した数", fixed)
print("単語：まだ認識が合わないもの", len(badw)); print("  ".join(badw))
print("例文：まだ認識が合わないもの", len(bads))
for w, d in bads: print(" ", w, d)
