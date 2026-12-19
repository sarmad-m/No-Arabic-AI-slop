# Arabic No-Slop Writer

A Claude skill (also usable in Codex and ChatGPT through `agents/openai.yaml`) for writing, editing and auditing Arabic so it reads as written by a skilled human: no stock openers, calques, contrastive negation, inflated vocabulary or formula endings, and none of the second-generation habits a model falls into once it has been told to avoid those (question openers answered with لأن، تخيل scenes، إذ as glue، بدلا من، call-to-action endings).

It covers فصحى articles and explainers, lessons for Iraqi students, Iraqi legal pleadings and official letters, emails, op-eds, carousels, captions, reel scripts in فصحى and Iraqi dialect, and translation from English.

## What is inside

| Path | What it is |
|---|---|
| `SKILL.md` | The workflow: mode, intake, specifics, shape, draft, check, deliver |
| `references/slop-catalog.md` | Every tell, what it pretends to do, and the real fix |
| `references/budgets-and-openers.md` | Budgets for every recommended move; opener rotation by genre |
| `references/gold-passages.md` | Model paragraphs for twelve registers, tested by the checker |
| `references/contrast-pairs.md` | Model drafts beside human rewrites |
| `references/mentors.md`, `references/reading-list.md` | Writers to borrow moves from, and books to read next |
| `references/genre-*.md`, `references/iraqi-dialect.md` | Legal, education, social and dialect packs |
| `references/orthography-and-terms.md` | Profiles, tanween, ة/ه، punctuation, tech terms |
| `scripts/slop_lint.py`, `scripts/patterns.py` | The checker and its rules (each rule carries examples) |
| `scripts/diversity.py` | Opener and closer spread across a batch of posts |
| `tests/`, `eval/` | Unit tests, corpora, and a 40-prompt blind-review harness |

## Quick start

```bash
python3 scripts/slop_lint.py draft.txt --profile sarmad
python3 scripts/diversity.py --split week_of_posts.txt
python3 tests/test_patterns.py && python3 tests/test_corpora.py && python3 tests/test_skill_files.py
```

Profiles: `msa` (default), `sarmad`, `legal-iq`, `edu-iq`, `dialect`. See `TESTING.md` for targets and how to run a real evaluation, and `CHANGELOG.md` for what changed in 2.0.
