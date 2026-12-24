# Can sales still quote the lamp a buyer saved?

A buyer picks four brass lamps in a 3D configurator. Before sales replies, the catalogue changes. A screenshot shows the colour, but it cannot tell the salesperson which price list the buyer saw.

[Download the offline exercise](https://github.com/bubnovev-create/bubnovev-create/raw/refs/heads/main/ngl-studio/saved-quote/saved-quote.html) and open it in your browser. The drawing is a two-dimensional illustration. The exercise models the handoff after selection. It uses fictional USD estimates and keeps the records in memory until you switch scenarios, restart or close the file. No customer details or uploads are needed.

## Give two suppliers the same request

Start each test with request **L42**, revision 1. The customer saw SKU **ARC40-BR**, four brushed brass lamps at $180 each, in catalogue 07. Sales should always be able to recover that $720 estimate.

| Change after saving | Buyer should see | Sales should keep |
| --- | --- | --- |
| Nothing changes | The same lamp and $720 total | A single record |
| Catalogue 08 lists brass at $195 | The same SKU, a $780 total and the $60 increase before saving | The original record and a second revision only if saved |
| Catalogue 09 drops brass | The original finish marked unavailable, with no automatic replacement | The original request, even if the buyer walks away |
| Buyer selects ink black at $170 | **ARC40-BK** and $680, a $40 reduction | A second record for black once saved, with the original brass record intact |

Choose **Download review notes** at any step. Compare the saved text with an anonymised example from each supplier. Ask where the product ID, quantity, currency, unit price and catalogue revision live when the viewer cannot load. An animation of the new lamp cannot answer that question.

This example assumes an indicative estimate that requires review after a price change. If your business holds a price for a fixed period, agree on the expiry time and repeat the test just before and after it.

## What belongs in the estimate?

Ask for three separate line items.

1. **Another finish on the same shape.** Who supplies the material sample, assigns the stock code and updates the still image?
2. **A new lamp with a taller shade.** Which model, framing and mobile checks need repeating?
3. **A change to the quoting rules.** Which system stores the saved request? Who handles retired items, price changes and the sales copy?

If you only need a shopper to inspect the product, leave the saved estimate out of the first release. If sales must follow up later, put the four checks above in the acceptance criteria before comparing prices.

[Scope an interactive product website with NGL Studio](https://nglabstudio.com/interactive-website-development/?utm_source=github&utm_medium=referral&utm_campaign=studio_saved_guide_20261224#scope). Bring one example product, one unavailable option and the fields your sales team needs. Use fictional values or redact customer details.

NGL Studio is a brand of North Growth Lab LLC.
