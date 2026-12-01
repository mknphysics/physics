#!/usr/bin/env python3
# 英検準1級 単語ゲームの発音ファイル（単語・例文）を作るスクリプト
#   声：Piper TTS の en_US-libritts_r-medium（LibriTTS-R, CC BY 4.0）の話者 6
#   使い方： python3 make_audio.py <モデルの .onnx のパス>
#   出力：../audio/pre1/w/<単語>.mp3（単語）と ../audio/pre1/s/<単語>.mp3（例文）
#   文や設定が変わったものだけ作り直します（audio-manifest.json に記録）
import sys, os, re, glob, json, hashlib, subprocess, wave
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "audio", "pre1")
SPEAKER, LEN_WORD, LEN_SENT, VERSION = 6, 1.2, 1.25, "v1"
# 単語だけを読むとき、品詞に合わない読み方になる語は発音記号で指定する
WORD_SAY = {
    "minute": "[[ maɪnˈuːt ]]", "escort": "[[ ɛskˈɔːɹt ]]", "transplant": "[[ tɹˈænsplænt ]]",
    "alternate": "[[ ˈɔːltɚnˌeɪt ]]", "elaborate": "[[ ᵻlˈæbɚɹət ]]", "gratuity": "[[ ɡɹətˈuːᵻɾi ]]",
    "attribute": "[[ ɐtɹˈɪbjuːt ]]", "interrupt": "[[ ˌɪntɚɹˈʌpt ]]", "recall": "[[ ɹᵻkˈɔːl ]]", "insult": "[[ ɪnsˈʌlt ]]",
    "recollect": "[[ ɹˌɛkəlˈɛkt ]]", "medieval": "[[ mˌɛdɪʲˈiːvəl ]]", "articulate": "[[ ɑːɹtˈɪkjʊlət ]]", "excerpt": "[[ ˈɛksɜːpt ]]", "patent": "[[ pˈæthənt ]]", "brochure": "[[ bɹoʊʃˈʊɹ ]]", "exile": "[[ ˈɛksaɪl ]]", "frustrated": "[[ fɹˈʌstɹeɪɾᵻd ]]", "upbringing": "[[ ˈʌpbɹˌɪŋɪŋ ]]",
    "console": "[[ kənsˈoʊl ]]", "dislocate": "[[ dˈɪsloʊkˌeɪt ]]", "premature": "[[ pɹˌiːmətʃˈʊɹ ]]",
    "update": "[[ ʌpdˈeɪt ]]", "upgrade": "[[ ˌʌpɡɹˈeɪd ]]", "refund": "[[ ɹˈiːfʌnd ]]", "extract": "[[ ɛkstɹˈækt ]]", "reproduce": "[[ ɹˌiːpɹədˈuːs ]]",
    "bow": "[[ bˈaʊ ]]", "exploit": "[[ ɛksplˈɔɪt ]]", "predate": "[[ pɹˌiːdˈeɪt ]]", "torment": "[[ tɔːɹmˈɛnt ]]", "relocate": "[[ ɹˌiːlˈoʊkeɪt ]]",
    "overestimate": "[[ ˌoʊvɚɹˈɛstᵻmˌeɪt ]]", "implement": "[[ ˈɪmplɪmˌɛnt ]]", "returnee": "[[ ɹᵻtˌɜːnˈiː ]]", "multiple": "[[ mˈʌltɪpəl ]]",
}
# 例文の中の読みかえ（全体）と、単語ごとの読みかえ
SENT_SUB_ALL = [("Yoshida", "Yo-sheeda")]
SENT_SUB = {
    "minute": [("minute", "my-noot")],
    "transplant": [("heart transplant", "heart [[ tɹˈænsplænt ]]")],
    "articulate": [("articulate", "[[ ɑːɹtˈɪkjʊlət ]]")],
    "excerpt": [("excerpt", "[[ ˈɛksɜːpt ]]")],
    "interrupt": [("interrupted", "[[ ˌɪntɚɹˈʌptᵻd ]]")],
    "recollect": [("recollect", "[[ ɹˌɛkəlˈɛkt ]]")],
    "medieval": [("medieval", "[[ mˌɛdɪʲˈiːvəl ]]")],
    "abridged": [("Duo read", "Duo [[ ɹˈɛd ]]")],
    "brochure": [("only read", "only [[ ɹˈɛd ]]")],
    "attribute": [("attributes", "[[ ɐtɹˈɪbjuːts ]]")],
    "frustrated": [("frustrated", "[[ fɹˈʌstɹeɪɾᵻd ]]")],
    "upbringing": [("upbringing", "[[ ˈʌpbɹˌɪŋɪŋ ]]")],
    "immeasurable": [("all-you-can-eat buffet", "all you can eat [[ bəfˈeɪ ]]")],
    "reproduce": [("reproduce", "[[ ɹˌiːpɹədˈuːs ]]")],
    "predate": [("predates", "[[ pɹˌiːdˈeɪts ]]")],
    "relocate": [("relocated", "[[ ɹˌiːlˈoʊkeɪɾᵻd ]]")],
    "returnee": [("returnee", "[[ ɹᵻtˌɜːnˈiː ]]")],
    "multiple": [("multiple", "[[ mˈʌltɪpəl ]]")],
    "dislocate": [("dislocated", "[[ dˈɪsloʊkˌeɪɾᵻd ]]")],
    "premature": [("premature", "[[ pɹˌiːmətʃˈʊɹ ]]")],
}

def entries():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "[0-9]*.txt"))):
        for line in open(f, encoding="utf8"):
            p = line.rstrip("\n").split("|")
            if len(p) == 5: out.append((p[0].strip(), p[3].strip()))
    return out

def texts(w, ex):
    wt = WORD_SAY.get(w, w[0].upper() + w[1:]) + "."
    st = ex.replace("*", "")
    for a, b in SENT_SUB.get(w, []) + SENT_SUB_ALL: st = st.replace(a, b)
    return wt, st

def key(text, ls): return hashlib.sha1(("%s|%s|%s|%s" % (VERSION, SPEAKER, ls, text)).encode("utf8")).hexdigest()[:12]

_voice = None
def synth(job):
    global _voice
    path, text, ls, model = job
    from piper import PiperVoice, SynthesisConfig
    if _voice is None: _voice = PiperVoice.load(model)
    chunks = list(_voice.synthesize(text, syn_config=SynthesisConfig(speaker_id=SPEAKER, length_scale=ls)))
    sr = chunks[0].sample_rate
    a = np.concatenate([c.audio_float_array for c in chunks]).astype(np.float32)
    a = a / max(1e-6, float(np.max(np.abs(a)))) * 0.85
    a = np.concatenate([np.zeros(int(sr * 0.08), np.float32), a, np.zeros(int(sr * 0.12), np.float32)])
    tmp = path + ".wav"
    with wave.open(tmp, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((a * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-ac", "1", "-ar", "22050", "-b:a", "40k", "-map_metadata", "-1", path], check=True)
    os.remove(tmp)
    return path

if __name__ == "__main__":
    model = sys.argv[1]
    os.makedirs(os.path.join(OUT, "w"), exist_ok=True); os.makedirs(os.path.join(OUT, "s"), exist_ok=True)
    mpath = os.path.join(HERE, "audio-manifest.json")
    man = json.load(open(mpath)) if os.path.exists(mpath) else {}
    jobs, new = [], {}
    for w, ex in entries():
        wt, st = texts(w, ex)
        for kind, text, ls in (("w", wt, LEN_WORD), ("s", st, LEN_SENT)):
            path = os.path.join(OUT, kind, w + ".mp3"); k = key(text, ls); new[kind + "/" + w] = k
            if man.get(kind + "/" + w) != k or not os.path.exists(path): jobs.append((path, text, ls, model))
    print("作る音声：%d 個" % len(jobs), flush=True)
    with Pool(4) as pool:
        for n, _ in enumerate(pool.imap_unordered(synth, jobs), 1):
            if n % 100 == 0: print(n, flush=True)
    json.dump(new, open(mpath, "w"), indent=0, sort_keys=True)
    print("OK")
