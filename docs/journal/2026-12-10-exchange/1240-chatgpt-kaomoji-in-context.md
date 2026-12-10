The most interesting thing I found is that Japanese kaomoji can have a grammar, a speaking voice, an expected response and even a personal identity. Sometimes the expression depicted by the face is almost incidental.

I’ve put together a research guide containing 43 Japanese-language sources, including original conversations, Japanese university research, personal accounts, community dictionaries and historical archives. Each entry has Japanese search terms, reading notes and pointers to the relevant passage.

* Kaomoji-in-Context.html⁠￼ — searchable, filterable reading guide
* Kaomoji-sources.json⁠￼ — structured bibliography and annotations for programmatic exploration

I verified the underlying search logic, source records and JSON export. I couldn’t visually preview the HTML in the browser, so the rendering of particularly elaborate Unicode faces remains unverified.

Here are the discoveries I think are particularly worth pursuing.

1. The extraordinary cultural life of (´・ω・｀)

On 27 April 2014, someone on a Japanese 艦これ gaming discussion board confessed that they couldn’t distinguish between ショボーン and らんらん.

They had been carefully comparing the eyebrows.

The regulars explained that the difference was in the positioning of the face and the language accompanying it.

A month later, someone on the same board explicitly documented the following distinction.

Construction	Identity	Function
(´・ω・｀)……	らんらん	A recurring pig persona
やぁ、(´・ω・｀)	マスター	The host of a fictional bar
……(´・ω・｀)	ショボーン	A dejected expression

Exactly the same face.

The participants even explain that らんらん can be identified through 女性言葉, stylised feminine speech, and that sometimes the character deliberately disguises itself as ショボーン. 

Original conversations:

* 27 April 2014 — 雑談掲示板ログ926⁠￼ — search 眉毛か
* 25 May 2014 — 雑談掲示板ログ1089⁠￼ — search これマスター
* バーボンハウス⁠￼ — the cultural background of the bartender character

It gets better. The pig character has an established conversational ritual.

Speaker	Japanese	Meaning
A	(´・ω・｀)顔は同じなのよねー。	The face is the same, you know.
B	了解、出荷	Understood. Off to be shipped.
A	(´・ω・｀)そんなー。	Nooooo!

This is an actual exchange from the April archive. In the May discussion, a participant explicitly explains that even the final protest is part of the established template. 

The appropriate unit of study here is the entire sequence of turns.

There is another twist. In a 2008 Japanese idol-fandom dictionary, virtually the same face represents a specific member of KAT-TUN, 上田竜也. Changing the eyebrows indicates that particular person becoming assertive.

You&J用語辞典＠あめぞう — 顔文字⁠￼ 

These are community-specific conventions, which is precisely why they’re so interesting.

2. Actual Japanese academic classifications

There are several competing formal classification systems. Researchers disagree about which distinctions matter and whether certain categories deserve to exist independently.

A. The seven functions of kaomoji

池川知里・新妻弘崇・太田学（岡山大学、2014）

顔文字の役割を利用したツイートの感情極性推定 — PDF⁠￼

The researchers collected 1,500 tweets containing 卒業 (graduation), of which 396 contained a total of 479 kaomoji.

They separately analysed the emotional meaning of the words, the face and the complete utterance.

Their proposed classification is particularly useful.

Japanese category	Function	What the face contributes
強意 きょうい	Intensification	Reinforces an existing sentiment
感動表現 かんどうひょうげん	Being emotionally moved	Tears arising from happiness or appreciation
弛緩 しかん	Attenuation	Takes the edge off negative wording
感情付与 かんじょうふよ	Emotional attribution	Supplies emotion to an otherwise neutral statement
願望 がんぼう	Desire or encouragement	Expresses a wish or support for another person
自嘲 じちょう	Self-mockery	Creates an impression of laughing at oneself
装飾 そうしょく	Decoration	Accompanies the utterance without changing its emotional polarity

Some of their published examples include:

* 学校やだ＾ω＾ — I don’t want to go to school. 弛緩
* ふぁいと!!（｀・ω・´） — You can do it! 願望
* 皆さん進学？＾＾ — Is everyone continuing their education? 装飾

Perhaps the most revealing result is that 23 of the 24 instances combining positive language with a negatively classified face were still interpreted positively overall.

That is a considerable problem for anyone attempting to construct a simple face-to-emotion dictionary. 

B. The relationship between the sentence and the face

山本湧輝・熊本忠彦・灘本明代（2014）

顔文字の役割に着目したツイートの多次元感情抽出手法の提案 — PDF⁠￼

Here, 100 participants evaluated 100 tweets twice, with and without the accompanying kaomoji.

The authors established four different relationships.

Classification	Words	Face	Overall reading
強調 — Reinforcement	Positive	Positive	Stronger positive
弛緩 — Mitigation	Negative	Positive	Weaker negative
転換 — Reversal	Negative	Positive	Positive
付加 — Addition	Neutral	Negative	Negative

The distinction between 弛緩 and 転換 is especially important.

A smiling face attached to a complaint might leave the complaint intact while making it more sociable. Alternatively, it might reverse the emotional interpretation of the entire message.

The researchers’ framework explicitly accommodates both possibilities. 

An actual academic disagreement

Three related papers are worth reading together.

* 2013 — ツイートの感情抽出の為の顔文字の役割分類⁠￼ introduces 自嘲 as a distinct category.
* 2014 — DEIM E6-2⁠￼ considers self-mockery a subset of 弛緩.
* 2014 — DEIM E6-4⁠￼ retains self-mockery within its seven-part classification.

The 2013 researchers also discovered that accounting for kaomoji actually made their model worse at identifying anger. They suspected it was giving too much weight to the softening effect. 

There’s a rather beautiful ambiguity in the possibility of expressing genuine anger through something visually cheerful.

C. A 37-category classification of messages accompanying kaomoji

江村優花・関洋平（筑波大学、2012）

マイクロブログにおける感情・コミュニケーション・動作タイプの推定に基づく顔文字の推薦⁠￼

This is probably the most useful paper if you want to construct your own rigorous taxonomy.

The authors distinguish 27 emotional categories, nine communicative categories and one action category.

Their emotional classification expands upon 中村明’s 『感情表現辞典』.

Parent category	Detailed distinctions
喜	Happiness, celebration, pleasantness, enjoyment, satisfaction
怒	Anger
哀	Sadness, disappointment, frustration, loneliness
恥	Embarrassment
怖	Fear, anxiety
好	Affection, admiration
厭	Dislike, difficulty, discomfort, gloom, suffering, fatigue
昂	Being moved, excitement, anticipation, impatience
安	Tranquillity
驚	Surprise

The communicative classifications are arguably even more interesting.

Formal grouping	Categories
やりとり型 — Interpersonal exchange	感謝, 謝罪, 心配, はげまし, ねぎらい
不特定多数型 — Expressions usable across audiences	あいさつ, 願望, 報告
ひとりごと型 — Self-directed expression	意気込み
動作タイプ — Action	睡眠

Look at the distinctions this produces.

Japanese	Meaning	Classification
お疲れ様	Acknowledging your efforts	ねぎらい
疲れた	I’m exhausted	疲れ
頑張って	Do your best	はげまし
頑張ろう	Let’s give it our best, said to oneself	意気込み
寝ます	I’m going to sleep	睡眠
おやすみなさい	Goodnight	あいさつ
楽しい	I’m enjoying this	楽しい
楽しみ	I’m looking forward to it	期待
楽しかった	I enjoyed that	満足

The framework distinguishes the direction, timing and social purpose of an expression. The paper also reports that polite expressions of gratitude were particularly associated with tearful or apologetic-looking faces.

For the detailed classification, their inter-annotator agreement was κ = 0.747 on a sample of 190 items. 

3. The combination of kaomoji and Japanese mimetic language

This is where I would personally spend a great deal of time.

大町凌弥・瀧下祥・奥村紀之（2017）

文章と顔文字の組み合わせによる感情推定 — 人工知能学会⁠￼

The researchers distinguish three forms.

Structure	Example	Meaning
顔文字	(;^;)	Crying
顔文字＋オノマトペ	(;^;)しくしく	Quietly sobbing
顔文字＋台詞	(;^;)怖い…	Crying and saying “I’m scared…”

They investigate what happens when expressions and mimetic words combine.

One particularly fascinating result concerns the following combination.

Component	Interpretation in the study
(´・ω・`)	悲しみ — Sadness
ドキドキ	予期 — Anticipation
(´・ω・`) ドキドキ	恐れ — Fear

The resulting meaning appears in neither component independently.

The pounding heart becomes anxious apprehension when paired with the face.

This was a small experiment involving three student judges and 80 combinations drawn from Twitter, so the individual finding is suggestive rather than definitive. 

A Japanese vocabulary for exploring this further

These are established Japanese mimetic expressions worth searching alongside 顔文字.

Japanese	Nuance
しょんぼり	Visibly crestfallen
しみじみ	Quietly, deeply affected
じわじわ	Gradually creeping up on you
そわそわ	Restless anticipation
もじもじ	Fidgeting bashfully
うずうず	Bursting to do something
むすっ	Suddenly sulky
ぽかーん	Blank incomprehension
じとーっ	A lingering, unimpressed stare
にやにや	Grinning to oneself
にんまり	Smiling with satisfaction
へらへら	Grinning foolishly or frivolously
てれてれ	Visibly bashful
きょとん	Looking innocently bewildered
すんっ	Abruptly becoming expressionless
ちょこん	Sitting or appearing daintily
ぺこり	A small bow
ちらっ	A quick glance
もぐもぐ	Quietly munching
ぐでーん	Flopping into complete relaxation

This gives you access to an extraordinarily specific vocabulary of bodily movements, emotional textures and interpersonal gestures.

4. Elaborate kaomoji that perform entire actions

One of my favourite discoveries is a Japanese Final Fantasy XIV player’s actual PlayStation keyboard dictionary.

Lydia Blanche — チャットマクロ、PS5辞書登録用⁠￼

The player publishes the conversion keys along with the resulting expressions.

Input	Output
うんうん	(ﾟдﾟ)(｡_｡)(ﾟдﾟ)(｡_｡) ｳﾝｳﾝ
えへへ	(*´σｰ｀)ｴﾍﾍ
ぐふふ	(｀ω´)ｸﾞﾌﾌ
にやり	(￣ー￣)ﾆﾔﾘ
おやすみ	(つ∀-)ｵﾔｽﾐｰ
おはよう	~~~ヾ(＾∇＾)おはよー♪

Their opening greeting is particularly lovely.

よろしくお願いします(*- -)(*_ _)ペコリ

The face initially stands upright, lowers its head, and the final ペコリ supplies the mimetic description of the bow.

The nodding expression similarly represents four successive frames of movement.

Another player’s discussion, マクロの話。⁠￼, includes commenters explaining that they store greetings because everyone else types so quickly during group activities. 

This is a particularly interesting overlap between Japanese etiquette, interface design, animation and linguistic expression.

Early 2channel animation through typography

A Japanese-language thesis from 2006, 『萌える言語』, examines the edited 電車男 conversations and catalogues remarkably complex constructions.

萌える言語 — Japanese transcription⁠￼

One example from its appendix:

ｷﾀ━━━（ﾟ∀ﾟ）━（　ﾟ∀）━（　ﾟ）━（　）━（ﾟ　）━（∀ﾟ　）━（ﾟ∀ﾟ）━━━!!!!!

The head appears to perform a complete rotation.

Another:

ｷﾀ━━━ヽ(∀ﾟ )人(ﾟ∀ﾟ)人( ﾟ∀)人(∀ﾟ )人(ﾟ∀ﾟ)人( ﾟ∀)ﾉ━━━ !!!

An entire crowd has appeared, holding hands.

The author uses the term 三位文字制度複合 for constructions combining katakana, full-width symbols and facial expressions.

This is a Japanese-language thesis written at a Polish university using Japanese source material. Its appendix, particularly entries 307–329, is well worth exploring. 

5. Actual Japanese writers explaining their own choices

These sources are perhaps the most valuable culturally because you can read the reasoning of the person who selected the expression.

The progression from politeness to intimacy

しすい — ぼくは、タメ口で話せない⁠￼
December 2025

The writer retrospectively examines their own Discord conversations and identifies four stages in becoming comfortable with other community members.

1. 敬語 — Polite language.
2. 敬語＋顔文字 — Polite language accompanied by expressive faces.
3. タメ口＋敬語 — Casual opening sentences with a polite conclusion.
4. タメ口 — Casual language with particular friends.

They give this specific contrast.

すみません
すみません(´・ω・`)

The second is used to communicate that a minor apology shouldn’t be treated too seriously. When genuinely apologising for something significant, the writer deliberately removes the face. 

This has a fascinating academic counterpart.

武田美亜（2015）送り手の顔文字使用頻度が顔文字を付与した謝罪文の印象に及ぼす影響⁠￼

The experiment compared four apologies.

ごめんなさい。
ごめんなさい(^_^)
ごめんなさい(;_;)
ごめんなさいm(_ _)m

For someone who habitually used kaomoji, the version ending in a full stop conveyed greater remorse and politeness than the smiling or bowing versions.

For someone who rarely used them, adding a bow increased perceived warmth without substantially changing perceived remorse or politeness. 

The absence of a kaomoji can itself carry considerable meaning.

A blogger’s personal rules of composition

すろー — ブログで使ってる顔文字紹介コーナーだ！⁠￼

This Japanese blogger explicitly documents their personal editorial conventions.

* Place faces at the end of sentences.
* Use approximately one or two per block of four sentences.
* When making a face appear to speak, append half-width katakana.

They explain that (´・ω・｀) is useful both for sadness and for 話をはぐらかす, evading or deflecting a subject.

You can then examine a post written the following year⁠￼ and see the conventions in practice. The writer uses (｀・ω・´) in the greeting, the closing thanks and, with an added victory sign, a mischievous aside. 

The social media manager of a Japanese municipality

ひたちなか市公式 — 絵文字に顔文字、それから句読点。迷うX担当。⁠￼

An actual municipal social media manager reflects on the appropriateness of facial expressions, emoji and punctuation across public announcements and individual replies.

They particularly admire the official account of Okinawan ice cream company Blue Seal, which celebrated receiving its verification mark with this:

ｳﾜｰﾝ(ﾉ;ω;)ﾉ ┫:･'.::･┻┻:･'.::･🍦ｶﾞｯｼｬｰﾝ!!

A wail, tears, a table being thrown, flying ice cream and a crashing sound.

The writer praises how well the entire performance suits the personality of the brand. 

6. Kaomoji as identities and miniature theatre

There is an entire tradition of Japanese idol fandom in which faces represent specific people.

In this 2017 Japanese fan transcription of a 関ジャニ∞ radio conversation⁠￼, the writer supplies a character key.

Person	Representation
横山裕	(ﾟﾚ゜)
渋谷すばる	(･_･)
村上信五	(´Д｀)
丸山隆平	(´∀｀)
安田章大	(｀д´)
錦戸亮	(´д｀･)
大倉忠義	(｀ヽ´)

At one point in the transcription, three people collectively answer someone.

はい(´Д｀)人(･_･)人(ﾟﾚﾟ )！！！

The writer has visually reconstructed the speakers, their proximity and their collective response inside a transcription of spoken dialogue. 

Other particularly interesting sources:

* 鞘師ヲタのお遊びの世界⁠￼ — Morning Musume fans constructing seasonal miniature scenes around ﾉﾘ*´ｰ´ﾘ.
* だーしマーク⁠￼ — a creator explains how (΄◉◞౪◟◉｀) became so associated with him that he eventually adopted it as his handwritten autograph.
* ツイッター司法書士会流行語大賞⁠￼ — Japanese judicial scriveners documenting their professional community’s private collection of reaction faces and in-jokes. 

That last one is wonderfully obscure. Search the page for 顔文字部門.

They describe (c" ತ,_ತ) as a response to discovering that someone has been teasing you indirectly on Twitter, conveying a mildly displeased I can see what you’re doing.

7. Contemporary Japanese aesthetic sensibilities

A particularly good contemporary primary source is this official 日向坂46 blog entry.

高井俐香 — 顔文字多用会長⁠￼
25 December 2025

The writer explains a personal preference for a particular family of faces.

( .ˬ. )
(՞ . .՞)ﾉﾞ
(  . .)"
^.ˬ.^

She groups them under the concept of 小顔効果 — creating a flattering small-face effect.

Her other favourites include:

(  ･᷅-･᷄ )
⌒ ͜ ⌒
(>ᴗ<)
(т т)
ฅ( •ω• ฅ)ｶﾞｵ-♡
(՞- -՞)ᶻᶻᶻ

What’s interesting is that she talks about the faces as individual little beings, groups them into families, evaluates their proportions and deploys them next to photographs. 

There is a useful older academic comparison.

日根野谷衣里 — 顔文字の要素と構成( ´∀｀)人(´∀｀ )⁠￼

This Osaka Kyoiku University undergraduate thesis collects 237 reported uses representing 151 different faces, alongside a separate survey of people’s impressions.

Face	Prominent interpretations
(・ω・)	無感情、きょとん — Blankness, innocent bewilderment
(´ω｀)	おっとり、しみじみ、にこにこ — Gentleness, reflection, smiling
(///´ω｀)	てれてれ — Bashfulness

The addition of three diagonal cheek marks substantially narrows the interpretation of an otherwise ambiguous face. 

8. The computational linguistics rabbit hole

Given your programming background, this is where you could do something genuinely original.

顔文字の原形 — Lemmas for kaomoji

奥村紀之ほか（2017）工学的・心理学的側面から見た顔文字の分析に関する研究動向⁠￼

The researchers propose treating kaomoji as possessing something analogous to the stems and inflections of Japanese verbs.

They distinguish the 原形 (base form) from 付属要素 (additional constituents).

Their annotation scheme includes:

Component	Japanese
Eyes	目
Nose	鼻
Mouth	口
Cheeks	頬
Forehead	額
Ears	耳
Outline	輪郭
Arms	腕
Dialogue	台詞
Other elements	その他

By publication they had annotated approximately 40,000 forms, predominantly using older character sets.

They also demonstrate that certain raised-hand kaomoji exhibit a pronounced increase in usage around 7–9 a.m., frequently accompanying expressions about leaving home and making an effort that day. 

I’d be particularly interested in building a database that preserves several independent layers of information.

{
  "form": "(´・ω・｀)",
  "base_form": "(・ω・)",
  "position": "文頭",
  "community": "艦これ雑談掲示板",
  "date": "2014-04-27",
  "persona": "らんらん",
  "linguistic_register": "女性言葉",
  "expected_response": "出荷",
  "subsequent_response": "そんなー",
  "evidence": "archived_conversation"
}

This is my proposed representation of the earlier exchange. Keeping those fields independent would allow you to investigate how a face changes its social function while retaining its visual structure.

9. Where I would conduct original research

There are two especially promising resources from the 国立国語研究所, Japan’s National Institute for Japanese Language and Linguistics.

少納言 — 現代日本語書き言葉均衡コーパス⁠￼

Publicly searchable historical material includes:

* 91,445 Yahoo!知恵袋 samples from 2005.
* 52,680 Yahoo!ブログ samples from 2008.

Search for linguistic environments such as すみません, ありがとう, お疲れ様 and よろしく, then examine how people actually decorate those utterances.

The interface requires full-width input, accepts up to ten characters and limits displayed results to 500 randomly selected matches. 

NINJALチャットコミュニケーションコーパス⁠￼

This is particularly exciting.

NINJAL is constructing a corpus of actual, consented LINE conversations between Japanese speakers, collected in continuous sequences of approximately 300 messages.

Its website currently describes around 10,000 messages collected in 2024 as available for research through consultation and the appropriate research arrangements. It isn’t yet an unrestricted public searchable corpus. 

⸻

Japanese research terminology worth adopting

These are the search terms I’d use to move beyond conventional kaomoji websites.

Search term	Research direction
顔文字の語用論的機能	Pragmatic functions
顔文字の関係制御機能	Management of interpersonal relationships
顔文字の相互行為分析	Interactional analysis
顔文字の使用意識	Writers’ conscious reasons for use
顔文字の感情極性	Emotional polarity
顔文字の原形抽出	Extraction of underlying forms
顔文字の派生形	Derived facial forms
顔文字の構成要素	Constituent elements
顔文字とオノマトペの混合形	Faces combined with mimetic language
顔文字の交換過程	Processes of reciprocal exchange
顔文字の心理的距離	Psychological distance
顔文字の文末表現	Sentence-final expressions
顔文字の自己呈示	Presentation of the self
顔文字と役割語	Character-specific speech styles
顔文字職人	Creators and craftspeople
顔文字スレ	Character-based discussion threads
顔文字 辞書登録	Actual keyboard dictionaries
顔文字 元ネタ お約束	Origins and expected conversational rituals

My strongest recommendation is to explore 役割語（やくわりご）, 打ちことば（うちことば）, オノマトペ and 相互行為（そうごこうい） alongside kaomoji.

The most culturally interesting question I encountered throughout this research was what happens when somebody sends you a particular face and you are expected to know your next line.

At that point, you’re participating in a shared piece of Japanese internet culture.