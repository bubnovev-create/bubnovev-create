"""Compare exactly two quotes in a shared currency, in whole cents."""
import argparse
import csv
import re
from pathlib import Path


def amount(raw):
    if not raw:
        return None
    if not re.fullmatch(r"[0-9]{1,12}(?:\.[0-9]{1,2})?", raw):
        raise ValueError(f"Enter a non-negative amount with up to two decimals: {raw!r}")
    major, _, minor = raw.partition(".")
    return int(major) * 100 + int(minor.ljust(2, "0"))


def money(cents):
    return f"{cents // 100:,}.{cents % 100:02}"


def compare(lines, extras=False):
    records = csv.reader(lines, strict=True)
    if next(records, []) != ["work", "scope", "frequency", "A", "B"]:
        raise ValueError("Expected columns work,scope,frequency,A,B")
    totals = {"A": [0, 0], "B": [0, 0]}
    seen = set()
    missing = []
    required = False
    for row in records:
        if len(row) != 5:
            raise ValueError(f"Line {records.line_num}: expected five fields")
        work, scope, frequency, a, b = (v.strip() for v in row)
        key = (work.casefold(), frequency)
        if not work or key in seen:
            raise ValueError(f"Line {records.line_num}: missing or duplicate work item")
        seen.add(key)
        if scope not in ("required", "optional") or frequency not in ("once", "monthly"):
            raise ValueError(f"Line {records.line_num}: invalid scope or frequency")
        required |= scope == "required"
        for supplier, price in (("A", amount(a)), ("B", amount(b))):
            if scope == "optional" and not extras:
                continue
            if price is None:
                missing.append(f"{supplier}: {work} ({frequency})")
            else:
                totals[supplier][int(frequency == "monthly")] += price

    if not required:
        raise ValueError("Include at least one required work item")
    if missing:
        raise ValueError("Confirm missing prices before comparing:\n" + "\n".join(missing))
    return totals


def summary(totals):
    rows = []
    annual = {}
    for supplier, (setup, monthly) in totals.items():
        annual[supplier] = setup + monthly * 12
        rows.append(f"{supplier}  once {money(setup)}  monthly {money(monthly)}"
                    f"  first year {money(annual[supplier])}")
    diff = annual["A"] - annual["B"]
    if diff:
        lower = "B" if diff > 0 else "A"
        rows.append(f"{lower} costs {money(abs(diff))} less over 12 months.")
    else:
        rows.append("First-year costs are equal.")
    return "\n".join(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="?", default=Path(__file__).with_name("quotes.csv"))
    parser.add_argument("--extras", action="store_true", help="Include every optional row")
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig", newline="") as source:
            result = compare(source, args.extras)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print("With all options" if args.extras else "Required scope only")
    print(summary(result))
