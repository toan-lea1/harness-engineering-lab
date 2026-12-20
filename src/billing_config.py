"""
Billing constants. This file is deliberately marked "protected" in AGENTS.md
to demonstrate the difference between an *instruction* and a *constraint*:

  - The instruction says "don't modify production configuration."
  - scripts/check_protected_files.py is the constraint that actually enforces it,
    regardless of whether an agent remembers or ignores the instruction.
"""

MINIMUM_PREMIUM = 100.0
DEFAULT_CURRENCY = "USD"
