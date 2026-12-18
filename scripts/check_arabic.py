"""Editorial linter for authored Arabic text (stdin or UTF-8 files). Exit 1 on errors."""
import argparse
import re
import sys
import unicodedata as ud
from pathlib import Path

# 1. High-confidence possessive taa-marbuta typos (noun ending in ة + ه mistakenly written as تة)
POSSESSIVE_TAA_TYPOS = {
    "خطتة", "فكرتة", "طريقتة", "نتيجتة", "تكلفتة", "قيمتة", "حالتة",
    "لغتة", "أهميتة", "اهميتة", "بنيتة", "صيغتة", "معرفتة", "قدرتة",
    "تجربتة", "منصتة", "مهمتة", "رؤيتة", "أداتة", "اداتة", "نهايتة",
    "بدايتة", "ميزتة", "دقتة", "سرعتة", "جودتة", "كفاءتة", "مادتة",
    "مصدرة", "هدفة", "نموذجة", "محتواة",
}

# 2. Hard errors: clear slop, colloquialisms, banned tech calques, English punctuation in Arabic
HARD_PHRASE_RULES = [
    ("banned-tech-calque", re.compile(r"(?<![\w])بالكود(?![\w])")),
    ("arabized-tech-term", re.compile(r"(?<![\w])(?:و|ف|ب|ل|ك)?بايثون(?![\w])")),
    ("colloquial-sar", re.compile(r"(?<![\w])(?:و|ف)?(?:صار|صارت|صاروا|صرت)(?![\w])")),
    ("colloquial-phrase", re.compile(r"تعطيك\s+إياها|تعطيك\s+اياها")),
    ("brochure-opener", re.compile(r"في\s+ظل\s+التطور\s+المتسارع")),
    ("slop-template", re.compile(r"ليس\s+فقط\b|ليس\s+مجرد\b|مرجع\s+هندسي\s+واضح")),
    ("meta-signpost", re.compile(r"في\s+هذا\s+المقال|في\s+آخر\s+المقال|في\s+نهاية\s+هذا\s+المقال")),
    ("calque-phrase", re.compile(r"يلعب\s+دورا|يسلط\s+الضوء|يأخذك\s+في\s+رحلة|تختار\s+لك\s+المصادر")),
]

# English punctuation adjacent to Arabic letters
EN_PUNCT_RE = re.compile(r"[\u0600-\u06FF]\s*[,?;]|[,?;]\s*[\u0600-\u06FF]")

# Tanween fath (U+064B) - flagged per Sarmad's no-default-tanween policy
TANWEEN_FATH_RE = re.compile(r"[\u0600-\u06FF]+\u064B[\u0600-\u06FF]*")

# Sentence starting with و after a period (e.g. ". وهذا")
PERIOD_WAW_RE = re.compile(r"\.\s+و[\u0621-\u064A]{2,}")

# Soft warnings (informational, do not fail exit code unless --strict)
WARN_PHRASE_RULES = [
    ("mediator-verb", re.compile(r"(?<![\w])(?:قام|قامت|قاموا|قم|قوموا)\s+ب[\u0621-\u064A]+")),
    ("en-opener", re.compile(r"(?:^|[.؟!])\s*(?:أيضا|ايضا|بالإضافة\s+إلى\s+ذلك|علاوة\s+على\s+ذلك)\s*[،,]")),
    ("stiff-llm-term", re.compile(r"نموذجا\s+لغويا|النماذج\s+اللغوية")),
]


# 7. Standing bans added with the book-style upgrade
B = r"(?<![\u0621-\u064A])"
E = r"(?![\u0621-\u064A])"
PFX = r"(?:[وفبلك]|وب|ول|وك|فب|فل)?"
BOOK_HARD_RULES = [
    ("emphasis-word", re.compile(B + PFX + r"(?:نفس|وحد)(?:ه|ها|هما|هم|هن|ك|كما|كم|كن|ي|نا)" + E)),
    ("emphasis-word", re.compile(B + PFX + r"ذات(?:ه|ها|هما|هم|هن|ك|كم|ي|نا)" + E)),
    ("banned-word", re.compile(B + r"(?:و|ف)?طلبت(?:ه|ها|هم|هن)" + E)),
    ("banned-word", re.compile(B + r"(?:و|ف)?(?:جينا|جئنا)" + E)),
    ("banned-word", re.compile(B + PFX + r"دعوا(?:ك|ه|ها|ي)" + E)),
    ("calque-phrase", re.compile(B + r"(?:و|ف)?باستخدام" + E)),
    ("meta-verb", re.compile(B + PFX + r"(?:يتناول|تتناول|يستعرض|تستعرض|يسلط|تسلط)" + E)),
    ("fake-range", re.compile(r"وصولا\s+(?:إلى|الى)")),
    ("hype-word", re.compile(B + r"(?:و|ف)?(?:السر|سر)" + E)),
    ("mixed-list", re.compile(r"[\u0621-\u064A]+،\s+(?![ف])[\u0621-\u064A]+\s+و[\u0621-\u064A]+")),
]
ELLIPSIS_RE = re.compile(r"\.{2,}|…")

STRIP_DIACRITICS = re.compile(r"[\u064B-\u065F\u0670\u0640]")


def strip_markdown_code(line: str) -> str:
    """Remove inline code spans so English punctuation inside backticks is not flagged."""
    return re.sub(r"`[^`]*`", " ", line)


def is_possessive_taa_typo(word: str) -> bool:
    if word in POSSESSIVE_TAA_TYPOS:
        return True
    # Strip single leading conjunction/preposition (و، ف، ب، ل، ك)
    if len(word) > 3 and word[0] in "وفبلك" and word[1:] in POSSESSIVE_TAA_TYPOS:
        return True
    # Strip double prefix like وبـ / ولـ / فبـ
    if len(word) > 4 and word[:2] in ("وب", "ول", "وك", "فب", "فل", "فك") and word[2:] in POSSESSIVE_TAA_TYPOS:
        return True
    return False


def scan(text: str):
    in_fence = False
    for n, raw_line in enumerate(text.splitlines(), 1):
        stripped = raw_line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        line = ud.normalize("NFKC", raw_line.replace("\u200b", " "))
        no_code = strip_markdown_code(line)

        # 1. Check tanween fath (hard error per Sarmad's orthography rule)
        for m in TANWEEN_FATH_RE.finditer(no_code):
            yield n, "ERROR", "tanween-fath", m.group(0)

        # 2. Check English punctuation adjacent to Arabic
        for m in EN_PUNCT_RE.finditer(no_code):
            yield n, "ERROR", "english-punctuation", m.group(0).strip()

        # 3. Check period followed by و
        for m in PERIOD_WAW_RE.finditer(no_code):
            yield n, "WARN", "period-then-waw", m.group(0).strip()

        # Normalized text without diacritics/tatweel for lexical & phrase checks
        clean = STRIP_DIACRITICS.sub("", no_code)

        # 4. Check possessive taa-marbuta typos
        for word in re.findall(r"[\u0621-\u064A]+", clean):
            if is_possessive_taa_typo(word):
                yield n, "ERROR", "taa-marbuta-typo", word

        # 5. Check hard slop/calque phrases
        for label, rx in HARD_PHRASE_RULES:
            for m in rx.finditer(clean):
                yield n, "ERROR", label, m.group(0)

        # 6. Check soft warnings
        for label, rx in WARN_PHRASE_RULES:
            for m in rx.finditer(clean):
                yield n, "WARN", label, m.group(0)

        # 7. Standing bans (book-style upgrade)
        for label, rx in BOOK_HARD_RULES:
            for m in rx.finditer(clean):
                yield n, "ERROR", label, m.group(0).strip()

        # 8. Ellipsis used as a style tic
        for m in ELLIPSIS_RE.finditer(no_code):
            yield n, "WARN", "ellipsis", m.group(0)

        # 9. Three or more questions in one line/paragraph
        if len(re.findall(r"[؟?]", no_code)) >= 3:
            yield n, "WARN", "question-chain", "3+ questions"


def main(argv):
    parser = argparse.ArgumentParser(description="Lint Arabic text for AI slop and orthography.")
    parser.add_argument("files", nargs="*", help="UTF-8 text/markdown files (default: stdin)")
    parser.add_argument("--score", action="store_true", help="Print counts: errors, warnings, Arabic words, issues per 100 words")
    parser.add_argument("--strict", action="store_true", help="Treat WARN findings as errors")
    args = parser.parse_args(argv)
    targets = args.files or ["-"]


    if args.score:
        for filename in targets:
            text = sys.stdin.read() if filename == "-" else Path(filename).read_text(encoding="utf-8")
            found = list(scan(text))
            e = sum(1 for f in found if f[1] == "ERROR")
            w = sum(1 for f in found if f[1] == "WARN")
            words = len(re.findall(r"[\u0621-\u064A]+", text))
            for n, sev, label, match in found:
                print(f"{filename}:{n}: [{sev}] {label}: {match}")
            rate = (e + w) * 100 / words if words else 0.0
            print(f"{filename}: errors={e} warnings={w} arabic_words={words} issues_per_100_words={rate:.2f}")
        return 0
    has_error = False
    for filename in targets:
        text = sys.stdin.read() if filename == "-" else Path(filename).read_text(encoding="utf-8")
        for n, sev, label, match in scan(text):
            print(f"{filename}:{n}: [{sev}] {label}: {match}", file=sys.stderr)
            if sev == "ERROR" or args.strict:
                has_error = True
    return int(has_error)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
