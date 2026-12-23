# BR-53 · Devise de la facture et devise de comptabilisation de la TVA

**Si BT-6 est renseigné, sa valeur doit être différente de BT-5** dans la révision annoncée sur [France_RFE #114](https://github.com/fnfempe/France_RFE/issues/114#issuecomment-7999175482). Lorsque la facture et la TVA sont toutes deux en EUR, le cas témoin utilise BT-5 = EUR, sans BT-6, avec un seul montant de TVA (BT-110). Ajouter un deuxième montant en EUR ne corrige pas l’égalité des devises.

## Cas de test

| Cas | BT-5 | BT-6 | Montants de TVA | Résultat attendu pour la règle annoncée |
|---|---|---|---|---|
| `absent` | EUR | absent | 1 en EUR | Aucun écart de devise |
| `same-one` | EUR | EUR | 1 en EUR | Signaler BT-6 identique à BT-5 |
| `same-two` | EUR | EUR | 2 en EUR | Signaler la même erreur, quel que soit l’ordre des montants |
| `different-one` | USD | EUR | 1 en USD | Devises distinctes, mais il manque BT-111 en EUR |
| `different-two` | USD | EUR | 1 en USD et 1 en EUR | BT-110 en USD et BT-111 en EUR |

Les colonnes des CSV indiquent les anomalies relevées (`yes` ou `no`). `check_currency_equality` signale que BT-6 répète BT-5. `check_amount_count` simule un simple comptage qui signale moins de deux montants en présence de BT-6. Dans `observed.csv`, le cas négatif `same-two` laisse volontairement passer l’égalité. C’est l’unique écart à détecter.

## Pourquoi les résultats BR-53 peuvent différer

Dans le profil EXTENDED-CTC-FR **1.4.0.04**, le contrôle [UBL](https://github.com/fnfempe/France_RFE/blob/97ba0f3d4ef2abed5780e9490d5c3a2be832ab1d/FNFE_RFE_INVOICE/UBL/EXTENDED-CTC-FR/schematron/EXTENDED-CTC-FR-UBL.sch#L145) cherche un montant de TVA dans la devise de BT-6. Le contrôle [CII](https://github.com/fnfempe/France_RFE/blob/97ba0f3d4ef2abed5780e9490d5c3a2be832ab1d/FNFE_RFE_INVOICE/CII/EXTENDED-CTC-FR/schematron/EXTENDED-CTC-FR-CII.sch#L71) vérifie aussi que les devises sont distinctes. Pour `same-one`, le contrôle BR-53 isolé passe donc en UBL et échoue en CII. Conserver la version du profil et le résultat brut de chaque validateur pour comparer les versions.

**English.** Under the announced revision, omit BT-6 when the currencies coincide. If supplied, BT-6 must differ from BT-5. Both same-currency rows are negative tests. A second EUR amount cannot resolve the error.

## Run the example offline

From the repository root, run this command with Python 3.9 or later.

```sh
python3 compare.py france/expected.csv france/observed.csv
```

[Reference snapshot](expected.csv) · [Synthetic comparison](observed.csv) · [How the reader works](../README.md#use-your-own-csv-files)

Expect exit code 1 and one difference in `same-two`, column `check_currency_equality`. The script compares synthetic CSV results. Use a full validator for invoice compliance.

## Related files

[Exemples de fichiers](https://review.worksbienstudios.com/france/) · [English](https://review.worksbienstudios.com/france/en/)

Use the linked site's own templates for its free preview. The two snapshots above are for the offline comparison.

## API

[Exemple GraphQL](../api/invoice-conversion/) · [GraphQL guide](../api/)
