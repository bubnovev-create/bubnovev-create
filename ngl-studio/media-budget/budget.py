"""Estimate media transfer for a sample of uncached product page visits."""
import argparse


def estimate(visits, opens, upfront, extra):
    if visits < 1 or not 0 <= opens <= visits:
        raise ValueError("Use positive visits and between zero and one opening per visit.")
    if upfront < 0 or extra < 0:
        raise ValueError("Transfer sizes in kilobytes must be non-negative.")
    return visits * upfront + opens * extra


def report(visits, viewer, video):
    result = []
    for title, (opens, upfront, extra) in (("3D", viewer), ("Video", video)):
        total = estimate(visits, opens, upfront, extra)
        result.append(f"{title}: {total:,} kB total, {total / visits:,.1f} kB per visit,"
                      f" {upfront + extra:,} kB on an opened visit")
    return "\n".join(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--visits", type=int, default=1000)
    for flag, default in (("--viewer", (100, 160, 3600)), ("--video", (300, 140, 1600))):
        parser.add_argument(flag, nargs=3, type=int, default=default,
                            metavar=("OPENS", "UPFRONT_KB", "EXTRA_KB"))
    args = parser.parse_args()
    try:
        print(report(args.visits, args.viewer, args.video))
    except ValueError as error:
        parser.error(str(error))
