# AI Ready Data Tool

A Python demo that validates a small, bundled synthetic sales CSV. The fixture was written for this repository and contains invented values.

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
