# Can a customer still request the same service after a website redesign?

Hand the new site to someone who has only an old bookmark and a task. For this first-party North Growth Lab example the task is: *I already have a business website. Find what a redesign covers and how to enquire.*

## A real route you can repeat

On 10 December 2026 the [old web design address](https://www.northgrowthlab.com/web-design-development) returned a permanent HTTP 308 redirect to the services catalogue. The catalogue is a genuine browsing decision for the customer. They still need to find the redesign service and its enquiry route.

| Starting point | What the customer looks for | Expected result |
| --- | --- | --- |
| An old bookmark ending in `/web-design-development` | The site should take them to an appropriate starting point. | A single 308 to `/services`. The catalogue responds 200 and declares itself canonical. |
| The services catalogue | “Website Redesign & Rebuild Services” | The link opens `/website-redesign-services`. The service page responds 200 and declares itself canonical. |
| The redesign service | “Discuss your website redesign ↗” | The link opens `/contact`. The contact page responds 200 and declares itself canonical. |

### Run the four read-only requests

Download [the checker](check_move.py) and [its example settings](journey.json) to the same folder. With Python 3 and curl installed, run:

```sh
python3 check_move.py
```

For your own project, copy the settings, enter the old URL and list the expected pages in order. For each page that leads to another, copy the link text exactly as it appears in the initial HTML. Run `python3 check_move.py your-journey.json`. A failed expectation exits with status 1 and prints the observed difference. For instance, if the old bookmark lands on the homepage while your settings specify the service catalogue, the check stops at that first redirect.

This example checks an agreed **single permanent redirect**, a direct 200 response and one HTML canonical on each destination, and the named links between them. It reads UTF-8 HTML and leaves forms untouched. Pages that build their links entirely in JavaScript need a separate rendered-browser review.

### Finish the check with a buyer

Give a reviewer the old bookmark on their phone and read them the task above. Let them choose the links. Record which page they reached, what made the service recognisable, and where they hesitated. If they open the enquiry page, ask what service they think the team will discuss. A broad catalogue can pass the automated checks while a buyer still struggles to select the right service.

| Review date and device | First place the reviewer hesitated | Last page or action reached | What the reviewer expected next | Follow-up owner and retest |
| --- | --- | --- | --- | --- |
| | | | | |

Record completed enquiries and their delivery separately, using authorised business records. A redirect check cannot establish whether a lead reached the team or whether Google retained a ranking.

North Growth Lab offers a keep / change / verify worksheet as part of its [website redesign service](https://www.northgrowthlab.com/website-redesign-services?utm_source=github&utm_medium=referral&utm_campaign=ngl_redesign_handover&utm_content=bookmark_check_20261210). Google also documents [how to map URLs during a site move](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes).
