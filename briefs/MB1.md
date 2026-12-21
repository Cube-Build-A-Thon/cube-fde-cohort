# MB1: Data for AI

Released Mon 21 Dec. Due Sun 27 Dec, 11:59 PM ET, so your work is in before the demos in Monday 28 Dec Office Hours. A pull request on your repo plus a 3 to 5 minute Loom (camera on, your own voice).

Get set up in the build setup sessions on Wed 23 Dec and Sun 27 Dec.

## Scenario

A marketplace seller says: "We sell more every month, but we keep less cash." You have six months of their data in seven tables, made by the course's generator with your own seed (`docs/DATA-DICTIONARY.md`). Find out where the money goes and say what you would do first.

Make your data with the generator (`cube-fde-cohort-data`), push it to a separate private repository, and record your seed, the generator version and that repository in `data/README.md`. It is never committed here.

Provider for step 8: any. Trainer and Veda support covers Claude only.

## Do this, with DuckDB

1. Contribution margin by SKU. Name the top 10.
2. Return rate by category.
3. SKUs with under 14 days of stock cover.
4. TACoS (ad spend divided by total sales) by SKU.
5. The 5 worst SKUs by contribution margin, and the cause of each.
6. Reconcile order revenue to the settlement payments. You do this once, here: S05 and SP-D01 teach it, and S05's five questions are these five. Explain the gap to within 1 percent of revenue. Report the second currency apart, not mixed in.
7. List at least 3 data quality problems, how you found each, and what you did about it.
8. Answer three questions a seller would ask, over your cleaned data, with Claude. For each, show the question, what Claude was given, its answer, and whether the answer matches the number you computed in steps 1 to 7. Say where it was wrong or you could not trust it.

## Definitions

- Contribution margin = sales, minus refunds, minus landed cost of the units kept, minus referral fee, minus fulfilment fee, minus storage and aged-inventory fees, minus ad spend tied to the SKU. Cancelled orders are not sales.
- Return rate = units returned / units sold.
- Days of cover = units on hand on the last snapshot / average daily units sold. State the window you used.
- TACoS = ad spend / total sales.

Where the data is unclear, choose, write the choice in `docs/decisions.md`, and keep going.

## Hand in

- Your numbers in `mb1/answers.json` (shape is given; add keys if you need).
- `mb1/README.md` filled in: what it does, how to run it, results, one design decision, prototype label, the question it tests, debt log, Loom link.
- Your SQL or notebook, runnable from a clean clone.
- A pull request using the template, shared with a classmate who reviews it. Review a classmate's too.

## Tests your work must pass

- Margin, rate, cover and TACoS answers land within the tolerance of the answers computed from your own seed's data.
- The reconciliation gap is explained to within 1 percent of revenue.
- At least 3 real data problems are found and handled.
- The three Claude answers are checked against your own numbers.
- No data, keys or secrets in Git.

## The Loom

Show the answer to the founder's question, one number you doubted and how you checked it, and what you would do first.
