// 選択肢の意味に英単語のカタカナ読み（parameter →「パラメーター」など）が入っていると答えがバレるので、選択肢でだけけずる（全級共通）
(function () {
  var R = {}, T = "ア a イ i ウ u エ e オ o カ ka キ ki ク ku ケ ke コ ko ガ ga ギ gi グ gu ゲ ge ゴ go サ sa シ shi ス su セ se ソ so ザ za ジ ji ズ zu ゼ ze ゾ zo タ ta チ chi ツ tu テ te ト to ダ da ヂ ji ヅ zu デ de ド do ナ na ニ ni ヌ nu ネ ne ノ no ハ ha ヒ hi フ fu ヘ he ホ ho バ ba ビ bi ブ bu ベ be ボ bo パ pa ピ pi プ pu ペ pe ポ po マ ma ミ mi ム mu メ me モ mo ヤ ya ユ yu ヨ yo ラ ra リ ri ル ru レ re ロ ro ワ a ヲ o ン n ヴ bu ァ a ィ i ゥ u ェ e ォ o ャ ya ュ yu ョ yo ッ  ー ".split(" ");
  for (var i = 0; i + 1 < T.length; i += 2) R[T[i]] = T[i + 1];
  function sk(s) { // 子音の並び（にごる・にごらないは区別しない）
    return s.replace(/sh|ch|j|z|t|d/g, "s").replace(/f/g, "h").replace(/g/g, "k").replace(/b|v/g, "p").replace(/[aeiouyw]/g, "").replace(/(.)\1+/g, "$1");
  }
  function kana(s) { var o = ""; for (var i = 0; i < s.length; i++) o += R[s[i]] || ""; return sk(o); }
  function eng(w, alt) {
    w = w.toLowerCase().replace(/[^a-z]/g, "");
    w = w.replace(/tch/g, "s").replace(/ch/g, alt ? "k" : "s").replace(/sh/g, "s").replace(/ph/g, "f").replace(/th/g, "s").replace(/gh/g, "").replace(/ck/g, "k").replace(/qu/g, "kw").replace(/x/g, "ks")
      .replace(/c(?=[eiy])/g, "s").replace(/c/g, "k").replace(/q/g, "k").replace(/g(?=[eiy])/g, alt ? "g" : "j").replace(/l/g, "r").replace(/([^aeiou])h/g, "$1").replace(/h$/, "").replace(/m(?=[pb])/g, "n");
    if (alt) w = w.replace(/([aeiou])r(?![aeiou])/g, "$1");
    return sk(w);
  }
  function lcs(a, b) { var p = [], i, j; for (j = 0; j <= b.length; j++) p[j] = 0; for (i = 1; i <= a.length; i++) { var d = 0; for (j = 1; j <= b.length; j++) { var t = p[j]; p[j] = a[i - 1] === b[j - 1] ? d + 1 : Math.max(p[j], p[j - 1]); d = t; } } return p[b.length]; }
  function close(a, b) {
    if (!a || !b) return false;
    if (a.length === 1 || b.length === 1) return a === b;
    var n = Math.min(a.length, b.length), m = lcs(a, b);
    if (a[0] !== b[0]) return m === a.length && b.length <= a.length + 1;
    return m >= Math.max(2, Math.ceil(n * 0.75));
  }
  window.kanaHit = function (run, w) { var a = kana(run); return close(a, eng(w)) || close(a, eng(w, 1)); };
  window.kanaSk = function (r, w) { return [kana(r), eng(w), eng(w, 1)]; };
})();
// 選択肢に出す意味から、英単語そのもののカタカナ読みをけずる
(function () {
  var ADD = { "suite": "スイートルーム", "roll": "ロールパン", "immune system": "システム", "biofuel": "バイオ", "roller-coaster": "ジェットコースター", "sewing machine": "ミシン", "toll-free": "フリーダイヤル" };
  var SKIP = { "token": 1, "grumble": 1, "chatter": 1, "seal": 1, "mole": "モグラ", "termite": 1, "wasp": 1, "pseudonym": 1, "pageant": 1, "exhaust": 1 };
  var RUN = /[ァ-ヴー]{2,}/g;
  function hit(seg, w) {
    var out = seg.replace(/（[^）]*）/g, "");
    return (out.match(RUN) || []).some(function (r) {
      if (ADD[w] && r.indexOf(ADD[w]) >= 0) return true;
      if (SKIP[w] === 1 || SKIP[w] === r) return false;
      return window.kanaHit(r, w);
    });
  }
  function split(s) { var a = [], d = 0, b = ""; for (var i = 0; i < s.length; i++) { var c = s[i]; if (c === "（") d++; if (c === "）") d--; if (c === "、" && !d) { a.push(b); b = ""; } else b += c; } a.push(b); return a; }
  var FIX = {"barricade|〜をバリケードでふさぐ": "〜を障害物でふさぐ", "tackle|〜にタックルする": "〜に（体ごと）ぶつかって止める", "clutch|（車の）クラッチ": "（車の）動力をつないだり切ったりする装置", "dock|（船）をドックに入れる": "（船）を修理用の船着き場に入れる", "buzz|ブザーを鳴らす": "呼び鈴を鳴らす", "fusion|（音楽・料理などの）フュージョン": "（音楽・料理などの）融合したスタイル", "knot|ノット（船・風の速さの単位）": "船・風の速さの単位（1時間に約1.85km）", "domain|（ネットの）ドメイン": "（ネットの）住所にあたる名前", "pose|ポーズをとる": "（写真などのために）姿勢をとる", "hurdle|（競技の）ハードル": "（競技の）障害物", "suite|（ホテルの）スイートルーム": "（ホテルの）続き部屋", "rally|（テニスなどの）ラリー": "（テニスなどの）打ち合いの応酬", "relay|リレー競走": "継走", "circuit|サーキット": "自動車レース場", "extract|エキス": "抽出物", "scan|〜をスキャンする": "〜を機械で読み取る", "crawl|クロール（泳法）": "自由形の泳ぎ方（水をかく泳法）", "tip|〜にチップをわたす": "〜に心づけをわたす", "concept|（基本的な）コンセプト": "（基本的な）考え方", "mineral|ミネラル（栄養素）": "無機質（栄養素）", "spray|スプレー": "噴霧器、しぶき", "label|〜にラベルをはる": "〜に札をはる", "complex|（心の）コンプレックス": "（心の）劣等感", "assist|（スポーツの）アシスト": "（スポーツの）得点の手助け", "instant|（食品が）インスタントの": "（食品が）すぐできる、即席の", "harmony|（音楽の）ハーモニー": "（音楽の）和音、調和", "commercial|（テレビ・ラジオの）コマーシャル": "（テレビ・ラジオの）広告放送", "link|（ウェブの）リンク": "（ウェブの）つながり", "switch|（switch on/off で）スイッチを入れる・切る": "（on/off で）電源を入れる・切る", "puzzle|パズル": "謎、なぞなぞ", "strike|ストライキ": "同盟罷業（労働者が仕事をやめて抗議すること）", "drag|（パソコンで）ドラッグする": "（パソコンで）押さえたまま動かす", "site|（インターネットの）サイト": "（インターネットの）ページの集まり", "match|マッチ（棒）": "（火をつける）付け木", "diet|ダイエットする": "食事制限をする", "pump|ポンプ": "（液体・空気を送る）くみ上げ機", "surf|サーフィンをする": "波乗りをする", "bubble|（経済の）バブル": "（経済の）実体のない好景気", "demonstrate|デモをする": "抗議の行進をする", "horn|（楽器の）ホルン": "（楽器の）角笛のような金管楽器", "bat|（野球などの）バット": "（野球などの）打つ棒", "worm|（コンピュータの）ワーム": "（コンピュータの）自分で増えて広がる悪いプログラム", "organ|（楽器の）オルガン": "（楽器の）鍵盤のある管楽器", "vitamin|ビタミン": "（体に必要な）微量栄養素", "shot|（スポーツの）シュート": "（スポーツの）ゴールをねらって打つこと", "virus|ウイルス": "病原体（細菌より小さいもの）", "virus|（コンピュータ）ウイルス": "（コンピュータに）害をおよぼすプログラム", "virus|（コンピューター）ウイルス": "（コンピューターに）害をおよぼすプログラム", "allergy|アレルギー": "（食べ物・花粉などへの）過敏症", "greenhouse gas|温室効果ガス": "地球を温める気体", "biofuel|バイオ燃料": "生物由来の燃料", "aluminum|アルミニウム": "（軽い銀白色の）金属の一種", "sewing machine|ミシン": "縫う機械", "theme park|テーマパーク": "（1つの題材でつくった）大きな遊園地", "documentary|ドキュメンタリー（番組・映画）": "記録番組・記録映画", "romantic comedy|ラブコメディー、ラブコメ": "恋愛喜劇", "roller-coaster|ジェットコースター": "高速で走る遊園地の乗り物", "reel|（糸・フィルムの）リール": "（糸・フィルムの）巻きわく", "mosaic|モザイク": "寄せ木細工、はめこみ細工", "hitch|ヒッチハイクする": "通りがかりの車に乗せてもらって旅をする", "juggle|〜をジャグリングする": "（いくつものボール）を投げては受ける", "racket|（テニスの）ラケット": "（テニスの）打つ道具", "dribble|（ボールを）ドリブルする": "（ボールを）小きざみにけって・ついて運ぶ", "fathom|ファゾム（水深の単位、約1.8m）": "水深の単位（約1.8m）", "widget|（コンピュータの）ウィジェット": "（コンピュータの）画面上の小さな部品", "lure|（釣りの）ルアー": "（釣りの）疑似餌", "allergen|アレルゲン、アレルギーを起こす物質": "過敏症を起こす物質", "genome|ゲノム（生物の全遺伝情報）": "生物の全遺伝情報", "nucleotide|ヌクレオチド": "核酸を作る単位", "ribonucleic acid|リボ核酸": "RNA（遺伝情報を伝える物質）", "synapse|シナプス": "神経細胞どうしのつなぎ目", "vaccine|ワクチン": "予防接種の薬", "ozone|オゾン": "（酸素原子3つでできた）気体", "cereal|シリアル": "穀物の加工食品", "mantle|（地球の）マントル": "（地球の）地殻と核の間の層", "spectrum|（光の）スペクトル": "（光の）分光した色の帯", "acetylene|アセチレン": "（溶接に使う）可燃性の気体", "amalgam|アマルガム（水銀の合金）": "水銀の合金", "iridium|イリジウム": "（白金に似た）かたい金属元素", "methane|メタン": "（天然ガスの主成分の）気体", "platinum|プラチナ製の": "白金製の", "radium|ラジウム": "放射性の金属元素", "cone|（アイスクリームの）コーン": "（アイスクリームの）円すい形の入れ物", "cylinder|（エンジンの）シリンダー": "（エンジンの）円筒", "radar|レーダー": "電波探知機", "inflation|インフレ（物価の上昇）": "物価の上昇", "bishop|（チェスの）ビショップ": "（チェスの）ななめに動く駒", "caste|カースト": "（インドの）身分制度", "varnish|ニス": "（木などにぬる）つや出し塗料", "varnish|〜にニスを塗る、うわべを飾る": "〜につや出し塗料を塗る、うわべを飾る", "pump|〜をポンプでくみ上げる、（空気）を入れる": "〜をくみ上げる、（空気）を入れる"};   // 「単語|もとの意味」→ 選択肢に出す意味
  window.kanaStrip = function (text, w) {
    if (FIX[w + "|" + text] != null) return FIX[w + "|" + text];
    var segs = split(text), keep = segs.filter(function (s) { return !hit(s, w); });
    return keep.length ? keep.join("、") : text;   // ぜんぶカタカナ読みで FIX にもないときは、そのまま
  };
})();
