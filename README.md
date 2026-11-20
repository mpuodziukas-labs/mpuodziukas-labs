# mpuodziukas-labs

Applied AI for the load-bearing layer: evaluation gates, AI security, AI governance controls,
and SQL over evaluation data.

Every repo is clone-and-run. Claims are reproducible or unmade.

## Selected work

<!-- selected-work:start -->
| Repo | What | Run |
|------|------|-----|
| [llm-adversarial-gate](https://github.com/mpuodziukas-labs/llm-adversarial-gate) | Reproducible LLM adversarial-validation gate (OWASP LLM Top 10) + eval corpus + CI | `python3 evaluate.py` |
| [judge-calibration](https://github.com/mpuodziukas-labs/judge-calibration) | Measures how far a pairwise LLM judge agrees with human labels and gates on floors | `bash scripts/verify.sh` |
| [ai-grc-gatekeeper](https://github.com/mpuodziukas-labs/ai-grc-gatekeeper) | Agent actions checked against written policy before they run, with a tamper-evident decision log | `bash check.sh` |
| [eval-warehouse-sql](https://github.com/mpuodziukas-labs/eval-warehouse-sql) | SQL over an eval-results warehouse: window functions and CTEs, with tests | `python3 evaluate.py` |
<!-- selected-work:end -->

## Public surface check

`.github/workflows/public-surface.yml` runs daily against the public GitHub API. It fails when a
public repo is not on `.github/public-surface.tsv`, when a listed repo's history carries an identity
other than the owner's, or when a listed repo's latest CI run on its default branch did not succeed.
`python3 .github/public-surface.py --selftest` plants each failure and shows it caught.

## Honesty Statement

The repos above use synthetic data. None of them carries client, employer, or production data, and
no number in them comes from a paid engagement.

## Limitations

The surface check reads only what the public API returns: it cannot see private repos, deleted
history held in forks, or CI runs older than the latest 20 on a branch.

Operated by Michael Puodziukas - https://puodziukas.dev
