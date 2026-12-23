# Compare Takeout series and an Immich inventory

[Path collision discussion](https://github.com/simulot/immich-go/issues/1473) · [Duplicate verification](https://github.com/simulot/immich-go/issues/1332)

Run in the parent workflows directory. Use trusted exports only. Provide all ZIP parts as distinct arguments, a complete JSON array of authorized Immich asset responses and, for album checks, one folder for each album in scope. Do not send credentials.

```sh
python3 inventory.py takeout first.zip second.zip > takeout.csv
python3 inventory.py immich assets.json trip/ family/ > immich.csv
python3 inventory.py compare takeout.csv immich.csv
```

### Album membership in Immich 3.4.1 and 4.0.1

Album details alone do not list the members. Keep all files local. For each album, save the album response as `album.json` in its own folder. It must have `id`, `albumName` and `assetCount`. Use a unique, consistent alias for each album on both sides, especially if two albums share a title.

Using your authorized export tool, save the complete responses from `POST /api/search/metadata` for **one album ID at a time**. Start with the following body, substituting the album UUID.

```json
{"filter":{"albumIds":{"any":["<album UUID>"]}}}
```

Save pages in order as `1.json`, `2.json` and so on. For each non-null `assets.nextCursor`, repeat the same filter with that value in the top-level `cursor` field. Preserve the two pagination fields and the per-page count. A final page must have null `nextCursor` and `nextPage`. A zero-member album still needs one complete empty page. Numbered pages from older searches with both fields also work. The older single-file input with `albumName` and an embedded `assets` array remains supported.

Use the same account, scope and snapshot throughout. Check archived, hidden, shared and partner assets separately. A page cannot prove which filter produced it. Keep the folder and album ID paired correctly. Missing pages, duplicate assets, unknown IDs or inconsistent totals require a fresh export. For presence checks only, omit the album arguments. Do not interpret absent album inputs as evidence of lost memberships.

[3.4.1 search response](https://github.com/immich-app/immich/blob/v3.4.1/server/src/dtos/search.dto.ts) · [4.0.1 album response](https://github.com/immich-app/immich/blob/v4.0.1/server/src/dtos/album.dto.ts) · [4.0.1 search response](https://github.com/immich-app/immich/blob/v4.0.1/server/src/dtos/search.dto.ts)

### Reading the results

The presence pass compares content identifiers, even when two series use the same path or size. Identical references collapse for that pass. Inspect unexpected files, including extensionless clips, before treating them as missing photos. Asset checksums must be base64 SHA-1. Hashes here are inventory identifiers only.

For relationship checks, align album aliases on both sides. The folder name is a hint. Review year folders in other languages, filenames, edited versions and sidecars. The helper reads exact matching sidecars in the same ZIP. It leaves uncertain capture dates and source motion references as ?. Replace ? with a verified timestamp including its offset, a partner hash, or a dash for known absence of motion. Blank source time or motion skips that check. Do not infer motion pairs by basename alone.

The included example flags one missing original, two album differences, a changed capture time and a disconnected video. Use [the optional report](https://review.worksbienstudios.com/immich/) in batches of 5,000 rows or fewer per table, keeping all album memberships and linked pairs together. The GraphQL sample checks a single original. Always retain the backups.
