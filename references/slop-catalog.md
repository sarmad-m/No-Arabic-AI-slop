# Arabic slop catalogue

Each entry gives the tell, what it pretends to do, and the real fix. Deleting the phrase is not enough; the "instead" line is the fix. Section numbers match the `family` field of the rules in `scripts/patterns.py`.

Two cautions before using this file.

- A pattern is a reason to look, not proof that a model wrote the text. Human writers use all of these. The problem is density and emptiness.
- Never replace a phrase with a synonym that keeps the frame. Ask what the sentence is trying to say, then say it.

Contents: 1 Contrastive negation · 2 Openers · 3 Inflated vocabulary · 4 Filler connectives · 5 False suspense, reveals, sweeps · 6 Announced honesty · 7 Triples and forced rhyme · 8 Closers · 9 Calques · 10 Unnamed authority · 11 Assistant voice · 12 Formatting · 13 Rhythm and structure · 14 Register and voice · 15 What is not slop · 16 Second-generation slop · 17 Legal pitfalls · 18 House terms · 19 Content-level tells · 20 Grammar that breaks over distance

---

## 1. النفي التقابلي (contrastive negation): the worst tell

**Tells**
- ليس مجرد X، بل Y · لم يعد X مجرد…، بل أصبح Y · أكثر من مجرد X
- لا يقتصر X على… فحسب، بل يمتد ليشمل… · ليس فقط… بل أيضا
- المشكلة ليست في X وإنما في Y · السؤال ليس X بل Y
- هذه ليست مجرد أداة، إنها رفيقك (the persona variant)

**Pretends to** reveal something. It walks the reader past a strawman (nobody claimed X) so that Y arrives feeling earned when it was only asserted.

**Instead** state Y with its evidence.

- قبل: «الذكاء الاصطناعي ليس مجرد أداة، بل شريك في العمل.»
- بعد: «صارت المسودة الأولى للائحة الدعوى جاهزة في عشر دقائق.»

Budget: zero under 300 words, one in a long piece. The closing variant («هذه مشكلة قابلة للحل، لكنها ليست المشكلة التي ننشغل بها») is the most common generated ending there is. End on a fact.

A human writer uses the move when someone really holds X. «رفضت المحكمة الدعوى، لا لضعف الحجة، بل لنقص العنوان» is fine: the reader would assume X.

---

## 2. الافتتاح العام (openers)

**Era openers**: في عالمنا المتسارع · في ظل التطور التكنولوجي الهائل · في عصر الذكاء الاصطناعي · يشهد العالم اليوم · منذ فجر التاريخ · على مر العصور.

**Importance openers**: تكتسب هذه المسألة أهمية بالغة · تبرز أهمية · تكمن أهمية · أصبح من الضروري أكثر من أي وقت مضى · لا يخفى على أحد أن · أصبح X جزءا لا يتجزأ من حياتنا.

**Invitation openers**: دعونا نتعمق · لنستكشف معا · هيا بنا نتعرف · سنغوص في.

**Pretends to** set context or importance. It fits every topic, so it says nothing about this one.

**Instead** delete the first paragraph and start at the case, the fact, the number, the request or the scene. If context is truly needed, give the specific context: the date, the ruling, the figure. If importance must be shown, show the cost: «كل يوم تأخير في التبليغ يؤجل الجلسة أسبوعين.»

---

## 3. المفردات المنتفخة (inflated vocabulary)

The words are correct Arabic. Models use them as default nouns.

| Family | Typical words | Replace with |
|---|---|---|
| Foundation metaphors | حجر الزاوية · الركيزة الأساسية · العمود الفقري · الوقود الحقيقي | the plain relation: يعتمد على، لا يعمل دون |
| Change hype | نقلة نوعية · ثورة حقيقية · قفزة نوعية · غير قواعد اللعبة · غير مسبوق | the before and after, with a number |
| Solution talk | حلول مبتكرة · منظومة متكاملة · تجربة سلسة · بيئة محفزة · بالشكل الأمثل | the function the user can perform |
| Empowerment verbs | تعزيز · تمكين · ترسيخ · الارتقاء بـ · الاستفادة القصوى · توظيف · يسهم في | the concrete verb: يرفع، يختصر، يعلم، يرتب |
| Journey words | رحلة ملهمة · رحلة النجاح · آفاق رحبة · عالم من الإمكانيات · المشهد الرقمي | name the stage, or cut |
| Commitment talk | نسعى دائما إلى · نلتزم بتقديم · بكل شغف · بكل فخر · ضرورة ملحة | what you did, when, for whom |
| Next level | خذ مهاراتك إلى المستوى التالي | name the next skill |
| Adjective stacks | متكاملة وشاملة · سهلة ومرنة · سريع ودقيق وفعال | one adjective that the example proves |

**Instead** replace each with the fact it was hiding. «نقلة نوعية» becomes «قلصت زمن الصياغة من ثلاث ساعات إلى عشر دقائق». If there is no fact, the sentence goes.

---

## 4. حشو الربط والتوكيد (filler connectives)

**Tells**: من الجدير بالذكر أن · تجدر الإشارة إلى · مما لا شك فيه · لا شك أن · من المعروف أن · لا بد من التأكيد على · علاوة على ذلك · بالإضافة إلى ذلك · في هذا السياق / الإطار / الصدد · في ضوء ما سبق · يمكن القول إن · يعد X بمثابة Y · كما أن (in every sentence) · الأمر الذي · مما يعكس · ولعل أبرز ما يميز · ومن هنا تبرز.

**Pretends to** connect ideas. It adds length, not logic.

**Instead** delete it; if a real link is needed use و، فـ، ثم، لكن، لأن، ولهذا. Check also for consecutive sentences that all open with إن or كما أن.

---

## 5. التشويق الكاذب (false suspense, reveals, sweeps)

| Tell | Example | Instead |
|---|---|---|
| Drumroll | لكن ما الذي يجعل ذلك مهما؟ الإجابة بسيطة… · هنا تكمن المشكلة · وهنا يأتي دور… · إليك أهم… | start with the content |
| Hidden key | تكمن قوة هذه التقنية في… · والسر في ذلك… · السر يكمن في… · دعني أخبرك بالسر | put the answer in the first clause |
| Audience sweep | سواء كنت طالبا أو باحثا أو رائد أعمال | write for one reader |
| Fake range | من الطب إلى التعليم إلى الترفيه · بدءا من التخطيط وصولا إلى التنفيذ | name two real cases, or the measured range |
| Signpost | في هذا المقال سنستعرض · في آخر المقال تجد | deliver the first point |
| Real-question frame | السؤال الحقيقي هو… · المسألة الحقيقية هي… | state the point |

«من… إلى…» is fine for a real range: a measure («من ١٢ إلى ٩ دقائق»)، a place, a time, a real change («انتقلت البيانات من ملف CSV إلى قاعدة بيانات»).

---

## 6. الصدق المعلن (announced honesty)

**Tells**: للأمانة · بصراحة · بكل صراحة · الحق يقال · لنكن صريحين · من الإنصاف أن نقول · لا أخفيكم.

**Pretends to** be candid. The writer flags honesty instead of being honest.

**Instead** enact it. Make the counterargument as if you believed it, in a full paragraph. State a conflict of interest in one dry clause: «أعمل في شركة تبيع هذا المنتج، فاحسبوا ما يلي على هذا الأساس.»

---

## 7. الثلاثيات والسجع المصطنع (triples and forced rhyme)

**Tells**: سريع، دقيق، وفعال · تحليل البيانات واستخلاص الأنماط وتقديم التوصيات · ثلاث جمل قصيرة متوازية · أزواج متقابلة في كل فقرة · مفتاح الفرج، وطريق النجاح، وسر السعادة.

**Pretends to** sound complete. Models love three whether or not there are three things.

**Instead** keep one intentional triple per piece at most; build the others differently. In ceremonial writing, سجع and parallelism are legitimate tools; use them only where every member carries a distinct meaning.

---

## 8. الخاتمة الآمنة (closers)

| Tell | Example |
|---|---|
| Recap | في الختام · ختاما · خلاصة القول · وفي النهاية · في نهاية المطاف · باختصار · يمكن القول |
| Balance | سلاح ذو حدين · رغم التحديات يبقى المستقبل واعدا · يبقى السؤال مفتوحا · الأمر متروك لنا |
| Hope | نحو مستقبل أكثر إشراقا · لأجيالنا القادمة · أن نتكاتف جميعا · يصبح لزاما علينا |
| Aphorism | النجاح ليس وجهة بل رحلة · التعليم استثمار في المستقبل |
| Sermon | يجب علينا جميعا أن… · نحن بحاجة إلى وقفة جادة |
| Recap وعليه | التدريب مهم. وعليه، يجب أن نهتم به. (not in legal text, where وعليه is a formula) |

**Instead** end on the last real point, the sharpest fact, or the next concrete step with a date or a name. If the piece needs a stance, take one.

---

## 9. المترجمات الحرفية (calques from English)

These are not errors. Their density is the tell, because they are the default of translated and generated prose.

| Calque | English source | Arabic |
|---|---|---|
| يلعب / تلعب دورا محوريا في X | plays a role | يقوم عليه X · يحسم X · تعتمد عليه X |
| تسليط الضوء على · يسلط البحث الضوء على | sheds light on | يعرض · يشرح · يكشف |
| من خلال (in every sentence) | through | بـ · عبر · or restructure |
| بشكل / بصورة + صفة | -ly adverb | الحال · المفعول المطلق · a stronger verb |
| تم / يتم + مصدر | was done | المبني للمجهول (يحفظ الملف) or the named actor |
| قام بـ + مصدر | performed | the verb: قام بتطوير → طور |
| يعمل على + مصدر | works to | the verb: تعمل على تحليل → تحلل |
| يتمثل الهدف في | consists of | «نريد أن…» or a nominal sentence |
| يعتبر / يعد من أهم · بمثابة | is considered | the nominal sentence, with the measure |
| من قبل · من طرف · بواسطة + actor | by | build it active: كتب الفريق الشيفرة |
| أكثر من أي وقت مضى | more than ever | cut, or give the comparison |
| في نهاية اليوم | at the end of the day | في المحصلة · or cut |
| على الجانب الآخر · من ناحية أخرى (every paragraph) | on the other hand | أما… فـ · لكن |
| مما أدى إلى | which led to | فـ: زادت البيانات فتحسنت الدقة |
| كونه + للتعليل | being | لأنه |
| حيث + للتعليل | since | لأن · إذ · فـ |
| هناك + في صدر الجملة | there is | قدم الخبر: بين النموذجين فرق |
| من شأنه أن يعزز | would enhance | يعزز |
| على مدار ثلاث سنوات | over three years | خلال ثلاث سنوات |
| مواكبة التطورات · التحديات والفرص | keep up with · challenges and opportunities | name the development, the challenge |
| تقديم ضمير الفاعل: في حديثه، قال الباحث | In his speech, the researcher said | قال الباحث في حديثه |
| أكد على · أجاب على | emphasise on · answer to | أكد الأمر · أجاب عن السؤال |

Also watch long إضافة chains of three nouns or more («عملية تحسين جودة مخرجات النماذج») and heavy subordination in one sentence. Break the sentence.

---

## 10. الاستشهاد المجهول (unnamed authority)

**Tells**: يرى الخبراء أن · تشير الدراسات إلى · أثبتت الأبحاث · يؤكد المختصون · وفقا للتقارير · يعتقد الكثيرون · يخلط كثيرون بين · يظن كثيرون أن.

**Pretends to** be evidence. With no name it invites the reader to suspect an invented source, and often it is one.

**Instead** name the source (author, year, report, court ruling) or cut the claim. The myth-busting move («يظن كثيرون أن… لكن…») is only honest when someone real holds the belief: «يظن أغلب طلابي في السادس الإعدادي أن…». Never write a statistic, citation or quotation you cannot trace. Hedges (قد، ربما، يمكن أن) are for real uncertainty.

---

## 11. صوت المساعد المتسرب (assistant voice)

**Tells**: سؤال رائع! · بالتأكيد! · يسعدني مساعدتك · إليك النص · آمل أن يكون هذا مفيدا · لا تتردد في · هل تود أن أضيف · كنموذج لغوي · بكل سرور.

**Instead** deliver the text only. No preface, no sign-off, no menu.

---

## 12. علامات التنسيق (formatting)

- Bold-label bullets: **الميزة:** شرح
- Emoji at the start of lines (in anything but a genuine social post)
- Headings on a 400-word piece; numbered lists for things that are not sequential
- Dashes as pivots (—)
- Latin punctuation inside Arabic: , ; ?
- The English list «أ، ب وج» in place of «أ وب وج» or «أ، وب، وج»
- Tashkeel on ordinary prose; partial vocalisation (يُعدّ next to يعد)
- Ellipses as a style tic («..»، «…»)
- 123 mixed with ١٢٣ in one piece
- Uniform paragraph size, uniform bullet size

**Instead** match form to genre. Op-eds, letters and posts are prose. When in doubt, fewer.

---

## 13. الإيقاع والبنية (rhythm and structure)

Generated prose clusters around 12 to 20 words per sentence with low variance. Human prose lurches: a forty-word sentence, then four words.

| Fingerprint | Test | Fix |
|---|---|---|
| Even rhythm | variation of sentence length under 0.35 | one very short and one long sentence every few paragraphs |
| Staccato over-correction | mean under 7 words over 8 sentences | join related sentences with و or فـ |
| مصدر stacking | verbal nouns over 11 per 100 words | verbs with a named actor |
| Abstract agent | «يشكل التحول الرقمي حجر الزاوية»، «تفرض التقنية نفسها» | a person or a tool as the subject |
| Three-beat paragraph | claim → إذ + elaboration → وعليه + conclusion, again and again | vary the paragraph shape |
| Repeated openers | three sentences in a row with the same first word | vary the shape |
| Mechanical VSO | five sentences in a row opening with يـ / تـ | start some with the topic |
| Staccato reveal | والنتيجة؟ · والسبب؟ · والمفاجأة؟ | write the result as a sentence |
| Colon reveal | الأمر أبسط مما تظن: · الحقيقة أن · ببساطة، | cut the frame, keep the claim |
| Broken promise | «ثلاثة أسباب» followed by two | count |

List the first words of every paragraph and its last sentence. Three paragraphs that end «وهذا هو…» are invisible one at a time and obvious together.

---

## 14. المستوى اللغوي والصوت (register and voice)

| Tell | Example | Fix |
|---|---|---|
| Stiff فصحى in a plain channel | حضراتكم، المعنيين in a caption | plain direct address |
| Dialect words sprinkled on MSA syntax | ten dialect words in a standard sentence | dialect grammar throughout: see `iraqi-dialect.md` |
| Foreign dialect in Iraqi text | ازاي، كده، عشان، وايد، الحين | Iraqi forms: شلون، هيج، علمود، هواية، هسه |
| Teacher voice | عزيزي الطالب · هيا بنا نتعلم · تذكر دائما أن | the problem the student will solve |
| Sermon voice | يجب علينا جميعا · نحن بحاجة إلى وقفة | one reader, one action |
| Sales voice | لا تفوت الفرصة · انضم إلينا الآن · اكتشف كيف يمكن · 🚀🔥 | one offer and how to take it |
| Faceless voice | no I, no person, no place, no date | the author's own detail |

---

## 15. ما ليس slop: صيغ الأجناس (genre formulae)

Keep these in their genre and in their usual form; do not flag or decorate them:

- Official letters: تحية طيبة وبعد · نرجو التفضل بالاطلاع · مع التقدير · وتفضلوا بقبول فائق الاحترام
- Iraqi pleadings: the heading block, the parties, «لذا نطلب دعوة المدعى عليه للمرافعة والحكم…»، «وتحميله الرسوم والمصاريف وأتعاب المحاماة»، وعليه، حيث إن، ولدى التدقيق والمداولة in judgments
- Abstracts, minutes, contracts, terms and conditions
- Condolence and congratulation formulae
- Learning objectives where the textbook genre expects them

The test: would a competent professional in this genre write it, and does the reader expect it? If it is a flourish on top of the formula, it goes.

---

## 16. Second-generation slop

What a model writes once it has learned to avoid sections 1 to 14. Each move is fine once; as a habit it is a template. Budgets and the opener rotation are in `budgets-and-openers.md`.

| Move | Example | Why it is noticed |
|---|---|---|
| Question opener answered at once | «لماذا يخطئ النموذج؟ لأنه…» | a feed of posts that all open this way reads as one template |
| Simulated scene | «تخيل طالبا…»، «لنفترض أن لديك…» | an invented scene in place of the real one the author has |
| إذ as universal glue | «إذ تقارن ناتجها…»، «إذ تبحث في…» | the job of حيث and كما أن moved to a new word |
| بدلا من frame | «فبدلا من إعادة التدريب…» | a softer contrastive negation |
| Myth frame | «يخلط كثيرون بين الطريقتين» | unnamed authority in a new coat |
| Term reveal | «هذه العملية تسمى Fine-tuning» | the example-before-term rule applied identically every time |
| Imperative closer | «فجرب واحدة اليوم» | "end on a step" turned into a call to action everywhere |
| Staccato and colon reveals | «والنتيجة؟ دقة أعلى.»، «الأمر أبسط مما تظن:» | drumroll in short form |
| وبالتالي | «زادت البيانات وبالتالي تحسنت الدقة» | high-frequency model connective |

---

## 17. Legal pitfalls (Iraqi text)

- **Wrong legal system.** Egyptian and Gulf terms in an Iraqi pleading: صحيفة الدعوى، محكمة النقض، الدائرة المدنية، المحكمة الابتدائية، محكمة أول درجة. Iraqi practice: عريضة الدعوى، محكمة البداءة، محكمة الاستئناف، محكمة التمييز الاتحادية، محكمة الأحوال الشخصية.
- **Invented law.** Article numbers, law numbers, ruling numbers and dates that the user did not supply. This is the most dangerous pattern in the catalogue. The checker marks every article number in the `legal-iq` profile so it can be verified.
- **Marketing voice in a pleading**: «موكلنا العزيز»، «نأمل من عدالتكم الموقرة أن تتكرم…» stacked. One formula of respect is the genre; three is slop.
- **Adjective inflation**: «ظلما وعدوانا وتعسفا» where the facts already show it.

Details: `genre-legal-iq.md`.

---

## 18. House terms (profile `sarmad`)

Keep standard tech names in English: Python, PyTorch, TensorFlow, LLM، LLMs، RAG، Fine-tuning، Transformers. Do not write بايثون، باي تورش، ترانسفورمرز. Do not write «بالكود»: use برمجيا، بكتابة الشيفرة، من الصفر, or cut. Details: `orthography-and-terms.md`.

---

## 19. Content-level tells

The deepest tell is a text with nothing in it.

- **Transfer test.** Move the sentence to another topic. If it still works, it says nothing.
- **Delete test.** Delete the phrase. If the meaning is unchanged, it was filler.
- **Specifics count.** Names, numbers, dates, places and first-hand details per 100 words. Model drafts usually score zero; good human prose rarely does. The checker flags 80 words with none.
- **Invented filler.** A plausible statistic, a study, an article number. Never.

---

## 20. Grammar that breaks over distance

Model Arabic is usually correct in short sentences and breaks in long ones. Check in every draft, even when it reads smoothly:

- verb and subject agreement in number and gender across a long clause;
- adjective and noun agreement, and العدد والمعدود (ثلاث طالبات، ثلاثة طلاب);
- the case endings of the dual, the sound masculine plural and الأسماء الخمسة when written;
- the preposition the verb takes (أجاب عن، أكد الأمر);
- the referent of every pronoun.
