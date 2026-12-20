"""
These tests are the actual specification for calculate_premium.

They exist to demonstrate the article's core point in "Feedback: Verify,
Don't Just Trust" — an agent (or a person) can report success confidently
without it being true. The only way to know is to run something that checks.
"""

from src.premium_calculator import calculate_premium
from src.billing_config import MINIMUM_PREMIUM


def test_premium_with_optional_covers_included():
    """The 'happy path' example — this is the one that 'works for one example'."""
    result = calculate_premium(
        base_rate=200,
        risk_factor=1.5,
        optional_covers=[{"name": "windscreen", "cost": 25.0}],
    )
    assert result == 200 * 1.5 + 25.0


def test_premium_enforces_minimum_when_covers_excluded():
    """
    This is the failure the article describes: 'fails when optional covers
    are excluded.' A low base_rate * risk_factor with no covers should still
    be bumped up to MINIMUM_PREMIUM, not returned as-is.
    """
    result = calculate_premium(base_rate=10, risk_factor=1.0, optional_covers=None)
    assert result == MINIMUM_PREMIUM


def test_premium_enforces_minimum_with_small_covers():
    """
    'A minimum premium is applied incorrectly' — even with a small optional
    cover, the total can still land under the minimum and must be raised.
    """
    result = calculate_premium(
        base_rate=5,
        risk_factor=1.0,
        optional_covers=[{"name": "roadside", "cost": 2.0}],
    )
    assert result == MINIMUM_PREMIUM


def test_premium_above_minimum_is_unaffected():
    """A premium already above the minimum should never be altered."""
    result = calculate_premium(base_rate=500, risk_factor=2.0, optional_covers=None)
    assert result == 1000.0
