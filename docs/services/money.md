# Money

Entries are acts in the Stream log. The journal and balances are worked out
from them each time; nothing else is stored.

| Route | Required | Optional |
|---|---|---|
| `/api/money/currency` | code (three capitals) | |
| `/api/money/enter` | phrase, amount (whole cents), date, note | party, first_account, second_account |
| `/api/money/reverse` | entry, reason | |
| `/api/money/journal` | board | start, end |

Only the board owner records money. A `phrase` is one of the 56 in
`money/phrases.py`, which fixes both categories and which side each takes.
Amounts assume two decimal places. A currency is chosen per board and stays once
anything is entered. A mistake is reversed, once, by a later entry.

Not yet: money entered on a device, tax, kernel books and posting grants, and
conversion between currencies. These entries are not kernel postings and claim
no conformance to Gen Spec 2 section 8.
