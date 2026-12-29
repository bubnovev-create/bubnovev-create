"""Compare a proposed URL map with an approved inventory. No network calls."""
from collections import Counter
import csv
from pathlib import Path


def review(rows):
    counts = Counter(r["old_path"] for r in rows)
    if "" in counts or any(n != 1 for n in counts.values()):
        raise ValueError("Each source needs one distinct, nonempty old_path")
    totals = Counter()
    problems = []
    for r in rows:
        visits = int(r["visits"])
        if visits < 0 or r["mandatory"] not in ("yes", "no"):
            raise ValueError("Use nonnegative visits and yes/no for mandatory")
        expected = r["approved_path"]
        if not expected or not expected.startswith("/"):
            raise ValueError("Approve a destination for each row before running")
        planned = r["planned_path"]
        totals["paths"] += 1
        totals["visits"] += visits
        if planned == expected:
            totals["matched"] += 1
            totals["covered"] += visits
        else:
            reason = "wrong destination" if planned else "missing"
            if r["mandatory"] == "yes":
                totals["blockers"] += 1
                reason += " (required)"
            problems.append((r["old_path"], reason, visits, expected))
    return totals, problems


if __name__ == "__main__":
    with Path(__file__).with_name("map.csv").open(encoding="utf-8-sig", newline="") as f:
        counts, issues = review(list(csv.DictReader(f)))
    print(f"Approved paths matched: {counts['matched']}/{counts['paths']}")
    print(f"Historical visits mapped: {counts['covered']}/{counts['visits']}")
    print(f"Required paths unresolved: {counts['blockers']}")
    for old, problem, weight, dest in issues:
        print(f"{old} | {problem} | {weight} visits | expected {dest}")
