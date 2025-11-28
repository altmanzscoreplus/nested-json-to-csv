"""JSON to CSV Converter (Infinite Depth)

Core functions for flattening arbitrarily nested JSON structures and
writing them as CSV.

Developed by Business Compass LLC.
MIT Licensed – see LICENSE file.
"""

from __future__ import annotations
import csv
from typing import Any, Dict, List, Union, Tuple, Iterable, Mapping
import sys

JSONType = Any
RowType = Dict[str, Any]


def flatten_json_iterative(obj: JSONType) -> RowType:
    """Flatten a nested JSON-like object into a single-level dict.

    Keys use dot-notation for objects and [index] for lists, e.g.:
      - user.name
      - user.address.street
      - items[0].name
      - items[1].price

    This implementation is *iterative* (stack-based) and safe for
    extremely deep nesting (no recursion depth limit).
    """
    result: RowType = {}
    stack: List[Tuple[JSONType, str]] = [(obj, "")]

    while stack:
        current, parent_key = stack.pop()

        if isinstance(current, Mapping):
            for key, value in current.items():
                new_key = f"{parent_key}.{key}" if parent_key else str(key)
                stack.append((value, new_key))

        elif isinstance(current, list):
            for idx, value in enumerate(current):
                new_key = f"{parent_key}[{idx}]" if parent_key else f"[{idx}]"
                stack.append((value, new_key))

        else:
            final_key = parent_key if parent_key else "value"
            result[final_key] = current

    return result


def json_to_csv_rows(data: JSONType) -> List[RowType]:
    """Convert loaded JSON to a list of flattened rows suitable for CSV.

    - If *data* is a list, each element becomes a separate row.
    - Otherwise, a single row is produced.
    """
    if isinstance(data, list):
        return [flatten_json_iterative(item) for item in data]
    return [flatten_json_iterative(data)]


def _collect_fieldnames(rows: Iterable[RowType]) -> List[str]:
    fields = set()
    for row in rows:
        fields.update(row.keys())
    return sorted(fields)


def write_csv(
    rows: List[RowType],
    out_file: Union[str, None] = None,
) -> None:
    """Write flattened rows to CSV.

    If *out_file* is None, CSV is written to stdout.
    """
    if not rows:
        raise ValueError("No data to write to CSV.")

    fieldnames = _collect_fieldnames(rows)

    if out_file:
        out_stream = open(out_file, "w", newline="", encoding="utf-8")
        close_stream = True
    else:
        out_stream = sys.stdout
        close_stream = False

    writer = csv.DictWriter(out_stream, fieldnames=fieldnames)
    writer.writeheader()
    for row in rows:
        writer.writerow({field: row.get(field, "") for field in fieldnames})

    if close_stream:
        out_stream.close()
