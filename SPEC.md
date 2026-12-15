# SPEC

What this hub repo shows and the command that checks each claim.

| Claim | Command |
|---|---|
| The public-surface check catches each planted failure and stays green on the control | `python3 .github/public-surface.py --selftest` |
| The repo test passes | `make test` |
| Six single-line bugs planted in the public-surface check are each caught by that test | `make mutants` |
| The README Selected work table is rebuilt from `.github/selected-work.tsv` with no diff | `make regen` |
