# FatturaPA · ritenuta in fatture provvisorie dello stesso fornitore

Con un unico fornitore configurato per la ritenuta, alternare due documenti di acquisto. Il primo contiene DatiRitenuta e il secondo ne è privo. Ripetere la prova in ordine inverso.

## Prova proposta per Electronic Invoice for Italy

Usare bozze nuove per le sequenze A → B e B → A, senza cambiare la scheda fornitore. La cella vuota indica l’assenza del dato. Il file di riferimento descrive il comportamento richiesto per B, con avviso e senza compilazione automatica.

Se B presenta 20,00 in entrambe le sequenze, controllare il valore predefinito del fornitore. Se succede soltanto dopo A, verificare anche lo stato condiviso fra le due elaborazioni. Registrare l’avviso separatamente dall’importo per rilevare una correzione parziale.

Il test riguarda la creazione della bozza. Non stabilisce se sia dovuta una ritenuta e non richiede registrazioni contabili.

**English.** Reversing two imports separates order-dependent carryover from an unconditional default. The reference rows specify the suggested warning behaviour. No running ERP is required.

## Run the example offline

From the repository root, run this command with Python 3.9 or later.

```sh
python3 compare.py italy/expected.csv italy/observed.csv
```

[Reference snapshot](expected.csv) · [Synthetic comparison](observed.csv) · [How the reader works](../README.md#use-your-own-csv-files)

Expect exit code 1 and **2 differing cases**. The CSV rows are small, deliberately constructed tests. They describe possible outcomes, without claiming a reproduction in the upstream software.

## Related files

[File di esempio](https://review.worksbienstudios.com/italy/) · [English](https://review.worksbienstudios.com/italy/en/)


Use the linked site's own templates for its free preview. The two snapshots above are for the offline comparison.
