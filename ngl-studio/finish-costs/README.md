# Which 3D viewer quote costs less over two years?

**NGL Studio · A buying exercise for product teams**

A furniture store wants one chair model in nine finishes. Its product manager expects to keep the viewer for two years. The offer with the lower fee per extra finish saves $180 in year one, then costs $540 more by the end of year two. One line in the agreement changes the decision.

## Set up a fair comparison

Use these fictional USD amounts for one geometry, the same storefront and the same acceptance tests. Both offers include two finishes. Every additional finish is a one-time charge. A includes hosting for the full comparison period. B charges $60 per month from launch.

| Offer | Launch | Each additional finish | Monthly hosting |
| --- | ---: | ---: | ---: |
| A | $6,000 | $450 | $0 |
| B | $7,200 | $150 | $60 |

For nine finishes you pay for seven extras. A totals $9,150. B starts at $8,250 and adds $720 per year. The first month when B costs more is month 16. At month 15 the totals are equal.

## Run the comparison

Save [compare.py](compare.py) and run `python3 compare.py` with Python 3.10 or newer. There are no external dependencies. The file prints twelve scenarios. Month zero isolates the setup invoice.

| Finishes | After 12 months | After 24 months |
| ---: | --- | --- |
| 6 | A saves $720 | A saves $1,440 |
| 8 | A saves $120 | A saves $840 |
| 9 | B saves $180 | A saves $540 |
| 11 | B saves $780 | B saves $60 |

Try changing B's monthly fee from 60 to 65. With eleven finishes over two years, the extra $120 turns B's $60 advantage into a $60 disadvantage. That is a good reason to ask for the renewal rate in writing.

## Check the unit on the invoice

Ask both suppliers to price the same change. “We add walnut to one chair in two markets. Show the new charge on the setup invoice, the first monthly bill and the next renewal.” Confirm whether they charge for one material, two store listings or a second model. Ask who owns the texture files if you switch providers.

For a second calculation, enter your figures in the [3D viewer quote comparison](https://nglabstudio.com/insights/3d-product-viewer-development-cost/?utm_source=github&utm_medium=referral&utm_campaign=studio_finish_renewal_20261230#compare-quotes). For a 12-month comparison fold B's $720 into its launch field once, bringing that input to $7,920. Leave A at $6,000. Enter nine total finishes, including the two supplied. A separate hosting charge on top of that adjustment would count the same bill twice.

The file assumes fixed fees over the specified period, a constant finish count, equal taxes and no minimum term or usage fees. Model a second geometry or a fee per viewing session separately. These numbers illustrate the arithmetic and are not a supplier price list.

*NGL Studio is a brand of North Growth Lab LLC. The linked calculator is ours. The example was prepared using AI and checked locally.*
