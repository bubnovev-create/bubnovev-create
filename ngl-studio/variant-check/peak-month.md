# What will a 3D product viewer cost during a sale?

Two stores each expect 120,000 billable viewer loads next year. One sells steadily. The other runs a holiday campaign. Should they sign the same hosting contract?

Here are two fictional offers in USD before tax. Both include the same features, asset capacity and support. Assume equal setup fees, no annual discount and no service cutoff.

- Metered costs $100 per month including 10,000 loads. Each additional load costs five cents. Unused loads expire each month.
- Flat costs $180 per month with no usage charge.

| Traffic forecast | Annual loads | Loads billed above allowance | Metered per year | Flat per year |
| --- | ---: | ---: | ---: | ---: |
| 10,000 every month | 120,000 | 0 | $1,200 | $2,160 |
| 11 months at 8,000 and one at 32,000 | 120,000 | 22,000 | $2,300 | $2,160 |

The holiday bill alone is $1,200 on the metered plan. Using the annual average hides the entire $1,100 excess charge. With annual pooling of 120,000 loads, both stores would pay $1,200 on that plan. Ask for the reset period in writing.

## Test your forecast

Download [peak_month.py](peak_month.py) and run it offline with Python 3.9 or later. Enter twelve monthly counts in billing order. Running without arguments uses the holiday example.

```sh
python3 peak_month.py 8000 8000 8000 8000 8000 8000 8000 8000 8000 8000 8000 32000
```

For these rates, the flat plan costs $960 more in base fees. The two plans tie at 19,200 **excess** loads across all months. Sum only the portion above 10,000 in each month. For different offers, divide the annual difference in base fees by the charge per extra load. Compare setup, model production and integration separately.

## Ask for one sample invoice

Give each supplier the same scenario. A shopper opens a product page, activates 3D, switches finishes twice and reopens the viewer. Ask how many units appear on the invoice. Repeat with an abandoned page where 3D never starts. Use those definitions when converting analytics into billable loads.

Ask the supplier to show the charge at load 10,001 and explain what customers see if spending is capped. If the viewer stops, require a demonstration that the selected finish, image and order code still match in the cart.

For a project estimate, bring one public product URL, your busiest month's forecast and the billing definition. Use the [NGL Studio 3D viewer cost guide](https://nglabstudio.com/insights/3d-product-viewer-development-cost/?utm_source=github&utm_medium=referral&utm_campaign=studio_peak_month_20261219) to separate the build from recurring costs and request an estimate.

NGL Studio is a brand of North Growth Lab LLC.
