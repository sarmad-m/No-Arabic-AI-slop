# -*- coding: utf-8 -*-
"""The skill's own files must follow its rules and its links must resolve.

The old version failed both: its largest reference used 71 tanween marks while the rules banned
tanween, and two references pointed at sections that no longer existed. A model copies the texture of
its references, so the references are linted like any other text.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import patterns as SP  # noqa: E402

DOCS = [ROOT / "SKILL.md"] + sorted((ROOT / "references").glob("*.md"))
DIAC = re.compile("[\u064B-\u0652]")
ALLOWED_DIACRITIC_EXAMPLES = {"يُدرَّب", "يدرّب", "يُعدّ", "مجانًا", "يومًا", "نموذجًا", "لغويًا", "يُعدّ"}


def test_no_diacritics_in_skill_files():
    bad = []
    for f in DOCS:
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            words = [w for w in re.findall(r"\S+", line) if DIAC.search(w)]
            words = [w for w in words if not any(a in w for a in ALLOWED_DIACRITIC_EXAMPLES)]
            if words:
                bad.append(f"{f.name}:{n}: {words[:3]}")
    assert not bad, "diacritics in skill files:\n" + "\n".join(bad)


def test_referenced_files_exist():
    missing = []
    for f in DOCS:
        text = f.read_text(encoding="utf-8")
        for ref in set(re.findall(r"`((?:references|scripts|tests|eval)/[\w./-]+)`", text)):
            if not (ROOT / ref).exists():
                missing.append(f"{f.name} -> {ref}")
        for ref in set(re.findall(r"`([\w-]+\.md)`", text)):
            if not ((ROOT / "references" / ref).exists() or (ROOT / ref).exists()):
                missing.append(f"{f.name} -> {ref}")
    assert not missing, "broken references:\n" + "\n".join(sorted(missing))


def test_catalogue_covers_every_rule_family():
    cat = (ROOT / "references" / "slop-catalog.md").read_text(encoding="utf-8")
    sections = {int(m) for m in re.findall(r"(?m)^## (\d+)\.", cat)}
    families = {r["family"] for r in SP.RULES}
    assert families <= sections, f"rule families without a catalogue section: {sorted(families - sections)}"


def test_frontmatter():
    head = (ROOT / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
    assert re.search(r"(?m)^name: arabic-no-slop-writer$", head)
    desc = re.search(r'(?m)^description: "(.+)"$', head)
    assert desc and len(desc.group(1)) <= 1024 and "<" not in desc.group(1)


if __name__ == "__main__":
    fails = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("PASS", name)
            except AssertionError as e:
                fails += 1
                print("FAIL", name, "\n   ", str(e)[:3000])
    sys.exit(1 if fails else 0)
