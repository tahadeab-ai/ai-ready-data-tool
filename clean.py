import argparse
import csv
import re
from pathlib import Path


FIXTURE = Path(__file__).resolve().parent / "fixtures" / "synthetic_sales.csv"


def normalize_columns(header):
    normalized = []
    for name in header:
        name = name.strip().lower()
        name = re.sub(r"[^\w\s]", "", name)
        name = re.sub(r"\s+", "_", name.strip())
        normalized.append(name.strip("_"))
    return normalized


def read_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as source:
        reader = csv.reader(source, strict=True)
        header = normalize_columns(next((row for row in reader if row), []))
        if not header or any(not name for name in header):
            raise ValueError("CSV must have a header with non-empty column names.")
        if len(set(header)) != len(header):
            raise ValueError("CSV column names must be unique after normalization.")

        rows = []
        for row in reader:
            if not row:
                continue
            if len(row) != len(header):
                raise ValueError(f"CSV row ending on line {reader.line_num} has the wrong number of fields.")
            rows.append(row)
    return header, rows


def main():
    parser = argparse.ArgumentParser(description="Validate the bundled synthetic CSV.")
    parser.parse_args()
    try:
        header, rows = read_rows(FIXTURE)
    except UnicodeError:
        parser.exit(1, "Validation failed: expected UTF-8 CSV.\n")
    except ValueError as exc:
        parser.exit(1, f"Validation failed: {exc}\n")
    except (OSError, csv.Error):
        parser.exit(1, "Validation failed: could not read a well-formed bundled CSV.\n")

    print(f"Validated synthetic CSV: {len(rows)} rows, {len(header)} columns.")


if __name__ == "__main__":
    main()
