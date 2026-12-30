# Does the item in the cart match the 3D preview?

A customer picks a 600 mm lamp, changes the finish from sand to ink, then switches to the 900 mm version. The preview looks right. The cart still contains the smaller lamp. Would your acceptance test catch that?

This small NGL Studio worksheet compares a recorded walkthrough with an approved product list. The lamps, asset names and errors below are fictional. No store access, dependencies beyond Python 3.9+, or network connection required.

## Try the example

From this folder run `python3 check.py catalog.csv observed.csv`. The [recording](observed.csv) deliberately fails against the [catalogue](catalog.csv).

```text
swatch (L60-I) poster expected 60-ink.webp, saw 60-sand.webp
size (L90-I) width_mm expected 900, saw 600
size (L90-I) cart expected L90-I, saw L60-I
3 issue(s)
```

The first defect is easy to miss on a fast connection. Someone relying on the still image sees the previous colour. At the next step, fixing the width label alone would leave the order wrong. Ask the store integrator to repeat the size change and show the actual cart line alongside the selected option.

Run `python3 check.py catalog.csv corrected.csv` for the [matching example](corrected.csv). Exit codes are 0 for a match, 1 for differences or missing coverage, and 2 for unreadable or malformed input files.

## Use it in a supplier review

1. Give merchandising ownership of the expected rows. Pick three sellable SKUs that isolate a finish change and a size change. Record the agreed model identifier, finish, still image filename and width in whole millimetres. Keep the CSV headers.
2. Ask the supplier for a staging walkthrough on a phone. Record the initial choice, a finish swap and a size swap. Repeat the steps in reverse with unique step names. Use a fresh test cart at each checkpoint and stop before checkout.
3. For each step, put the intended SKU in `selected`. Capture actual model and finish identifiers from the staging viewer's debug labels, the image shown with 3D unavailable, the visible width and the SKU returned in the cart. If a value is unavailable, use `UNKNOWN`. Never copy missing observations from the expected sheet.
4. Run the [checker](check.py) locally. Keep a screen recording beside the CSV. It compares exact text and flags every expected SKU with no observation. A pass cannot establish image accuracy, rendering speed or whether every possible transition was attempted. Check those separately.

## What happens if the phone rotates during a size change?

Start from the ink lamp at 600 mm. Switch to 900 mm and rotate the phone before the new model finishes loading. On the same staging page, repeat with the 3D layer unavailable. Can a shopper still read the size and order the correct lamp from the fallback view?

In a copy of [corrected.csv](corrected.csv) named `rotation.csv`, append these fictional observations.

```csv
rotate,L90-I,L90,ink,90-ink.webp,900,L60-I
fallback,L90-I,L90,ink,90-ink.webp,900,L90-I
```

Run `python3 check.py catalog.csv rotation.csv`. Both rows describe the right lamp on screen. Only the first puts the smaller model in the cart. A passing fallback row cannot cancel out that failure.

For an actual mobile acceptance test, record the first moment the purchase button becomes available. If the button is intentionally disabled during the change, wait for it to become available before recording the cart line. A blocked action and a wrong item require different fixes. Use the [mobile 3D acceptance guide](https://nglabstudio.com/insights/mobile-3d-website-acceptance/?utm_source=github&utm_medium=referral&utm_campaign=studio_rotate_cart_20261230) to agree what a customer should be able to do without the scene.

## Put this in the quote

> Please price the initial three-SKU walkthrough, fallback images and cart verification separately from the cost of adding another finish. Identify who maintains the mapping after launch and include one repeat run after a catalogue update.

For a scoped review, bring a public product URL, three sample variants and the name of the system that owns the cart. Choose **Discuss your WebGL integration** on the [NGL Studio WebGL development page](https://nglabstudio.com/webgl-development/?utm_source=github&utm_medium=referral&utm_campaign=studio_variant_qa_20261214). Keep credentials and customer data out of the brief.

NGL Studio is a brand of North Growth Lab LLC.

## Before you sign

[Compare per-SKU quotes](quote.md) with the same sample catalogue and a fourth product. Run `python3 quote.py` to see the cost of reusing a finish versus building a new model.

[Compare viewer hosting plans](peak-month.md) using twelve monthly counts. See how one holiday sale can reverse the cheaper quote.
