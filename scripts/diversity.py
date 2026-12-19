#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
diversity.py - how a batch of pieces opens and closes.

Second-generation slop is invisible in one piece and obvious in ten: every caption opens with a
question, every lesson starts with تخيل, every post ends with «جرّب اليوم». This script classifies
the opener and closer of each piece and flags any type that covers more than the limit.

Usage
  python3 scripts/diversity.py a.txt b.txt c.txt ...
  python3 scripts/diversity.py --split batch.txt        # pieces separated by lines of ---
  python3 scripts/diversity.py --limit 0.3 --json *.txt
Exit code 1 when a type is over the limit.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import slop_lint as L  # noqa: E402

TRACKED = {  # watch moves counted across the batch: (regex on normalised text, max share of pieces)
    "imagine": (r"(?<![ء-ي])(?:تخيل|تخيلي|لنفترض|افترض|تصور)(?![ء-ي])", 0.2),
    "badalan": (r"(?<![ء-ي])بدلا\s+من(?![ء-ي])", 0.3),
    "idh": (r"(?<![ء-ي])و?اذ(?![ء-ي])", 0.4),
    "answered-question": (r"[؟?]\s*(?:لان|لانه|لانها)(?![ء-ي])", 0.2),
    "myth-frame": (r"(?:يظن|يعتقد|يخلط|يتصور)\s+(?:ال)?(?:كثيرون|كثير\s+من)", 0.2),
}


def load(args):
    items = []
    for p in args.files:
        text = Path(p).read_text(encoding="utf-8")
        if args.split:
            for i, chunk in enumerate(re.split(r"(?m)^---\s*$", text)):
                body = "\n".join(l for l in chunk.strip().split("\n") if not l.startswith(("#", "@profile")))
                if body.strip():
                    items.append((f"{p}#{i}", body))
        else:
            items.append((p, text))
    return items


def main(argv=None):
    ap = argparse.ArgumentParser(description="Opener and closer spread across a batch of Arabic pieces.")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--split", action="store_true", help="split each file on lines of ---")
    ap.add_argument("--limit", type=float, default=0.3, help="max share for one opener or closer type")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    items = load(a)
    if len(items) < 3:
        print("Need at least 3 pieces.", file=sys.stderr)
        return 2
    rows, op, cl, moves = [], Counter(), Counter(), Counter()
    for name, text in items:
        o, c = L.opener_type(text), L.closer_type(text)
        n = L.norm(text)
        used = [k for k, (rx, _) in TRACKED.items() if re.search(rx, n)]
        moves.update(used)
        op[o] += 1
        cl[c] += 1
        rows.append({"piece": name, "opener": o, "closer": c, "moves": used})
    total = len(items)
    problems = []
    for kind, counter in (("opener", op), ("closer", cl)):
        for t, k in counter.items():
            if t != "statement" and k / total > a.limit:
                problems.append(f"{kind} '{t}' in {k} of {total} pieces (limit {a.limit:.0%})")
    for m, k in moves.items():
        lim = TRACKED[m][1]
        if k / total > lim:
            problems.append(f"move '{m}' in {k} of {total} pieces (limit {lim:.0%})")
    out = {"pieces": total, "openers": dict(op), "closers": dict(cl), "moves": dict(moves), "problems": problems, "rows": rows}
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(f"pieces: {total}")
        print("openers: " + ", ".join(f"{k} {v}" for k, v in op.most_common()))
        print("closers: " + ", ".join(f"{k} {v}" for k, v in cl.most_common()))
        if moves:
            print("moves:   " + ", ".join(f"{k} {v}" for k, v in moves.most_common()))
        for r in rows:
            print(f"  {r['opener']:10} {r['closer']:9} {' '.join(r['moves']):30} {r['piece']}")
        print("\n".join(["OVER LIMIT:"] + problems) if problems else "No type over the limit.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
