# Testing the skill

## 1. Run the tests

```bash
python3 tests/test_patterns.py      # every rule catches its examples and spares correct Arabic
python3 tests/test_corpora.py       # recall, false flags, gold passages
python3 tests/test_skill_files.py   # the skill's own files follow its rules; links resolve
# or, with pytest installed:
python3 -m pytest -q tests/
```

## 2. Targets (definition of done)

| Test | Target | Status on 19 December 2026 |
|---|---|---|
| Recall on model-style text (`tests/corpora/must_flag.txt`, 30 pieces) | at least 80% rated notable or heavy | 30 of 30 |
| Held-out recall: the 7 Arabic slop inputs in the previous version's `tests/eval/*.input.txt` (not written for this checker) | at least 80% | 7 of 7 rated heavy |
| False flags on correct فصحى (`tests/corpora/must_not_flag_sentences.txt`, 80 sentences) | at most 5% | 0 of 80 |
| Good paragraphs and gold passages rated clean or light | all | 20 of 20 |
| Review benchmark: 20 lines of typical model Arabic | 15+ findings | 38 findings, heavy |
| Review benchmark: 10 correct sentences the old checker banned | at most 1 finding | 0, clean |
| Skill files: no diacritics, no broken links | 0 | 0 |
| Blind preference, with-skill vs without, 40 prompts | at least 30 of 40 | not yet run: needs two human raters (section 4) |
| Opener diversity: no type in more than 3 of 10 captions | pass | not yet run on generated outputs (section 4) |

**Read the corpus numbers with care.** The must-flag and must-not-flag corpora were written by the same author as the checker, so they show the checker does what it was designed to do, not that it generalises. The held-out row is the only independent evidence so far. Extend both corpora with real outputs (section 3) before trusting the numbers.

## 3. Grow the corpora

- **must-flag**: paste real outputs from ChatGPT, Gemini, Claude and others, produced with no style guidance, into `tests/corpora/must_flag.txt`, separated by lines of `---`. Add `@profile legal-iq` (or another profile) on the first line of a piece when needed. Aim for 100.
- **must-not-flag**: add correct sentences from your own writing and from public-domain books to `must_not_flag_sentences.txt`, one per line. Every time the checker flags a correct sentence, add that sentence here and fix the rule.
- **rules**: add a rule in `scripts/patterns.py` with `flag` and `ok` examples; `test_patterns.py` checks both.

## 4. Real evaluation with generated outputs

1. Generate one output per prompt in `eval/prompts.tsv` with the skill, into `eval/runs/with-skill/<id>.txt`, and one without it, into `eval/runs/without-skill/<id>.txt`. Use the same model for both. Do not edit the outputs.
2. Run `python3 eval/score_outputs.py eval/runs/with-skill eval/runs/without-skill`. It writes `eval/report.md` (checker scores and opener diversity per run) and `eval/blind_review.csv` (pairs in random order).
3. Two native editors fill `blind_review.csv` without reading the `_key` column: which text is better, and which lines read as machine-made.
4. Count preferences from the key. Target: the skill output preferred in at least 30 of 40 pairs, and at most one machine-made line per piece on average.

Never write the "with skill" outputs by hand. The previous version's evaluation did that, so its 0 / 0 scores proved only that the author avoided the checker's word list.

## 5. Check any text

```bash
python3 scripts/slop_lint.py my_text.txt --profile sarmad
python3 scripts/slop_lint.py my_text.txt --json
echo "النص هنا" | python3 scripts/slop_lint.py -
python3 scripts/diversity.py --split week_of_posts.txt
```
