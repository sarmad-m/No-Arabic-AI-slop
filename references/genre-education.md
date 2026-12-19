# Genre pack: lessons and explainers for Iraqi students

For lessons, worksheets, exam explanations and study guides (المتوسطة، الإعدادية، مدارس المتميزين والموهوبين، الامتحان الوزاري). Run the checker with `--profile edu-iq`.

## Shape of a lesson section

1. **A problem the student can attempt** before the rule is named, with numbers and a name from the student's world: «اشترت زينب ثلاثة أمتار من القماش بخمسة عشر ألف دينار…».
2. **The method in plain verbs**: «نقسم… ثم نضرب…». One step per sentence.
3. **The term after the work**: «هذا هو التناسب الطردي». Use the curriculum's own term, exactly as the textbook writes it.
4. **One warning tied to the exam**: the mistake that costs marks, and the habit that prevents it.
5. **Stop.** No «تذكر دائما أن…», no moral about effort.

Model: `gold-passages.md`, section 2.

## Voice

- Address the student directly and plainly: «اكتب الوحدة في أول سطر». Not «عزيزي الطالب» and not «هيا بنا نتعلم».
- Use the student's own world for examples: the market, the bus fare, the football league, the mobile data package. Iraqi dinars, Iraqi names, Iraqi places.
- Keep the curriculum's terms. If the textbook says «النسبة والتناسب», do not write «العلاقة النسبية».
- Lesson objectives at the top are allowed where the textbook genre uses them («سنتعرف في هذا الدرس على…»); the `edu-iq` profile does not flag them.

## Exam explanations

- State the answer first, then why, then why each tempting wrong answer is wrong.
- Name the trap the question sets («السؤال يعطي الطول بالمتر ويطلب المساحة بالسنتيمتر المربع»).
- Do not praise the question («سؤال ذكي»).

## Mathematics in Arabic text

- Numbers in figures inside working, in words inside narrative.
- One digit system per lesson.
- Write equations so they read correctly right to left in the surrounding text; keep each equation on its own line in HTML lessons.

## Budgets for lessons

- تخيل: only when there is no real situation to use. A real price from the market beats an imagined one.
- A question opener: at most one lesson section in five.
- A recap box at the end of a lesson is a genre device; keep it to the facts, never a motivational line.
