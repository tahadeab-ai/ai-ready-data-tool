# Contributing to AI Ready Data Tool

1. Create a branch for a focused change and explain the problem it addresses.
2. Run the project checks from the repository root before opening a pull request:

```sh
python -m unittest discover -s test -v
python clean.py
```

3. In the pull request, list the checks you ran and any limitations. For changes to validation, include a synthetic fixture or a temporary-file test that reproduces the behavior.
4. Use invented data in examples and tests. Do not commit personal records, API keys, or local output files. Credit any material taken from another project and include its source and terms.
