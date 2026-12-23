# Odoo 18 • register close versus B2C Flow 10

[Transaction case](https://github.com/odoo/odoo/issues/310961) · [Payment case](https://github.com/odoo/odoo/issues/310983) · [Proposed fix](https://github.com/odoo/odoo/pull/311441)

Two independent examples use different dates so their totals cannot be mistaken for one cash close. The tiny XML excerpts contain the fields used in the comparison. They are not complete filing documents.

| Day | Field | Close | Report | Report less close |
|---|---|---:|---:|---:|
| December 16 | Taxable base | 37.50 | 231.25 | +193.75 |
| December 16 | VAT | 7.50 | 46.25 | +38.75 |
| December 17 | Collected | 120.00 | 141.82 | +21.82 |

Use the same issuer, reporting scope, dates and currency. Sum signed sales and refunds, then group by day, currency and percentage rate across the selected registers. Enter one row per group. Compare the base and VAT together. Compare collections on payment dates. Keep unknown or out-of-scope measures empty. Zero means an actual zero.

To replay the example, run `python3 -m zipfile -c flow.zip transaction.xml payment.xml` in this folder. Use [close.csv](close.csv) and that ZIP for the optional [hosted comparison](https://review.worksbienstudios.com/odoo/en/). Exclude personal header data, individual invoices and overlapping revisions. The comparison cannot determine which amount should be filed.

**Français** — Consultez les écarts par jour, devise et taux. Les deux exemples sont indépendants. Les remboursements diminuent la base. Ne confondez pas une case vide avec un montant nul. Les totaux du flux se comparent à la clôture correspondante. [Aperçu en français](https://review.worksbienstudios.com/odoo/).

The GraphQL example compares a single matched group. Amounts use integer millionths as text (37.50 becomes 37500000). The API receives totals, never XML.
