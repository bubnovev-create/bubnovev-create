# A website redesign can cover 100% of past visits and still lose a customer

**North Growth Lab · Migration workshop**

A repair shop includes a warranty URL on a card in every new box. The first shipment leaves next week. An export of last month's site visits shows zero visits to that address. Would you sign off on a migration spreadsheet that leaves it blank?

Try the fictional inventory in [map.csv](map.csv). The shop has already approved where each old path should go. Someone has proposed a redirect for the summer campaign to the homepage. Two other destinations are blank.

## Check the proposal before the site exists

Save [check.py](check.py) and [map.csv](map.csv) in the same folder. Run `python3 check.py` with Python 3.10 or newer. The script reads only the local CSV. Keep customer data out of it.

```text
Approved paths matched: 3/6
Historical visits mapped: 900/1000
Required paths unresolved: 1
/summer | wrong destination | 70 visits | expected /maintenance
/parts | missing | 30 visits | expected /parts/request
/warranty-card | missing (required) | 0 visits | expected /warranty/register
```

The first line gives every URL one vote. The second weights each match by previous visits. The third records a promise the shop has made to customers. All three describe the same proposal.

## Make the report look perfect with two edits

Change the planned path for `/summer` to `/maintenance` and fill in `/parts/request` for `/parts`. Run it again. Your traffic report now says 1,000 of 1,000 visits covered. The card inside each box still points to an unresolved address.

Put `/warranty/register` in the last cell. Now the file has six matches and no unresolved required path. Ask the person who owns packaging to try the actual printed address on a phone once the staging equivalent is available. Record which product they could register and where the journey ended, without submitting a live warranty.

## Adapt the decision to your launch

Get one list from the web team and another from whoever orders packaging, signs and printed receipts. Include future campaigns, agree on required paths and approve each destination before comparing the proposal. A large number of visits should influence test order. Give required paths their own sign-off.

This exercise compares exact path strings for a single host. Use one row per source and a consistent reporting window. Decide separately how to handle retired pages, redirects that depend on query parameters and different domains. A matched row proves agreement on paper. It says nothing about the server response, the page content or how much traffic will return.

The [website redesign brief and migration worksheets](https://www.northgrowthlab.com/insights/website-redesign-brief-template?utm_source=github&utm_medium=referral&utm_campaign=north_printed_paths_20261230) include a place to record launch requirements. Add the person responsible for anything printed well before the release date.

*North Growth Lab is a brand of North Growth Lab LLC. The shop and figures are fictional. The example was prepared using AI and tested with the supplied file.*
