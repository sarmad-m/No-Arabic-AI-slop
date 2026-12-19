# Iraqi dialect mode

These rules apply when the text itself is in Iraqi dialect: reel and video scripts, Instagram captions, podcast copy, ad copy aimed at Iraqi merchants and parents, WhatsApp and DM outreach.

They do **not** apply to standard Arabic press statements, bylined articles, investor material, lessons, letters, or anything in English. Applying the punctuation rule below to an op-ed would destroy it. When in doubt about the channel, ask which register the user wants.

Dialect varies across Baghdad, the south, Mosul and Anbar. Follow the user's own usage when they give it. If you are unsure of a word, use the plainest form the user has used, or ask. The user's ear decides.

## 1. Lexical floor

Use the Iraqi word, never the standard equivalent:

| Standard | Iraqi |
|---|---|
| تقدر | تكدر |
| جالس | كاعد |
| تقول | تكول |
| ماذا | شنو |
| لا يوجد | ماكو |
| يوجد | اكو |
| تمسك | تلزم |
| كيف | شلون |
| أين | وين |
| لماذا | ليش |
| كم | شكد |
| الآن | هسه |
| كثيرا | هواية |

This list is the **floor, not the ceiling**. Swapping ten words while keeping standard Arabic sentence structure produces something worse than either register: text that reads as translated rather than spoken. Verb forms, word order, negation and question particles all have to be dialect too. Read it aloud in the dialect. If it does not sound like speech, the substitutions did not fix it.

Keep the spelling convention the user uses (ك for the sound written گ elsewhere, as in تكول، تكدر, unless the user writes گ).

## 1b. Other dialects leaking in

Models trained mostly on Egyptian, Gulf and Levantine text slip their forms into "Iraqi" output. The checker flags these in the `dialect` profile:

| Not Iraqi | Iraqi |
|---|---|
| ازاي | شلون |
| كده | هيج |
| عشان | علمود، حتى |
| ليه | ليش |
| وايد | هواية |
| الحين | هسه |
| زي | مثل |
| بدي | اريد |
| مش | مو |

Mosul and some western speech use forms (ايش، اش) that sound foreign in Baghdad. Follow the user's region when they give it.

## 2. Punctuation

None, except the question mark.

No commas, full stops, exclamation marks, ellipses, quotation marks, brackets or emoji. No diacritics at all.

## 3. Line breaks carry the structure

Where a comma or a full stop would have gone, break the line. One thought per line.

This is the rule most easily overdone. Breaking every three or four words produces the fragmented influencer look, which is itself a recognised tell and reads as performance. Lines should vary the way sentences do: some run long and hold a full clause, some are two words. At most two consecutive lines under five words.

## 4. Slop in dialect

The same tells exist in dialect, in dialect clothes:
- the contrastive reveal (مو X ... بس Y) used as a hook in every reel
- the fake-suspense hook (شنو تتوقع صار؟ ...) with no payoff
- an announced-honesty line (بصراحة، وبكل صراحة) with nothing candid after it
- stacking three parallel lines for rhythm
- an inspirational last line that restates the point

Fix them the same way: do the work the phrase was faking, with a specific fact, an example from the user's world, a number, a named place.

## 5. Check

```
python3 scripts/slop_lint.py script.txt --profile dialect
```

In the dialect profile the checker flags punctuation, diacritics, emoji, standard-Arabic words from the table above, Egyptian and Gulf forms, runs of very short lines, and lines of uniform length, together with the general tells. A model script in both registers is in `gold-passages.md`, sections 8 and 9. It cannot judge whether the dialect sounds natural. Read the text aloud, and tell the user if you are unsure of a word.
