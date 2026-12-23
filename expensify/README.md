# Expensify and QuickBooks Desktop · distinguish a retry from a second posting

Two legitimate card charges can share a date, merchant and amount. Two export attempts can also resolve to one destination transaction. Use distinct destination IDs for each source expense when testing the outcome.

## Useful test controls

- Replay report R1, expense E1 with a simulated timeout after a destination write. Feed acknowledgements Q7 and Q7 into the log. Repeat with Q7 and Q8 instead. Both runs can show one history entry. Only the second has two distinct destination IDs for the same expense.
- Retain two separate expense IDs for two USD 24.75 charges. They must survive even though the values match.
- Include a missing expense as a negative control. In the example one extra posting and one missing posting cancel out in the grand total.

Check the company, report, expense and line or split identity first. A legitimate split can have several lines. A missing join or missing access to the ledger means the result is unknown. Do not retry a live export to run this test.

## Run the example offline

From the repository root, run this command with Python 3.9 or later.

```sh
python3 compare.py expensify/expected.csv expensify/observed.csv
```

[Reference snapshot](expected.csv) · [Synthetic comparison](observed.csv) · [How the reader works](../README.md#use-your-own-csv-files)

Expect exit code 1 and **2 differing cases**. The CSV rows are small, deliberately constructed tests. They describe possible outcomes, without claiming a reproduction in the upstream software.

## Related files

[WorksBien Expensify templates](https://review.worksbienstudios.com/expensify/)
Use the linked site's own templates for its free preview. The two snapshots above are for the offline comparison.
