# Verification harness

This repository hosts the external deep-verification workflows for the
UETians Zone platform. It contains **no application source code** and never
will: the workflows fetch the private platform repository at runtime using a
stored read credential, run its verification matrix, and publish only
outcome summaries — test identifiers, counts and gate results.

## What runs

- `deep-verify` — the full matrix on demand (`workflow_dispatch`, optional
  `ref` input), nightly (`schedule`), and on every harness change (`push`):
  - PHP 8.3 + 8.4 against PostgreSQL 17 (pgvector image, migration-fresh)
  - PHP 8.3 against SQLite (in-memory)
  - static gates: formatting and dependency-advisory checks

## Non-disclosure rules for contributors

1. Never print or upload the fetched repository's content: no diffs, no
   stack traces, no JUnit failure messages, no artifacts. The parser
   (`parse_results.py`) exists so that only identifiers and counts reach
   the public log.
2. The target repository and credential live only in repository secrets
   (`TARGET_REPO`, `REPO_TOKEN`); never reference them literally.
3. Keep `rm -rf` cleanup steps `if: always()` so nothing persists on the
   runner.
