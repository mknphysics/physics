// =============================================
//  設定ファイル（ここだけ書きかえればOK）
// =============================================
const CONFIG = {
  // サイトの名前（ページ左上とタブに表示されます）
  siteTitle: "物理のHP",

  // トップページの大きな見出しと説明
  // 見出しの中で *（半角アスタリスク）ではさんだところが、青むらさきの色になります。\n で改行
  heroTitle: "物理で*遊ぶ*。",
  heroText: "大学入試問題と物理シミュレーション",

  // ↓↓↓ Googleスプレッドシートを「ウェブに公開（CSV）」したURL ↓↓↓
  sheetCsvUrl: "https://docs.google.com/spreadsheets/d/e/2PACX-1vQc0YLa2m16LuWB4iHzAj3BDn2nthRvx7Bm7GwQcZsVfzEyHlWSDk2GLQsEhIqsmI9VdMXOMPoX6B70/pub?gid=1816583427&single=true&output=csv",

  // 質問箱の「質問への回答」：スプレッドシートの「回答」タブ（ウェブに公開したCSV）
  answersCsvUrl: "https://docs.google.com/spreadsheets/d/e/2PACX-1vQc0YLa2m16LuWB4iHzAj3BDn2nthRvx7Bm7GwQcZsVfzEyHlWSDk2GLQsEhIqsmI9VdMXOMPoX6B70/pub?gid=390186708&single=true&output=csv",

  // ↓↓↓ 質問箱：Apps Scriptを「ウェブアプリ」としてデプロイしたURLを貼ります ↓↓↓
  // 空のままだと「準備中」と表示されます。（やり方は 使い方ガイド.md の「質問箱」）
  questionUrl: "https://script.google.com/macros/s/AKfycbzTRMAtQgEXKkmxsSEvKpAjhOmPvIidU2UEJ8Z5sslN5gSkRO6vfw96nw0YQoX22LEc/exec",

  // ↓↓↓ 英検アプリ：生徒のID・パスワードを確かめる Apps Script（ウェブアプリ）のURL ↓↓↓
  // 空のままだと、英語のページはいままでどおりサイトのパスワードで開きます。
  // URLを入れると、英語のページ（english/）は生徒ごとのIDとパスワードでログインするようになります。
  studentUrl: "",

  // アニメーション集の分野（この順番で並びます）
  categories: ["力学", "電磁気学", "熱力学", "波動", "原子"],

  // 過去問研究の見出しの右に出る、ほかの教科のボタン（教科: [はじめから出しておく大学タブ]）
  // 中身はシートの行：「分野」に教科名、「大学」に大学名（「共通テスト」など）、「年」、タグに「第1問」
  examSubjects: {
    "英語": ["共通テスト", "東京大学"],
    "数学": [],
    "化学": [],
  },

  // 過去問研究で大学を押すと出る「出題一覧表」の年度の範囲
  // from より古い年がサイトにあれば、その年までの年をすべて出します（ない年は「まだ」）。to を書かないと、いちばん新しい年まで。
  examTable: {
    from: 2015,
    ranges: { "センター試験": { to: 2020 }, "共通テスト": { from: 2021 } },
    // 学部などで分ける大学：[ボタンの名前, 英語]。問題のタグに学部名を書く（書いていない問題は最初のボタンに入る）
    groups: {
      "慶應義塾大学": [["理工学部", "Science and Technology"], ["医学部", "Medicine"]],
      "早稲田大学": [["理工学部", "Science and Engineering"], ["教育学部", "Education"]],
    },
    // 1つのタブにまとめる試験：タブの名前: [[シートの「大学」, ボタンの名前, 英語], …]（最初がはじめに出る）
    merge: {
      "共テ・センター": [["共通テスト", "共テ", "Common Test"], ["センター試験", "センター", "Center Test"]],
    },
    // 列を分野ではなく 第1問・第2問… にする試験（分野は色で見分ける）
    byQuestion: ["共通テスト", "センター試験"],
    // 本試・追試のある試験：タグ「追試」の問題は「追試」ボタンの表に出ます（追試の問題が1つもなければボタンは出ません）
    retake: ["共通テスト", "センター試験"],
    mergeEn: { "共テ・センター": "Common Test / Center Test" },
    // まとめたタブに「予想」のボタンを足す：key がボタンの名前、src が文章（書き方は overview/tokyotech.md と同じ）
    predict: {
      "共テ・センター": { key: "予想(AI)", en: "Forecast (AI)", src: "overview/kyotsu2027.md", uni: "共通テスト" },
    },
    // まとめたタブに、別のページへのボタンを足す（自動採点：60分で解いてマークして自動採点）
    links: {
      "共テ・センター": { key: "自動採点", en: "Auto-grading", href: "honban.html" },
    },
    // 前期・後期のボタンを出す大学（シートに「後期」タグの問題がある大学は自動で出ます）
    // lateTo：後期試験があった最後の年。note：ボタンの横に出る一言
    stages: {
      "東京大学": { lateTo: 2015, note: "後期試験は2016年度入試で廃止", noteEn: "Second-round exam ended in 2016" },
      "東京科学大学（旧 東京工業大学）": { lateTo: 2020, note: "後期試験は2021年度入試で廃止", noteEn: "Second-round exam ended in 2021" },
    },
  },

  // ↓↓↓ 大学ごとの「概要」（出題傾向の文章）↓↓↓
  // ここに 大学名: "文章のファイル" を足すと、過去問研究の一覧表の画面に「概要」ボタンが出ます。
  // 文章は overview フォルダの .md ファイルです（書き方は overview/tokyotech.md が見本）。
  examOverview: {
    "東京科学大学（旧 東京工業大学）": "overview/tokyotech.md",
  },

  // 一覧表の問題数の右に出す小さい注意書き（大学ごと）
  examNotes: {
    "千葉大学": { ja: "※学部でどの大問を解くのかは各自できちんと調べてください。", en: "* Please check for yourself which problems your faculty has to answer." },
  },

  // ↓↓↓ 大学ごとの外部リンク（一覧表の画面に小さいボタン、新しいタブで開く）↓↓↓
  // 大学名: [{ label: "ボタンの名前", labelEn: "英語の名前", url: "https://..." }, ...]
  examLinks: {
    "東京科学大学（旧 東京工業大学）": [
      { label: "入試データ", labelEn: "Exam data", url: "https://www.yozemi.ac.jp/nyushi/data/tokyokogyo/tokyokogyo_data_3.html" },
    ],
  },

  // ↓↓↓ パスワード：パスワードそのものではなく「SHA-256」という方式で変換した値を入れます ↓↓↓
  // ※ パスワードはサイトの「管理」ページから変えられます（そちらが優先されます）。
  //   ここの値は、管理ページで一度も変えていないとき／Apps Script に届かないときの予備です。
  passwordHash: "1be2e452b46d7a0d9656bbb1f768e8248eba1b75baed65f5d99eafa948899a6a",

  // ↓↓↓ 訪問者数：GoatCounter（無料）に登録したときの「コード名」（例："mknphysics"）↓↓↓
  // 空のままだと数えません。
  goatcounterCode: "mknphysics",

  // ↓↓↓ 今日の一言（トップページの上に小さく出ます）。空 "" にすると表示しません ↓↓↓
  todayWord: "VIVANTをいまだに2分くらいしか見れてない",
  todayWordEn: "", // 英語表示のときの一言（空なら日本語のまま出ます）

  // ↓↓↓ パスワード画面の一言（パスワード入力欄の上に出ます）。空 "" にすると表示しません ↓↓↓
  // ※ ふだんは「管理」ページで書きかえます（そちらが優先されます）。ここは予備です。
  gateWord: "",
  gateWordEn: "", // 英語表示のときの一言（空なら日本語のまま出ます）

  // ↓↓↓ リンク集（メニューの「リンク集」）↓↓↓
  // 1つのリンク = { name: "大学名", nameEn: "英語名", url: "URL", note: "ひとこと", noteEn: "英語のひとこと" }
  // 過去問そのものではなく入試情報のページなら info: true をつけると「入試情報」の印がつきます
  // 足したいときは { … }, の行をコピーして書きかえるだけ。グループ（見出し）も同じようにコピーで増やせます。
  links: [
    {
      group: "旧帝大", groupEn: "Former Imperial Universities",
      items: [
        { name: "北海道大学", nameEn: "Hokkaido University", url: "https://www.hokudai.ac.jp/admission/faculty/general/R8examanswer.html", note: "一般選抜の試験問題・正解・解答例（令和8年度）", noteEn: "General admission: questions and answers (2026)" },
        { name: "東北大学", nameEn: "Tohoku University", url: "https://www.tnc.tohoku.ac.jp/kakomon.php", note: "アドミッション機構の過去問ページ", noteEn: "Past exams (Admission Center)" },
        { name: "東京大学", nameEn: "The University of Tokyo", url: "https://www.u-tokyo.ac.jp/ja/admissions/undergraduate/e01_04.html", note: "これまでの試験問題・解答等の公表", noteEn: "Past questions and answers" },
        { name: "名古屋大学", nameEn: "Nagoya University", url: "https://www.nagoya-u.ac.jp/admissions/exam/data/answer/index.html", note: "試験問題・解答例等", noteEn: "Questions and model answers" },
        { name: "京都大学", nameEn: "Kyoto University", url: "https://www.kyoto-u.ac.jp/ja/admissions/undergrad/past-eq/r8-eq", note: "試験問題・解答例・出題意図（令和8年度）", noteEn: "Questions, answers and aims (2026)" },
        { name: "大阪大学", nameEn: "Osaka University", url: "https://www.osaka-u.ac.jp/ja/admissions/faculty/admission/official.html", note: "過去入試問題の公表状況一覧", noteEn: "List of published past exams" },
        { name: "九州大学", nameEn: "Kyushu University", url: "https://www.kyushu-u.ac.jp/ja/admission/faculty/general/", info: true, note: "過去問の公開ページはないため、一般選抜の入試情報ページ", noteEn: "No official past-exam page; general admission info" },
      ],
    },
    {
      group: "その他の国立大学", groupEn: "Other national universities",
      items: [
        { name: "東京科学大学（旧 東京工業大学）", nameEn: "Institute of Science Tokyo (formerly Tokyo Tech)", url: "https://admissions.isct.ac.jp/ja/013/undergraduate/examination-questions", note: "過去の入試問題・出題の意図等", noteEn: "Past questions and their aims" },
        { name: "一橋大学", nameEn: "Hitotsubashi University", url: "https://juken.hit-u.ac.jp/admission/info/ito_26.html", note: "入試問題・出題の意図等（令和8年度）", noteEn: "Questions and their aims (2026)" },
        { name: "千葉大学", nameEn: "Chiba University", url: "https://www.chiba-u.jp/admissions/gakubu/past-eq/r8zenki.html", note: "一般選抜（前期日程）過去問題（令和8年度）", noteEn: "General admission (first stage) past questions (2026)" },
        { name: "神戸大学", nameEn: "Kobe University", url: "https://www.office.kobe-u.ac.jp/stdnt-examinavi/juken/past_exam/", note: "過年度入試問題", noteEn: "Past exam questions" },
        { name: "筑波大学", nameEn: "University of Tsukuba", url: "https://ac.tsukuba.ac.jp/examination/exam_questions/", note: "過去問題（年度ごと）", noteEn: "Past questions by year" },
        { name: "名古屋工業大学", nameEn: "Nagoya Institute of Technology", url: "https://www.nitech.ac.jp/examination/gakubu/test.html", note: "入学試験過去問題", noteEn: "Past entrance exam questions" },
      ],
    },
    {
      group: "私立大学", groupEn: "Private universities",
      items: [
        { name: "早稲田大学", nameEn: "Waseda University", url: "https://www.waseda.jp/inst/admission/undergraduate/past-test/", note: "過去の入試問題", noteEn: "Past entrance exams" },
        { name: "慶應義塾大学", nameEn: "Keio University", url: "https://www.keio.ac.jp/ja/admissions/faculty/examinations/general-admissions/", info: true, note: "学部の過去問の公開ページはないため、一般選抜の入試情報ページ", noteEn: "No official past-exam page; general admission info" },
        { name: "上智大学", nameEn: "Sophia University", url: "https://adm.sophia.ac.jp/jpn/gakubu_ippan_ad/ippan_kaitourei/", note: "一般選抜の試験問題・解答例・出題の意図", noteEn: "General admission: questions, answers and aims" },
        { name: "東京理科大学", nameEn: "Tokyo University of Science", url: "https://www.tus.ac.jp/admissions/university/data/", info: true, note: "一般選抜の過去問の公開ページはないため、過去の入試データのページ", noteEn: "No official past-exam page; past admission data" },
      ],
    },
  ],

  // ↓↓↓ リンク集の教科タブだけに出すリンク（大学のリンクより上に並びます）↓↓↓
  // 書き方は links と同じ。"数学": [ … ] のように教科を足せます。
  subjectLinks: {
    "英語": [
      {
        group: "英語辞典", groupEn: "Dictionaries",
        items: [
          { name: "Cambridge Dictionary", url: "https://dictionary.cambridge.org/", note: "英英・英和。例文と発音が見やすい", noteEn: "English and bilingual dictionary with examples and audio" },
          { name: "Oxford Learner's Dictionaries", url: "https://www.oxfordlearnersdictionaries.com/", note: "学習者向けの英英辞典", noteEn: "Learner's English dictionary" },
          { name: "Longman (LDOCE)", url: "https://www.ldoceonline.com/", note: "学習者向けの英英辞典。やさしい説明", noteEn: "Learner's dictionary with simple definitions" },
          { name: "英辞郎 on the WEB", nameEn: "Eijiro on the WEB", url: "https://eow.alc.co.jp/", note: "英和・和英。用例やイディオムがとても多い", noteEn: "English–Japanese dictionary with many examples" },
        ],
      },
      {
        group: "英文ニュース・記事を読む", groupEn: "Read news and articles",
        items: [
          { name: "BBC News", url: "https://www.bbc.com/news", note: "イギリスのニュース。世界のできごとを幅広く", noteEn: "British news on world events" },
          { name: "TIME", url: "https://time.com/", note: "アメリカの雑誌。社会・科学・政治の記事", noteEn: "American magazine: society, science and politics" },
          { name: "The Economist", url: "https://www.economist.com/", note: "イギリスの週刊誌。経済・国際の硬めの記事（有料・無料は数本まで）", noteEn: "British weekly on economics and world affairs (paid; a few free articles)" },
          { name: "The Guardian", url: "https://www.theguardian.com/international", note: "イギリスの新聞。論説やコラムも多い", noteEn: "British newspaper with many opinion pieces" },
          { name: "NHK WORLD-JAPAN", url: "https://www3.nhk.or.jp/nhkworld/en/news/", note: "日本のニュースを英語で。話題が身近で読みやすい", noteEn: "Japan's news in English" },
          { name: "The Japan Times", url: "https://www.japantimes.co.jp/", note: "日本の英字新聞。日本の話題を英語で", noteEn: "Japan's English-language newspaper" },
          { name: "Scientific American", url: "https://www.scientificamerican.com/", note: "科学の記事。英検1級の長文に近い話題", noteEn: "Science articles, close to Eiken Grade 1 topics" },
        ],
      },
      {
        group: "英語コーパス", groupEn: "Corpora",
        items: [
          { name: "COCA", url: "https://www.english-corpora.org/coca/", note: "現代アメリカ英語。ジャンル別の使用頻度・コロケーション", noteEn: "Contemporary American English" },
          { name: "BNC", url: "https://www.english-corpora.org/bnc/", note: "イギリス英語（主に1980〜90年代）", noteEn: "British English (mainly 1980s–90s)" },
          { name: "COHA", url: "https://www.english-corpora.org/coha/", note: "1820年からのアメリカ英語。使われ方の変化", noteEn: "Historical American English from 1820" },
          { name: "NOW", url: "https://www.english-corpora.org/now/", note: "ネットのニュース記事。新しい表現に強い", noteEn: "Web news. Good for new expressions" },
          { name: "SKELL", url: "https://skell.sketchengine.eu/", note: "例文とよく一緒に使う語をかんたんに見られる", noteEn: "Simple tool for examples and collocations" },
        ],
      },
      {
        group: "語源・英語史", groupEn: "Etymology",
        items: [
          { name: "Etymonline", url: "https://www.etymonline.com/", note: "語源辞典。起源・初出年・意味の変化", noteEn: "Online Etymology Dictionary" },
          { name: "OED", url: "https://www.oed.com/", note: "オックスフォード英語大辞典。くわしい語史（多くは有料）", noteEn: "Oxford English Dictionary (mostly paid)" },
        ],
      },
      {
        group: "単語の使用頻度", groupEn: "Word frequency",
        items: [
          { name: "Google Books Ngram Viewer", url: "https://books.google.com/ngrams/", note: "本の中での使われ方の移り変わりをグラフで比べる", noteEn: "Graph how often words appear in books" },
        ],
      },
      {
        group: "発音・リスニング", groupEn: "Pronunciation",
        items: [
          { name: "YouGlish", url: "https://youglish.com/", note: "YouTubeの動画で単語の実際の発音を聞ける", noteEn: "Hear words in real YouTube videos" },
        ],
      },
    ],
  },

  // ↓↓↓ その他（メニューの「その他」）：物理以外の教科のストック ↓↓↓
  // ここに書いた教科が、この順番で「その他」のページに並びます。足したいときは "国語" のように足すだけ。
  // 中身は、スプレッドシートに1行足して「分野」にこの教科名（英語・数学・化学 など）を書くと、その教科に入ります。
  otherSubjects: ["英語", "数学", "化学", "大学の物理", "S2026"],
  // 教科の中のタブ。スプレッドシートの「タグ」にタブ名（例：単語）を書いた行が、そのタブに入ります。
  // どのタブ名も書いていない行は「その他」に入ります。ほかの教科にもタブを作るときは "数学": ["…", "…"], の行を足します。
  otherTabs: {
    "英語": ["共通テスト", "２次・私大", "単語", "熟語", "英検", "その他"],
  },
  // タブの中に、まだ中身がなくても先に出しておくしぼりこみボタン（"教科/タブ": [ボタン名…]、左からこの順）。
  // 中身は、シートの「タグ」にボタン名（例：1級）を書いた行が入ります。
  otherTagButtons: {
    "英語/単語": ["1級", "準1級", "2級"],
    "英語/英検": ["1級", "準1級", "2級"],
  },
  otherTagButtonsEn: { "1級": "Grade 1", "準1級": "Grade Pre-1", "2級": "Grade 2" },
  // 教科の中を「分野のボタン」で分ける教科。fields が分野のボタン、tabs が各分野の中のタブです。
  // スプレッドシートの「タグ」に、分野名とタブ名を「、」で区切って書きます（例：量子力学、基礎知識）。
  otherFields: {
    "大学の物理": {
      fields: ["量子力学", "力学", "電磁気学", "熱力学", "統計力学", "解析力学", "素粒子物理学", "相対論"],
      tabs: ["基礎知識", "問題"],
      // 分野の中をさらに分けるボタン（例：相対論 →「LC」→ 章ごと）。
      // シートの「タグ」に、ボタン名（LC）と章（第2章）を書いた行が入ります（例：相対論、LC、第2章、問題）。
      // chapters は [タグに書く名前, 章の名前, 英語の名前]。
      groups: {
        "相対論": [{
          name: "LC",
          chapters: [
            ["第1章", "はじめに", "Introduction"],
            ["第2章", "特殊相対性理論", "Special Relativity"],
            ["第3章", "ローレンツ変換", "The Lorentz Transformation"],
            ["第4章", "ローレンツ変換の「見える化」", "Visualizing the Lorentz Transformation"],
            ["第5章", "相対性理論に基づく諸現象", "Phenomena Based on Relativity"],
            ["第6章", "相対性理論に必要な数学ツール", "Mathematical Tools for Relativity"],
            ["第7章", "相対論的な電磁気学", "Relativistic Electromagnetism"],
            ["第8章", "相対論的な電磁気学に基づく諸現象", "Phenomena Based on Relativistic Electromagnetism"],
            ["第9章", "相対論的な力学", "Relativistic Mechanics"],
            ["第10章", "相対論的な力学に基づく諸現象", "Phenomena Based on Relativistic Mechanics"],
          ],
        }],
      },
    },
    // S2026 は章のボタン。シートの「タグ」に章（例：第Ⅰ章）を書いた行が、その章に入ります。
    // looks は、章のボタンに使う絵と色（どの分野と同じにするか）。
    "S2026": {
      fields: ["序章", "第Ⅰ章 力学Ⅰ", "第Ⅱ章 力学Ⅱ", "第Ⅲ章 熱力学", "第Ⅳ章 波動", "第Ⅴ章 電気", "第Ⅵ章 磁気", "第Ⅶ章 原子", "巻末"],
      tabs: [],
      unit: ["章", "chapter"],
      looks: {
        "序章": "S2026", "第Ⅰ章 力学Ⅰ": "力学", "第Ⅱ章 力学Ⅱ": "力学", "第Ⅲ章 熱力学": "熱力学", "第Ⅳ章 波動": "波動",
        "第Ⅴ章 電気": "電磁気学", "第Ⅵ章 磁気": "電磁気学", "第Ⅶ章 原子": "原子", "巻末": "S2026",
      },
    },
  },

  // フッターに表示する文字
  footerText: "© 物理のHP",

  // ↓↓↓ 英語表示（右上の「EN」ボタン）のときに使う文字 ↓↓↓
  siteTitleEn: "Physics HP",
  heroTitleEn: "*Play* with physics.",
  heroTextEn: "University entrance exam problems and physics simulations",
  footerTextEn: "© Physics HP",
};
