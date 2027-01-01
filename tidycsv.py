"""Find CSV rows with the wrong number of columns."""
import argparse
import csv
import sys


def find_bad_rows(lines, delimiter=","):
    """Yield (line_number, expected, found) for each mismatched row.

    The first non-blank row sets the expected column count.
    line_number is the line where the row ends.
    """
    reader = csv.reader(lines, delimiter=delimiter)
    expected = None
    for row in reader:
        if not row:
            continue
        if expected is None:
            expected = len(row)
        elif len(row) != expected:
            yield reader.line_num, expected, len(row)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("-d", "--delimiter", default=",")
    args = parser.parse_args(argv)
    try:
        with open(args.file, newline="", encoding="utf-8-sig") as f:
            bad = list(find_bad_rows(f, args.delimiter))
    except (OSError, UnicodeError, csv.Error, TypeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    for line, expected, found in bad:
        print(f"line {line}: expected {expected} columns, found {found}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
