# ZUGFeRD · Artikelnummer aus der Bestellung prüfen

Zwei Bestellpositionen können dasselbe Produkt zu unterschiedlichen Zeitpunkten referenzieren. Ein Vergleich nur mit den heutigen Produktdaten übersieht den historischen Unterschied.

## Wiederholbarer Test

1. Artikel mit Nummer `00043` bestellen. Nummer in `00044` ändern und erneut bestellen. Beide Rechnungen erst dann erzeugen. Das XML der ersten Bestellung sollte die frühere Nummer enthalten. Die zweite dient als Kontrolle.
2. Das Produkt in einer isolierten Testumgebung entfernen. Die gespeicherte Artikelnummer der ersten Bestellung bleibt der Vergleichswert. Im Beispiel fehlt sie in der dritten XML-Ausgabe.
3. Bei einer älteren Bestellposition ohne gespeicherte Nummer den Rückgriff auf das vorhandene Produkt getrennt prüfen. Die Übereinstimmung mit dem aktuellen Produkt belegt keinen historischen Wert.

Die Spalte `historical_gtin` bleibt bewusst offen. Ohne historischen Beleg für die GTIN lässt sich BT-157 nicht aus BT-156 ableiten. Beide Dokumentpfade und den sichtbaren PDF-Text getrennt prüfen.

**English.** Generate invoices for two orders placed on either side of a SKU rename, while the current product is identical for both. Check the XML identifier against each order separately. The fallback row only tests the selected fallback behaviour.

## Run the example offline

From the repository root, run this command with Python 3.9 or later.

```sh
python3 compare.py shopware/expected.csv shopware/observed.csv
```

[Reference snapshot](expected.csv) · [Synthetic comparison](observed.csv) · [How the reader works](../README.md#use-your-own-csv-files)

Expect exit code 1 and **2 differing cases**. The CSV rows are small, deliberately constructed tests. They describe possible outcomes, without claiming a reproduction in the upstream software.

## Related files

[Beispieldateien](https://review.worksbienstudios.com/shopware/) · [English](https://review.worksbienstudios.com/shopware/en/)


Use the linked site's own templates for its free preview. The two snapshots above are for the offline comparison.
