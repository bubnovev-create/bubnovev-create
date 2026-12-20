# Which redesign quote actually costs less in the first year?

Two fictional proposals list a build at $4,200 and $5,400. The larger quote includes moving the archive, mapping old links and testing the enquiry form. The smaller one charges for those separately. Both suppliers offer monthly support.

| Same required work, illustrative USD | Quote A | Quote B |
|---|---:|---:|
| Build | 4,200 | 5,400 |
| Migrate the archive | 900 | Included |
| URL map and form test | 450 | Included |
| Monthly hosting and maintenance | 95 | 85 |
| **First year** | **6,690** | **6,420** |

B costs $270 less over the first year. Add the optional layout and twelve monthly analytics reviews in the [sample sheet](quotes.csv) and the difference grows to $440. These are made-up numbers for practising a comparison.

## Compare your proposals

Download [compare.py](compare.py) and [quotes.csv](quotes.csv) into one folder. Run these commands in that folder with Python 3.9 or later. All calculations run locally.

```sh
python3 compare.py
python3 compare.py --extras
python3 test_compare.py  # if you also downloaded the tests
```

1. Save a copy of the CSV as `mine.csv`. Use one currency and the same tax treatment throughout. Enter plain amounts such as `1200.50`. Use a period as the decimal separator.
2. Match the deliverables first. Ask how many pages move, who rewrites copy, which booking and contact journeys will be tested, and who handles fixes after launch. Include any third-party cost the buyer will pay directly.
3. Give each item a unique name per frequency. Set the scope to `required` or `optional`. Set the frequency to `once` or `monthly`. The script counts twelve identical monthly payments. For partial-year charges, enter the agreed first-year total as a separate one-time row.
4. Leave an unknown cost blank. Enter zero only for a confirmed zero additional cost. If one supplier excludes a required task, get that task priced before comparing totals.
5. Run `python3 compare.py mine.csv`. Add `--extras` to include every optional line. To compare a particular bundle, work in a copy and remove the unwanted optional rows.

Try deleting the zero for B's archive move. The calculator will identify the outstanding item and withhold the comparison. A spreadsheet cannot tell you whether both suppliers agreed to move the same archive. Keep the written scope beside your numbers.

## Take the comparison into a review

For each line, write the person responsible, what you will inspect and what happens if it fails. For a migration, try the [old bookmark handover exercise](../redesign-handover/README.md). For a discussion of the actual pages and integrations, see [North Growth Lab's website redesign service](https://www.northgrowthlab.com/website-redesign-services?utm_source=github&utm_medium=referral&utm_campaign=ngl_scope_comparison_20261221&utm_content=first_year).
