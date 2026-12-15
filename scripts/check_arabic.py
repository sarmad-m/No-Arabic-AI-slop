"""Check authored Arabic text on stdin or in UTF-8 text files. Exit 1 on a match."""
import re
import sys
import unicodedata as ud
from pathlib import Path

# Match whole words: a substring search would flag ordinary professional terms.
SUFFIX = r"(?:ه|ها|هما|هم|هن|ك|كما|كم|كن|ي|نا)"
PATTERNS = {
    "particle": r"[وف]?(?:[بكل]?ما|مما|عما|ماذا)",
    "emphasis": rf"[وف]?[بكل]?(?:نفس|انفس|وحد|مفرد|ذات){SUFFIX}",
    "case-pronoun": rf"[وف]?[بكل]?دعوا{SUFFIX}",
    "request": r"[وف]?(?:طلبت|طلبتمو|طلبتو|طلبنا)(?:ه|ها|هما|هم|هن)",
    "colloquial-intro": r"[وف]?(?:جينا|اجينا|جئنا)(?:ك|كم|لك|لكم)?",
}
RULES = [(label, re.compile(pattern)) for label, pattern in PATTERNS.items()]
FOLD = str.maketrans("أإآٱکی", "ااااكي")


def scan(text):
    for n, line in enumerate(text.splitlines(), 1):
        line = ud.normalize("NFKC", line.replace("\u200b", " ")).translate(FOLD)
        clean = "".join(c for c in line if c != "ـ" and ud.category(c) not in ("Mn", "Cf"))
        for word in re.findall(r"[^\W\d_]+", clean):
            for label, pattern in RULES:
                if pattern.fullmatch(word):
                    yield n, label


def main(files):
    found = False
    for filename in files or ["-"]:
        text = sys.stdin.read() if filename == "-" else Path(filename).read_text(encoding="utf-8")
        for n, label in scan(text):
            print(f"{filename}:{n}: {label}", file=sys.stderr)
            found = True
    return int(found)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
