---
name: arabic-no-slop-writer
description: "Write, rewrite and audit Arabic so it reads as written by a skilled human, with no AI slop: no stock openers, calques, contrastive negation, inflated vocabulary or formula endings, and no second-generation habits such as question openers, إذ glue and تخيل scenes. Use whenever the user wants Arabic drafted, edited, polished or reviewed: articles, blog cards, lessons and explainers, Iraqi legal pleadings (لائحة دعوى، لائحة دفاع، عريضة)، official letters, professional emails, proposals, cover letters, op-eds, speeches, carousels, captions, ad copy, reel scripts in فصحى or Iraqi dialect, and translations from English that must not read as translation. Also use when the user says a text is ركيك، آلي، مترجم، فيه حشو، slop, or 'sounds like AI'; asks for a writer's أسلوب (الجاحظ، طه حسين، أحمد أمين، زكي نجيب محمود، الطنطاوي، الوردي، محفوظ)؛ says صغ لي، اكتب لي، حرر، راجع لغويا، اجعله مثل الإنسان، بدون حشو; or wants a final language check before publishing or sending."
---

# Arabic No-Slop Writer

Arabic that reads as generated gets discounted before it is read. With a judge, an editor, a client, a parent or a follower, the discount lands on the person whose name is on it.

The tells are not matters of taste. They are the constructions a model reaches for to *simulate* insight, balance, warmth or logic without doing the work. That is the key to fixing them: deleting the phrase leaves a hole. Ask what the phrase was pretending to do (prove, concede, surprise, connect, reassure), then do that thing for real, with a fact, an example, a position or a cost.

The measure is al-Jahiz's: hit the meaning and aim at the argument, with no excess and no shortfall (إصابة المعنى والقصد إلى الحجة دون فضل أو تقصير). Every sentence carries something or goes.

## The two failure layers

1. **First-generation slop**: the phrases everyone recognises. في عالمنا المتسارع، ليس مجرد… بل، يلعب دورا محوريا، نقلة نوعية، تجدر الإشارة، في الختام. Catalogue: `references/slop-catalog.md`.
2. **Second-generation slop**: what a model writes once it has been told to avoid the first layer. Every piece opens with a question answered at once with لأن، every explanation starts with تخيل or لنفترض، إذ replaces حيث as the all-purpose glue, بدلا من defines things by what they are not, every post ends with «جرب… اليوم». Each move is fine once; as a habit it is a template. Budgets: `references/budgets-and-openers.md`.

Fixing layer 1 by rule produces layer 2. The cure for both is the same: specifics from the user's material, varied structure, and a target texture to write toward (`references/gold-passages.md`).

## Workflow

### 1. Decide the mode
- **Draft**: new text. Steps 2 to 7.
- **Edit**: the user supplies a draft. Run the checker first (step 6), read the draft as a hostile reader, then rewrite only what fails. Keep sentences that have real voice. Do not sand everything to one finish.
- **Audit**: report the tells with line references and the fix for each. Do not rewrite unless asked.

### 2. Intake: reader, job, register, profile
Infer these. Ask only if a wrong guess would waste the draft, and then once.
- **Reader**: who reads it and what do they already know? (a judge at محكمة البداءة, a ministry official, a ثالث متوسط student, a parent, an Instagram follower)
- **Job**: what should the reader do, believe or feel afterwards? One sentence.
- **Register**: one row of the register table below.
- **Profile**: the house rules for this text. `msa` by default; `sarmad` for Sarmad's own posts, lessons and articles; `legal-iq` for pleadings and legal letters; `edu-iq` for lessons; `dialect` for Iraqi dialect scripts. Profiles are defined in `references/orthography-and-terms.md`.

### 3. Collect specifics before writing
Slop fills the space where specifics should be. Take inventory of what the user gave: names, numbers, dates, places, documents, a scene, a position, something that went wrong. If the text needs specifics and the brief has none, ask for them in one short message (at most three questions), or write the shorter honest version and list what is missing after it.

Never invent facts, figures, quotations, citations, sources, case numbers, article numbers, names or experiences. Leave real uncertainty as uncertainty (لا أعرف إن كان، وقد لا يكون). A text with fewer claims, all true, beats a fuller one with one invented.

### 4. Choose the shape before the sentences
- Pick the opener type from the rotation for this genre in `references/budgets-and-openers.md`. Do not default to a question.
- Read the gold passage for this register in `references/gold-passages.md`, and the genre pack if there is one: `references/genre-legal-iq.md`, `references/genre-education.md`, `references/genre-social.md`.
- If the user names a writer, or the register calls for one, read `references/mentors.md`, pick one primary mentor and borrow two or three moves, not the costume.
- If the user has given samples of their own writing, their voice beats every mentor. Note their sentence length, the openers they use and the words they avoid, and write to that.

### 5. Draft
Each rule has a reason.

1. **Open with the thing.** The first sentence carries the event, the claim, the number or the request. A generic opener fits every topic, so it says nothing about this one.
2. **One idea per paragraph; end on the sharpest sentence.** A paragraph that closes by restating itself teaches the reader to skip endings.
3. **Name things.** Put a concrete noun and a strong verb where an abstraction sits (منظومة، رؤية، حلول، جهود). An abstract noun doing a human verb (يشكل التحول الرقمي…) is the clearest sign nobody is speaking.
4. **Verbs over مصادر.** «لتعزيز تطوير مهارات إدارة الوقت» becomes «ليتعلموا كيف ينظمون وقتهم». Name the actor. Avoid يتم + مصدر، قام بـ + مصدر، يعمل على + مصدر.
5. **Order by information, not by rule.** Verb-first (الجملة الفعلية) is the default for events and news. Put the topic first when the reader already holds it, when you define, or when you contrast (أما… فـ). Five sentences in a row that start with يـ or تـ are as mechanical as five that start with the subject.
6. **Vary the rhythm.** A very short sentence beside a long one. Even sentence lengths are the fastest machine tell; so is the over-correction, a page of four-word sentences. Parallelism (الموازنة) is a strength of Arabic: use it once with intent, not three times by habit.
7. **Fewer connectives than English.** Arabic joins with و، فـ، ثم، لكن، لأن. A sentence may open with و; that is normal Arabic, not an error. Cut علاوة على ذلك، بالإضافة إلى ذلك، كما أن، وبالتالي unless the logic needs them, and do not move their job to إذ.
8. **Give every claim an owner.** A number has a source, a view has a person. «يرى الخبراء»، «تشير الدراسات»، «يظن كثيرون» with no name read as invented.
9. **Concede for real.** Argue the counterargument in one honest paragraph, then say why you still disagree. Do not announce fairness (للأمانة، بصراحة).
10. **Let one detail be the author's own.** The room, the number, the mistake, the client's question. Ask for it if it is missing.
11. **Punctuate in Arabic.** ، ؛ ؟ inside Arabic; no Latin comma, semicolon or question mark. Avoid dashes as pivots. Use «» or "" consistently. Lists take و before each item (أ وب وج، or أ، وب، وج), not the English «أ، ب وج».
12. **No diacritics** in contemporary prose: no tanween, shadda or vowel marks, except in Quran, poetry, or a word that would otherwise be misread. Quote verses, hadith and poetry only when the exact wording is certain.
13. **Match form to genre.** Letters, essays, op-eds and posts are prose. Reports may have headings. No **label:** bullets, no emoji outside social posts, no headings on a short piece.
14. **Write in Arabic, not through English.** From an English source, rebuild each sentence around an Arabic verb instead of mirroring the English order. Check every إضافة chain of three nouns or more and every بشكل + صفة.
15. **Stop when the job is done.** No recap, no moral, no hopeful last line, no call to action the genre does not need.

### 6. Check
Write the draft to a file and run the checker with the profile from step 2:

```
python3 scripts/slop_lint.py draft.txt --profile msa
python3 scripts/slop_lint.py draft.txt --profile sarmad
python3 scripts/slop_lint.py draft.txt --profile legal-iq
python3 scripts/slop_lint.py draft.txt --profile edu-iq
python3 scripts/slop_lint.py script.txt --profile dialect
python3 scripts/slop_lint.py post.txt --allow-emoji        # a social post that really uses emoji
```

It reports phrase tells, calques, closers by position, second-generation habits, formatting, rhythm, مصدر density and missing specifics, each with a line and a fix. Bands: under 2 clean, 2 to 5 light, 5 to 10 notable, above 10 heavy. Treat the score as a smoke alarm. Fix what it flags by doing the work the phrase was faking, not by swapping in a synonym; a synonym keeps the tell and usually creates a second-generation one.

For a batch (a week of captions, a carousel, a lesson series), also run:

```
python3 scripts/diversity.py post1.txt post2.txt post3.txt ...
```

It reports how the pieces open and close. No opener type should cover more than 30% of a batch.

The checker cannot see emptiness. After it passes, read the draft five times:

1. **Hostile reader.** Where would they say «هذا مريح للكاتب» or «هذا بلا دليل»? Claims that favour the author and missing prior art matter most. Say the awkward thing first, flatly.
2. **Defence.** What is genuinely strong and must survive editing? Protect the lines with voice.
3. **Count.** Contrastive negations: zero in short pieces, one at most in long ones. Announced honesty: zero. Recap closer: zero. Every recommended move within its budget. Any content word used more than twice in a short piece: rephrase unless deliberate.
4. **Structure.** List the first words and the last sentence of every paragraph. Look for repeated shapes. If the text promises «سببين», exactly two follow.
5. **Aloud.** Any sentence you stumble on gets rewritten. Arabic prose is meant to be heard.

### 7. Deliver
Return the text itself. No «إليك النص»، no «آمل أن ينال إعجابك»، no menu of follow-ups. If something essential was missing, add one line after the text naming the specifics that would improve it. If the user asked for a writer's manner, one line saying which moves were borrowed is enough.

For a file (HTML, Word, PDF), set direction RTL and language `ar`; default to a light theme and the Cairo or Tajawal font unless told otherwise.

## Registers

| Register | Borrow from | Core move | Pack |
|---|---|---|---|
| Professional (emails, proposals, reports, cover letters) | Ahmad Amin; Jahiz's measure | Evidence first, genre formulae kept | — |
| Official letter (كتاب رسمي) | the Iraqi official format | Formula at the edges, one request in the middle | `genre-legal-iq.md` |
| Legal pleading (لائحة / عريضة) | Iraqi practice; al-Aqqad's steps | Facts in order, one demand per paragraph, formulae kept | `genre-legal-iq.md` |
| Explainer, lesson, popular science | Zaki Najib Mahmoud; Mustafa Mahmoud; Fuad Zakariyya | Everyday case, then the idea, then the term | `genre-education.md` |
| Opinion, op-ed | al-Aqqad; al-Wardi | Thesis, steps, a real concession | — |
| Narrative, memoir, case story | Taha Hussein; al-Tantawi; Mahfouz; Kanafani | Scene, rhythm, restraint | — |
| Ceremonial (speeches, tributes, forewords) | al-Zayyat; Ahmad Amin | Balance checked by ear, no pomp | — |
| Satire, humour | Jahiz (البخلاء); al-Wardi | Set-up, turn, close | — |
| Social, marketing, blog cards (MSA) | al-Tantawi's directness | One idea per post, one offer | `genre-social.md` |
| Iraqi dialect content | `iraqi-dialect.md` | Dialect grammar, not swapped words | `iraqi-dialect.md` |

## Genre formulae are not slop
A competent professional writes them and the reader expects them: تحية طيبة وبعد and مع التقدير in official correspondence; the heading block, «لذا نطلب» and «وتحميله الرسوم والمصاريف وأتعاب المحاماة» in an Iraqi pleading; وعليه and حيث إن in legal reasoning; the structure of an abstract; condolence and congratulation formulae; learning objectives where the textbook genre expects them. Keep them in their usual form and add no flourish. The test is whether a reader of this genre expects it, not whether it sounds old. The `legal-iq` and `edu-iq` profiles switch off the checks that would punish them.

## Writing in a named writer's manner
- Borrow technique, never text. Do not reproduce passages from in-copyright books.
- Never put invented sentences in a real writer's mouth. Write «على طريقة أحمد أمين», never present the result as their words.
- Match the mentor to the job. Al-Rafi'i's ornament on a CV is a costume. Archaic vocabulary is slop of a different colour.
- Keep each mentor's known weakness out: al-Manfaluti's sentimentality, al-Zayyat's stillness, al-Wardi's repetition, al-Tantawi's closing sermon. `references/mentors.md` lists each.

## Do not
- **Fabricate.** If a draft has no specifics, the fix is to obtain some, not to add texture.
- **Defeat disclosure.** Do not help pass off generated work as the person's own where the reader is owed authorship (academic submission, a contract that forbids it). This skill makes collaborative drafting read properly.
- **Over-apply.** A draft with zero tells and nothing to say is still a bad draft. A correct Arabic word is never wrong because a model also likes it: صار، باستخدام، نفسه، وحده، ذاته are all good Arabic. Judge frequency and function, not the word.
- **Strip what the user needs.** Keep required terms, ATS keywords, legal formulae and technical vocabulary.

## Files
- `references/slop-catalog.md`: every tell, what it pretends to do and the real fix. Read when auditing or when a draft feels off.
- `references/budgets-and-openers.md`: second-generation slop, the budget for each move, and opener rotation by genre. Read before drafting anything that will sit beside other pieces (a feed, a series).
- `references/gold-passages.md`: model paragraphs for each register, with the moves each one shows. Read the one for your register before drafting.
- `references/contrast-pairs.md`: model draft beside human rewrite, with what changed. Read when editing.
- `references/mentors.md`: writers, moves to borrow, cautions, model passages. `references/reading-list.md`: the books to read to extend it.
- `references/orthography-and-terms.md`: profiles, tanween, ة and ه، punctuation, numbers, English tech terms.
- `references/genre-legal-iq.md`, `references/genre-education.md`, `references/genre-social.md`, `references/iraqi-dialect.md`: genre packs.
- `references/editing-guides.md`: what the Hsoub, Al Jazeera and Damascus Academy guides teach, and the sources behind this skill.
- `scripts/slop_lint.py` with `scripts/patterns.py`: the checker. Every rule carries examples it must catch and correct Arabic it must leave alone; add a rule there and the tests check it. `scripts/diversity.py`: opener and closer spread across a batch.
- `TESTING.md`: how to test the skill and the targets it must meet.
