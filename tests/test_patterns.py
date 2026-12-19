# -*- coding: utf-8 -*-
"""Every rule must catch its `flag` examples and leave its `ok` examples alone.

Run: python3 tests/test_patterns.py   (or: python3 -m pytest -q tests/)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import patterns as SP  # noqa: E402
import slop_lint as L  # noqa: E402


def profile_for(rule):
    return sorted(rule["profiles"])[0] if "profiles" in rule else "msa"


def rule_hits(rule, sentence):
    """Run the full linter so zones, overlaps and profiles behave as in real use."""
    res = L.lint(sentence, profile_for(rule))
    return [f for f in res["findings"] if f["id"] == rule["id"]]


def raw_match(rule, sentence):
    return re.search(rule["pat"], L.norm(sentence)) is not None


def test_every_rule_has_examples():
    for r in SP.RULES:
        assert r.get("flag") and r.get("ok"), f"{r['id']} needs flag and ok examples"


def test_flag_examples_are_caught():
    failures = []
    for r in SP.RULES:
        for s in r["flag"]:
            if r["zone"] == "any":
                if not rule_hits(r, s) and not raw_match(r, s):
                    failures.append((r["id"], s))
            elif not raw_match(r, s):
                failures.append((r["id"], s))
    assert not failures, "missed: " + repr(failures)


def test_ok_examples_are_not_flagged():
    failures = []
    for r in SP.RULES:
        for s in r["ok"]:
            plain = r["zone"] == "any" and not r.get("start")
            if rule_hits(r, s) or (plain and raw_match(r, s)):
                failures.append((r["id"], s))
    assert not failures, "false positives: " + repr(failures)


def test_ids_unique():
    ids = [r["id"] for r in SP.RULES] + [w[0] for w in SP.WATCH]
    assert len(ids) == len(set(ids))


def test_profiles_switch_rules():
    legal = "وعليه نطلب دعوة المدعى عليه للمرافعة."
    assert any(f["id"] == "wa-alayh-closer" for f in L.lint("الطلب واضح. " + legal, "msa")["findings"])
    assert not any(f["id"] == "wa-alayh-closer" for f in L.lint("الطلب واضح. " + legal, "legal-iq")["findings"])
    assert any(f["id"] == "tanween" for f in L.lint("الدخول مجانًا للطلاب.", "sarmad")["findings"])
    assert not any(f["id"] == "tanween" for f in L.lint("الدخول مجانًا للطلاب.", "msa")["findings"])


def test_taa_typo():
    assert any(f["id"] == "taa-marbuta-typo" for f in L.lint("عرض المهندس خطتة على الفريق.")["findings"])
    assert not any(f["id"] == "taa-marbuta-typo" for f in L.lint("عرض المهندس خطته على الفريق.")["findings"])


def test_answered_question():
    t = "لماذا يخطئ النموذج في الحساب؟ لأنه يتوقع الكلمة التالية."
    assert any(f["id"] == "answered-question" for f in L.lint(t)["findings"])


def test_dialect_foreign():
    t = "شلونكم اليوم\nازاي تكدر تتعلم هسه\nعشان تفهم الدرس زين"
    ids = {f["id"] for f in L.lint(t, "dialect")["findings"]}
    assert "foreign-dialect" in ids


if __name__ == "__main__":
    fails = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("PASS", name)
            except AssertionError as e:
                fails += 1
                print("FAIL", name, "\n   ", str(e)[:2000])
    sys.exit(1 if fails else 0)
