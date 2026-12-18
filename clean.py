import argparse
import csv
import re
from pathlib import Path


FIXTURE = Path(__file__).resolve().parent / "fixtures" / "synthetic_sales.csv"
DEFAULT_MAX_FILE_SIZE_BYTES = 50 * 1024 * 1024  # 50 MB
DEFAULT_MAX_ROWS = 1_000_000


def normalize_columns(header):
    normalized = []
    for name in header:
        name = name.strip().lower()
        name = re.sub(r"[^\w\s]", "", name)
        name = re.sub(r"\s+", "_", name.strip())
        normalized.append(name.strip("_"))
    return normalized


def iter_rows(
    path,
    max_file_size_bytes=DEFAULT_MAX_FILE_SIZE_BYTES,
    max_rows=DEFAULT_MAX_ROWS,
):
    """Stream CSV header and rows while enforcing file size and row count limits."""
    file_path = Path(path)
    if max_file_size_bytes is not None and file_path.stat().st_size > max_file_size_bytes:
        raise ValueError(
            f"CSV file exceeds maximum allowed size of {max_file_size_bytes} bytes."
        )

    source = open(file_path, newline="", encoding="utf-8-sig")
    try:
        reader = csv.reader(source, strict=True)
        header = normalize_columns(next((row for row in reader if row), []))
        if not header or any(not name for name in header):
            raise ValueError("CSV must have a header with non-empty column names.")
        if len(set(header)) != len(header):
            raise ValueError("CSV column names must be unique after normalization.")
    except BaseException:
        source.close()
        raise

    def _row_stream():
        try:
            row_count = 0
            for row in reader:
                if not row:
                    continue
                row_count += 1
                if max_rows is not None and row_count > max_rows:
                    raise ValueError(
                        f"CSV exceeds maximum allowed row count of {max_rows}."
                    )
                if len(row) != len(header):
                    raise ValueError(
                        f"CSV row ending on line {reader.line_num} has the wrong number of fields."
                    )
                yield row
        finally:
            source.close()

    return header, _row_stream()


def read_rows(
    path,
    max_file_size_bytes=DEFAULT_MAX_FILE_SIZE_BYTES,
    max_rows=DEFAULT_MAX_ROWS,
):
    """Read bounded CSV header and rows into memory."""
    header, row_stream = iter_rows(
        path,
        max_file_size_bytes=max_file_size_bytes,
        max_rows=max_rows,
    )
    return header, list(row_stream)


def main():
    parser = argparse.ArgumentParser(description="Validate the bundled synthetic CSV.")
    parser.parse_args()
    try:
        header, row_stream = iter_rows(FIXTURE)
        row_count = sum(1 for _ in row_stream)
    except UnicodeError:
        parser.exit(1, "Validation failed: expected UTF-8 CSV.\n")
    except ValueError as exc:
        parser.exit(1, f"Validation failed: {exc}\n")
    except (OSError, csv.Error):
        parser.exit(1, "Validation failed: could not read a well-formed bundled CSV.\n")

    print(f"Validated synthetic CSV: {row_count} rows, {len(header)} columns.")


if __name__ == "__main__":
    main()
