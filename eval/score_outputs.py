#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
score_outputs.py - score model outputs for the prompt set and prepare a blind review sheet.

Layout:  eval/runs/<run-name>/<id>.txt   one output per prompt id from prompts.tsv
Usage:   python3 eval/score_outputs.py eval/runs/with-skill eval/runs/without-skill
Writes:  eval/report.md (checker scores, specifics, diversity per run)
         eval/blind_review.csv (pairs in random order, for two human raters)
"""
import csv
import random
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import slop_lint as L  # noqa: E402


def prompts():
    with open(ROOT / "eval" / "prompts.tsv", encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}


def main(runs):
    P = prompts()
    report = ["# Evaluation report", ""]
    scored = {}
    for run in runs:
        run = Path(run)
        rows = []
        for pid, p in P.items():
            f = run / f"{pid}.txt"
            if not f.exists():
                continue
            res = L.lint(f.read_text(encoding="utf-8"), p["profile"])
            rows.append((pid, p["genre"], res["band"], res["score"], res["stats"]["opener"]))
        scored[run.name] = {r[0]: r for r in rows}
        if not rows:
            continue
        mean = sum(r[3] for r in rows) / len(rows)
        heavy = sum(r[2] in ("notable", "heavy") for r in rows)
        report += [f"## {run.name}", "", f"- outputs: {len(rows)}", f"- mean score: {mean:.2f}",
                   f"- notable or heavy: {heavy}", ""]
        files = [str(run / f"{r[0]}.txt") for r in rows]
        if len(files) >= 3:
            div = subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "diversity.py"), *files],
                                 capture_output=True, text=True)
            report += ["```", div.stdout.strip(), "```", ""]
    (ROOT / "eval" / "report.md").write_text("\n".join(report), encoding="utf-8")
    if len(runs) == 2:
        a, b = [Path(r) for r in runs]
        rnd = random.Random(7)
        with open(ROOT / "eval" / "blind_review.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "prompt", "text_1", "text_2", "better (1/2)", "lines that read as machine-made", "_key"])
            for pid, p in P.items():
                fa, fb = a / f"{pid}.txt", b / f"{pid}.txt"
                if not (fa.exists() and fb.exists()):
                    continue
                pair = [(a.name, fa.read_text(encoding="utf-8")), (b.name, fb.read_text(encoding="utf-8"))]
                rnd.shuffle(pair)
                w.writerow([pid, p["prompt"], pair[0][1], pair[1][1], "", "", f"1={pair[0][0]};2={pair[1][0]}"])
    print((ROOT / "eval" / "report.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    if not sys.argv[1:]:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1:])
