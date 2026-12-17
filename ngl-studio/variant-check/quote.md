# What does “per SKU” buy in a 3D product viewer quote?

Ask both suppliers to price the same three products in [this sample catalogue](catalog.csv). The 600 mm light comes in sand and ink. The 900 mm light comes in ink only. A supplier who multiplies two sizes by two finishes has priced a fourth combination you never sell.

## Compare the next purchase order

Both illustrative USD quotes include $600 setup. A charges $240 per sellable SKU. B charges $220 per model, $70 per reusable finish, $30 to review each available model/finish pair and $10 to check each store mapping. Assume identical deliverables, one review round and no recurring fees. These invented rates are for testing proposals.

| Catalogue | A | B | What changed |
| --- | ---: | ---: | --- |
| Three original SKUs | $1,320 | $1,300 | Two models, two finishes, three pairs |
| Add sand to the 900 mm light | $1,560 | $1,340 | Reuse both assets and review one new pair |
| Instead add a 1200 mm light in ink | $1,560 | $1,560 | Build a model and reuse ink |
| Instead add a 1200 mm light in a new brass finish | $1,560 | $1,630 | Build a model and a material |

The same fourth SKU can cost $40 or $330 under B. Get the supplier to confirm whether the ink material works across models. If a new UV layout requires repainting, give that finish its own ID and ask for the extra charge in writing.

## Reproduce the comparison

Run `python3 quote.py` from this folder. Copy the CSV, append one line such as `L90-S,L90,sand,90-sand.webp,900` and run `python3 quote.py my-copy.csv`. Use unique SKU codes and consistent, case-sensitive asset IDs. The script counts identifiers. It cannot inspect your 3D files or verify that a supplier can reuse them.

Before signing, ask for a phone recording of the new size in the chosen finish, then disable 3D and confirm the still image, dimensions and basket code agree. Use the [acceptance check](README.md) to record that evidence.

For a scoped estimate, [compare viewer proposals with NGL Studio](https://nglabstudio.com/insights/3d-product-viewer-development-cost/?utm_source=github&utm_medium=referral&utm_campaign=studio_catalog_20261217#compare-quotes) and bring one representative product plus the next planned SKU to the project brief.
