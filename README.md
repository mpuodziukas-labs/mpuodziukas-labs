# mpuodziukas-labs

Shows: applied AI for the load-bearing layer: evaluation gates, AI security, AI governance controls,
and SQL over evaluation data.

<!-- if-then:begin sha=ae120c54 -->
Holds the public repo list to a keep table and flags any repo, email or CI run drift.

| if | then | expect |
|---|---|---|
| you want to see the check turn RED on eight planted bad states while the control stays GREEN; no exit 1 demo exists, so this is the selftest with exit 0 | run `python3 .github/public-surface.py --selftest` | exit 0, last lines below |

```text
PASS ARCHIVE row still live RED
PASS no CI run RED
PASS own failing run never counts GREEN
PASS own green run cannot mask a red CI RED
public-surface selftest 9/9
```

| caught | limit |
|---|---|
| control stays GREEN; non-owner email RED; failing main RED; repo off the keep table RED; listed repo gone private RED; ARCHIVE row still live RED; no CI run RED; own failing run RED; own green run masking a red CI RED; selftest 9/9 | Reads only what the public API returns; cannot see private repos or CI runs older than the latest 20 on a branch. |

Exit 0 means these checks passed on this repo's own cases. It does not grade any other result.
<!-- if-then:end -->

Every repo is clone-and-run. Each README names its own Python floor and dependencies; this page
adds none.

## Selected work

<!-- selected-work:start -->
| Repo | What | Run |
|------|------|-----|
| [llm-adversarial-gate](https://github.com/mpuodziukas-labs/llm-adversarial-gate) | Reproducible LLM adversarial-validation gate (OWASP LLM Top 10) + eval corpus + CI | `python3 evaluate.py` |
| [judge-calibration](https://github.com/mpuodziukas-labs/judge-calibration) | Measures how far a pairwise LLM judge agrees with human labels and gates on floors | `bash scripts/verify.sh` |
| [ai-grc-gatekeeper](https://github.com/mpuodziukas-labs/ai-grc-gatekeeper) | Agent actions checked against written policy before they run, with a tamper-evident decision log | `bash check.sh` |
| [eval-warehouse-sql](https://github.com/mpuodziukas-labs/eval-warehouse-sql) | SQL over an eval-results warehouse: window functions and CTEs, with tests | `python3 evaluate.py` |
<!-- selected-work:end -->

## Quick start

Clone a repo and run the command in its Run column from the repo root. The run commands for
`llm-adversarial-gate`, `judge-calibration` and `eval-warehouse-sql` use Python 3 and its standard
library only. `ai-grc-gatekeeper` needs `python3` (3.9 or newer) and `bash`. Test and mutation
steps may need pytest, which each repo's README pins with hashes. Check this repo's own test:

```
python3 -m pip install pytest==8.3.3
python3 -m pytest -q
```

Last run on 2026-12-13 with Python 3.11.15: `1 passed in 0.06s`.

## Public surface check

`.github/workflows/public-surface.yml` runs daily against the public GitHub API. It fails when a
public repo is not on `.github/public-surface.tsv`, when a listed repo's history carries an identity
other than the owner's, or when a listed repo's latest CI run on its default branch did not succeed.
`python3 .github/public-surface.py --selftest` plants each failure and shows it caught.

## Honesty Statement

The repos above use synthetic data. None of them carries client, employer, or production data. That
is a statement about where the data came from, not a measurement you can rerun; each repo's README
carries the numbers that can be rerun.

## Limitations

The surface check reads only what the public API returns: it cannot see private repos, deleted
history held in forks, or CI runs older than the latest 20 on a branch.

Operated by Michael Puodziukas - https://puodziukas.dev
