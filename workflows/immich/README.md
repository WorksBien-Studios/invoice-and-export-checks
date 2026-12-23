# Compare Takeout series and an Immich inventory

[Path collision discussion](https://github.com/simulot/immich-go/issues/1473) · [Duplicate verification](https://github.com/simulot/immich-go/issues/1332)

Run in the parent workflows directory. Use trusted exports only. Provide all ZIP parts as distinct arguments, a complete JSON array of authorized Immich asset responses and, optionally, full album responses with albumName and assets. Do not send credentials.

```sh
python3 inventory.py takeout first.zip second.zip > takeout.csv
python3 inventory.py immich assets.json album-one.json album-two.json > immich.csv
python3 inventory.py compare takeout.csv immich.csv
```

The presence pass compares content identifiers, even when two series use the same path or size. Identical references collapse for that pass. Inspect unexpected files, including extensionless clips, before treating them as missing photos. Asset checksums must be base64 SHA-1. Hashes here are inventory identifiers only.

For relationship checks, align album aliases on both sides. The folder name is a hint. Review year folders in other languages, filenames, edited versions and sidecars. The helper reads exact matching sidecars in the same ZIP. It leaves uncertain capture dates and source motion references as ?. Replace ? with a verified timestamp including its offset, a partner hash, or a dash for known absence of motion. Blank source time or motion skips that check. Do not infer motion pairs by basename alone.

The included example flags one missing original, two album differences, a changed capture time and a disconnected video. Use [the optional report](https://review.worksbienstudios.com/immich/) in batches of 5,000 rows or fewer per table, keeping all album memberships and linked pairs together. The GraphQL sample checks a single original. Always retain the backups.
