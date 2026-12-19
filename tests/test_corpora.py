# -*- coding: utf-8 -*-
"""Corpus tests: recall on model-style text, precision on correct Arabic, and the gold passages.

Run: python3 tests/test_corpora.py          (prints a report and exits 1 on failure)
     python3 tests/test_corpora.py --verbose
Thresholds match the definition of done in TESTING.md.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import slop_lint as L  # noqa: E402

CORPORA = ROOT / "tests" / "corpora"
GOLD = ROOT / "references" / "gold-passages.md"

RECALL_MIN = 0.80          # share of must-flag pieces rated notable or heavy
FALSE_FLAG_MAX = 0.05      # share of must-not-flag sentences with a phrase finding (severity >= 2)
GOLD_BANDS = {"clean", "light"}


def pieces(path: Path):
    text = path.read_text(encoding="utf-8")
    out = []
    for chunk in re.split(r"(?m)^---\s*$", text):
        lines = [l for l in chunk.strip().split("\n") if not l.startswith("#")]
        if not lines or not "".join(lines).strip():
            continue
        profile = "msa"
        if lines[0].startswith("@profile"):
            profile = lines[0].split()[1]
            lines = lines[1:]
        out.append((profile, "\n".join(lines).strip()))
    return out


def gold_passages():
    """Passages in gold-passages.md sit between ```text fences; the line before names the profile."""
    text = GOLD.read_text(encoding="utf-8")
    out = []
    for m in re.finditer(r"<!--\s*profile:\s*(\S+)\s*-->\s*```text\n(.*?)```", text, re.S):
        out.append((m.group(1), m.group(2).strip()))
    return out


PHRASE_IDS = None


def phrase_ids():
    import patterns as SP
    return {r["id"] for r in SP.RULES} | {"taa-marbuta-typo", "answered-question"}


def run(verbose=False):
    ok = True
    report = []

    # 1. recall on must-flag
    mf = pieces(CORPORA / "must_flag.txt")
    hit = 0
    for prof, t in mf:
        res = L.lint(t, prof)
        good = res["band"] in ("notable", "heavy")
        hit += good
        if verbose or not good:
            report.append(f"  must-flag [{prof}] {res['band']:8} {res['score']:6.2f}  {t[:60]!r}")
    recall = hit / len(mf)
    report.insert(0, f"must-flag recall: {hit}/{len(mf)} = {recall:.2f} (min {RECALL_MIN})")
    ok &= recall >= RECALL_MIN

    # 2. false flags on must-not-flag sentences
    ids = phrase_ids()
    sents = [l.strip() for l in (CORPORA / "must_not_flag_sentences.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    bad = []
    for s in sents:
        f = [x for x in L.lint(s)["findings"] if x["id"] in ids and x["severity"] >= 2]
        if f:
            bad.append((s, [x["id"] for x in f]))
    rate = len(bad) / len(sents)
    report.append(f"must-not-flag false flags: {len(bad)}/{len(sents)} = {rate:.3f} (max {FALSE_FLAG_MAX})")
    for s, i in bad:
        report.append(f"  false flag {i}: {s}")
    ok &= rate <= FALSE_FLAG_MAX

    # 3. must-not-flag paragraphs and gold passages: clean or light
    paras = pieces(CORPORA / "must_not_flag_paragraphs.txt") + gold_passages()
    worse = []
    for prof, t in paras:
        res = L.lint(t, prof)
        if res["band"] not in GOLD_BANDS:
            worse.append((prof, res, t))
        elif verbose:
            report.append(f"  good [{prof}] {res['band']:6} {res['score']:5.2f}  {t[:50]!r}")
    report.append(f"good paragraphs rated clean or light: {len(paras) - len(worse)}/{len(paras)}")
    for prof, res, t in worse:
        report.append(f"  too harsh [{prof}] {res['band']} {res['score']}: {[f['id'] for f in res['findings']]}  {t[:60]!r}")
    ok &= not worse
    return ok, report


def test_corpora():
    ok, report = run()
    assert ok, "\n".join(report)


if __name__ == "__main__":
    ok, report = run("--verbose" in sys.argv)
    print("\n".join(report))
    sys.exit(0 if ok else 1)
