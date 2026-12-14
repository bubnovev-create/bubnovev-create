"""Compare a recorded product viewer walkthrough with a catalogue. Python 3.9+."""
import csv
import sys

FIELDS = ["model", "finish", "poster", "width_mm"]


def rows(path, header, key):
    seen = set()
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != header:
            raise ValueError(f"{path} expected columns {','.join(header)}")
        for row in reader:
            if None in row or any(not (v or "").strip() for v in row.values()):
                raise ValueError(f"{path} line {reader.line_num} missing or extra data")
            if row[key] in seen:
                raise ValueError(f"{path} repeated {key} {row[key]}")
            seen.add(row[key])
            yield row
    if not seen:
        raise ValueError(f"{path} has no records")


def compare(catalog, observed):
    expected = {r["sku"]: r for r in rows(catalog, ["sku", *FIELDS], "sku")}
    tested = set()
    errors = []
    for row in rows(observed, ["step", "selected", *FIELDS, "cart"], "step"):
        sku = row["selected"]
        prefix = f"{row['step']} ({sku})"
        if sku not in expected:
            errors.append(f"{prefix} unknown SKU")
            continue
        tested.add(sku)
        for field in [*FIELDS, "cart"]:
            want = sku if field == "cart" else expected[sku][field]
            if row[field] != want:
                errors.append(f"{prefix} {field} expected {want}, saw {row[field]}")
    return errors + [f"Untested SKU {k}" for k in sorted(expected.keys() - tested)]


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 check.py catalog.csv observed.csv")
    try:
        problems = compare(*sys.argv[1:])
    except (OSError, ValueError, csv.Error) as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
    for problem in problems:
        print(problem)
    print(f"{len(problems)} issue(s)")
    sys.exit(int(bool(problems)))
