# KSeF FA(3) · kwota brutto i kwota do zapłaty

Trzy faktury mają identyczne pole P_15. Test sprawdza, czy po imporcie da się nadal odróżnić brak pola DoZaplaty, jawne zero oraz kwotę powiększoną o kaucję.

## Co powinien zachować importer

W wierszu `deposit` różnica wynosi 76,00 PLN. W wierszu `explicit-zero` wartość 0,00 pozostaje zerem. Pusta komórka w `no-field` oznacza brak elementu w źródle. Warto powtórzyć te trzy przypadki po serializacji i ponownym odczycie danych. Podstawianie kwoty brutto w każdym przypadku gubi tę różnicę.

Wiersz `payment-recorded` ma tę samą wartość DoZaplaty co `deposit`, ale odnotowano już wpłatę. To przypadek kontrolny. Zgodność danych z dokumentem nie przesądza o saldzie ani o zleceniu przelewu.

**English.** The test checks whether an importer preserves absent, explicit zero and deposit-adjusted values across a round trip. The payment marker is synthetic. These rows describe field preservation only.

## Run the example offline

From the repository root, run this command with Python 3.9 or later.

```sh
python3 compare.py ksef/expected.csv ksef/observed.csv
```

[Reference snapshot](expected.csv) · [Synthetic comparison](observed.csv) · [How the reader works](../README.md#use-your-own-csv-files)

Expect exit code 1 and **3 differing cases**. The CSV rows are small, deliberately constructed tests. They describe possible outcomes, without claiming a reproduction in the upstream software.

## Related files

[Przykładowe pliki do porównania](https://review.worksbienstudios.com/ksef/) · [English](https://review.worksbienstudios.com/ksef/en/)


Use the linked site's own templates for its free preview. The two snapshots above are for the offline comparison.

## API

[Przykład GraphQL](../api/ksef-preflight/) · [GraphQL guide](../api/)
