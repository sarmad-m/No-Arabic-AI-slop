# Changelog

## 2.0.0 — 19 December 2026

Merged `no-arabic-ai-slop` (this repository) and `arabic-no-slop-writer` (the Claude account skill) into one skill, `arabic-no-slop-writer`.

### Removed (they punished correct Arabic)
- Bans on صار، جئنا، طلبته، دعواه / دعواك، باستخدام، يتناول، سر.
- Blanket bans on نفسه، وحده، ذاته (these flagged «في الوقت نفسه» and «الله وحده»).
- The rule against starting a sentence with و after a full stop.
- The recommendation of «وبالتالي» and of the bare «يظن كثيرون… لكن» frame.
- Tanween as an error for everyone: now only in the `sarmad` profile.

### Added
- Workflow with draft, edit and audit modes; intake; specifics inventory; five read-through passes.
- Second-generation slop: budgets for question openers, تخيل، إذ، بدلا من، term reveals and call-to-action closers (`references/budgets-and-openers.md`), opener rotation by genre, and `scripts/diversity.py` for batches.
- Gold passages for twelve registers, each checked by the tests; fourteen contrast pairs.
- Genre packs: Iraqi legal and official writing, lessons, social and marketing.
- Profiles: `msa`, `sarmad`, `legal-iq`, `edu-iq`, `dialect`.
- New mentors from Sarmad's books (Mustafa Mahmoud, al-Shugairi, al-Ahmadi) and from the reading list (Yahya Haqqi, Fuad Zakariyya, Mustafa Jawad); `references/reading-list.md`.
- Checker rebuilt on the account skill's linter: one pattern file with examples per rule, normalisation and clitic handling, sentence-start and position rules, مصدر density, missing-specifics check, Iraqi legal terms, article-number marking, Egyptian and Gulf forms in Iraqi dialect.
- Tests: per-rule examples, recall and false-flag corpora, skill-file hygiene, and a 40-prompt evaluation harness for blind human review.

### Fixed
- The checker missed most of the patterns its own reference listed (بشكل + صفة، تجدر الإشارة، في الختام، من خلال، تسليط الضوء…).
- `mixed-list` fired on any word starting with و after a comma.
- Two references pointed at sections that no longer existed.
- The largest reference file broke the skill's own orthography rules 71 times.
