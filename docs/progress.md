# Progress Notes

Short, dated entries so a new session (human or agent) can pick up without
re-deriving context. Append, don't rewrite history.

## 2026-12-20

- Repo scaffolded as a practice demonstration of the Harness Engineering
  article series (Instructions, Constraints, Feedback, Memory, Orchestration).
- `calculate_premium` seeded with the article's own "minimum premium
  applied incorrectly / fails when optional covers are excluded" bug,
  intentionally, as the exercise.
- Tests written first (`tests/test_premium_calculator.py`) — they currently
  fail against the seeded implementation. That's expected: fixing them is
  the point of the demo.
- Next: apply the fix described in
  `docs/decisions/0001-minimum-premium-enforcement.md`, confirm `pytest -v`
  is green, then move the corresponding line in `known-issues.md` to
  "Resolved."
