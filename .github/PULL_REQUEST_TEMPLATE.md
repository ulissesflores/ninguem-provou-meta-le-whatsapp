## What changes, and why

<!-- Two or three lines. Link the issue if there is one. -->

## Checks

- [ ] `python code/make_provenance.py --verify`
- [ ] `python run_all.py`
- [ ] `python -m unittest discover -s tests_readme`
- [ ] `ruff format --check . && ruff check .`
- [ ] `interrogate -f 100 code tests`
- [ ] I did not edit a frozen file (`docs/fontes-oficiais/`, `data/`, `code/`, `tests/`, `output/provenance.json`, `output/hash-chain.md`), or this is a new version
- [ ] A number, a claim or a behaviour changed: the test that locks it changed too
- [ ] New functionality has a test in `tests/`, added in this pull request
- [ ] No secret, token, personal path or e-mail address in the diff

By contributing you agree that your contribution is licensed under the terms in `NOTICE`.
