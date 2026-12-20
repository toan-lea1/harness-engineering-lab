"""
Premium calculator — the worked example from Part 2 of the Harness Engineering
article: "Imagine an agent implementing a premium calculation feature. It produces
the code and reports: 'Implementation completed successfully.'"

This module is written exactly that way on purpose: it looks done, it reads fine,
and it fails in the two specific ways the article calls out:

  1. "the calculation works for one example but fails when optional covers
     are excluded."
  2. "a minimum premium is applied incorrectly."

Run `pytest -v` to see the feedback loop catch it, then fix the
`# BUG` line below.
"""

from src.billing_config import MINIMUM_PREMIUM


def calculate_premium(base_rate: float, risk_factor: float, optional_covers=None) -> float:
    """
    Calculate the total premium.

    base_rate: the policy's base rate.
    risk_factor: multiplier reflecting the insured's risk profile.
    optional_covers: an optional list of dicts like {"name": "...", "cost": 25.0}.
    """
    covers = optional_covers or []

    total = base_rate * risk_factor
    total += sum(cover["cost"] for cover in covers)

    # BUG: the minimum premium is never enforced. When optional_covers is empty
    # (or small) and base_rate * risk_factor is below MINIMUM_PREMIUM, this
    # silently returns a premium lower than the business rule allows.
    #
    # Fix: return max(total, MINIMUM_PREMIUM)
    return total
