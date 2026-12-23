# BR-53 · comparer les devises en UBL et en CII

Le cas où BT-5 et BT-6 sont identiques permet de distinguer deux contrôles. Le premier porte sur les devises, le second sur le nombre et le rôle des montants de TVA.

## Cas discriminant

Pour `same-two`, conserver les deux montants et la même devise, puis inverser l’ordre des deux montants. Avec deux montants en EUR, une recherche par code devise seul donne toujours deux candidats pour BT-110 et BT-111. L’ordre ne doit pas décider du rôle. Si les autres éléments ne permettent pas de le déterminer, signaler l’ambiguïté.

Le fichier de référence signale séparément l’égalité et l’absence du second montant quand BT-6 est présent. La colonne `check_currency_equality` indique si l’égalité a été signalée. Dans la simulation, le contrôle fondé sur le nombre de montants laisse passer `same-two`. Les deux indicateurs sont des observations de test. Ils ne constituent pas un verdict de conformité.

Conserver le profil, la version des artefacts, la syntaxe et le résultat brut pour chaque validation. Comparer les versions à données constantes.

**English.** Two same-currency amounts can satisfy a count check while leaving the semantic roles ambiguous. Reverse their order to test mapping stability.

## Run the example offline

From the repository root, run this command with Python 3.9 or later.

```sh
python3 compare.py france/expected.csv france/observed.csv
```

[Reference snapshot](expected.csv) · [Synthetic comparison](observed.csv) · [How the reader works](../README.md#use-your-own-csv-files)

Expect exit code 1 and **1 differing cases**. The CSV rows are small, deliberately constructed tests. They describe possible outcomes, without claiming a reproduction in the upstream software.

## Related files

[Exemples de fichiers](https://review.worksbienstudios.com/france/) · [English](https://review.worksbienstudios.com/france/en/)


Use the linked site's own templates for its free preview. The two snapshots above are for the offline comparison.

## API

[Exemple GraphQL](../api/invoice-conversion/) · [GraphQL guide](../api/)
