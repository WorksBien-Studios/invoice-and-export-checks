"""Compare two small CSV snapshots on case_id. Python 3.9+, standard library only."""
import argparse
import csv
import io
import json
import sys
from pathlib import Path

MAX_BYTES = 4 * 1024 * 1024
MAX_ROWS = 10_000
KEY = "case_id"


def table(path):
    if not path.is_file():
        raise ValueError("Expected a regular file")
    with path.open("rb") as handle:
        data = handle.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES or b"\x00" in data:
        raise ValueError("Use UTF-8 CSV up to 4 MiB without NUL characters")
    reader = csv.reader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    header = next(reader, [])
    if (KEY not in header or not 2 <= len(header) <= 40 or
            len(set(header)) != len(header) or
            any(not h or h != h.strip() or not h.isascii() or not h.isidentifier() for h in header)):
        raise ValueError("Provide case_id and unique ASCII column names")
    rows = {}
    for row in reader:
        if len(row) != len(header) or any(len(cell) > 1024 for cell in row):
            raise ValueError(f"Wrong field count or long cell near line {reader.line_num}")
        record = dict(zip(header, row))
        key = record.pop(KEY)
        if not key or key.strip() != key or key in rows:
            raise ValueError(f"Blank, padded or repeated case_id near line {reader.line_num}")
        if len(rows) >= MAX_ROWS:
            raise ValueError("Use at most 10,000 data rows")
        rows[key] = record
    return set(header), rows


def compare(expected, observed):
    fields, left = table(expected)
    others, right = table(observed)
    if fields != others or not left:
        raise ValueError("Use the same columns and at least one expected row")
    changes = []
    for key in sorted(left.keys() | right.keys()):
        if key not in right:
            changes.append({KEY: key, "status": "missing"})
        elif key not in left:
            changes.append({KEY: key, "status": "unexpected"})
        else:
            columns = sorted(c for c in left[key] if left[key][c] != right[key][c])
            if columns:
                changes.append({KEY: key, "status": "changed", "columns": columns})
    return changes


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("expected", type=Path)
    p.add_argument("observed", type=Path)
    opts = p.parse_args()
    try:
        changes = compare(opts.expected, opts.observed)
    except (ValueError, OSError, csv.Error) as problem:
        print(json.dumps({"error": str(problem)}), file=sys.stderr)
        return 2
    print(json.dumps(changes, indent=2))
    return int(bool(changes))


if __name__ == "__main__":
    sys.exit(main())
