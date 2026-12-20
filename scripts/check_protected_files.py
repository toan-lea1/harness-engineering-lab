#!/usr/bin/env python3
"""
A constraint, not an instruction.

AGENTS.md *says* src/billing_config.py is protected. That sentence alone
doesn't stop anything — it relies on whoever (or whatever) is editing the
repo remembering and agreeing. This script is the mechanical enforcement:
it inspects the files staged for commit and refuses the commit if a
protected file changed, regardless of why.

Wire it up as a pre-commit hook (see .pre-commit-config.yaml) or a CI step
(see .github/workflows/ci.yml). Either way, the point from the article
stands: "A warning message printed by a script is not necessarily an
enforced restriction" — this one returns a non-zero exit code, which is
what actually blocks the commit/merge.
"""

import subprocess
import sys

PROTECTED_FILES = {
    "src/billing_config.py",
}


def staged_files() -> set[str]:
    result = subprocess.run(
        ["git", "diff", "--cached", "--name-only"],
        capture_output=True,
        text=True,
        check=True,
    )
    return {line.strip() for line in result.stdout.splitlines() if line.strip()}


def main() -> int:
    changed = staged_files() & PROTECTED_FILES
    if changed:
        print("Commit blocked: protected file(s) changed:")
        for f in sorted(changed):
            print(f"  - {f}")
        print(
            "\nsrc/billing_config.py holds production billing constants. "
            "If this change is intentional, get it reviewed explicitly "
            "(see docs/decisions/) instead of routing around this check."
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
