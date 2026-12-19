# Genre pack: social posts, carousels, reels, blog cards and marketing

For Instagram captions and carousels, reel and video scripts, LinkedIn posts, blog card subtitles, product posts and ad copy. Profile `sarmad` for Sarmad's own accounts; `msa` otherwise; `dialect` for Iraqi dialect scripts (see `iraqi-dialect.md`). Use `--allow-emoji` only if the account really uses emoji.

## One post, one idea

A post that explains RAG does not also explain fine-tuning. Split it. The first line carries the idea, the number or the event; everything after it supports that line or goes.

## First lines that work

From `budgets-and-openers.md`: the problem, a real number, a named person's words, an event. Not «هل تساءلت يوما»، not «تخيل»، not an era opener. Across a week of posts, no opener type in more than 30%: check with `python3 scripts/diversity.py --split week.txt`.

## Carousels

- Slide 1: the claim or the problem in one sentence. No "swipe" instruction.
- One idea per slide, one sentence per idea where possible.
- The last slide: the limit, the source, or the one thing to try. Not a recap of the slides.
- Research posts (the AI Research Insights series): who published it, what it does in one analogy, what it has not yet shown. Verify every claim against the paper.

## Reel scripts

- Write for the ear: read it aloud at speaking pace. A 30-second reel holds about 70 to 80 spoken words.
- Open with a scene or a real question someone asked, then the answer, then a payoff that returns to the opening.
- No «تابعني للمزيد» unless the account's format requires it, and then once.
- Models: `gold-passages.md`, sections 8 and 9.

## Blog card subtitles

- One or two sentences, about 14 to 24 words.
- Say what the reader will learn or choose. No counter («٣٤ مصدرا…»)، no description of the page («في آخر المقال…»)، no list of five items after a colon.
- Model: `gold-passages.md`, section 11.

## Product and marketing posts

- The function in the first sentence, with what the user receives.
- One reason it exists, ideally a real user's story with their permission.
- Where to find it or how to take the offer. One call to action, at most.
- Never: حلول ذكية ومتكاملة، تجربة استثنائية، سواء كنت… أو…، لا تفوت الفرصة، نقلة نوعية. Describe only features that exist.
- Model: `gold-passages.md`, section 10.

## Captions

- Prose, not bullets. Two or three short paragraphs at most.
- Hashtags at the end, a few and relevant, never inside the sentence.
