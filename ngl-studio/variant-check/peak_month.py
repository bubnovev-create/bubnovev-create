"""Compare two fictional viewer plans in USD cents. Python 3.9+, offline."""
import sys


def compare(months):
    if len(months) != 12 or any(type(n) is not int or n < 0 for n in months):
        raise ValueError("Supply twelve non-negative whole monthly view counts.")
    excess = sum(max(0, n - 10_000) for n in months)
    return excess, 120_000 + 5 * excess, 216_000


if __name__ == "__main__":
    try:
        views = [int(x) for x in sys.argv[1:]] if sys.argv[1:] else [8000] * 11 + [32000]
        over, metered, fixed = compare(views)
    except ValueError as error:
        sys.exit(str(error))
    print(f"Annual views {sum(views):,} | Excess views {over:,}")
    for label, price in (("Metered", metered), ("Flat", fixed)):
        print(f"{label} USD {price // 100:,}.{price % 100:02d}")
