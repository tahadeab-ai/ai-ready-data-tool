# AI Ready Data Tool

[![Python](https://img.shields.io/badge/Python-306998?style=flat-square&logo=python&logoColor=white)](https://docs.python.org/3/)

A Python demo that validates a small, bundled synthetic sales CSV. The fixture was written for this repository and contains invented values.

The [Python 3.12 synthetic CSV checks](https://github.com/tahadeab-ai/ai-ready-data-tool/actions/runs/48598612494/job/149338190641) passed on PR #8. The workflow runs on pull requests that change its listed paths, not on README-only changes.

See [rights and attribution](RIGHTS.md) for contributor credit and the repository's reuse limits.

## Run the demo

From the repository root, run with Python 3.10 or later:

```sh
python clean.py
```

Expected output:

```text
Validated synthetic CSV: 3 rows, 3 columns.
```

The validator checks CSV syntax, requires non-empty column names that remain unique after normalization, and checks that each record has the same number of fields as the header. Empty field values are allowed. Validation failures return a nonzero exit code. The command reads the bundled fixture and reports aggregate counts. It accepts no dataset path and writes no output files. The legacy `config.yaml` is unused by the demo.

## Project layout

- `clean.py`: command-line entry point and CSV validation.
- `fixtures/synthetic_sales.csv`: invented example data.
- `test/test_clean.py`: CLI and invalid-input regression tests.

## Run the tests

```sh
python -m unittest discover -s test -v
```

The demo and tests use only the Python standard library.

## Contributing and credit

See [CONTRIBUTING.md](CONTRIBUTING.md). Changes are credited in the [commit history](https://github.com/tahadeab-ai/ai-ready-data-tool/commits/main/).

## License

No license file is published for this repository. Contact the repository owner before reusing or redistributing the code.
