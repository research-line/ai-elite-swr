# Contributing to ai-elite-swr

Thank you for your interest in improving reproducibility, tooling, and documentation in `research-line/ai-elite-swr`.

## Workflow

1. Fork or branch from `master` using a focused topic branch (for example `fix/...`, `docs/...`, or `chore/...`).
2. Keep changes scoped: do not commit local SQLite databases (`*.db`, `*.sqlite*`), unblinded snapshots (`_raw_recovery_*`), temporary directories (`.pytest_temp/`, `.ruff_cache/`), or LaTeX build artifacts (`*.aux`, `*.log`, `*.pdf` side outputs).
3. Respect the **Data Blinding & Privacy** rules enforced by `tests/test_privacy_and_security.py`.
4. Run the verification suite before opening a pull request:

```bash
ruff check --no-cache .
python -B -m compileall -q _data_A _results_A tests paper_A paper_B conftest.py
python -B -m pytest
pip install --no-deps --no-build-isolation --dry-run .
```

## Code of Conduct

All contributors are expected to follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
