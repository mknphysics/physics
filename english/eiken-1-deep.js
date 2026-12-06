// 英検1級「じっくり読む例文」（手で書くファイル。今ある例文とは別に足す、学術的で長めのオリジナル英文）
// 形：{単語: {f: 分野, en: 英文（*見出し語*）, ja: 和訳, g: [[構文の部分, 説明], …], bg: 背景, v: [[語句, 意味], …]}}
// 単語リストで英文を押すと、解説（訳・構文・背景・語句）がぽよっと開く。2026-12-06 サンプル8語
window.EIKEN_1_DEEP = {
  "cognitive": {
    f: "脳と心",
    en: "For most of history, people assumed that the mind was something separate from the body, a soul that merely lived inside it for a while. Only in the last two centuries did we begin to suspect that every thought, memory and fear is produced by electrical signals passing between billions of nerve cells, and that our *cognitive* abilities, however grand they may seem to us, are the work of an organ shaped by millions of years of evolution to help our ancestors find food, avoid danger and get along with one another.",
    ja: "歴史の大半を通じて、人は心を体とは別のもの、つまり、しばらくのあいだ体の中に住んでいるだけの魂だと考えてきた。私たちが、あらゆる思考や記憶や恐れは何十億もの神経細胞のあいだを行き交う電気信号から生まれるのではないか、そして私たちの認知能力は、自分にはどれほど壮大に思えても、祖先が食べ物を見つけ、危険を避け、たがいにうまくやっていけるように何百万年もの進化によって形づくられた一つの器官のしわざなのではないか、と疑いはじめたのは、ここ200年ほどのことにすぎない。",
    g: [
      ["a soul that merely lived inside it", "直前の something separate from the body を言いかえた同格。it は the body。"],
      ["Only in the last two centuries did we begin", "Only ＋ 時を表す語句が文頭に来ると、後ろが疑問文の語順（did we begin）になる倒置。「〜になってはじめて…した」。"],
      ["suspect that A, and that B", "suspect の目的語の that 節が2つならんでいる。2つ目の that を見落とさないこと。suspect that は「〜ではないかと思う」（doubt that は「〜ではないと思う」）。"],
      ["however grand they may seem to us", "however ＋ 形容詞 ＋ S V で「どんなに〜でも」という譲歩。挿入なので、ここを飛ばすと文の骨組み（our cognitive abilities are the work of …）が見える。"],
      ["an organ shaped by … to help our ancestors find …", "shaped は過去分詞で organ を後ろから説明。help O do（O が〜するのを助ける）の do が find / avoid / get along の3つ。"]
    ],
    bg: "17世紀のデカルトは、心と体は別のものだと考えた（心身二元論）。いまの脳科学では、心のはたらきは脳の神経細胞の活動から生まれると考えるのがふつう。脳は体重の約2%しかないのに、体が使うエネルギーの約20%を使う、とても「燃費の悪い」器官。",
    v: [["merely", "ただ〜にすぎない"], ["nerve cell", "神経細胞（= neuron）"], ["get along with", "〜とうまくやっていく"]]
  },
  "hypothesis": {
    f: "地球と生命の歴史",
    en: "Sixty-six million years ago, a rock about ten kilometers wide struck what is now Mexico, and in a geological instant the rulers of the planet were gone. Yet when scientists first proposed this *hypothesis* in 1980, many experts dismissed it as fantasy; it took the discovery of the buried crater a decade later to show that the history of life is shaped not only by slow, steady change but also by sudden accidents from the sky.",
    ja: "6600万年前、幅およそ10キロの岩が現在のメキシコにあたる場所に衝突し、地質学的には一瞬のうちに、この惑星の支配者たちは姿を消した。しかし1980年に科学者たちがはじめてこの仮説を発表したとき、多くの専門家はそれを空想だとして相手にしなかった。生命の歴史をつくるのはゆっくりとした着実な変化だけではなく、空から突然やってくる偶然の出来事でもあるのだと示すには、その10年後に埋もれたクレーターが見つかるのを待たなければならなかった。",
    g: [
      ["struck what is now Mexico", "what は「〜するもの・ところ」。what is now Mexico で「今はメキシコであるところ」。当時はまだメキシコという国がないので、こう言う。"],
      ["in a geological instant", "地質学の時間の物さしで見れば「一瞬で」。実際には何年もかかったかもしれないが、何億年という歴史の中では一瞬、という言い方。"],
      ["dismiss A as B", "A を B だとして退ける・相手にしない。"],
      ["it took A to show that …", "it takes A to do で「〜するには A が必要だ」。ここでは「示すにはクレーターの発見が必要だった」。"],
      ["not only by A but also by B", "not only A but also B。by がそろっていることで、A と B が対等にならんでいるのがわかる。"]
    ],
    bg: "物理学者ルイス・アルバレスと地質学者の息子ウォルターが、世界中の約6600万年前の地層に、地表には少なく隕石に多いイリジウムが濃くふくまれることに気づき、1980年に衝突説を出した。1990年ごろ、メキシコのユカタン半島の地下に直径約180kmのチクシュルーブ・クレーターが確認され、有力な説になった。",
    v: [["geological", "地質学の"], ["dismiss", "退ける、相手にしない"], ["crater", "クレーター"]]
  },
  "catalyst": {
    f: "化学と歴史",
    en: "Roughly half of the nitrogen atoms in your body have, at some point, passed through a factory. In the early twentieth century, chemists learned how to use an iron-based *catalyst* to pull nitrogen out of the air and turn it into fertilizer, and the harvests this made possible now feed billions of people who would otherwise never have been born.",
    ja: "あなたの体の中にある窒素原子のおよそ半分は、どこかの時点で工場を通ってきたものだ。20世紀のはじめ、化学者たちは鉄をもとにした触媒を使って空気から窒素を取り出し、肥料に変える方法を身につけた。それが可能にした収穫は、今や、それがなければ生まれてくることのなかった何十億もの人々を養っている。",
    g: [
      ["have, at some point, passed through", "現在完了（経験）の have と passed のあいだに at some point（どこかの時点で）が入りこんでいる。"],
      ["use A to do", "A を使って〜する。to pull … and (to) turn … の2つ。"],
      ["the harvests this made possible", "harvests のあとに関係代名詞 which が省略。もとは this made the harvests possible（make O C：O を C にする）。this は「空気から肥料を作ること」全体。"],
      ["who would otherwise never have been born", "仮定法過去完了。otherwise は「もしそうでなかったら（＝その収穫がなかったら）」で、if 節の代わり。"]
    ],
    bg: "空気の約78%は窒素だが、植物はそのままでは使えない。1909年ごろドイツのハーバーが、空気中の窒素からアンモニアを作る方法を見つけ、ボッシュが工場で大量生産できるようにした（ハーバー・ボッシュ法）。いまの世界の人口の約半分は、この方法で作った肥料に支えられていると言われる。ハーバーはノーベル賞を受けたが、第一次世界大戦で毒ガスの開発にも関わった。",
    v: [["nitrogen", "窒素"], ["fertilizer", "肥料"], ["harvest", "収穫"]]
  },
  "mortality": {
    f: "医学の歴史",
    en: "In 1854, when cholera was killing hundreds of Londoners, most doctors blamed \"bad air.\" John Snow instead went from door to door recording the deaths, noticed that they clustered around a single water pump, and persuaded officials to remove its handle. It was a quiet moment, but it marked a turning point: humans had begun to see that *mortality* was not simply a matter of fate, but something that careful observation could bring down.",
    ja: "1854年、コレラが何百人ものロンドン市民の命をうばっていたとき、ほとんどの医者は「悪い空気」のせいにした。ジョン・スノウはそうせず、一軒ずつ回って死者を記録し、死者が一つの井戸のポンプのまわりに集まっていることに気づき、役人を説得してそのポンプの取っ手を外させた。それは静かな出来事だったが、一つの転換点となった。人間は、死亡率がただの運命の問題ではなく、注意深い観察によって下げることのできるものだと気づきはじめたのである。",
    g: [
      ["blamed \"bad air\"", "blame A で「A のせいにする」。目的語は責められる「原因」。"],
      ["went …, noticed …, and persuaded …", "動詞が3つならぶ。主語はすべて John Snow。recording は「記録しながら」（分詞構文）。"],
      ["persuade O to do", "O を説得して〜させる。"],
      ["It was a quiet moment, but it marked a turning point:", "コロン（:）のあとで、何が転換点なのかを具体的に説明している。"],
      ["not simply A, but B", "ただの A ではなく B。B の something を that careful observation could bring down（関係代名詞）が説明。bring down は「下げる」。"]
    ],
    bg: "当時は、病気は悪い空気（瘴気）から広がるという考えが主流で、コレラ菌はまだ見つかっていなかった（見つかったのは約30年後）。スノウの地図は、データから病気の原因をさぐる「疫学」のはじまりとされる。死者の位置を点で示した彼の地図はのちにまとめられ、いまも有名。",
    v: [["cholera", "コレラ"], ["cluster", "集まる、かたまる"], ["fate", "運命"]]
  },
  "threshold": {
    f: "環境と社会",
    en: "We tend to imagine that change happens gradually, the way water warms on a stove. But many systems, from lakes and forests to financial markets, behave differently: they absorb pressure quietly for years and then, once a hidden *threshold* is crossed, collapse almost overnight. What makes such moments so dangerous is that by the time we notice them, the way back may already be far harder than the way down.",
    ja: "私たちは、コンロの上で水が温まるように、変化は少しずつ起こるものだと思いがちだ。しかし湖や森林から金融市場にいたるまで、多くのシステムはそうはふるまわない。何年も静かに圧力を吸収しつづけ、そして目に見えない境目をいったん越えると、ほとんど一夜にして崩れてしまう。こうした瞬間がこれほど危険なのは、私たちがそれに気づくころには、もとに戻る道は、落ちてきた道よりもはるかに険しくなっているかもしれないからだ。",
    g: [
      ["the way water warms on a stove", "the way S V で「S が V するように」。ここでは接続詞のように使われている。"],
      ["from A and B to C", "A や B から C にいたるまで。例のはばの広さを示す。"],
      ["they absorb … and then, once …, collapse", "主語 they に動詞 absorb と collapse の2つ。あいだに once ～（いったん〜すると）がはさまっている。"],
      ["What makes such moments so dangerous is that …", "What … dangerous が主語のかたまり（make O C：O を C にするもの）。「〜を危険にしているのは、…ということだ」。"],
      ["by the time we notice them", "by the time S V で「S が V するころには（もう）」。"]
    ],
    bg: "生態学で「レジームシフト」と呼ばれる。たとえば湖は、栄養（肥料などが流れこんだもの）がふえてもしばらく澄んだままだが、ある量を超えると急に藻でにごる。しかも、栄養をもとの量に戻しても澄んだ湖には戻らないことが多い。気候変動の「ティッピング・ポイント」も同じ考え方。",
    v: [["gradually", "少しずつ"], ["absorb", "吸収する"], ["collapse", "崩れる"]]
  },
  "momentum": {
    f: "物理",
    en: "In 1920, a leading American newspaper mocked the rocket scientist Robert Goddard, claiming that a rocket could never work in the vacuum of space because there would be nothing for it to push against. The paper had forgotten a basic law of physics: because total *momentum* is conserved, a rocket that throws gas backward is itself pushed forward. Forty-nine years later, as Apollo 11 was heading for the Moon, the newspaper printed a brief correction.",
    ja: "1920年、アメリカの有力な新聞が、ロケット科学者ロバート・ゴダードをあざ笑い、宇宙の真空ではロケットが押す相手が何もないので、ロケットは決して働かないと主張した。その新聞は物理の基本法則を忘れていた。運動量の合計は保存されるので、ガスを後ろに投げ出すロケットは、それ自体が前に押されるのである。49年後、アポロ11号が月に向かっているさなかに、その新聞は短い訂正記事をのせた。",
    g: [
      ["claiming that …", "分詞構文。「〜と主張しながら・主張して」。主語は the newspaper。"],
      ["nothing for it to push against", "不定詞 to push against が nothing を説明。for it は不定詞の意味上の主語（it = a rocket）。push against nothing のように前置詞が最後に残る形。"],
      ["The paper had forgotten", "過去完了。1920年の時点で「すでに忘れてしまっていた」。"],
      ["a rocket that throws gas backward is itself pushed forward", "主語は a rocket（that ～ backward は関係代名詞）。itself は「それ自体が」と強める。"],
      ["as Apollo 11 was heading for the Moon", "as は「〜しているときに」。進行形とよくいっしょに使う。"]
    ],
    bg: "運動量（質量×速度）の合計は、外から力が加わらないかぎり変わらない（運動量保存則）。氷の上でボールを投げると、自分が逆向きにすべるのと同じ。ロケットは空気を押しているのではなく、自分が投げたガスとの押し合いで進むので、真空でも飛べる。新聞が訂正を出したのは1969年7月で、ゴダードはすでに亡くなっていた。",
    v: [["mock", "あざける、ばかにする"], ["vacuum", "真空"], ["conserve", "保存する（物理）"]]
  },
  "proximity": {
    f: "心理学",
    en: "We like to believe that we choose our friends for their character, humor or shared values. Yet when psychologists studied a student housing complex in 1950, they found that simple *proximity* mattered more than almost anything else: residents were far more likely to become friends with the people next door than with those living just a few doors away. Perhaps our closest relationships owe less to fate than to architecture.",
    ja: "私たちは、友だちを人柄やユーモアや価値観が同じかどうかで選んでいると思いたがる。ところが1950年に心理学者たちが学生向けの集合住宅を調べたところ、単に近くにいることが、ほかのほとんど何よりも大きく影響していることがわかった。住人たちは、ほんの数部屋先に住む人よりも、となりの部屋の人とはるかに友だちになりやすかったのだ。私たちのいちばん親しい関係は、運命よりもむしろ建物の設計のおかげなのかもしれない。",
    g: [
      ["choose A for B", "B を理由に A を選ぶ。for は理由を表す。"],
      ["mattered more than almost anything else", "matter は動詞で「重要である」。「ほかのほとんど何よりも重要だった」。"],
      ["far more likely to A than (to) B", "be likely to do（〜しやすい）の比較。far は比較級を強める。with the people … と with those … がならんでいる。"],
      ["those living just a few doors away", "those は「人々」。living 以下が後ろから説明（現在分詞）。"],
      ["owe less to A than to B", "owe A to B（A は B のおかげだ）を使った比較。「A よりむしろ B のおかげだ」。"]
    ],
    bg: "フェスティンガーらがアメリカのマサチューセッツ工科大学（MIT）の学生用住宅「ウェストゲート」で行った研究。階段や郵便受けの近くの部屋の人は、ほかの階の人とも友だちになりやすかった。何度も顔を合わせるだけで好感が高まる「単純接触効果」とも関係があると考えられている。",
    v: [["housing complex", "集合住宅"], ["resident", "住人"], ["architecture", "建築、建物の設計"]]
  },
  "eclipse": {
    f: "天文学",
    en: "On 29 May 1919, as the Moon slid in front of the Sun, astronomers on an island off the coast of Africa photographed the stars that briefly appeared around the darkened disk. Their measurements suggested that the starlight had been bent by the Sun's gravity, just as Einstein had predicted, and the total *eclipse* that day did more than darken the sky: it shook a picture of the universe that had stood since Newton.",
    ja: "1919年5月29日、月が太陽の前にすべりこんだとき、アフリカ沖の島にいた天文学者たちは、暗くなった太陽のまわりにほんの短いあいだ現れた星々を写真にとった。その測定は、星の光が太陽の重力によって曲げられていたことを示していた。まさにアインシュタインが予言したとおりだった。その日の皆既日食は、空を暗くしただけではなかった。ニュートン以来ゆるがなかった宇宙の姿を、ゆさぶったのである。",
    g: [
      ["as the Moon slid in front of the Sun", "as は「〜したとき・〜するにつれて」。slid は slide の過去形。"],
      ["an island off the coast of Africa", "off は「〜から離れて」。off the coast で「沖に」。"],
      ["had been bent", "過去完了の受け身。写真にとる前に、光はすでに曲げられていた。"],
      ["just as Einstein had predicted", "just as S V で「まさに S が V したとおりに」。予言は観測より前なので過去完了。"],
      ["did more than darken the sky", "do more than do で「〜する以上のことをする」。コロンのあとで、何をしたのかを説明。"]
    ],
    bg: "ふだんは太陽がまぶしすぎて、そのすぐ近くの星は見えない。皆既日食で太陽がかくれた数分間だけ、近くの星の位置をはかれる。エディントンらはアフリカ沖のプリンシペ島とブラジルで観測し、光の曲がり方がニュートンの理論の約2倍で、アインシュタインの一般相対性理論の予言に近いと発表した。アインシュタインはこれで一気に世界的に有名になった。",
    v: [["disk", "円盤（ここでは太陽の丸い姿）"], ["measurement", "測定"], ["predict", "予言する"]]
  }
};
