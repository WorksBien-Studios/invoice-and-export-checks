# Compare a QField package with the intended source

[Offline copy returning success](https://github.com/qgis/QGIS/issues/67103) · [Relative path discussion](https://github.com/opengisch/qfieldsync/issues/684)

From the parent workflows directory, use Python 3.9 or newer on a trusted local project after closing GIS software.

```sh
python3 inventory.py maps reference/project.qgs qfield/layers.csv > intended.csv
python3 inventory.py maps field/project.qgz qfield/layers.csv > packed.csv
python3 inventory.py compare intended.csv packed.csv
```

Adapt layers.csv to select unique layer names, type and a stable business key shared by both tables. Use a reference copy already clipped to the exact intended area and filters. Do not compare provider row numbers assigned during export. Use an explicit relative path like ./data.gpkg|layername=parcels. Absolute paths, remote services, unrecognized providers and filtered sources need manual review. Raster checks use file bytes. External layers have no offline guarantee.

The final command compares layer-name presence only. For each selected layer, check status first. Then compare count, ids and fields in the two CSVs. The ID digest uses sorted unique text ID values. The field digest uses sorted name/type pairs. Each record is encoded as compact UTF-8 JSON with one LF and the stream is measured with SHA-256. Geometry, field values, styles and rendering are outside these checks.

The sample files use synthetic digests. Parcels lost 2,136 features and its ID digest changed. Hills references an outside file. Roads matches. A successful packaging return value cannot replace opening a fresh copy in airplane mode.

[Optional hosted layer report](https://review.worksbienstudios.com/qfield/) · The GraphQL sample compares one layer. The helper never uploads project data.
