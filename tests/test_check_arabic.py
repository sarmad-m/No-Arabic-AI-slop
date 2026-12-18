"""Verification tests for scripts/check_arabic.py. Run: python3 -m pytest tests/"""
import subprocess
import sys
from pathlib import Path

LINTER = Path(__file__).resolve().parent.parent / "scripts" / "check_arabic.py"


def run_lint(text: str):
    return subprocess.run(
        [sys.executable, str(LINTER)],
        input=text,
        text=True,
        capture_output=True,
    )


def main():
    # Must FAIL (exit 1) with expected rule labels
    bad_cases = [
        ("هذا الكتاب يشرح بناء نموذجًا لغويًا مجانًا بالكود بلغة بايثون.", ["tanween-fath", "banned-tech-calque", "arabized-tech-term"]),
        ("في آخر المقال خطة دراسة تختار لك المصادر حسب هدفك وخطتة واضحة.", ["meta-signpost", "calque-phrase", "taa-marbuta-typo"]),
        ("صارت هذه الأدوات أساسية، تعطيك إياها المنصة بسرعة, وهذا جيد.", ["colloquial-sar", "colloquial-phrase", "english-punctuation"]),
    ]
    for i, (text, expected_labels) in enumerate(bad_cases, 1):
        res = run_lint(text)
        assert res.returncode == 1, f"Bad case {i} expected exit 1, got {res.returncode}"
        for label in expected_labels:
            assert label in res.stderr, f"Bad case {i} missing {label}; got:\n{res.stderr}"

    # Must PASS (exit 0) — including natural Arabic using «ما» and clean no-default-tanween orthography
    good_cases = [
        "يشرح هذا الكتاب بناء نماذج LLM من الصفر بلغة Python، ويمكنك قراءته مجانا.",
        "رتبنا المصادر في ثلاث خطط دراسة لتختار منها ما يناسب هدفك، وتبقى خطته العملية واضحة.",
        "أصبحت هذه الأدوات أساسية في العمل اليومي، إذ تتيح لك اختبار النماذج بسرعة ودقة.",
        "ماذا تتعلم من هذا الدليل؟ تتعلم ما تحتاج إليه لبناء تطبيق عملي دون حشو.",
    ]
    for i, text in enumerate(good_cases, 1):
        res = run_lint(text)
        assert res.returncode == 0, f"Good case {i} failed unexpectedly:\n{res.stderr}"
        assert res.stderr.strip() == "", f"Good case {i} produced warnings:\n{res.stderr}"

    print(f"ALL {len(bad_cases) + len(good_cases)} TESTS PASSED")


if __name__ == "__main__":
    main()


def _run(text):
    return subprocess.run([sys.executable, str(LINTER)], input=text, text=True, capture_output=True)


def test_emphasis_words_flagged():
    for s in ["النموذج نفسه يتعلم.", "الأداة وحدها لا تكفي.", "يعمل بآليته ذاتها."]:
        assert "emphasis-word" in _run(s).stderr, s


def test_calques_and_meta_verbs_flagged():
    assert "calque-phrase" in _run("نبني النموذج باستخدام Python.").stderr
    assert "meta-verb" in _run("يتناول المقال موضوع الوكلاء.").stderr
    assert "meta-verb" in _run("يستعرض الدليل الأدوات.").stderr
    assert "fake-range" in _run("من الأساسيات وصولا إلى الاحتراف.").stderr
    assert "hype-word" in _run("السر في جودة البيانات.").stderr


def test_mixed_list_flagged_but_not_fa_clause():
    assert "mixed-list" in _run("كتب، دورات ومدونات وأوراق.").stderr
    assert "mixed-list" not in _run("الأدوات متاحة مجانا، فجرب واحدة اليوم.").stderr


def test_ma_is_allowed():
    r = _run("ماذا تتعلم؟ تتعلم ما تحتاجه لبناء نموذج LLM.")
    assert r.returncode == 0 and r.stderr.strip() == ""


def test_ellipsis_and_question_chain_are_warnings_only():
    r = _run("الفكرة بسيطة.. ثم نكمل.")
    assert "ellipsis" in r.stderr and r.returncode == 0
    r = _run("ما هذا؟ كيف يعمل؟ لماذا يهم؟")
    assert "question-chain" in r.stderr and r.returncode == 0


def test_score_mode_reports_counts():
    r = subprocess.run([sys.executable, str(LINTER), "--score"], input="نص سليم وواضح.", text=True, capture_output=True)
    assert r.returncode == 0 and "errors=0" in r.stdout


def test_original_bad_cases_strict_labels():
    cases = [
        ("هذا الكتاب يشرح بناء نموذجًا لغويًا مجانًا بالكود بلغة بايثون.", ["tanween-fath", "banned-tech-calque", "arabized-tech-term"]),
        ("في آخر المقال خطة دراسة تختار لك المصادر حسب هدفك وخطتة واضحة.", ["meta-signpost", "calque-phrase", "taa-marbuta-typo"]),
        ("صارت هذه الأدوات أساسية، تعطيك إياها المنصة بسرعة, وهذا جيد.", ["colloquial-sar", "colloquial-phrase", "english-punctuation"]),
    ]
    for text, labels in cases:
        r = _run(text)
        assert r.returncode == 1, text
        for label in labels:
            assert label in r.stderr, (label, r.stderr)


def test_original_good_cases():
    for text in [
        "يشرح هذا الكتاب بناء نماذج LLM من الصفر بلغة Python، ويمكنك قراءته مجانا.",
        "رتبنا المصادر في ثلاث خطط دراسة لتختار منها ما يناسب هدفك، وتبقى خطته العملية واضحة.",
        "أصبحت هذه الأدوات أساسية في العمل اليومي، إذ تتيح لك اختبار النماذج بسرعة ودقة.",
        "ماذا تتعلم من هذا الدليل؟ تتعلم ما تحتاج إليه لبناء تطبيق عملي دون حشو.",
    ]:
        r = _run(text)
        assert r.returncode == 0 and r.stderr.strip() == "", (text, r.stderr)
