"""Unit tests for scripts/check_arabic.py.

Banned words fail the run. Review tells warn, and fail only with --strict.
Lines are the v3 study-plan audit: every flagged line must be a review hit,
and every reviewed-and-kept line must stay clean.
"""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import check_arabic

# Legacy bans named in SKILL.md. The matched text must be the word itself.
LEGACY_BANNED = [
    "ما",
    "وما",
    "فما",
    "بما",
    "كما",
    "لما",
    "ولما",
    "فلما",
    "مما",
    "عما",
    "ماذا",
    "وماذا",
    "فماذا",
    "نفسه",
    "بنفسها",
    "وحده",
    "لوحدك",
    "ذاته",
    "ذاتها",
    "أنفسهم",
    "مفرده",
    "طلبته",
    "طلبتها",
    "طلبناه",
    "طلبتموه",
    "جينا",
    "اجينا",
    "جئنا",
    "جيناك",
    "وجينا",
    "دعواك",
    "دعواه",
    "دعواي",
    "بدعواك",
]

# Particle + ما, including one و/ف/ل prefix. لماذا is not in this list.
MA_COMPOUNDS = [
    "عندما",
    "بينما",
    "ربما",
    "إنما",
    "مهما",
    "كلما",
    "فيما",
    "طالما",
    "مثلما",
    "بعدما",
    "قبلما",
    "حيثما",
    "كيفما",
    "أينما",
    "ريثما",
    "وعندما",
    "فبينما",
    "لربما",
    "وإنما",
    "فكلما",
    "لأينما",
    "وطالما",
    "فحيثما",
]

# Ordinary words that contain ما, plus لماذا. None of these are compounds.
ALLOWED_WORDS = [
    "لماذا",
    "ولماذا",
    "فلماذا",
    "معلومات",
    "ومعلومات",
    "مهام",
    "النماذج",
    "الماء",
    "الاحتمالات",
    "الأمان",
    "بترتيبهما",
    "بينهما",
    "عنهما",
    "معهما",
    "فيهما",
    "عليهما",
    "إليهما",
    "كلاهما",
    "تماما",
    "تمامًا",
    "كأنها",
    "بماذا",
    "مهمًّا",
    "مهمًا",
]

# Real lines the v3 audit flagged, and the review rules that must see them.
FLAGGED = [
    (
        "عشرة كتب مرتّبة تبدأ ببايثون وتنتهي ببناء تطبيقات LLM في الإنتاج.",
        {"fake-range", "arabicized-term"},
    ),
    (
        "وتستغرق 9–12 شهرًا بواقع 8–10 ساعات أسبوعيًا.",
        {"bureaucratic"},
    ),
    (
        "أساسيات لغة البرمجة بايثون، ثم تنظيم الكود واختباره باستخدام Git، Docker والاختبارات.",
        {"arabicized-term", "calque-using", "mixed-list"},
    ),
    ("أنظمة ذكاء اصطناعي", {"vague-label"}),
    (
        "معظم كود الذكاء الاصطناعي مكتوب بلغة بايثون. اقرأ الكتابين بترتيبهما، وجرّب أمثلة كل فصل على ملفات من عملك.",
        {"arabicized-term"},
    ),
    (
        "أساسيات لغة البرمجة بايثون، وقراءة ملفات Excel، PDF وكتابتها، وأتمتة المهام المتكررة.",
        {"arabicized-term", "mixed-list"},
    ),
    (
        "تحوّل Notebook إلى حزمة بايثون فيها اختبارات، وتشغّلها داخل Docker.",
        {"arabicized-term"},
    ),
    (
        "بناء نموذج GPT صغير من Tokenization، Embeddings، Attention حتى التدريب وFine-tuning.",
        {"range-until"},
    ),
    (
        "بناء تطبيقات فوق Foundation Models باستخدام Prompting، RAG، Agents، Fine-tuning، وطريقة تقييمها.",
        {"calque-using"},
    ),
    (
        "موضوعات تعلّم الآلة وLLMs، Prompts، Agentic AI موجّه للمبرمجين.",
        {"agreement"},
    ),
    ("المرحلة 2 · الأساس الرياضي للشبكات", {"vague-label"}),
    ("تقطيع النص", {"arabicized-term"}),
    ("التمثيلات المتجهية", {"arabicized-term"}),
    ("آلية الانتباه", {"arabicized-term"}),
    ("الضبط الدقيق", {"arabicized-term"}),
    ("الاسترجاع من قاعدة المتجهات", {"arabicized-term"}),
    ("النموذج الأساسي وحلقة الوكيل", {"arabicized-term"}),
    (
        "الكتاب 9 يشرح Prompting، RAG، Agents، Evals. الكتاب 10 يتناول بناء Agents. الكتاب 2 يوفّر الأدوات اللازمة للنشر: الاختبارات، Logging، Git، Docker.",
        {"academic-verb", "padding"},
    ),
    (
        "سكربت بايثون يجمع بيانات من ملفات Excel ويُخرج تقريرًا أسبوعيًا.",
        {"arabicized-term"},
    ),
    ("المخرج العملي", {"bureaucratic"}),
    ("أشرح Gradient Descent لزميل باستخدام رسم واحد.", {"calque-using"}),
]

# Replacements from the same audit. The suggested fix must not retrigger.
REPLACEMENTS = [
    "عشرة كتب مرتّبة في مراحل: Python، ثم الرياضيات، ثم تعلّم الآلة، ثم بناء تطبيقات LLM.",
    "المدة 9–12 شهرًا، إذا درست 8–10 ساعات أسبوعيًا.",
    "أساسيات Python، ثم تنظيم الكود واختباره بـ Git وDocker والاختبارات.",
    "تطبيقات ذكاء اصطناعي",
    "معظم كود الذكاء الاصطناعي مكتوب بـ Python. اقرأ الكتابين بترتيبهما، وجرّب أمثلة كل فصل على ملفات من عملك.",
    "أساسيات Python، وقراءة ملفات Excel وPDF وكتابتها، وأتمتة المهام المتكررة.",
    "تحوّل Notebook إلى Python package فيه اختبارات، وتشغّله داخل Docker.",
    "بناء نموذج GPT صغير: Tokenization وEmbeddings وAttention، ثم التدريب وFine-tuning.",
    "بناء تطبيقات فوق Foundation Models بـ Prompting وRAG وAgents وFine-tuning، وطريقة تقييمها.",
    "مواضيع في تعلّم الآلة وLLMs وPrompts وAgentic AI، موجّهة للمبرمجين.",
    "المرحلة 2 · الأساس الرياضي للشبكات العصبية",
    "الاسترجاع من Vector DB في RAG",
    "النموذج الأساسي وAgent Loop",
    "الكتاب 9 يشرح Prompting وRAG وAgents وEvals، والكتاب 10 يشرح بناء Agents، والكتاب 2 يشرح أدوات النشر: الاختبارات وLogging وGit وDocker.",
    "Script بلغة Python يجمع بيانات من ملفات Excel ويُخرج تقريرًا أسبوعيًا.",
    "المشروع",
    "أشرح Gradient Descent لزميل برسم واحد.",
    "Script أتمتة منشور على GitHub",
]

# "راجعته وتركته" in the v3 audit. These must produce no findings at all.
KEPT = [
    "6 إلى 8 أسابيع",
    "9 إلى 12 شهرًا",
    "من اليسار إلى اليمين",
    "تبدأ المراحل من اليمين",
    "تبدأ المرحلة التالية بعد أن تنشر مشروعك.",
    "تحويل كود Notebooks إلى مشروع منظّم",
    "تحوّل Notebook إلى حزمة فيها اختبارات، مع Logging وGit وDocker.",
    "أشرح Backpropagation خطوة بخطوة",
    "أقيس جودة تطبيق LLM بأرقام، لا بالانطباع.",
    "طريقة السير",
    "علامة الإتقان",
    "التدريب المسبق",
    "النص",
    "مشروعك",
    "التفاضل والإحصاء والجبر الخطي",
    "سكربت أتمتة منشور على GitHub",
    "فيه اختبارات، مع Logging وGit وDocker.",
]


def rules(text, tier=None):
    found = []
    for _n, got_tier, rule, matched in check_arabic.scan(text):
        if tier is None or got_tier == tier:
            found.append((got_tier, rule, matched))
    return found


def run_main(text, *args):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "sample.txt"
        path.write_text(text, encoding="utf-8")
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = check_arabic.main([str(path), *args])
        return code, stdout.getvalue(), stderr.getvalue()


class BannedTierTests(unittest.TestCase):
    def test_legacy_words_are_banned_and_printed_exactly(self):
        for word in LEGACY_BANNED:
            with self.subTest(word=word):
                hits = rules(word, "banned")
                self.assertEqual(len(hits), 1, hits)
                self.assertEqual(hits[0][2], word)

    def test_ma_compounds_and_prefixes(self):
        self.assertGreaterEqual(len(MA_COMPOUNDS), 15)
        for word in MA_COMPOUNDS:
            with self.subTest(word=word):
                hits = rules(f"اقرأ {word} في الدرس.", "banned")
                self.assertTrue(hits, word)
                self.assertTrue(any(rule == "particle" and matched == word for _t, rule, matched in hits))

    def test_diacritics_and_tatweel_still_match_the_word(self):
        hits = rules("عِنْدَمَا عنـدما إِنَّمَا أَيْنَمَا", "banned")
        self.assertEqual([item[2] for item in hits], ["عندما", "عندما", "إنما", "أينما"])

    def test_allowed_words_that_contain_ma(self):
        for word in ALLOWED_WORDS:
            with self.subTest(word=word):
                self.assertEqual(rules(word, "banned"), [], word)
        sentence = (
            "لدينا معلومات عن مهام النماذج، وفي النص الماء والاحتمالات والأمان بترتيبهما، "
            "والشرح تمامًا كافٍ. فلماذا نبدأ من هنا؟"
        )
        self.assertEqual(rules(sentence), [])

    def test_btrtibhima_line_is_review_not_banned(self):
        line = FLAGGED[4][0]
        self.assertIn("بترتيبهما", line)
        self.assertEqual(rules(line, "banned"), [])
        self.assertIn("بايثون", [item[2] for item in rules(line, "review")])


class ReviewTierTests(unittest.TestCase):
    def test_every_flagged_audit_line(self):
        for line, expected in FLAGGED:
            with self.subTest(line=line):
                self.assertEqual(rules(line, "banned"), [], line)
                got = {rule for _t, rule, _m in rules(line, "review")}
                self.assertTrue(expected <= got, f"{expected - got} missing in {got}")

    def test_wa_after_period_across_lines_and_on_one_line(self):
        two = (
            "عشرة كتب مرتّبة في مراحل: Python، ثم الرياضيات.\n"
            "وتستغرق 9–12 شهرًا بواقع 8–10 ساعات أسبوعيًا."
        )
        hits = [item for item in rules(two, "review") if item[1] == "wa-after-period"]
        self.assertEqual([item[2] for item in hits], ["وتستغرق"])
        same = "ينتهي المسار. وتستغرق 9–12 شهرًا إذا درست بانتظام."
        shown = [item[2] for item in rules(same, "review") if item[1] == "wa-after-period"]
        self.assertEqual(shown, ["وتستغرق"])

    def test_replacements_and_kept_lines_pass(self):
        for line in REPLACEMENTS + KEPT:
            with self.subTest(line=line):
                self.assertEqual(rules(line), [], line)

    def test_other_review_tells_and_their_safe_neighbours(self):
        samples = {
            "range-up-to": "يمتد الشرح وصولًا إلى النشر.",
            "negation-template": "هذا ليس مجرّد ملخص، والنموذج ليس فقط سريعًا.",
            "latin-punct": "راجع الملف, ثم أغلقه. هل فهمت? ثم طبّق. احفظ العمل; ثم غادر.",
            "padding": "اكتب الحل دون الرجوع إلى أمثلة جاهزة.",
            "academic-verb": "الكتاب يستعرض الفكرة ويسلّط الضوء على الحد.",
            "fake-range": "ينطلق من التهيئة ليصل إلى النشر.",
        }
        for rule, line in samples.items():
            with self.subTest(rule=rule):
                self.assertIn(rule, {item[1] for item in rules(line, "review")})
        clean = [
            "هل فهمت؟ ثم طبّق.",
            "احفظ العمل؛ ثم غادر.",
            "احفظ الملف، ثم أغلقه.",
            "هذا ليس ملخص الدرس.",
            "طريقة عملية واضحة، وهذه طريقة عملي في الشرح.",
            "صِف المشهد بواقعية.",
            "النموذج — سريع، والمدة 9–12 شهرًا.",
            "على الطاولة كتاب.",
            "مطابقة الصفة والموصوف، والعدد والمعدود.",
            "راجع الضمائر والهمزات، والطول والشكل.",
            "تلعب البيانات دورًا مهمًّا في التدريب.",
        ]
        for line in clean:
            with self.subTest(line=line):
                self.assertEqual(rules(line), [], line)
        ellipsis_rules = {item[1] for item in rules("المدى «تبدأ … وتنتهي» في العنوان.")}
        self.assertIn("fake-range", ellipsis_rules)
        self.assertNotIn("wa-after-period", ellipsis_rules)

    def test_level_phrase_and_method_noun(self):
        self.assertIn("bureaucratic", {item[1] for item in rules("ينجح على مستوى الشركة.")})
        self.assertIn("padding", {item[1] for item in rules("طريقة عمل الشبكات العصبية.")})
        self.assertEqual(rules("طريقة السير في الدرس واضحة."), [])


class ExitCodeTests(unittest.TestCase):
    def test_banned_exits_1_and_prints_the_word(self):
        code, stdout, stderr = run_main("اقرأ كلما زاد الضجيج باستخدام أداة.\n")
        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn(":1: banned particle كلما", stderr)
        self.assertIn(":1: review calque-using باستخدام", stderr)
        code, _stdout, _stderr = run_main("اقرأ كلما زاد الضجيج.\n", "--strict")
        self.assertEqual(code, 1)

    def test_review_warns_unless_strict(self):
        line = "أشرح Gradient Descent لزميل باستخدام رسم واحد.\n"
        code, stdout, stderr = run_main(line)
        self.assertEqual(code, 0)
        self.assertEqual(stdout, "")
        self.assertIn("review calque-using باستخدام", stderr)
        code, _stdout, stderr = run_main(line, "--strict")
        self.assertEqual(code, 2)
        self.assertIn("review calque-using باستخدام", stderr)

    def test_clean_text_exits_0(self):
        code, stdout, stderr = run_main("أشرح Gradient Descent لزميل برسم واحد.\n", "--strict")
        self.assertEqual((code, stdout, stderr), (0, "", ""))


if __name__ == "__main__":
    unittest.main()
