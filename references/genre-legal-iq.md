# Genre pack: Iraqi legal and official writing

For pleadings (عريضة الدعوى، لائحة دعوى، لائحة دفاع، لائحة تمييزية), legal letters, warnings (إنذار), contracts and official correspondence (كتاب رسمي). Run the checker with `--profile legal-iq`.

## The first rule: never invent law

Do not write an article number, a law number, a ruling number, a date of a ruling or a quotation from a law unless the user supplied it or you have the text in front of you. A pleading with one invented article is worse than a pleading with none: the judge stops trusting everything else in it. Where the legal basis is needed and not supplied, write the facts and the demand, and put one line after the text: «أضف السند القانوني (رقم المادة والقانون) بعد التحقق من النص».

The checker marks every «المادة + رقم» in this profile so each one can be verified.

## Iraqi terms, not borrowed ones

| Use (Iraq) | Not (other systems) |
|---|---|
| عريضة الدعوى | صحيفة الدعوى |
| محكمة البداءة | المحكمة الابتدائية، محكمة أول درجة |
| محكمة الاستئناف (بصفتها الأصلية أو التمييزية) | — |
| محكمة التمييز الاتحادية | محكمة النقض |
| محكمة الأحوال الشخصية، محكمة العمل، محكمة التحقيق | الدائرة المدنية، الدائرة التجارية |
| إنذار عدلي (عن طريق الكاتب العدل) | — |

If the user uses another term, follow the user: they know the court.

## The shape of a pleading

1. **Heading block**, each item on its own line: إلى / [المحكمة] · المدعي / [الاسم، ووكيله] · المدعى عليه / [الاسم، ومن يمثله] · الموضوع / [سطر واحد].
2. **Facts in date order**, one fact per sentence, each tied to an attached document where there is one («بموجب العقد المرفق»).
3. **The legal basis**, only if supplied or verified.
4. **The demand**: «لذا نطلب دعوة المدعى عليه للمرافعة والحكم بـ…» with the exact amount or act, then «وتحميله الرسوم والمصاريف وأتعاب المحاماة».
5. **Close**: «مع الاحترام» or the firm's usual formula, the lawyer's name and signature.

A model is in `gold-passages.md`, section 3.

## Formulae that stay

وعليه · حيث إن · وحيث إن · ولدى التدقيق والمداولة (in judgments) · نلتمس · مع الاحترام · تحية طيبة (in letters) · م / (الموضوع) · للتفضل بالاطلاع · مع التقدير. Use each in its usual place, once, with no decoration.

## What is slop in legal text

- Adjective stacks where the facts already speak: «ظلما وعدوانا وتعسفا وبدون وجه حق».
- Several formulae of deference in a row: «نلتمس من عدالة محكمتكم الموقرة أن تتكرم مشكورة…». One is the genre.
- Marketing language: «موكلنا العزيز»، «نسعى دائما إلى تحقيق العدالة».
- Unnamed authority: «استقر الفقه والقضاء على» with no ruling named.
- Summaries of what the court already read.

## Official letters (كتاب رسمي)

The Iraqi format is fixed and the reader expects it: the issuing body, العدد and التاريخ, «إلى /», «م /» with a one-line subject, «تحية طيبة», the request in the first sentence of the body with every detail the reader needs to say yes, what the sender will do, «مع التقدير», the signature. Nothing ornamental between the formulae. Model: `gold-passages.md`, section 4.

## Improve this pack

Add five anonymised pleadings from the user's own practice and two published decisions of محكمة التمييز الاتحادية as further gold passages. Real documents teach this register better than any rule here.
