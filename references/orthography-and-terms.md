# Orthography, punctuation, terms and profiles

## Profiles

Pick one in intake and pass it to the checker with `--profile`.

| Profile | For | What changes |
|---|---|---|
| `msa` | any modern standard Arabic text | the default rules |
| `sarmad` | Sarmad's own posts, lessons, articles and cards | tanween is an error; standard tech names stay in English; «بالكود» and Arabised names (بايثون) are flagged |
| `legal-iq` | Iraqi pleadings, legal letters, contracts | وعليه and حيث إن are allowed as formulae; non-Iraqi legal terms are flagged; every article number is marked for verification |
| `edu-iq` | Iraqi lessons and worksheets | lesson signposts the textbook genre expects are allowed («سنتعرف في هذا الدرس على») |
| `dialect` | Iraqi dialect reels, captions, WhatsApp | punctuation, MSA leakage and Egyptian or Gulf forms are flagged |

## Diacritics and tanween

- Contemporary prose carries no diacritics: no tanween, shadda or vowel marks.
- Exceptions: Quran, poetry, and a word that the context does not disambiguate (يُدرَّب النموذج beside يدرّب المهندس).
- Profile `sarmad`: tanween is an error even where other writers keep it. Write مجانا، عمليا، غالبا، مباشرة، أولا، نموذجا لغويا.
- Never vocalise some words and not others in the same paragraph.

## ة and ه

A noun ending in ة takes ت before a pronoun: خطة → خطته، فكرة → فكرته، نتيجة → نتيجته. The pronoun is always ه: مصدره، هدفه. The checker catches the common typos (خطتة، هدفة).

Also check ى and ي (إلى، على، مستوى، محتوى; في، التي، عملي), and همزة القطع والوصل (إلى، أن، إعداد; استخدام، اختيار، اسم).

## Punctuation

- Inside Arabic: ، ؛ ؟. Never the Latin , ; ? between Arabic words.
- Attach the mark to the word before it and leave a space after it. Attach و to the next word: «الكتب والدورات».
- A sentence may begin with و after a full stop. That is normal Arabic (الواو الاستئنافية) and every writer in `mentors.md` does it.
- Lists: «كتب ودورات ومدونات» or «الكتب، والدورات، والمدونات». Not the English «كتب، دورات ومدونات».
- Dashes are not pivots; use ، : . or parentheses.
- No ellipses as a tic. Quotation marks «» or "" consistently in one piece.

## Numbers

Use one digit system per piece. Follow the user's habit; if unsure, Western digits (0123) for business and technical text, Arabic-Indic (٠١٢٣) when the user writes that way. Write small numbers in words in narrative prose, figures in data.

## Technical terms

- Profile `sarmad`: keep the standard name in English where the technical reader uses it daily: Python، PyTorch، TensorFlow، LLM، LLMs، RAG، Fine-tuning، Transformers، API.
- Do not transliterate (بايثون، باي تورش، ترانسفورمرز). Do not write «بالكود»: برمجيا، بكتابة الشيفرة، من الصفر, or cut.
- Prefer LLM or «نماذج اللغة الكبيرة» to the stiff repeated «النماذج اللغوية» where it reads as translation.
- Choose one Arabic equivalent per concept (الاستدلال for reasoning، الوكلاء for agents) and keep it from the first line to the last. Give the English term once in brackets at first use when the reader needs it.
- For a beginner audience, define each term in one sentence with an example the first time it appears.

## Register hygiene

- No dialect words inside فصحى by accident. Dialect content follows `iraqi-dialect.md` throughout.
- صار، بات، أصبح are all فصحى. Choose by sound and meaning, not by a ban.
