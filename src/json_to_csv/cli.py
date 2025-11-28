"""Command-line interface for the json_to_csv package."""
from __future__ import annotations

import argparse
import json
import sys
from typing import Optional

from . import json_to_csv_rows, write_csv


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="json-to-csv",
        description="Convert nested JSON (any depth) into flat CSV.",
    )
    parser.add_argument(
        "input",
        help="Path to the input JSON file. Use '-' to read from stdin.",
    )
    parser.add_argument(
        "output",
        nargs="?",
        default=None,
        help="Optional output CSV file. Defaults to stdout if omitted.",
    )
    return parser.parse_args(argv)


def main(argv: Optional[list[str]] = None) -> None:
    args = parse_args(argv)

    if args.input == "-":
        data = json.load(sys.stdin)
    else:
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)

    rows = json_to_csv_rows(data)
    write_csv(rows, args.output)


if __name__ == "__main__":
    main()
