"""Compare finish counts across billing periods. All inputs are whole USD."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Quote:
    launch: int
    included: int
    extra: int
    monthly: int

    def total(self, finishes, months):
        values = (self.launch, self.included, self.extra, self.monthly, finishes, months)
        if any(type(v) is not int or v < 0 for v in values) or finishes == 0:
            raise ValueError("Use whole nonnegative inputs and at least one finish")
        return self.launch + max(0, finishes - self.included) * self.extra + months * self.monthly


a = Quote(6000, 2, 450, 0)
b = Quote(7200, 2, 150, 60)


def compare(n, months):
    x, y = a.total(n, months), b.total(n, months)
    return x, y, "A" if x < y else "B" if y < x else "tie"


if __name__ == "__main__":
    print("months | finishes | A USD | B USD | lower total")
    for months in (0, 12, 24):
        for n in (6, 8, 9, 11):
            x, y, result = compare(n, months)
            print(f"{months:6} | {n:8} | {x:5} | {y:5} | {result}")
