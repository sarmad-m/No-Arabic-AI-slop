# -*- coding: utf-8 -*-
"""
Single source of truth for the checker's patterns.

Every rule carries its own examples. tests/test_patterns.py asserts that each `flag` example is
caught and each `ok` example is not, so a new rule cannot ship without proving it does not punish
correct Arabic.

Matching runs on normalised text: diacritics and tatweel removed, أ إ آ ٱ -> ا, ى -> ي.
Write patterns in that normalised form (اكثر not أكثر, علي not على).
Inside P(...), a space between words means "one or more spaces".

Rule fields
  id        stable identifier, used in reports and in profile switches
  family    catalogue section in references/slop-catalog.md
  sev       1 note, 2 light, 3 clear tell, 4 strong tell, 5 signature tell
  zone      any | open (first sentence or paragraph) | close (last sentence or paragraph)
  pat       regex on normalised text
  why, fix  report text
  flag, ok  example sentences (original, written for the tests)
  profiles  optional set: rule runs only in these profiles
  off_in    optional set: rule is switched off in these profiles
  start     optional: the match must open a sentence (after optional و or ف)
"""

AR = "ء-ي"
# word start: not preceded by a letter; optional clitics و ف ب ل ك and optional article ال
B0 = rf"(?<![{AR}])(?:[وف])?(?:[بلك])?(?:ال)?"
B0_STRICT = rf"(?<![{AR}])(?:[وف])?"
B1 = rf"(?![{AR}])"


def P(*phrases, strict=False):
    parts = [r"\s+".join(p.split()) for p in phrases]
    return (B0_STRICT if strict else B0) + "(?:" + "|".join(parts) + ")" + B1


NEG_CORE = (
    r"(?:ليس|ليست|لم\s+يعد|لم\s+تعد|لا\s+يقتصر|لا\s+تقتصر|لا\s+يتعلق|لا\s+تتعلق|"
    r"لا\s+يتوقف|لا\s+تتوقف|لا\s+يكمن|لا\s+تكمن|لا\s+يعني|لا\s+تعني)"
)
NEG = (
    rf"(?<![{AR}])(?:[وف])?{NEG_CORE}[^.!؟?\n]{{2,100}}?"
    rf"(?:[،,]\s*(?:بل|وانما|انما|لكن)|\s+(?:بل|وانما|انما))(?![{AR}])"
)

LEGAL = {"legal-iq"}

RULES = [
    # ---------------------------------------------------------------- 1 contrastive negation
    dict(id="contrastive-negation", family=1, sev=5, zone="any", pat=NEG,
         why="Not X, but Y: a strawman that makes an ordinary point feel like a reveal.",
         fix="State Y with its evidence. Budget: zero under 300 words, one in a long piece.",
         flag=["الذكاء الاصطناعي ليس أداة فقط، بل شريك في العمل.",
               "لم يعد التعليم حكرا على المدارس، بل أصبح متاحا للجميع."],
         ok=["ليس عندي وقت اليوم.", "لم يعد المدير إلى مكتبه بعد الظهر."]),
    dict(id="not-merely", family=1, sev=5, zone="any",
         pat=P(r"(?:ليس|ليست|لم\s+يعد|لم\s+تعد|لا\s+يعد|لا\s+تعد|لا\s+يمثل|لا\s+تمثل|لا\s+يشكل|لا\s+تشكل)\s+(?:\S+\s+){0,3}?مجرد", strict=True),
         why="'ليس مجرد' is the signature construction of generated Arabic.",
         fix="Say what the thing is and does, with a fact.",
         flag=["هذه ليست مجرد أداة، إنها رفيقك.", "لم يعد الهاتف مجرد وسيلة اتصال."],
         ok=["اشترى مجرد قلم وخرج.", "كان ردا مجردا من العاطفة."]),
    dict(id="more-than-merely", family=1, sev=4, zone="any",
         pat=P("اكثر من مجرد", "اكبر من مجرد", "تجاوز مجرد", strict=True),
         why="'أكثر من مجرد' is the same trick in another coat.", fix="Cut it and give the specific claim.",
         flag=["المنصة أكثر من مجرد برنامج."], ok=["دفع أكثر من مئة دينار."]),
    dict(id="not-only", family=1, sev=4, zone="any",
         pat=rf"(?<![{AR}])(?:[وف])?(?:ليس\s+فقط|لا\s+[{AR}]+(?:\s+[{AR}]+){{0,3}}\s+فحسب|لا\s+[{AR}]+\s+فقط\s+بل)(?![{AR}])",
         why="Calque of 'not only ... but also'. Inflates instead of adding.",
         fix="Join with و, or give the second point its own sentence.",
         flag=["النموذج ليس فقط سريعا بل دقيق.", "لا يوفر الوقت فحسب، بل يقلل الأخطاء."],
         ok=["حضر فقط ثلاثة طلاب.", "قرأ الفصل الأول فحسب."]),
    dict(id="real-question", family=1, sev=3, zone="any",
         pat=P(r"السؤال\s+(?:الحقيقي|الاهم|الاساسي)\s+هو", "السؤال الذي يجب ان نطرحه", "المسالة الحقيقية هي", strict=True),
         why="Announces that the real point is coming instead of making it.", fix="State the point.",
         flag=["السؤال الحقيقي هو: هل نحن مستعدون؟"], ok=["طرح الطالب سؤالا عن الواجب."]),

    # ---------------------------------------------------------------- 2 openers
    dict(id="generic-opener", family=2, sev=4, zone="open",
         pat=P(r"في\s+عالم\s+(?:اليوم|ال(?:متسارع|رقمي|متغير|تقني|تكنولوجيا|ذكاء))", r"في\s+عالمنا\s+(?:ال\w+|اليوم)",
               r"في\s+عصرنا\s+(?:الحالي|الحديث|الرقمي|هذا)", r"في\s+ظل\s+ال(?:تطور|تقدم|تغيرات|تحولات|ثورة)\w*",
               "يشهد العالم", "منذ فجر التاريخ", r"علي\s+مر\s+(?:العصور|التاريخ|الزمن)",
               r"في\s+(?:زمن|عصر)\s+ال(?:سرعة|تكنولوجيا|معلومات|ذكاء|رقمنة)", strict=True),
         why="Era opener: fits any topic, so it says nothing about this one.",
         fix="Start with the case, the fact, the person or the request.",
         flag=["في عالمنا المتسارع اليوم، تغيرت طرق التعلم.", "في ظل التطور التكنولوجي الهائل، ظهرت أدوات جديدة."],
         ok=["في عالم الرياضيات مسائل لم تحل بعد.", "في عصر يوم الجمعة خرجنا إلى النهر."]),
    dict(id="importance-opener", family=2, sev=3, zone="any",
         pat=P(r"(?:تكتسب|يكتسب)\s+[\w\s]{0,30}?اهمية\s+(?:بالغة|كبيرة|خاصة|متزايدة)", r"(?:تبرز|تتجلي|تكمن)\s+اهمية",
               r"اصبح\s+من\s+(?:الضروري|المهم|الملح)", r"اكثر\s+من\s+اي\s+وقت\s+مضي", strict=True),
         why="Importance asserted instead of shown.", fix="Show the cost or the consequence for this reader.",
         flag=["تكتسب هذه المسألة أهمية بالغة في عصرنا.", "أصبح من الضروري أكثر من أي وقت مضى أن نتعلم البرمجة."],
         ok=["هذه المسألة مهمة لطلاب السادس الإعدادي لأنها تأتي في الوزاري."]),
    dict(id="invitation", family=5, sev=3, zone="any",
         pat=P(r"هيا\s+بنا", r"(?:دعنا|دعونا)\s+(?:نغوص|نستكشف|نتعرف|نبدا|نتعمق|نلقي|نتناول|ننطلق)",
               r"(?:لنستكشف|لنكتشف|لنتعرف|لنتعمق)\s+معا", r"(?:نغوص|سنغوص|الغوص)\s+في", strict=True),
         why="Invites the reader on a tour instead of starting.", fix="Delete. Begin with the content.",
         flag=["دعونا نتعمق أكثر في هذا الموضوع الشيق.", "هيا بنا نتعلم الكسور."],
         ok=["دعنا من هذا الحديث الآن.", "غاص الصياد في الماء ليجمع الشبكة."]),
    dict(id="meta-signpost", family=5, sev=2, zone="any",
         pat=P(r"في\s+(?:هذا|هذه)\s+(?:المقال|المقالة|المنشور|الفيديو|الريل|التدوينة)\s+(?:سوف\s+|س)?\w*",
               r"في\s+(?:اخر|نهاية)\s+(?:هذا\s+)?(?:المقال|المقالة|المنشور)", strict=True),
         why="Describes the piece instead of delivering it.", fix="Deliver the first point.",
         flag=["في هذا المقال سنستعرض أهم الأدوات.", "في آخر المقال تجد خطة دراسة."],
         ok=["نشرت المجلة صورة في هذا العدد."],
         off_in={"edu-iq"}),

    # ---------------------------------------------------------------- 3 inflated vocabulary
    dict(id="inflated-vocab", family=3, sev=3, zone="any",
         pat=P("نقلة نوعية", r"افاقا?\s+(?:رحبة|واسعة|جديدة|واعدة)", r"رحلة\s+(?:ملهمة|استثنائية|مميزة|رائعة|النجاح)",
               r"عالم\s+من\s+(?:الامكانيات|الفرص|الاحتمالات)", "حجر الزاوية", r"ركيزة\s+(?:ال)?(?:اساسية|اساسيه)",
               "العمود الفقري", "لا غني عنه", "لا غني عنها", "غير مسبوق", "غير مسبوقة", r"ثورة\s+(?:حقيقية|حقيقيه)",
               "فسيفساء", r"مشهد\s+(?:ال(?:رقمي|تقني|اقتصادي|تعليمي))", "منظومة متكاملة",
               r"حلولا?\s+(?:مبتكرة|ذكية|متكاملة|شاملة)", r"رؤية\s+(?:استراتيجية|ثاقبة)",
               r"تجربة\s+(?:استثنائية|فريدة|لا\s+تنسي|سلسة)", "بكل شغف", "بكل فخر", "نسعي دائما", r"نلتزم\s+بتقديم",
               r"ملتزمون\s+بتقديم", r"استكشاف\s+عالم", "عصر جديد من", r"الشكل\s+الامثل", r"ضرورة\s+ملحة",
               r"الوقود\s+الحقيقي", r"بكل\s+سهولة\s+ويسر", r"غير\s+قواعد\s+اللعبة", r"قفزة\s+(?:نوعية|هائلة)",
               r"المستوي\s+التالي"),
         why="Inflated vocabulary: praise with no content behind it.",
         fix="Replace with the fact the phrase was hiding: a number, a name, a result.",
         flag=["تعد هذه المنصة نقلة نوعية في إدارة القضايا.", "التحول الرقمي حجر الزاوية في رؤية المؤسسات.",
               "خذ مهاراتك إلى المستوى التالي.", "يمثل التعليم الركيزة الأساسية لبناء المجتمع."],
         ok=["وضع البناؤون الحجر الأول في الزاوية الشمالية.", "انتقل الطالب إلى المستوى الثاني."]),
    dict(id="plays-a-role", family=9, sev=3, zone="any",
         pat=P(r"(?:يلعب|تلعب|لعب|لعبت|يلعبون|تلعبان)\s+(?:\S+\s+){0,2}?دورا(?:\s+\w+)?", strict=True),
         why="Calque of 'plays a role'.", fix="Use the verb that does the work: يحسم، يحرك، تعتمد عليه.",
         flag=["تلعب البيانات دورا محوريا في التدريب.", "يلعب المعلم دورا في بناء الشخصية."],
         ok=["لعب الأطفال الكرة في الساحة.", "أدى الممثل دوره ببراعة."]),
    dict(id="two-edged", family=8, sev=3, zone="any", pat=P("سلاح ذو حدين", "سلاحا ذا حدين", strict=True),
         why="Stock balance cliché.", fix="Name the specific risk and the specific safeguard.",
         flag=["الذكاء الاصطناعي سلاح ذو حدين."], ok=["للسكين حدان، فانتبه وأنت تقطع."]),
    dict(id="persona-claim", family=3, sev=4, zone="any",
         pat=P(r"(?:انه|انها)\s+(?:رفيقك|شريكك|صديقك)", r"(?:رفيقك|شريكك|مساعدك)\s+(?:الذكي|المثالي|الامثل)", strict=True),
         why="Gives a product a personality instead of a function.", fix="Say what it does for the user.",
         flag=["إنها رفيقك الذكي في رحلة النجاح."], ok=["جاء رفيقك في السكن يسأل عنك."]),

    # ---------------------------------------------------------------- 4 filler connectives
    dict(id="filler-connective", family=4, sev=2, zone="any",
         pat=P(r"من\s+الجدير\s+بالذكر", r"جدير\s+بالذكر", r"تجدر\s+الاشارة", r"مما\s+لا\s+شك\s+فيه", "لا شك ان",
               r"من\s+المعروف\s+ان", r"لا\s+بد\s+من\s+(?:التاكيد|الاشارة|التنويه)", "علاوة علي ذلك", "علاوة علي",
               r"اضافة\s+الي\s+(?:ذلك|ما\s+سبق)", r"بالاضافة\s+الي\s+ذلك", r"في\s+(?:هذا|ذلك)\s+(?:السياق|الاطار|الصدد)",
               r"في\s+ضوء\s+ما\s+سبق", r"يمكن\s+القول\s+ان", "خلاصة القول", r"مما\s+يعكس", r"الامر\s+الذي",
               r"ولعل\s+(?:ابرز|اهم|اجمل)", r"ومن\s+هنا\s+(?:تبرز|تاتي|يتضح|نري)", strict=True),
         why="Filler connective: adds length, not logic.", fix="Delete it, or use و، ف، ثم، لكن، لأن.",
         flag=["وفي هذا السياق، تجدر الإشارة إلى أن البيانات مهمة.", "ولعل أبرز ما يميز هذه التقنية سهولتها.",
               "ومن هنا تبرز أهمية التخطيط."],
         ok=["أشار المهندس إلى الخلل في الصفحة الثالثة.", "من هنا يبدأ الطريق إلى القرية."]),
    dict(id="bimathaba", family=4, sev=2, zone="any", pat=P("بمثابة", strict=True),
         why="'يعد ... بمثابة' is a stock frame.", fix="Use هو, or name the function.",
         flag=["تعد المنصة بمثابة مكتب محاماة رقمي."], ok=["كان الشيخ يعامله معاملة الابن."]),
    dict(id="considered-frame", family=9, sev=2, zone="any",
         pat=P(r"(?:يعتبر|تعتبر|يعد|تعد)\s+(?:\S+\s+){0,3}?من\s+(?:اهم|ابرز|اكثر|افضل|احد|اكبر)", strict=True),
         why="'يعد من أبرز / يعتبر من أهم': ranking asserted with no measure.",
         fix="Give the measure, or use the nominal sentence.",
         flag=["يعتبر الأمن السيبراني من أهم التحديات.", "تعد بغداد من أكبر المدن العربية."],
         ok=["يعد المعلم الدرجات كل خميس.", "عد الأطفال النجوم حتى ناموا."]),

    # ---------------------------------------------------------------- 5 false suspense, reveals
    dict(id="false-suspense", family=5, sev=3, zone="any",
         pat=P(r"لكن\s+ما\s+الذي", r"فما\s+الذي\s+يجعل", r"ما\s+الذي\s+يجعل", r"الاجابة\s+(?:بسيطة|ببساطة)", "هنا تكمن",
               r"وهنا\s+يات[يى]\s+دور", r"اليك\s+(?:اهم|ابرز|قائمة|بعض)", r"وهذا\s+ما\s+سنكتشفه", strict=True),
         why="Promises a reveal and delivers an ordinary observation.", fix="Start with the content.",
         flag=["وهنا يأتي دور المحامي الذكي.", "إليك أهم خمس نصائح."], ok=["هنا تسكن عائلة أبي أحمد."]),
    dict(id="hidden-key", family=5, sev=3, zone="any",
         pat=P(r"(?:تكمن|يكمن)\s+(?:قوة|السر|سر|اهمية|جمال|روعة|سحر|قيمة)", r"والسر\s+(?:في|هو)", r"السر\s+يكمن",
               r"اليك\s+السر", r"دعني\s+اخبرك\s+بالسر", strict=True),
         why="The 'secret lies in' reveal.", fix="Put the answer in the first clause.",
         flag=["تكمن قوة هذه التقنية في سرعتها.", "والسر في ذلك بسيط."],
         ok=["كان سر نجاحه أنه لا يؤجل عمل اليوم.", "حفظ السر ولم يخبر أحدا."]),
    dict(id="staccato-reveal", family=13, sev=3, zone="any",
         pat=rf"(?<![{AR}])و?(?:ال)?(?:نتيجة|سبب|مفاجاة|حل|جواب|خلاصة|فرق|سر)\s*[؟?]",
         why="One-word question as a drumroll: والنتيجة؟ والسبب؟",
         fix="Write the result as a normal sentence.",
         flag=["والنتيجة؟ دقة أعلى ووقت أقل.", "والسبب؟ البيانات."],
         ok=["ما سبب تأخر القطار اليوم؟"]),
    dict(id="colon-reveal", family=13, sev=2, zone="any",
         pat=P(r"الامر\s+(?:ابسط|اسهل|اعقد)\s+مما\s+(?:تظن|تتصور|تعتقد)", r"(?:الحقيقة|والحقيقة|في\s+الحقيقة)\s+ان",
               r"ببساطة\s*[،,:]", strict=True),
         why="'الحقيقة أن' and 'ببساطة،' are the new 'من الجدير بالذكر'.",
         fix="Delete the frame and keep the claim.",
         flag=["الحقيقة أن معظم المشكلات تبدأ من البيانات.", "الأمر أبسط مما تظن: النموذج يتوقع الكلمة التالية."],
         ok=["قال الحقيقة كاملة أمام القاضي.", "عاش ببساطة في بيت صغير."]),
    dict(id="audience-sweep", family=5, sev=3, zone="any",
         pat=P(r"سواء\s+(?:كنت|كنتم|كنتي)\s+\w+\s+(?:او|ام)", strict=True),
         why="Sweeps every audience into one sentence.", fix="Write for one reader.",
         flag=["سواء كنت طالبا أو باحثا أو رائد أعمال، ستجد ما يناسبك."],
         ok=["سواء أحضر أم غاب، سنبدأ في الموعد."]),
    dict(id="fake-range", family=5, sev=2, zone="any",
         pat=P(r"بدءا\s+من\s+[^.،؟\n]{2,40}?\s+(?:وصولا|وانتهاء)\s+(?:الي|ب)",
               r"من\s+ال\w+\s+الي\s+ال\w+\s+الي\s+ال\w+", strict=True),
         why="A range that names nothing: من الطب إلى التعليم إلى الترفيه.",
         fix="Name two real cases, or the actual measured range.",
         flag=["من الطب إلى التعليم إلى الترفيه، دخل الذكاء الاصطناعي كل مكان.",
               "بدءا من التخطيط وصولا إلى التنفيذ."],
         ok=["انخفض زمن الصياغة من ثلاث ساعات إلى عشر دقائق.", "سافر من بغداد إلى البصرة."]),

    # ---------------------------------------------------------------- 6 announced honesty
    dict(id="announced-honesty", family=6, sev=3, zone="any",
         pat=P("للامانة", "بصراحة", r"الحق\s+يقال", r"لنكن\s+(?:صريحين|واقعيين|منصفين)", r"من\s+الانصاف\s+ان", "بكل صراحة",
               r"لا\s+اخفيكم", strict=True),
         why="Announces candour instead of enacting it.", fix="Make the counterargument for real.",
         flag=["بصراحة، المنصة ليست مثالية."], ok=["سلمه الأمانة ورحل."]),

    # ---------------------------------------------------------------- 8 closers
    dict(id="summary-closer", family=8, sev=4, zone="close", start=True,
         pat=P("في الختام", "ختاما", r"وفي\s+النهاية", "خلاصة القول", r"في\s+نهاية\s+المطاف", r"يمكننا\s+القول", r"يمكن\s+القول",
               "باختصار", strict=True),
         why="Recap closer: restates what the reader just read.",
         fix="End on the last real point, the sharpest fact or the next concrete step.",
         flag=["الدرس طويل. في الختام، التعلم رحلة مستمرة."],
         ok=["وصل القطار في النهاية الصغرى للمحطة.", "سنلتقي في الختام عند باب القاعة."]),
    dict(id="wa-alayh-closer", family=8, sev=3, zone="close", start=True, pat=P("وعليه", strict=True),
         why="'وعليه' as a closing recap outside legal genres.", fix="End on the point itself.",
         flag=["التدريب مهم. وعليه، يجب أن نهتم به."], ok=["سلم عليه وجلس."],
         off_in=LEGAL),
    dict(id="hope-closer", family=8, sev=4, zone="close",
         pat=P(r"(?:نحو|من\s+اجل|لبناء)\s+مستقبل\s+(?:افضل|اكثر\s+اشراقا|مشرق|واعد|زاهر)", r"اجيالنا\s+القادمة",
               r"(?:نتكاتف|نتعاون)\s+(?:جميعا|من\s+اجل)", r"يصبح\s+لزاما\s+علينا", r"(?:المستقبل|الغد)\s+(?:واعد|مشرق|ينتظرنا)",
               r"رغم\s+ال(?:تحديات|صعوبات|عقبات)", r"علي\s+الرغم\s+من\s+ال(?:تحديات|صعوبات|عقبات)",
               r"يبقي\s+(?:المستقبل|الامل|السؤال)", r"الامر\s+متروك\s+ل", strict=True),
         why="Safe hopeful ending.", fix="Cut it. If a stance is needed, take one.",
         flag=["علينا أن نعمل. نحو مستقبل أكثر إشراقا لأجيالنا القادمة."],
         ok=["رجعنا إلى البيت. كان الغد يوم امتحان."]),
    dict(id="sermon-voice", family=14, sev=2, zone="any",
         pat=P(r"(?:يجب|ينبغي)\s+علينا\s+جميعا", r"علينا\s+جميعا\s+ان", r"نحن\s+بحاجة\s+(?:ماسة\s+)?الي\s+وقفة", r"لا\s+بد\s+لنا\s+(?:جميعا\s+)?من", strict=True),
         why="Sermon voice: 'we all must'.", fix="Address one reader with one action.",
         flag=["يجب علينا جميعا أن ننتبه لأطفالنا."], ok=["يجب عليك أن توقع العقد قبل الخميس."]),

    # ---------------------------------------------------------------- 9 calques
    dict(id="calque-phrases", family=9, sev=2, zone="any",
         pat=P(r"في\s+نهاية\s+اليوم", r"تسليط\s+الضوء", r"(?:يسلط|تسلط|نسلط|سلط|سلطت|سنسلط)\s+(?:\S+\s+){0,3}?الضوء", r"علي\s+مدار",
               r"من\s+شانه\s+ان", r"من\s+شانها\s+ان", r"التحديات\s+والفرص", r"مواكبة\s+(?:التطورات|التغيرات)", r"نقطة\s+تحول",
               r"في\s+المقام\s+الاول", r"علي\s+الجانب\s+الاخر", strict=True),
         why="Calque or stock phrase from English-style prose.",
         fix="The direct verb, the named development.",
         flag=["يسلط هذا البحث الضوء على العوامل المؤثرة.", "في نهاية اليوم، القرار لك."],
         ok=["أطفأ الضوء ونام.", "عاد العمال في نهاية الدوام."]),
    dict(id="works-on-masdar", family=9, sev=2, zone="any",
         pat=P(r"(?:يعمل|تعمل|يعملون|نعمل)\s+(?:\S+\s+){0,2}?علي\s+(?:ال)?(?:ت\w{2}ي\w+|است\w{3,}|ا\w{2}ا\w+)", strict=True),
         why="'تعمل على تحليل': calque of 'works to analyse'.", fix="Use the verb: تحلل.",
         flag=["تعمل الخوارزمية على تحليل البيانات واستخلاص الأنماط."],
         ok=["يعمل على مشروع تخرجه منذ شهرين.", "تعمل على الكهرباء فقط."]),
    dict(id="consists-in", family=9, sev=2, zone="any",
         pat=P(r"(?:يتمثل|تتمثل)\s+(?:\S+\s+){0,6}?في", strict=True),
         why="'يتمثل الهدف في': calque of 'consists of'.", fix="«نريد أن…» or a plain nominal sentence.",
         flag=["يتمثل الهدف الرئيسي من هذه الدراسة في قياس الأداء."], ok=["تمثل الطالبة مدرستها في المسابقة."]),
    dict(id="qam-bi", family=9, sev=2, zone="any",
         pat=P(r"(?:قام|قامت|قاموا|قم|يقوم|تقوم|نقوم|سنقوم|سيقوم)\s+(?:\w+\s+)?ب(?:ال)?(?:ت\w{2}ي\w+|است\w{3,}|ا\w{2}ا\w+|\w+ة)", strict=True),
         why="'قام بـ + مصدر': a nominalised verb.", fix="Use the verb itself: قام بتطوير -> طور.",
         flag=["قام الفريق بتطوير التطبيق.", "سنقوم بتحليل البيانات."],
         ok=["قام الطالب من مقعده.", "قام الليل يصلي."]),
    dict(id="yatimm", family=9, sev=2, zone="any",
         pat=P(r"(?:يتم|تم|سيتم|ويتم|وتم)\s+(?:ال)?(?:ت\w{2}ي\w+|است\w{3,}|ا\w{2}ا\w+|\w{3,}ة)", strict=True),
         why="'تم / يتم + مصدر': who acted?", fix="Name the actor, or use المبني للمجهول.",
         flag=["تم تدريب النموذج على مليون صورة.", "يتم استخدام هذه الطريقة كثيرا."],
         ok=["تمت الصلاة في وقتها.", "أتم الطالب حفظ الجزء."]),

    # ---------------------------------------------------------------- 10 unnamed authority
    dict(id="unnamed-authority", family=10, sev=3, zone="any",
         pat=P(r"(?:يري|يؤكد|يشير|يعتقد|يتفق|يجمع|يقول|يظن|يخلط|يتصور|تري|تؤكد|يرون|يؤكدون|يتفقون)\s+(?:ال)?(?:خبراء|باحثون|مختصون|متخصصون|علماء|محللون|كثيرون|كثير\s+من\s+الناس|مراقبون)",
               r"(?:تشير|تؤكد|اثبتت|تظهر|تفيد|توضح|كشفت|تبين|بينت|تدل)\s+(?:ال)?(?:دراسات|ابحاث|احصائيات|احصاءات|تقارير|ارقام)",
               r"وفقا\s+(?:لل)?(?:خبراء|دراسات|ابحاث)", strict=True),
         why="Authority with no name: often an invented source.",
         fix="Name the source (author, year, report, ruling) or cut the claim.",
         flag=["تشير الدراسات إلى أن القراءة تحسن الذاكرة.", "يخلط كثيرون بين الطريقتين."],
         ok=["تشير دراسة جامعة بغداد لعام ٢٠٢٤ إلى ذلك.", "يرى أحمد أن الموعد مناسب."]),

    # ---------------------------------------------------------------- 11 assistant voice
    dict(id="assistant-voice", family=11, sev=4, zone="any",
         pat=P(r"سؤال\s+(?:رائع|ممتاز|جيد|مهم)", r"بالتاكيد\s*!", r"يسعدني\s+(?:ان|مساعدتك)",
               r"(?:اتمني|امل)\s+ان\s+(?:يكون|تكون)\s+(?:هذا|ذلك)?\s*(?:مفيدا|مفيدة|مفيد)",
               r"لا\s+تتردد\s+في", r"هل\s+(?:تود|ترغب)\s+ان\s+(?:اقوم|اضيف|اكتب|اعدل)", r"بصفتي\s+(?:نموذج|ذكاء)",
               "بكل سرور", r"كنموذج\s+لغوي", r"اليك\s+(?:النص|المسودة|الصياغة|نسخة)", strict=True),
         why="Chat-assistant phrasing inside a finished text.", fix="Remove. Deliver the text only.",
         flag=["بالتأكيد! إليك النص المطلوب.", "آمل أن يكون هذا مفيدا."],
         ok=["أكد المدير الموعد بالتأكيد الرسمي."]),
    dict(id="teacher-voice", family=14, sev=2, zone="any",
         pat=P(r"(?:عزيزي|عزيزتي)\s+(?:ال)?(?:طالب|طالبة|قارئ|قارئة|متعلم|متابع)", r"اعزائي\s+(?:ال)?(?:طلبة|طلاب|قراء|متابعين)",
               r"هيا\s+(?:بنا\s+)?نتعلم", strict=True),
         why="Stock teacher voice.", fix="Start with the problem the student will solve.",
         flag=["عزيزي الطالب، سنتعلم اليوم الكسور."], ok=["كتب رسالة إلى صديقه العزيز."]),
    dict(id="sales-voice", family=14, sev=2, zone="any",
         pat=P(r"لا\s+(?:تفوت|تفوتوا)\s+(?:الفرصة|العرض)", r"سارع\s+(?:ب|الي|في)", r"انضم\s+(?:الينا|لنا)\s+(?:الان|اليوم)",
               r"اكتشف\s+كيف\s+(?:يمكن|يمكنك)", r"لا\s+تنتظر\s+اكثر", strict=True),
         why="Sales voice with no offer.", fix="One concrete offer and how to take it.",
         flag=["لا تفوت الفرصة وانضم إلينا الآن!", "اكتشف كيف يمكن للذكاء الاصطناعي أن يغير حياتك."],
         ok=["فاتته الحافلة فمشى إلى الجامعة."], off_in=set()),

    # ---------------------------------------------------------------- watch words for second-generation slop
    dict(id="wabittali", family=16, sev=2, zone="any", pat=P("وبالتالي", "بالتالي", strict=True),
         why="'وبالتالي' is a high-frequency model connective.", fix="فـ، لذلك، ومن ثم.",
         flag=["زادت البيانات وبالتالي تحسنت الدقة."], ok=["تلا الفصل التالي من الكتاب."]),

    # ---------------------------------------------------------------- legal profile
    dict(id="non-iraqi-legal-term", family=17, sev=3, zone="any",
         pat=P(r"صحيفة\s+(?:ال)?دعوي", r"محكمة\s+النقض", r"محكمة\s+اول\s+درجة", r"(?:ال)?دائرة\s+(?:المدنية|التجارية|الجنائية|الادارية)",
               r"(?:ال)?محكمة\s+الابتدائية", strict=True),
         why="Term from another Arab legal system in an Iraqi pleading.",
         fix="Iraqi terms: عريضة الدعوى، محكمة البداءة، محكمة التمييز الاتحادية، محكمة الاستئناف.",
         flag=["نرفع صحيفة الدعوى إلى المحكمة الابتدائية.", "طعن الموكل أمام محكمة النقض."],
         ok=["قدمنا عريضة الدعوى إلى محكمة بداءة الكرخ."], profiles=LEGAL),
    dict(id="article-number", family=17, sev=1, zone="any",
         pat=rf"(?<![{AR}])(?:[وف])?(?:ب|ل)?(?:ال)?(?:مادة|مواد)\s*[(\[]?\s*[0-9٠-٩]+",
         why="An article number. Models invent these.",
         fix="Keep it only if the user supplied it or you verified it in the law text.",
         flag=["استنادا إلى المادة 204 من القانون المدني."], ok=["قرأ مادة الرياضيات كلها."], profiles=LEGAL),

    # ---------------------------------------------------------------- sarmad profile: tech terms
    dict(id="arabized-tech-term", family=18, sev=2, zone="any",
         pat=P("بايثون", r"باي\s*تورش", r"تنسر\s*فلو", "ترانسفورمرز", r"(?:بال|بلغة\s+ال)كود", "الكود", strict=True),
         why="House style keeps standard tech names in English and avoids 'الكود'.",
         fix="Python، PyTorch، TensorFlow؛ «برمجيا» أو «بكتابة الشيفرة» أو «من الصفر».",
         flag=["تعلم بايثون في أسبوعين.", "بنينا النموذج بالكود."],
         ok=["تعلم Python في أسبوعين."], profiles={"sarmad"}),
]

# Possessive taa marbuta typos (خطتة for خطته). High-precision list, all profiles.
TAA_TYPOS = {
    "خطتة", "فكرتة", "طريقتة", "نتيجتة", "تكلفتة", "قيمتة", "حالتة", "لغتة", "اهميتة", "بنيتة", "صيغتة",
    "معرفتة", "قدرتة", "تجربتة", "منصتة", "مهمتة", "رؤيتة", "اداتة", "نهايتة", "بدايتة", "ميزتة", "دقتة",
    "سرعتة", "جودتة", "كفاءتة", "مادتة", "هدفة", "نموذجة", "محتواة",
}

# Density watchlist: (id, regex, limit, unit, why, fix)
#   unit "per100" = matches per 100 words; "count" = matches per piece.
WATCH = [
    ("bishakl", P(r"(?:بشكل|بصورة)\s+(?:ال)?\w+", strict=True), 0.8, "per100",
     "Adverbs built as 'بشكل / بصورة + صفة' (calque of -ly).", "Accusative adverb, a stronger verb, or restructure."),
    ("min-khilal", P(r"من\s+خلال", strict=True), 0.8, "per100",
     "'من خلال' as all-purpose glue.", "بـ، عبر، or restructure."),
    ("kama-anna", P(r"كما\s+ان", r"كما\s+انه", r"كما\s+انها", r"كما\s+يمكن", strict=True), 1.0, "per100",
     "'كما أن' chains stack points without relating them.", "Relate the points or cut one."),
    ("hedges", P("قد", r"ربما", r"يمكن\s+ان", r"من\s+الممكن", r"غالبا", r"عادة", strict=True), 3.5, "per100",
     "Hedge density is high.", "Keep a hedge only where you are genuinely unsure."),
    ("empty-adjectives", P("متكامل", "متكاملة", "احترافي", "احترافية", "مرن", "مرنة", "شامل", "شاملة", "رائد", "رائدة",
                           "مبتكر", "مبتكرة", "فعال", "فعالة", "متميز", "متميزة", "استثنائي", "استثنائية", "نوعي", "نوعية",
                           "سلس", "سلسة", "ذكي", "ذكية"), 1.5, "per100",
     "Empty adjectives in bulk.", "Replace each with a measurable fact."),
    ("reinforce-words", P(r"تعزيز", r"يعزز", r"تعزز", r"تمكين", r"ترسيخ", r"الاستفادة\s+من", r"الارتقاء\s+ب", r"تحقيق\s+اقصي",
                          r"ريادة", r"توظيف", r"تبني", r"يسهم\s+في", r"تسهم\s+في", r"الاسهام\s+في"), 1.2, "per100",
     "Corporate verbs (تعزيز، تمكين، يسهم في ...) in bulk.", "Plain verbs: يقوي، يتيح، يثبت، يستخدم."),
    ("idh-glue", rf"(?<![{AR}])(?:و)?اذ(?![{AR}])", 0.7, "per100",
     "'إذ' used as all-purpose glue (it replaced the banned حيث).", "Two sentences, or فـ."),
    ("badalan", P(r"بدلا\s+من", r"عوضا\s+عن", strict=True), 1, "count",
     "'بدلا من' defines the thing by what it is not.", "One per piece at most."),
    ("imagine", P(r"(?:تخيل|تخيلي|تخيلوا|لنفترض|افترض|تصور)", strict=True), 1, "count",
     "Simulated scene. Use a real case from the user's material when one exists.", "One per piece at most."),
    ("term-reveal", P(r"(?:هذه|هذا)\s+(?:ال\w+\s+)?(?:تسمي|يسمي|يطلق\s+عليها|يطلق\s+عليه|تعرف\s+باسم|يعرف\s+باسم)", strict=True), 1, "count",
     "'هذه العملية تسمى X': the example-before-term move applied the same way every time.", "Vary how the term arrives."),
    ("dash-pivot", r"\s[—–-]\s", 1, "count",
     "Dashes used as pivots.", "Use ، : . or parentheses."),
]

# Masdar density: verbal nouns of the forms تفعيل، افتعال، استفعال plus a short list of common heavy ones.
MASDAR = (rf"(?<![{AR}])(?:[وف])?(?:[بلك])?(?:ال)?(?:ت[{AR}]{{2}}ي[{AR}](?:ات)?|است[{AR}]{{2}}ا[{AR}](?:ات)?|ا[{AR}]ت[{AR}]ا[{AR}](?:ات)?|"
          rf"معالجة|مواكبة|تنمية|تبني|توعية|تهيئة|تلبية|تقوية)(?![{AR}])")
MASDAR_LIMIT = 11.0   # per 100 words; calibrated on tests/corpora (see TESTING.md)

# Iraqi dialect mode
DIALECT_MSA = [
    ("تقدر", "تكدر"), ("جالس", "كاعد"), ("تقول", "تكول"), ("ماذا", "شنو"), ("لا يوجد", "ماكو"), ("يوجد", "اكو"),
    ("تمسك", "تلزم"), ("كيف", "شلون"), ("اين", "وين"), ("لماذا", "ليش"), ("كم", "شكد"), ("الان", "هسه"),
    ("كثيرا", "هواية"),
]
DIALECT_FOREIGN = [  # Egyptian / Gulf / Levantine forms that leak into "Iraqi" model output
    ("ازاي", "شلون"), ("كده", "هيج"), ("عشان", "حتى / علمود"), ("ليه", "ليش"), ("وايد", "هواية"),
    ("الحين", "هسه"), ("زي", "مثل"), ("بدي", "اريد"), ("هلا", "هسه"), ("مش", "مو"),
]

# Words that count as specifics for the specificity metric (besides digits, «quotes», acronyms)
MONTHS = ("كانون", "شباط", "اذار", "نيسان", "ايار", "حزيران", "تموز", "اب", "ايلول", "تشرين", "يناير", "فبراير", "مارس",
          "ابريل", "مايو", "يونيو", "يوليو", "اغسطس", "سبتمبر", "اكتوبر", "نوفمبر", "ديسمبر")
PLACES = ("بغداد", "البصرة", "الموصل", "اربيل", "النجف", "كربلاء", "الكرخ", "الرصافة", "الانبار", "ديالي", "بابل",
          "ذي قار", "كركوك", "السليمانية", "دهوك", "واسط", "ميسان", "المثني", "صلاح الدين", "القادسية", "العراق",
          "مانشستر", "لندن", "القاهرة", "دمشق", "بيروت", "عمان", "الرياض", "الكوفة", "سامراء")

NUMBER_WORDS = ("اثنان", "اثنين", "ثلاث", "ثلاثة", "اربع", "اربعة", "خمس", "خمسة", "ست", "ستة", "سبع", "سبعة",
                "ثماني", "ثمانية", "تسع", "تسعة", "عشر", "عشرة", "عشرون", "عشرين", "ثلاثين", "اربعين", "خمسين",
                "مئة", "مائة", "مئتي", "مئتين", "الف", "الفا", "الاف", "مليون", "ملايين", "مليار", "ثلث", "ربع")

PROFILES = {
    "msa": "Neutral modern standard Arabic.",
    "sarmad": "No tanween, English tech terms (Python, LLM, RAG), no 'الكود'.",
    "legal-iq": "Iraqi legal drafting: keeps وعليه and حيث إن formulae, checks non-Iraqi terms and article numbers.",
    "edu-iq": "Iraqi lessons: allows lesson signposts the textbook genre expects.",
    "dialect": "Iraqi dialect social text: punctuation, MSA leakage and foreign-dialect checks.",
}
