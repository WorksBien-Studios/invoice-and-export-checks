# KSeF supplier payments

[Example request](request.json) · [Expected data](expected.json) · [GraphQL schema](schema.graphql) · [Status request](status.json)

The proposed transfer is 173946 grosze. With a 7600 grosze deposit the supplier invoice states 181546 grosze due. Expect `PAYMENT_MISMATCH` and a positive difference of `7600`. Change `proposed` to `"181546"` for a matching case.

Use one locally matched standard FA(3) VAT invoice with an explicit amount due. Use unsigned integer strings for minor units (up to 18 digits), three uppercase currency letters and up to 100 charges and 100 deductions. Include stated subtotals where available. Flag previous payments and discounts. Exclude advances, credits and corrections. A null difference calls for review. A negative difference is an excess. A match is never a payment authorization.

[How to run the example](../) · [English guide](https://apis.worksbienstudios.com/ksef-preflight/) · [Przykład GraphQL](https://apis.worksbienstudios.com/ksef-preflight/pl/) · [RapidAPI plans](https://rapidapi.com/WorksBienStudiosInc/api/check-ksef-supplier-payments/pricing)
