# Security Policy

## Supported Scope

| Artifact | Supported |
| --- | --- |
| Repository metadata & tooling (`8.1.x`) | Yes (`master`) |
| Paper A (`v8.1`) & Paper B (`v6.1`) reproducibility scripts | Yes (`master`) |

## Security & Privacy Boundaries

1. **Public Research Data Only:** Only blinded synthesis units (`_results_A/synthesis_units/`), public statements/actions scripts (`_data_A/`), and published validation outputs are tracked in this repository.
2. **Database & Unblinded Recovery Exclusion:** Local SQLite databases (`_data_A/tools/aussagen_top100*.db*`), SQLite WAL/SHM side files, and unblinded recovery snapshots (`_data_A/_raw_recovery_*/`) are excluded by `.gitignore` and enforced by `tests/test_privacy_and_security.py`.
3. **No Credentials or Telemetry:** The pipeline scripts contain no telemetry and no embedded API secrets. Any local credentials or `.env` files remain ignored.

## Reporting a Vulnerability or Data-Privacy Issue

Please **do not** disclose unpatched security vulnerabilities or accidental private-data exposures in public GitHub issues, pull requests, or discussions.

Report findings privately by email to:
- **Primary Contact:** `support@lukasgeiger.com` (CC: `security@open-bricks.org`, `lukas@open-bricks.org`)
- **Maintainer Handle:** `@lukisch`

Please include the affected file path or commit SHA, reproduction steps, and potential impact. We aim to acknowledge reports within **48 hours** and triage within **5 business days**.
