# AGENTS.md

A concise map, not an encyclopedia. If something isn't here, it probably belongs in `docs/`
instead — follow the link rather than guessing.

## Project overview

- A tiny insurance "premium calculator" service used purely as a teaching example.
- Language: Python 3.
- No database, no web framework — this is intentionally minimal so the harness ideas stay
  visible instead of buried in application plumbing.

## Architecture

- `src/premium_calculator.py` — the one function that matters: `calculate_premium`.
- `tests/` — pytest tests that are the actual spec. If a test and this file disagree, the
  test wins; update this file.
- Full rationale for non-obvious decisions lives in `docs/decisions/` (ADRs), not here.

## Testing

- Run `pytest -v` before reporting any change complete.
- A change is "done" when the tests pass, not when the implementation looks plausible.
- If you add behavior, add a test for it first (or alongside it).

## Constraints (enforced, not just documented)

- `src/billing_config.py` is protected: `scripts/check_protected_files.py` blocks commits
  that touch it. If it genuinely needs to change, say so explicitly and get it reviewed —
  don't route around the script.
- Do not push directly to `main`. Work on a feature branch; CI (`.github/workflows/ci.yml`)
  must pass before merge.
- See `docs/workflow.md` before starting anything larger than a one-line fix.

## Git conventions

- Branch per change, e.g. `fix/minimum-premium`.
- Open a PR; don't merge your own PR without the CI check going green.

## Memory

- Known unresolved issues: `docs/known-issues.md`.
- What's been tried and decided already: `docs/decisions/`.
- Current state of in-flight work: `docs/progress.md`.

Read those before re-deriving something that was already figured out.
