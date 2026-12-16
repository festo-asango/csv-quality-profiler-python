# csv-quality-profiler-python

[![CI](https://github.com/festo-asango/csv-quality-profiler-python/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/festo-asango/csv-quality-profiler-python/actions/workflows/ci.yml)

A small command-line tool that inspects a CSV file and reports basic data-quality signals before you load it into an ETL pipeline. It uses only the Python standard library.

## What it reports

- number of rows and the column names
- missing (empty) values per column
- duplicate rows
- columns that are entirely numeric, with their min, max and mean

## Usage

```sh
python -m csv_profiler.cli sample.csv
```

Example output:

```json
{
  "rows": 3,
  "columns": ["name", "temperature", "site"],
  "missing": {"name": 0, "temperature": 1, "site": 0},
  "duplicate_rows": 0,
  "numeric": {"temperature": {"min": 18.5, "max": 19.2, "mean": 18.85}}
}
```

(The real output is pretty-printed JSON.) A missing file, or a file without a header row, prints an error and exits with code `2`.

## Development

Requires Python 3.11 or newer.

```sh
python -m unittest discover -s tests -v
```

CI runs the tests on Python 3.11, 3.12 and 3.13.
