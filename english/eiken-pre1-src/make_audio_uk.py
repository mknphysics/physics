#!/usr/bin/env python3
# 英検準1級 英単語ゲームの「イギリス英語の単語の発音」ファイルを作るスクリプト（例文はアメリカ英語の声だけ）
#   声：Piper TTS の en_GB-cori-medium（LibriVox の朗読から作られた声。パブリックドメイン）
#   使い方： python3 make_audio_uk.py <en_GB-cori-medium.onnx> <sherpa-onnx-whisper-base.en のフォルダー> [単語 …]
#   出力：../audio/pre1/wuk/<単語>.mp3
#   ・ふつうはつづりから読ませる。ask / dance などの「ɑː」になる語や、品詞・アクセントで読み方が変わる語は、
#     ipauk-NN.txt の発音記号（イギリス英語）から音を指定して読ませる（SAY_IPA）
#   ・作った音声を音声認識（Whisper base.en）で聞き取らせ、聞き取れないときは作り直す（合成は毎回少しちがう）
#   ・文や設定が変わったものだけ作り直す（audio-manifest-uk.json に記録）
import sys, os, re, glob, json, hashlib, subprocess, wave, difflib
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "audio", "pre1", "wuk")
LEN_WORD, VERSION, TRIES = 1.2, "uk1", 6
V = "ɑæɔaeɪoʊəʌiu"
# 発音記号から読ませる語：æ→ɑː の語
BATH = """ask task mask basket after craft draft shaft staff graph photograph paragraph autograph telegraph branch avalanche dance chance glance
enhance advance advantage answer plant grant slant chant command demand reprimand example sample clasp grasp gasp contrast forecast broadcast
outcast overcast downcast pastime passport surpass bypass pasture disaster disastrous master masterpiece plaster castle fasten nasty vast last fast past
cast blast pass class glass grass path bath half calf behalf laugh laughter aunt transplant implant enchant rather banana morale panorama exasperate
ghastly aghast stance outlast steadfast rascal lance trance flask casket bask raft graft daft disadvantage slander impassable""".split()
# 発音記号から読ませる語：つづりから読ませると品詞やアクセントが合わない語
SAY_IPA = set(BATH) | set("""anarchy minute alternate upbringing formidable excerpt entrepreneur patriot interrupt recollect dislocate premature bow dissolve
resilient resistant absorb overestimate returnee upcoming outgoing outsource multiple diagnose drowsy transaction transition decode predate remodel
revitalize reproduce relocate posture wholesome nonetheless problematic escort elaborate gratuity attribute recall insult medieval articulate patent
brochure exile frustrated console update upgrade refund extract exploit torment implement""".split())
# 同じ音・ほぼ同じ音に聞こえる語（認識がこう出たら合格とする）
SAME = {"heed": "heat he'd", "weary": "wary", "barren": "baron", "vain": "vane vein", "seize": "seas sees", "earnest": "ernest", "dock": "doc", "graze": "grays greys",
        "lease": "least", "accord": "a cord", "wholesale": "whole sale", "foresight": "for sight", "envelop": "envelope", "heap": "heep", "thaw": "thor", "foe": "faux"}

def uk_ipa():
    out = {}
    for f in sorted(glob.glob(os.path.join(HERE, "ipauk-[0-9]*.txt"))):
        for line in open(f, encoding="utf8"):
            line = line.strip()
            if not line or line.startswith("#"): continue
            w, t = line.split("|"); out[w] = t.split(";")[0].split(":")[-1]
    return out

def to_phonemes(t):
    """ipauk の書き方 → Piper（espeak-ng en-gb）の音の記号"""
    if "'" not in t: t = re.sub("([" + V + "])", r"'\1", t, count=1)
    t = t.replace("əː", "ɜː").replace("ɪə", "iə")
    out = ""
    for i, ch in enumerate(t):
        nx = t[i + 1] if i + 1 < len(t) else ""
        if ch == "e" and nx not in ("ɪ", "ə"): out += "ɛ"
        elif ch == "æ": out += "a"
        elif ch == "ɔ" and nx not in ("ː", "ɪ"): out += "ɒ"
        elif ch == "r": out += "ɹ"
        elif ch == "'": out += "ˈ"
        elif ch == "`": out += "ˌ"
        else: out += ch
    return out

def words():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "[0-9]*.txt"))):
        for line in open(f, encoding="utf8"):
            p = line.rstrip("\n").split("|")
            if len(p) == 5: out.append(p[0].strip())
    return out

def texts(w, ipa):
    """読ませ方の候補（上から順にためす）"""
    ph = "[[ " + to_phonemes(ipa[w]) + " ]]."
    plain = [w[0].upper() + w[1:] + ".", w + ".", w[0].upper() + w[1:] + "!"]
    return [ph] if w in SAY_IPA else plain + [ph]

def key(w, ipa): return hashlib.sha1(("%s|%s|%s" % (VERSION, LEN_WORD, "|".join(texts(w, ipa)))).encode("utf8")).hexdigest()[:12]
def norm(t): return re.sub(r"[^a-z0-9 ]", "", t.lower().replace("-", " ")).split()
def word_ok(w, hyp):
    h = " ".join(norm(hyp)); return h == w.replace("-", " ") or h == w.replace("-", "") or h in SAME.get(w, "").split(" ") or h == SAME.get(w)

_voice = _rec = None
def job(a):
    global _voice, _rec
    w, cands, model, wdir = a
    from piper import PiperVoice, SynthesisConfig
    import sherpa_onnx
    if _voice is None:
        _voice = PiperVoice.load(model)
        _rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=wdir + "base.en-encoder.int8.onnx", decoder=wdir + "base.en-decoder.int8.onnx", tokens=wdir + "base.en-tokens.txt", num_threads=1)
    best = None
    for n in range(TRIES):
        text = cands[min(n // 2, len(cands) - 1)] if len(cands) > 1 else cands[0]
        ch = list(_voice.synthesize(text, syn_config=SynthesisConfig(length_scale=LEN_WORD)))
        au = np.concatenate([c.audio_float_array for c in ch]).astype(np.float32); sr = ch[0].sample_rate
        au = au / max(1e-6, float(np.max(np.abs(au)))) * 0.85
        s = _rec.create_stream(); s.accept_waveform(sr, au); _rec.decode_stream(s); hyp = s.result.text.strip()
        ok = word_ok(w, hyp); score = 2.0 if ok else difflib.SequenceMatcher(a=w, b=" ".join(norm(hyp))).ratio()
        if best is None or score > best[0]: best = (score, au, sr, hyp, text)
        if ok: break
    score, au, sr, hyp, text = best
    au = np.concatenate([np.zeros(int(sr * 0.08), np.float32), au, np.zeros(int(sr * 0.12), np.float32)])
    path = os.path.join(OUT, w + ".mp3"); tmp = path + ".wav"
    with wave.open(tmp, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((au * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-ac", "1", "-ar", "22050", "-b:a", "40k", "-map_metadata", "-1", path], check=True)
    os.remove(tmp)
    return w, score >= 2.0, hyp, text

if __name__ == "__main__":
    model, wdir = sys.argv[1], sys.argv[2].rstrip("/") + "/"
    only = set(sys.argv[3:])
    os.makedirs(OUT, exist_ok=True)
    mpath = os.path.join(HERE, "audio-manifest-uk.json")
    man = json.load(open(mpath)) if os.path.exists(mpath) else {}
    ipa = uk_ipa(); jobs = []
    skip = set(l.strip() for l in open(os.path.join(HERE, "uk-device-voice.txt"), encoding="utf8") if l.strip() and not l.startswith("#"))
    for w in words():
        if w in skip:   # 機械チェックに合わなかった語：ファイルを置かず、端末の読み上げにまかせる
            if os.path.exists(os.path.join(OUT, w + ".mp3")): os.remove(os.path.join(OUT, w + ".mp3"))
            continue
        if only and w not in only: continue
        k = key(w, ipa)
        if only or man.get(w) != k or not os.path.exists(os.path.join(OUT, w + ".mp3")): jobs.append((w, texts(w, ipa), model, wdir))
    print("作る音声：%d 個" % len(jobs), flush=True)
    bad = []
    with Pool(4) as pool:
        for n, (w, ok, hyp, text) in enumerate(pool.imap_unordered(job, jobs), 1):
            man[w] = key(w, ipa)
            if not ok: bad.append("%s→%s 〔%s〕" % (w, hyp, text))
            if n % 100 == 0: print(n, flush=True)
    json.dump(man, open(mpath, "w"), indent=0, sort_keys=True)
    print("認識が合わなかったもの：%d 個" % len(bad)); print("\n".join(sorted(bad)))
