"""Check authored Arabic text on stdin or in UTF-8 text files.

Banned-word matches are errors and exit 1. Review-tier matches warn on
stderr and exit 0, or exit 2 when --strict is set. A banned match still
exits 1 if both tiers fire. Each finding prints the matched text.
"""
import re
import sys
import unicodedata as ud
from pathlib import Path

# Whole words only. A substring search would flag ordinary professional terms.
SUFFIX = r"(?:ه|ها|هما|هم|هن|ك|كما|كم|كن|ي|نا)"
# Particle stems that form a banned word when the word is exactly (و|ف|ل)? + stem + ما.
# لماذا stays allowed: it does not end in ما. Ordinary words that merely contain
# ما (معلومات، النماذج، بترتيبهما، تماما) are not in this list.
# مهما is مه + ما in spelling (not مهم + ما). The other stems concatenate directly.
MA_STEMS = "عند|بين|رب|ان|مه|كل|في|طال|مثل|بعد|قبل|حيث|كيف|اين|ريث"
BANNED = {
    "particle": rf"(?:[وف]?(?:[بكل]?ما|مما|عما|ماذا)|[وفل]?(?:{MA_STEMS})ما)",
    "emphasis": rf"[وف]?[بكل]?(?:نفس|انفس|وحد|مفرد|ذات){SUFFIX}",
    "case-pronoun": rf"[وف]?[بكل]?دعوا{SUFFIX}",
    "request": r"[وف]?(?:طلبت|طلبتمو|طلبتو|طلبنا)(?:ه|ها|هما|هم|هن)",
    "colloquial-intro": r"[وف]?(?:جينا|اجينا|جئنا)(?:ك|كم|لك|لكم)?",
}
BANNED_RULES = [(label, re.compile(pattern)) for label, pattern in BANNED.items()]

# Applied to the folded line (hamza/alef unified, alef maqsura written as ي).
# Patterns name editorial tells. They warn; they do not decide authorship.
REVIEW = [
    ("fake-range", r"(?<![ء-ي])[وف]?تبدا\S{0,4}[^.]{0,80}?وتنتهي|(?<![ء-ي])ينطلق\s+من[^.]{0,60}?ليصل\s+الي"),
    ("range-until", r"(?<![ء-ي])من(?:\s+\S+){1,14}\s+حتي(?![ء-ي])"),
    ("range-up-to", r"(?<![ء-ي])وصولا?\s+الي(?![ء-ي])"),
    ("calque-using", r"(?<![ء-ي])[وفل]?باستخدام"),
    ("academic-verb", r"(?<![ء-ي])[وف]?(?:يتناول|يستعرض)|(?<![ء-ي])[وف]?يسلط\s+الضوء"),
    ("bureaucratic", r"(?<![ء-ي])[وفب]?بواقع(?![ء-ي])|المخرج\s+العملي(?![ء-ي])|(?<![ء-ي])علي\s+مستوي"),
    ("padding", r"(?<![ء-ي])[وفل]?يوفر\s+الادوات|(?<![ء-ي])[وف]?دون\s+الرجوع|(?<![ء-ي])طريقة\s+عمل(?!ي)"),
    ("negation-template", r"(?<![ء-ي])[وف]?ليس(?:ت)?\s+(?:فقط|مجرد)(?![ء-ي])"),
    (
        "arabicized-term",
        r"بايثون|تقطيع\s+النص|التمثيلات\s+المتجهية|الية\s+الانتباه|الضبط\s+الدقيق|حلقة\s+الوكيل|قاعدة\s+المتجهات",
    ),
    ("latin-punct", r"[ء-ي]\s*[,?;]\s*[ء-ي]"),
    # The item before و must not itself start with و, so «، والعدد والمعدود» stays clean.
    ("mixed-list", r"[,،]\s*(?!و)[A-Za-z\u0621-\u064A][\w.-]*\s+و(?=[ء-ي])"),
    # A sentence period, not a dot inside an ellipsis or a decimal.
    ("wa-after-period", r"(?<![.\d])\.(?![.\d])\s*و(?=[ء-ي])"),
    ("agreement", r"موضوعات(?:\s+\S+){0,24}\s+موجه(?![ء-ي])"),
    # Narrow tells from the v3 study-plan diagrams. A warning, not a ban:
    # «أنظمة» stays when the text really is about systems, and «الشبكات العصبية» is specific.
    (
        "vague-label",
        r"انظمة\s+ذكاء\s+اصطناعي|الاساس\s+الرياضي\s+للشبكات(?!\s+العصبية)",
    ),
]
REVIEW_RULES = [(label, re.compile(pattern)) for label, pattern in REVIEW]
FOLD = str.maketrans("أإآٱکی", "ااااكي")
WORD = re.compile(r"[^\W\d_]")
# مهمًّا / مهمًا is the adjective «مهم», not the particle مهما. Shadda or tanween marks it.
MAHMA = re.compile(r"[وفل]?مهما")
ADJECTIVE_MARKS = frozenset("\u064b\u064c\u064d\u0651")


def clean_line(line):
    line = ud.normalize("NFKC", line.replace("\u200b", " ").replace("\ufeff", ""))
    # NFKC expands «…» into three periods, which would look like a sentence break.
    line = line.replace("...", "…")
    return "".join(c for c in line if c != "ـ" and ud.category(c) not in ("Mn", "Cf"))


def iter_words(raw):
    """Yield (letters_only, has_shadda_or_tanween) for each word in a raw line."""
    text = ud.normalize("NFKC", raw.replace("\u200b", " ").replace("\ufeff", ""))
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch == "ـ" or ud.category(ch) in ("Mn", "Cf") or not WORD.match(ch):
            i += 1
            continue
        letters = []
        marked = False
        while i < n:
            ch = text[i]
            if ch == "ـ":
                i += 1
                continue
            if ud.category(ch) in ("Mn", "Cf"):
                marked = marked or ch in ADJECTIVE_MARKS
                i += 1
                continue
            if WORD.match(ch):
                letters.append(ch)
                i += 1
                continue
            break
        yield "".join(letters), marked


def fold_review(cleaned):
    # Alef maqsura is folded only for review patterns so حتى/إلى match both spellings.
    # Banned-word matching keeps the historical fold and does not map ى to ي.
    return cleaned.translate(FOLD).replace("\u0649", "\u064a")


def _extend_arabic_word(text, start):
    end = start
    while end < len(text) and WORD.match(text[end]):
        end += 1
    return end


def _display(cleaned, match, rule):
    start, end = match.start(), match.end()
    if rule == "wa-after-period":
        start = cleaned.find("و", start, end + 1)
        if start < 0:
            start = match.start()
        end = _extend_arabic_word(cleaned, start)
    return cleaned[start:end].strip()


def scan(text):
    """Yield (line_number, tier, rule, matched_text) for banned and review hits."""
    prev_ends_period = False
    for n, raw in enumerate(text.splitlines(), 1):
        cleaned = clean_line(raw)
        folded = fold_review(cleaned)
        for display, marked in iter_words(raw):
            folded_word = display.translate(FOLD)
            # Keep «مهمًّا» (important). Bare «مهما» is the particle and stays banned.
            if marked and MAHMA.fullmatch(folded_word):
                continue
            for label, pattern in BANNED_RULES:
                if pattern.fullmatch(folded_word):
                    yield n, "banned", label, display
                    break
        for label, pattern in REVIEW_RULES:
            for match in pattern.finditer(folded):
                display = _display(cleaned, match, label)
                if display:
                    yield n, "review", label, display
        stripped = cleaned.lstrip()
        # A new line whose first word starts with و, right after a line ending in "."
        if (
            prev_ends_period
            and stripped.startswith("و")
            and len(stripped) > 1
            and "\u0621" <= stripped[1] <= "\u064a"
        ):
            yield n, "review", "wa-after-period", stripped[:_extend_arabic_word(stripped, 0)]
        tail = cleaned.rstrip()
        prev_ends_period = bool(re.search(r"(?<![.\d])\.$", tail))


def main(files):
    strict = "--strict" in files
    paths = [item for item in files if item != "--strict"]
    banned = False
    review = False
    for filename in paths or ["-"]:
        text = sys.stdin.read() if filename == "-" else Path(filename).read_text(encoding="utf-8")
        for n, tier, rule, matched in scan(text):
            print(f"{filename}:{n}: {tier} {rule} {matched}", file=sys.stderr)
            banned = banned or tier == "banned"
            review = review or tier == "review"
    if banned:
        return 1
    if review and strict:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
