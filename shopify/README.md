# Shopify transactions after a BigQuery refresh

The source and first warehouse snapshot each have four transactions. Both total CAD 79.96. A count and a sum both pass while a transaction is missing.

## A control for a silent skip

1. Fix one store and a half-open UTC interval. Capture independent transaction IDs and statuses for that interval before refreshing. Check source permissions, completion and pagination first.
2. Use a small, deterministic bulk result in a connector test. Run it just below, exactly at and just above a checkpoint threshold. Include a completed job and a job still running. Retain the emitted IDs and next cursor per run. A successful advance past a known, unconsumed result is the failure to catch.
3. Compare the rows after a retry as well. In the first snapshot, transaction 12 is absent, 13 has a different status and 15 is extra. The supplied refresh recovers 12 and 13. Run the second comparison below. Only 15 remains. Absence from one extract cannot establish deletion.

```sh
python3 compare.py shopify/expected.csv shopify/refreshed.csv
```

The keys here combine a fixed-width order and transaction ID for one synthetic store. With live exports use a stable, collision-free key. Do not treat a bulk job's object count as the expected transaction count.

## Run the example offline

From the repository root, run this command with Python 3.9 or later.

```sh
python3 compare.py shopify/expected.csv shopify/observed.csv
```

[Reference snapshot](expected.csv) · [Synthetic comparison](observed.csv) · [How the reader works](../README.md#use-your-own-csv-files)

Expect exit code 1 and **3 differing cases**. The CSV rows are small, deliberately constructed tests. They describe possible outcomes, without claiming a reproduction in the upstream software.

## Related files

[WorksBien Shopify to BigQuery templates](https://review.worksbienstudios.com/shopify/)
Use the linked site's own templates for its free preview. The two snapshots above are for the offline comparison.
