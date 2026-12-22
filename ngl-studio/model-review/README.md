# Which 3D viewer quote wins if six models need rebuilding?

Your furniture shop has 30 designs. A supplier can prepare a usable model for the web or rebuild a missing or unusable one from drawings. One disputed chair can change which quote costs less.

**[Download the standalone quote calculator](https://github.com/bubnovev-create/bubnovev-create/raw/refs/heads/main/ngl-studio/model-review/viewer-quotes.html)** and open the saved HTML file in a browser with JavaScript enabled. If your browser shows source code, save it as `viewer-quotes.html` first. Change **Need rebuilding** from 5 to 6. You can edit both proposals, change currency labels and print a copy. The calculator runs locally without an account or uploads. [Inspect the source](viewer-quotes.html).

## What changes at the sixth file?

Both suppliers cover the same viewer, one store template, one finish per design, fallback images and a mobile review. These are fictional USD amounts before tax. Recurring charges, extra finishes and further revisions are outside this example.

| Cost | Quote A | Quote B |
| --- | ---: | ---: |
| Setup, paid once | $5,000 | $7,200 |
| Prepare a usable model | $280 | $260 |
| Rebuild one model, including preparation | $940 | $620 |
| 25 prepared and 5 rebuilt | $16,700 | $16,800 |
| 24 prepared and 6 rebuilt | $17,360 | $17,160 |

Moving one file from preparation to rebuild adds $660 to A and $360 to B. That $300 difference wipes out A’s $100 advantage and puts B ahead by $200. Count each model once. If a supplier lists a rebuild surcharge, add it to their preparation fee before entering the full rebuild rate.

## Resolve the disputed chair

Ask both suppliers to open the same authorised files. Pick a clean export, an older export and a drawing. For each one, write down what the supplier can reuse, what is missing and which price applies. A file extension alone tells you little about missing geometry.

Suppose the older export omits a support under the seat. Ask to see the underside in the original drawing and the test viewer. Agree whether restoring that part is covered by preparation. Record the classification and its price before authorising the batch.

If A can prepare the chair and B must rebuild it, compare **A at five** ($16,700) with **B at six** ($17,160). The shared six-file scenario would have led you to the other supplier. The calculator's crossover assumes both suppliers agree on the count.

For a scoped estimate, bring your model count, a public product page and the disputed change. [See how NGL Studio separates finish changes from new geometry](https://nglabstudio.com/insights/3d-product-viewer-development-cost/?utm_source=github&utm_medium=referral&utm_campaign=studio_rebuild_20261222&utm_content=guide#model-preparation) and use **Discuss a project**. Keep private files and credentials out of the first message.

NGL Studio is a brand of North Growth Lab LLC.
