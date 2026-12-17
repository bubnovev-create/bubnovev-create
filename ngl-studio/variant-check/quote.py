"""Count billable work in a viewer catalogue. Example USD rates only."""
import csv
import sys
from pathlib import Path


def counts(rows):
    skus, models, finishes, pairs = set(), set(), set(), set()
    for line, row in enumerate(rows, 2):
        sku, model, finish = (row[key].strip() for key in ('sku', 'model', 'finish'))
        if not all((sku, model, finish)) or sku in skus:
            raise ValueError(f"Line {line}: missing ID or duplicate SKU")
        skus.add(sku)
        models.add(model)
        finishes.add(finish)
        pairs.add((model, finish))
    if not skus:
        raise ValueError('Empty catalogue')
    return len(skus), len(models), len(finishes), len(pairs)


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('catalog.csv')
    with path.open(encoding='utf-8-sig', newline='') as source:
        s, m, f, p = counts(csv.DictReader(source))
    print(f'{s} SKUs, {m} models, {f} shared finishes, {p} model/finish pairs')
    print(f'Example A (USD): {600 + 240*s}')
    print(f'Example B (USD): {600 + 220*m + 70*f + 30*p + 10*s}')
