#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
slop_lint.py - find the mechanical tells of generated Arabic prose.

Usage
  python3 scripts/slop_lint.py draft.txt                      # neutral MSA
  python3 scripts/slop_lint.py draft.txt --profile sarmad     # house style: no tanween, English tech terms
  python3 scripts/slop_lint.py draft.txt --profile legal-iq   # Iraqi legal drafting
  python3 scripts/slop_lint.py draft.txt --profile edu-iq     # Iraqi lessons
  python3 scripts/slop_lint.py script.txt --profile dialect   # Iraqi dialect social text
  cat draft.txt | python3 scripts/slop_lint.py -              # stdin
  python3 scripts/slop_lint.py draft.txt --json               # machine-readable
  python3 scripts/slop_lint.py draft.txt --max-score 3        # exit 1 above this score

It finds stock phrases, calques, rhetorical frames, closers by position, second-generation habits
(question openers, إذ glue, بدلا من, تخيل), formatting, rhythm, مصدر density and missing specifics.
It cannot judge whether the text has anything to say. A clean score is a smoke alarm that stayed
quiet, not a proof of quality.
"""
import argparse
import json
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import patterns as SP  # noqa: E402

DIAC_RE = re.compile("[\u064B-\u0652\u0670\u0640]")
TANWEEN_RE = re.compile("[\u064B-\u064D]")
MAP = {ord("أ"): "ا", ord("إ"): "ا", ord("آ"): "ا", ord("ٱ"): "ا", ord("ى"): "ي"}
AR_WORD = re.compile(r"[\u0621-\u064A]+")
WORD = re.compile(r"[\u0621-\u064A]+|[A-Za-z][A-Za-z\-]*|[0-9٠-٩]+")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B06\u2705\u274C\u2728]")
STOP = set("""من في علي الي عن مع هذا هذه ذلك تلك الذي التي الذين كان كانت يكون تكون ليس لكن ثم او ام قد لقد
هو هي هم هن انا نحن انت انتم كل بعض غير بين عند حتي حيث اذا اذ لان لانه لانها ايضا فقط هناك هنا ما لا لم لن
عليه عليها منه منها فيه فيها به بها له لها كما انه انها وان وقد وهو وهي وما ولا ولم""".split())
IMPERATIVE_CTA = set("جرب ابدا جربي ابداي سجل انضم تابع شارك اشترك احجز حمل اضغط راسلنا اكتب لنا اطلب".split())
NOT_VERB = set("تلك تحت تماما تقريبا تجاه تبعا يوم يوما تاريخ تالي ثلاث ثلاثة نحن نحو نفس نعم نهاية".split())


def norm(s: str) -> str:
    return DIAC_RE.sub("", s).translate(MAP)


def norm_with_map(text: str):
    out, idx = [], []
    for i, ch in enumerate(text):
        if DIAC_RE.match(ch):
            continue
        out.append(MAP.get(ord(ch), ch))
        idx.append(i)
    return "".join(out), idx


def paragraph_spans(n: str):
    spans, pos = [], 0
    for part in re.split(r"(\n\s*\n)", n):
        if not re.fullmatch(r"\n\s*\n", part) and part.strip() and not part.lstrip().startswith("#"):
            spans.append((pos, pos + len(part)))
        pos += len(part)
    return spans


def sentence_spans(n: str):
    spans, start = [], 0
    for m in re.finditer(r"[.!؟?]+|\n+", n):
        if n[start:m.end()].strip():
            spans.append((start, m.end()))
        start = m.end()
    if n[start:].strip():
        spans.append((start, len(n)))
    return spans


def zones(n: str):
    """First and last zone: the first/last paragraph when there are several, else first/last sentence."""
    paras = paragraph_spans(n)
    if len(paras) >= 2:
        return paras[0], paras[-1]
    sents = sentence_spans(n)
    if not sents:
        return (0, len(n)), (0, len(n))
    return sents[0], sents[-1]


def clean_sentence(s: str) -> str:
    return re.sub(r"^[\s#>*\-•\d.)]+", "", s).strip()


def sentences(n: str):
    out = []
    for a, b in sentence_spans(n):
        s = clean_sentence(n[a:b])
        if WORD.findall(s):
            out.append(s)
    return out


def first_word(s: str) -> str:
    t = AR_WORD.findall(s)
    if not t:
        return ""
    w = t[0]
    if len(w) > 3 and w[0] in "وف":
        w = w[1:]
    return w


def opener_type(text: str) -> str:
    """Classify how a piece opens. Used by the single-piece checks and by diversity.py."""
    n = norm(text)
    sents = sentences(n)
    if not sents:
        return "empty"
    s = sents[0]
    raw = n[sentence_spans(n)[0][0]:sentence_spans(n)[0][1]] if sentence_spans(n) else s
    w = first_word(s)
    if raw.strip().endswith(("؟", "?")):
        return "question"
    if w in ("تخيل", "تخيلي", "لنفترض", "افترض", "تصور"):
        return "imagine"
    if re.search(r"(?:ليس|ليست|لم\s+يعد|لم\s+تعد)\s", s) and re.search(r"\s(?:بل|وانما)\s", s):
        return "contrast"
    if re.match(r"في\s+(?:عالم|عصر|ظل|زمن)", s):
        return "era"
    if re.search(r"[0-9٠-٩]", " ".join(WORD.findall(s)[:6])):
        return "number"
    if s.startswith(("«", '"')):
        return "quote"
    if w in IMPERATIVE_CTA:
        return "imperative"
    if w in ("كان", "كانت", "حين", "عندما", "لما", "امس", "صباح", "مساء", "قبل", "بعد", "دخل", "جاء", "جاءت", "وصل",
             "وصلت", "اتصل", "اتصلت", "رفض", "رفضت", "سالني", "سالتني", "قال", "قالت"):
        return "scene"
    if re.search(r"^(?:\S+\s+){0,3}(?:هو|هي|هما|هم)\s", s) or re.search(r"\s(?:تقنية|طريقة|عملية|مفهوم)\s", " ".join(s.split()[:4])):
        return "definition"
    return "statement"


def closer_type(text: str) -> str:
    n = norm(text)
    sents = sentences(n)
    if not sents:
        return "empty"
    s = sents[-1]
    w = first_word(s)
    spans = sentence_spans(n)
    raw = n[spans[-1][0]:spans[-1][1]] if spans else s
    if w in IMPERATIVE_CTA or w in ("لا", "اضغط", "تابعني", "تابعونا"):
        return "cta"
    if raw.strip().endswith(("؟", "?")):
        return "question"
    if re.match(r"(?:في\s+الختام|ختاما|باختصار|خلاصة|وفي\s+النهاية)", s):
        return "recap"
    return "statement"


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def rule_active(rule: dict, profile: str) -> bool:
    if "profiles" in rule and profile not in rule["profiles"]:
        return False
    if profile in rule.get("off_in", set()):
        return False
    return True


def lint(text: str, profile: str = "msa", allow_tashkeel: bool = False, allow_emoji: bool = False):
    mode = "dialect" if profile == "dialect" else "msa"
    n, idx = norm_with_map(text)
    words = WORD.findall(n)
    nwords = max(len(words), 1)
    findings = []

    def add(fid, sev, detail, fix, start=None, end=None, count=1):
        item = {"id": fid, "severity": sev, "detail": detail, "fix": fix, "count": count}
        if start is not None and idx:
            o_start = idx[min(start, len(idx) - 1)]
            o_end = idx[min(end, len(idx)) - 1] + 1
            item["line"] = line_of(text, o_start)
            item["snippet"] = re.sub(r"\s+", " ", text[o_start:o_end])[:90]
        findings.append(item)

    ar_letters = len(re.findall(r"[\u0621-\u064A]", n))
    if ar_letters < 0.3 * max(len(re.findall(r"\S", n)), 1):
        findings.append({"id": "not-arabic", "severity": 0, "count": 1, "fix": "",
                         "detail": "Less than 30% of the text is Arabic letters; results may be unreliable."})

    open_z, close_z = zones(n)

    # ---- phrase rules -----------------------------------------------------------------
    raw_hits = []
    for r in SP.RULES:
        if not rule_active(r, profile):
            continue
        for m in re.finditer(r["pat"], n):
            s = m.start()
            if r["zone"] == "open" and not (open_z[0] <= s < open_z[1]):
                continue
            if r["zone"] == "close" and not (close_z[0] <= s < close_z[1]):
                continue
            if r.get("start") and not re.search(r"(?:^|[.!؟?\n:،]|\A)\s*(?:[وف])?\s*$", n[max(0, s - 40):s]):
                continue
            raw_hits.append((r["sev"], m.start(), m.end(), r))
    accepted = []
    for sev, a, b, r in sorted(raw_hits, key=lambda h: (-h[0], h[1])):
        if any(a < b2 and a2 < b for _, a2, b2, _ in accepted):
            continue
        accepted.append((sev, a, b, r))
        add(r["id"], sev, r["why"], r["fix"], a, b)

    # ---- taa marbuta typos ------------------------------------------------------------
    for m in AR_WORD.finditer(n):
        w = m.group(0)
        for cut in (0, 1, 2):
            if len(w) - cut > 3 and w[cut:] in SP.TAA_TYPOS and (cut == 0 or w[:cut] in ("و", "ف", "ب", "ل", "ك", "وب", "ول", "فب", "فل", "وك")):
                add("taa-marbuta-typo", 3, f"'{w}' is written with ة before the pronoun ه.", "خطته not خطتة.", m.start(), m.end())
                break

    # ---- density watchlist ------------------------------------------------------------
    for wid, pat, limit, unit, msg, fix in SP.WATCH:
        hits = list(re.finditer(pat, n))
        if wid == "dash-pivot":
            hits = list(re.finditer(pat, text))
        over = (len(hits) > limit) if unit == "count" else (len(hits) >= 2 and len(hits) / nwords * 100 > limit)
        if over and hits:
            rate = len(hits) / nwords * 100
            lim = f"limit {limit} per piece" if unit == "count" else f"{rate:.1f} per 100 words; limit {limit}"
            if wid == "dash-pivot":
                findings.append({"id": wid, "severity": 1, "count": len(hits), "detail": f"{msg} ({len(hits)}; {lim})", "fix": fix})
            else:
                add(wid, 1, f"{msg} ({len(hits)} hits, {lim})", fix, hits[0].start(), hits[0].end(), count=len(hits))

    # ---- masdar density ---------------------------------------------------------------
    if mode == "msa" and nwords >= 40:
        ms = re.findall(SP.MASDAR, n)
        rate = len(ms) / nwords * 100
        if rate > SP.MASDAR_LIMIT:
            findings.append({"id": "masdar-density", "severity": 2, "count": len(ms),
                             "detail": f"Verbal nouns (تفعيل، افتعال، استفعال) at {rate:.1f} per 100 words; limit {SP.MASDAR_LIMIT}.",
                             "fix": "Turn the nouns back into verbs with a named actor: لتعزيز تطوير المهارات -> ليتعلموا."})

    # ---- specifics --------------------------------------------------------------------
    spec = len(re.findall(r"[0-9٠-٩]+", n)) + len(re.findall(r"«[^»]{2,80}»", n)) + len(re.findall(r"\b[A-Z]{2,}\b", n))
    spec += sum(len(re.findall(rf"(?<![\u0621-\u064A])(?:[وفبل])?(?:ال)?{re.escape(norm(w))}(?![\u0621-\u064A])", n))
                for w in SP.MONTHS + SP.PLACES + SP.NUMBER_WORDS)
    if mode == "msa" and nwords >= 80 and spec == 0:
        findings.append({"id": "no-specifics", "severity": 2, "count": 1,
                         "detail": f"{nwords} words and no number, date, place, quoted name or acronym.",
                         "fix": "Add the fact, case or name from the user's material, or ask for it."})

    # ---- orthography and formatting ---------------------------------------------------
    if mode == "msa":
        latin = list(re.finditer(r"[\u0600-\u06FF]\s*[,;]\s*[\u0600-\u06FF]|[\u0600-\u06FF]\s*\?", text))
        if latin:
            m = latin[0]
            findings.append({"id": "latin-punctuation", "severity": 2, "count": len(latin), "line": line_of(text, m.start()),
                             "snippet": text[max(0, m.start() - 10):m.end() + 10].strip(),
                             "detail": f"{len(latin)} Latin punctuation marks (, ; ?) inside Arabic.", "fix": "Use ، ؛ ؟"})
    tanw = list(TANWEEN_RE.finditer(text))
    if profile == "sarmad" and tanw:
        findings.append({"id": "tanween", "severity": 3, "count": len(tanw), "line": line_of(text, tanw[0].start()),
                         "detail": f"{len(tanw)} tanween marks. House style writes مجانا، عمليا، أولا without them.",
                         "fix": "Remove every tanween unless it prevents a real misreading."})
    diacs = [m for m in re.finditer(r"[\u064B-\u0652\u0670]", text)]
    if diacs and not allow_tashkeel and not (profile == "sarmad" and len(diacs) == len(tanw)):
        findings.append({"id": "diacritics", "severity": 2 if len(diacs) > 2 else 1, "count": len(diacs),
                         "line": line_of(text, diacs[0].start()),
                         "detail": f"{len(diacs)} diacritic marks. Contemporary prose does not carry them.",
                         "fix": "Remove, unless quoting Quran or poetry or preventing a real misreading."})
    ell = re.findall(r"\.{2,}|…", text)
    if mode == "msa" and len(ell) >= 2:
        findings.append({"id": "ellipsis", "severity": 1, "count": len(ell), "detail": f"{len(ell)} ellipses as a style tic.",
                         "fix": "End the sentence."})
    emojis = EMOJI.findall(text)
    if emojis and not allow_emoji:
        findings.append({"id": "emoji", "severity": 2, "count": len(emojis), "detail": f"{len(emojis)} emoji.",
                         "fix": "Remove unless the channel truly calls for them (--allow-emoji)."})
    bold = re.findall(r"\*\*[^*\n]{1,40}[:：]\*\*|\*\*[^*\n]{1,40}\*\*\s*[:：]", text)
    if len(bold) >= 2:
        findings.append({"id": "bold-labels", "severity": 2, "count": len(bold),
                         "detail": f"{len(bold)} '**label:** text' items.", "fix": "Connected prose, or drop the labels."})
    heads = len(re.findall(r"(?m)^#{1,4}\s", text))
    if nwords < 600 and heads >= 3:
        findings.append({"id": "over-headed", "severity": 2, "count": heads,
                         "detail": f"{heads} headings in a {nwords}-word piece.", "fix": "Short pieces need no headings."})
    lines = [l for l in text.split("\n") if l.strip()]
    bullets = [l for l in lines if re.match(r"^\s*([-*•]|\d+[.)])\s", l)]
    if len(lines) >= 6 and len(bullets) / len(lines) > 0.6 and mode == "msa":
        findings.append({"id": "bullet-heavy", "severity": 1, "count": len(bullets),
                         "detail": f"{len(bullets)} of {len(lines)} lines are bullets.", "fix": "Prose, unless it is a real list."})

    # ---- rhythm, openers, closers -----------------------------------------------------
    sents = sentences(n)
    spans = sentence_spans(n)
    lens = [len(WORD.findall(s)) for s in sents]
    stats = {"sentences": len(sents), "opener": opener_type(text), "closer": closer_type(text)}
    if len(sents) >= 6 and mode == "msa":
        mean, sd = statistics.mean(lens), statistics.pstdev(lens)
        cv = sd / mean if mean else 0
        stats.update({"mean_words": round(mean, 1), "cv": round(cv, 2), "shortest": min(lens), "longest": max(lens)})
        one_per_line = len(lines) >= len(sents) * 0.8
        if cv < 0.35 and not one_per_line:
            findings.append({"id": "flat-rhythm", "severity": 3, "count": 1,
                             "detail": f"Sentence lengths are too even (mean {mean:.1f} words, variation {cv:.2f}).",
                             "fix": "Put one very short sentence and one long one in every few paragraphs."})
        if len(sents) >= 8 and mean < 7 and not one_per_line:
            findings.append({"id": "staccato", "severity": 2, "count": 1,
                             "detail": f"Mean sentence length {mean:.1f} words: the over-corrected staccato look.",
                             "fix": "Join related short sentences with و or فـ."})
        if len(sents) >= 8 and min(lens) > 6:
            findings.append({"id": "no-short-sentence", "severity": 1, "count": 1,
                             "detail": "No sentence under 7 words.", "fix": "Place a short sentence where the point lands."})

    if stats["opener"] == "question" and mode == "msa":
        findings.append({"id": "question-opener", "severity": 1, "count": 1,
                         "detail": "Opens with a question. Budget: one piece in five.",
                         "fix": "Open with the event, the number, the problem or the claim instead."})
    for i in range(len(spans) - 1):
        q = n[spans[i][0]:spans[i][1]].strip()
        nxt = clean_sentence(n[spans[i + 1][0]:spans[i + 1][1]])
        if q.endswith(("؟", "?")) and re.match(r"(?:لان|لانه|لانها|لانهم|السبب\s+ان)(?![\u0621-\u064A])", nxt):
            add("answered-question", 2, "A question answered at once with لأن: the Q-and-A formula.",
                "State the cause as a claim.", spans[i][0], spans[i + 1][1])
            break
    if stats["closer"] == "cta" and mode == "msa" and len(sents) >= 3:
        findings.append({"id": "cta-closer", "severity": 1, "count": 1,
                         "detail": "Ends on an imperative call to action.", "fix": "Keep it only where the genre needs one."})

    firsts = [first_word(s) for s in sents]
    run, best, best_w = 1, 1, None
    for i in range(1, len(firsts)):
        run = run + 1 if firsts[i] and firsts[i] == firsts[i - 1] else 1
        if run > best:
            best, best_w = run, firsts[i]
    if best >= 3:
        findings.append({"id": "repeated-openers", "severity": 3, "count": best,
                         "detail": f"{best} consecutive sentences open with '{best_w}'.", "fix": "Vary the sentence shape."})
    vrun, vbest = 0, 0
    for w in firsts:
        verbish = len(w) >= 4 and w[0] in "يت" and w not in NOT_VERB
        vrun = vrun + 1 if verbish else 0
        vbest = max(vbest, vrun)
    if vbest >= 5 and mode == "msa":
        findings.append({"id": "mechanical-vso", "severity": 2, "count": vbest,
                         "detail": f"{vbest} consecutive sentences open with an imperfect verb (يـ / تـ).",
                         "fix": "Verb-first is a default, not a rule. Start some sentences with the topic the reader already holds."})
    if len(firsts) >= 8:
        top = max(set(firsts), key=firsts.count)
        if top and firsts.count(top) / len(firsts) >= 0.3 and top not in ("لكن",):
            findings.append({"id": "opener-dominance", "severity": 2, "count": firsts.count(top),
                             "detail": f"{firsts.count(top)} of {len(firsts)} sentences start with '{top}'.", "fix": "Vary the openings."})
    paras = [n[a:b] for a, b in paragraph_spans(n)]
    pfirst = [first_word(p) for p in paras]
    if len(paras) >= 4:
        top = max(set(pfirst), key=pfirst.count)
        if top and pfirst.count(top) >= 3:
            findings.append({"id": "repeated-paragraph-openers", "severity": 2, "count": pfirst.count(top),
                             "detail": f"{pfirst.count(top)} paragraphs open with '{top}'.", "fix": "Vary paragraph openings."})
    tri = list(re.finditer(r"(?<![\u0621-\u064A])(?!و)([\u0621-\u064A]{3,})[،,] ?(?!و)([\u0621-\u064A]{3,})(?:[،,] ?| )و([\u0621-\u064A]{3,})(?![\u0621-\u064A])", n))
    if len(tri) >= 2 or (len(tri) == 1 and nwords < 120):
        m = tri[0]
        add("tricolon", 2, f"{len(tri)} three-item word lists (X، Y، وZ).",
            "Keep one at most; build the others differently.", m.start(), m.end(), count=len(tri))
    counts = {}
    for w in AR_WORD.findall(n):
        base = w[2:] if w.startswith("ال") and len(w) > 5 else w
        if len(base) >= 4 and base not in STOP and w not in STOP:
            counts[base] = counts.get(base, 0) + 1
    rep = sorted([(c, w) for w, c in counts.items() if c >= 4], reverse=True)[:6]
    if rep and nwords < 400:
        findings.append({"id": "repeated-words", "severity": 1, "count": len(rep),
                         "detail": "Words used 4+ times: " + "، ".join(f"{w} ({c})" for c, w in rep),
                         "fix": "Check each is deliberate; otherwise rephrase."})

    # ---- dialect ----------------------------------------------------------------------
    if mode == "dialect":
        punct = [m for m in re.finditer(r"[.,،؛;:!\"'“”«»()\[\]…\-—–/*]", text)]
        if punct:
            findings.append({"id": "dialect-punctuation", "severity": 3, "count": len(punct), "line": line_of(text, punct[0].start()),
                             "detail": f"{len(punct)} punctuation marks besides the question mark.", "fix": "Line breaks instead."})
        for msa, dia in SP.DIALECT_MSA:
            hits = list(re.finditer(SP.B0_STRICT + r"\s+".join(norm(msa).split()) + SP.B1, n))
            if hits:
                add("msa-word-in-dialect", 2, f"MSA word '{msa}' (Iraqi: '{dia}').",
                    "Check that the whole sentence is dialect.", hits[0].start(), hits[0].end(), count=len(hits))
        for foreign, iraqi in SP.DIALECT_FOREIGN:
            hits = list(re.finditer(SP.B0_STRICT + norm(foreign) + SP.B1, n))
            if hits:
                add("foreign-dialect", 3, f"'{foreign}' is not Iraqi (Iraqi: '{iraqi}').",
                    "Use the Iraqi form, or the user's own word.", hits[0].start(), hits[0].end(), count=len(hits))
        wl = [len(WORD.findall(norm(l))) for l in lines]
        short_run, worst = 0, 0
        for w in wl:
            short_run = short_run + 1 if w < 5 else 0
            worst = max(worst, short_run)
        if worst > 2:
            findings.append({"id": "fragmented-lines", "severity": 3, "count": worst,
                             "detail": f"{worst} consecutive lines under 5 words.", "fix": "Let some lines hold a full clause."})
        if len(wl) >= 6 and statistics.mean(wl) and statistics.pstdev(wl) / statistics.mean(wl) < 0.35:
            findings.append({"id": "even-lines", "severity": 2, "count": 1, "detail": "Line lengths are too even.",
                             "fix": "Vary line length like sentence length."})

    watch_ids = {w[0] for w in SP.WATCH}
    score = sum(f["severity"] * (min(f["count"], 3) if f["id"] in watch_ids else 1)
                for f in findings if f["severity"] > 0) / nwords * 100
    band = "clean" if score < 2 else "light" if score < 5 else "notable" if score < 10 else "heavy"
    findings.sort(key=lambda f: (-f["severity"], f.get("line", 0)))
    return {"words": nwords, "profile": profile, "score": round(score, 2), "band": band, "stats": stats, "findings": findings}


def render(res: dict) -> str:
    out = [f"words: {res['words']}   profile: {res['profile']}   slop score: {res['score']} ({res['band']})   "
           + "   ".join(f"{k}: {v}" for k, v in res["stats"].items())]
    if not res["findings"]:
        out.append("No mechanical tells found. (This does not prove the text has anything to say.)")
    for f in res["findings"]:
        where = f" line {f['line']}" if "line" in f else ""
        times = f" x{f['count']}" if f["count"] > 1 else ""
        out.append(f"[sev {f['severity']}] {f['id']}{times}{where}")
        if f.get("snippet"):
            out.append(f"    text: «{f['snippet']}»")
        out.append(f"    why:  {f['detail']}")
        if f.get("fix"):
            out.append(f"    fix:  {f['fix']}")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lint Arabic text for AI-slop tells.")
    ap.add_argument("path", help="file path, or - for stdin")
    ap.add_argument("--profile", choices=sorted(SP.PROFILES), default="msa")
    ap.add_argument("--mode", choices=["msa", "dialect"], help="kept for compatibility: --mode dialect = --profile dialect")
    ap.add_argument("--allow-tashkeel", action="store_true", help="do not flag diacritics")
    ap.add_argument("--allow-emoji", action="store_true", help="do not flag emoji")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max-score", type=float, default=None, help="exit 1 if the score exceeds this")
    a = ap.parse_args(argv)
    profile = "dialect" if a.mode == "dialect" else a.profile
    text = sys.stdin.read() if a.path == "-" else Path(a.path).read_text(encoding="utf-8")
    res = lint(text, profile, a.allow_tashkeel, a.allow_emoji)
    print(json.dumps(res, ensure_ascii=False, indent=2) if a.json else render(res))
    if a.max_score is not None and res["score"] > a.max_score:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
