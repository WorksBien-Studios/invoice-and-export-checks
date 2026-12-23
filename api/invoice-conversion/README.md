# UBL and CII invoice comparison

[Example request](request.json) · [Expected data](expected.json) · [GraphQL schema](schema.graphql) · [Status request](status.json)

This is a **negative test**. The [announced rule](../../france/) requires the VAT accounting currency (BT-6) to differ from the invoice currency (BT-5) when supplied. The sample deliberately uses EUR for both and provides one VAT total. The selected EXTENDED-CTC-FR 1.4.0.04 BR-53 check changes from PASS to FAIL. API 1.1.0 returns `BR53_CHANGED` for that comparison. It also reports `BT6_EQUALS_BT5_UBL` and `BT6_EQUALS_BT5_CII` separately for the two affected formats. A second EUR total does not clear either flag. Omit the optional `taxCurrency` on both sides in this synthetic fixture to see a matching case.

Match one source and converted invoice locally. Use signed integer strings in minor currency units (up to 18 digits), decimal strings for rates, and uppercase currency codes. Preserve shared temporary positive line numbers across both formats. Supply 1–500 lines, 1–10 tax totals and 1–100 VAT breakdown entries per side. This is a comparison of selected terms. Run full standards validation separately.

[How to run the example](../) · [English guide](https://apis.worksbienstudios.com/invoice-conversion/) · [Exemple GraphQL](https://apis.worksbienstudios.com/invoice-conversion/fr/) · [RapidAPI plans](https://rapidapi.com/WorksBienStudiosInc/api/compare-ubl-and-cii-invoices/pricing)
