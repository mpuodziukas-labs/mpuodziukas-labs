# prevents: a green claim for the hub without its test, planted-bug check and rebuilt table behind it
PYTHON ?= python3

.PHONY: test mutants regen

test:
	$(PYTHON) -m pytest -q -p no:cacheprovider

# Plant single-line bugs in a copy of the public-surface check; the test must go red for each.
mutants:
	$(PYTHON) scripts/mutants.py

# Rebuild the README Selected work table from .github/selected-work.tsv.
regen:
	$(PYTHON) scripts/regen.py
