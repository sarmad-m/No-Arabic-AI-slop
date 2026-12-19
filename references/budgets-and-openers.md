# Budgets and openers

A rule that says "write it this way" with no limit becomes the next template. Every recommended move in this skill has a budget, and openers rotate by genre. The checker enforces the single-piece budgets; `scripts/diversity.py` enforces the batch ones.

## Budgets

| Move | Single piece | Across a batch | Checker id |
|---|---|---|---|
| Question opener | allowed | 1 piece in 5 (20%), never two in a row | `question-opener`, diversity |
| Question answered at once with لأن | 0 | 0 | `answered-question` |
| تخيل / لنفترض / تصور | 1, only when there is no real case | 1 piece in 5 | `imagine` |
| إذ | 1 per 150 words | — | `idh-glue` |
| بدلا من / عوضا عن | 1 | 1 piece in 3 | `badalan` |
| «يظن كثيرون أن… لكن» | 0 unless the holder is named | — | `unnamed-authority` |
| «هذه العملية تسمى X» | 1 | vary how the term arrives | `term-reveal` |
| Imperative closer (جرب، ابدأ) | only where the genre asks for action | 1 piece in 3 | `cta-closer` |
| Contrastive negation | 0 under 300 words, 1 above | — | `contrastive-negation` |
| Deliberate triple | 1 | — | `tricolon` |
| وبالتالي | 0 | — | `wabittali` |
| Dash as pivot | 1 | — | `dash-pivot` |
| Hedges (قد، ربما، يمكن أن) | 3.5 per 100 words | — | `hedges` |

## Opener types

| Type | Example | Notes |
|---|---|---|
| Event | «رفضت محكمة بداءة الكرخ الدعوى في جلستها الأولى.» | strongest default for news, cases, stories |
| Number | «نزل زمن التحميل من ست ثوان إلى ثانيتين.» | only a real, sourced number |
| A named person's words | «قالت لي طالبة في الثالث المتوسط: لماذا نحفظ القانون؟» | the person must be real or clearly an example |
| The problem | «يجيب النموذج عن مستندات لم يقرأها، فيخترع.» | best for explainers and product posts |
| Scene from the user's material | «كان الموكل يحمل ملفه بكلتا يديه.» | from the brief, never invented as fact |
| Definition | «الضبط الدقيق تدريب إضافي على أمثلة من مهمة واحدة.» | lessons, glossaries |
| Claim | «أغلب أخطاء الطلاب في النسبة أخطاء وحدات.» | op-eds, arguments; defend it next |
| Question | «لماذا يتغير ناتج القسمة إذا غيرنا الوحدة؟» | the reader must really ask it; answer later, not in the next clause |
| Imagine | «تخيل قاعة فيها مئة طالب…» | last resort |

## Rotation by genre

| Genre | First choices | Avoid as default |
|---|---|---|
| Instagram caption, carousel slide 1 | problem, number, event | question, imagine |
| Reel script | scene, a named person's words, problem | question («هل تساءلت»), imagine |
| Lesson, explainer | problem, definition, a student's question quoted | تخيل, «عزيزي الطالب» |
| Blog card subtitle | what the reader will be able to do | counter («٣٤ مصدرا»), signpost |
| Article intro | event, number, claim | era opener, question |
| Op-ed | claim, event | question, quotation of a famous person |
| Professional email | the request or the answer | thanks paragraph |
| Official letter | the formula, then the request | anything else first |
| Legal pleading | the heading block, then the facts in order | rhetoric of any kind |
| Product or marketing post | the function in one sentence, or a user's real result | sweep («سواء كنت…»), hype |

## Closers

| Type | When |
|---|---|
| Last fact or sharpest sentence | default |
| Next concrete step with a date or name | emails, plans, letters |
| One call to action | marketing posts only, one per post |
| A question | only if the reader should answer it (a comment prompt), not as a flourish |
| Recap, moral, hope | never |

## Batch check

```
python3 scripts/diversity.py --split week.txt
```

On the old skill's own eight evaluation outputs it reports four question openers and two تخيل scenes, both over the limit: that is the second-generation template this file exists to break.
