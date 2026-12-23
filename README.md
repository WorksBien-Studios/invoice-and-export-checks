# Invoice and export checks

Two exports can have the same total and the wrong transactions. Try the [Shopify example](shopify/). Four captures on each side add to CAD 79.96. One ID disappeared, another appeared and a third changed status.

This repository includes seven **free, offline regression examples** and a small CSV comparison script. Python 3.9 or newer is sufficient. No package installation, sign-in, network request or live connector is needed.

## Try a comparison

Download the [sample repository ZIP](https://github.com/WorksBien-Studios/invoice-and-export-checks/archive/refs/heads/main.zip), extract it, then run these commands from the extracted directory.

```sh
python3 compare.py shopify/expected.csv shopify/observed.csv
python3 compare.py shopify/expected.csv shopify/refreshed.csv
python3 -m unittest -v
```

The first two commands deliberately exit with code 1. The first flags `020-12`, `020-13` and `020-15`. After the simulated refresh, only `020-15` remains. The tests should pass. On Windows, use `py -3` in place of `python3`.

## Choose an example

| Workflow | What to check | Differences |
|---|---|---:|
| [Shopify → BigQuery](shopify/) | Equal totals hiding missing, additional or stale transactions after sync | 3 |
| [KSeF FA(3) · Polska](ksef/) | Empty, zero and deposit-adjusted amounts after import | 3 |
| [Expensify → QuickBooks Desktop](expensify/) | A repeated acknowledgement versus two destination IDs | 2 |
| [UBL → CII / Factur-X · France](france/) | A second VAT amount cannot fix identical invoice and VAT accounting currencies | 1 |
| [Shopware ZUGFeRD · Deutschland](shopware/) | Article numbers before and after a product change | 2 |
| [Vyúčtování dotace · Česko](grants/) | Split funding, two payments and attachment permissions | 3 |
| [FatturaPA → Business Central · Italia](italy/) | Withholding defaults when two documents arrive in reverse order | 2 |

Each example has a short test plan, a reference CSV and a synthetic CSV with deliberately introduced differences. The [expected results](results.json) are provided for automated tests. These are small representations of observations. A passing comparison alone cannot establish successful upstream processing or compliance.

## Use your own CSV files

Use a local working folder outside your Git checkout. Pass two UTF-8 comma-separated files with the same unique column names, including a unique, nonempty `case_id`. Header order and row order can differ. Use simple ASCII identifiers for headers. Make the key identify one observation, including the line, attempt or test variant when appropriate.

```sh
python3 compare.py /path/to/reference.csv /path/to/current.csv
```

The script compares text exactly, preserving leading zeros. Blank and zero differ. Normalize timestamps and decimal formatting before comparing. Each file can contain up to 10,000 rows, 40 columns, 1,024 characters per cell and 4 MiB. Supply at least one reference row.

| Exit | Meaning |
|---|---|
| 0 | No differences |
| 1 | Differences found. JSON reports each case ID and any changed column names. |
| 2 | Invalid input or a file could not be read |

Keep identifiers, console output and file paths private. Use invented examples in public issues. Never attach customer invoices, exports, credentials or payment details.

## More local workflow checks

[Four worked examples](workflows/) cover QField offline inventories, Odoo Flow 10 register totals, Immich archive comparisons and podcast scheduling. The local inventory helper uses only Python’s standard library.

## Optional GraphQL examples

The [API examples](api/) include public schemas, fictional requests and expected results. Read them offline for free. Running a live comparison uses a paid RapidAPI plan. The CSV script and fixtures work without a subscription.

## Related file reviews

WorksBien Studios Inc. maintains these examples and the [hosted review tools](https://review.worksbienstudios.com/). The site has separate input templates for each workflow, a free summary and optional paid reports. The CSV reader here works independently. Hosted processing requires uploading files. Only use records you are authorized to share.
