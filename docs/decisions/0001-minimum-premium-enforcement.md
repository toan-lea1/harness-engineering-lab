# ADR 0001: Enforce minimum premium inside `calculate_premium`

**Status:** Proposed (fix this as the exercise)
**Date:** 2026-12-20

## Context

`calculate_premium` computes `base_rate * risk_factor + sum(optional_covers)` but
never compares the result against `MINIMUM_PREMIUM`. Two business rules are
violated as a result:

1. A policy with a low base rate and no optional covers can be quoted below
   the company's minimum premium.
2. A policy with small optional covers can still land under the minimum,
   because the covers are added before the floor is applied, not after.

This is the scenario the Harness Engineering article uses to illustrate
"confidence is not evidence" — the function looks complete and returns a
plausible number for the common case, so a quick manual check wouldn't
necessarily catch it.

## Decision

Enforce the floor as the very last step of the calculation:

```python
return max(total, MINIMUM_PREMIUM)
```

This keeps the business rule in exactly one place and makes it impossible to
reach a code path that returns a sub-minimum premium.

## Consequences

- `tests/test_premium_calculator.py` encodes this rule as an executable
  spec, so a future change that reintroduces the bug fails CI immediately,
  rather than being caught (or missed) in review.
- `MINIMUM_PREMIUM` stays defined in `src/billing_config.py`, which is a
  protected file (see `scripts/check_protected_files.py`) — changing the
  minimum itself is a separate, deliberate decision, not a side effect of
  fixing this bug.

## Alternatives considered

- Enforcing the minimum at the API boundary instead of inside the function:
  rejected, because it would let any other caller of `calculate_premium`
  bypass the rule.
