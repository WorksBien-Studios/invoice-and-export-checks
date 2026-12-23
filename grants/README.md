# Vyúčtování dotace · rozdělený doklad a dvě úhrady

Faktura na 12 000 Kč je rozdělena na 7 000 Kč pro zdroj A a 5 000 Kč pro zdroj B. Dvě úhrady činí 4 000 a 8 000 Kč. Test ukazuje, jak se může po spojení tabulek částka v soupisce zdvojnásobit.

## Kontrola soupisky

Každý řádek je samostatný výsledek filtru. Řádky se nesčítají. U zdroje A mají být k jednomu dokladu dvě potvrzení o úhradě, částka k doložení však zůstává 7 000 Kč. Při stejném filtru u zdroje B je to 5 000 Kč. Přidání dimenze projektu k úhradě nesmí vytvořit další náklad.

Pro kontrolu oprávnění zopakujte export A s uživatelem bez přístupu ke skenu. Částka zůstane stejná. V archivu nesmí být sken ani funkční odkaz na něj. Řádky `reversed` a `internal` slouží jako samostatné kontroly úplného storna a interního dokladu. Konkrétní požadavky na přílohy určuje poskytovatel dotace.

**English.** A two-way split joined to two payments gives four rows. Check the claim once per funding source. Verify that removing attachment access changes the exported files without changing the permitted totals.

## Run the example offline

From the repository root, run this command with Python 3.9 or later.

```sh
python3 compare.py grants/expected.csv grants/observed.csv
```

[Reference snapshot](expected.csv) · [Synthetic comparison](observed.csv) · [How the reader works](../README.md#use-your-own-csv-files)

Expect exit code 1 and **3 differing cases**. The CSV rows are small, deliberately constructed tests. They describe possible outcomes, without claiming a reproduction in the upstream software.

## Related files

[Ukázkové soubory](https://review.worksbienstudios.com/grants/) · [English](https://review.worksbienstudios.com/grants/en/)


Use the linked site's own templates for its free preview. The two snapshots above are for the offline comparison.
