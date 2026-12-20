# Known Issues

Durable, trustworthy notes — not a dump of every conversation. If you resolve
one of these, move it to the matching ADR and delete it from here rather than
leaving it to rot.

## Open

- **Minimum premium not enforced** — `src/premium_calculator.py` can return a
  premium below `MINIMUM_PREMIUM`. Caught by
  `tests/test_premium_calculator.py::test_premium_enforces_minimum_when_covers_excluded`
  and `::test_premium_enforces_minimum_with_small_covers`. See
  `docs/decisions/0001-minimum-premium-enforcement.md` for the intended fix.

## Resolved

_(none yet — this is a demo repo; resolving the issue above and moving its
line here is part of the exercise)_
