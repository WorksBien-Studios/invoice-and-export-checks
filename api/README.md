# Invoice API examples

| Example | Fictional test | Expected result |
|---|---|---|
| [KSeF supplier payment](ksef-preflight/) | Proposed payment omits a deposit | Shortfall of PLN 76 |
| [UBL and CII](invoice-conversion/) | The same currency is used for two purposes | The selected BR-53 result changes |

## Run in the RapidAPI playground

1. Open the [Polish payment API](https://rapidapi.com/WorksBienStudiosInc/api/check-ksef-supplier-payments) or [French conversion API](https://rapidapi.com/WorksBienStudiosInc/api/compare-ubl-and-cii-invoices). Review the paid plan before subscribing.
2. Open the playground. Paste the `query` string from the matching `status.json` first. Status uses zero Checks. Platform request limits still apply.
3. To run one paid example, paste the `query` from `request.json` into the GraphQL editor and its `variables` object into the variables panel. Run once. Compare the object under `data` for that operation with `expected.json`.
4. Inspect `errors` and `extensions.units`. A completed comparison, including REVIEW, uses one Check. Rejected input returns zero Checks. Repeats count again. Avoid automatic retries after timeouts.

Keep the complete request within 64 KiB. Use fictional or anonymized data only. Do not attach real invoices, payment files, credentials or account identifiers to issues. Keep subscription keys on your server.

[WorksBien API directory](https://apis.worksbienstudios.com/) · [Free CSV examples](../)
