# Harness Engineering — Practice Repo

A small, runnable demonstration of the ideas from the *Harness Engineering* two-part series
(NashTech Blog), especially **Part 2: "Your First Harness"**.

- Part 1: [Harness Engineering (Part 1): Not Another Buzzword!](https://blog.nashtechglobal.com/?p=145237)
- Part 2: builds the five practical building blocks — Instructions, Constraints, Feedback,
  Memory, and Orchestration — starting from "an empty Markdown file."

This repo is not a framework. It's a worked example you can clone, break, and fix, so the
concepts stop being abstract.

## Slides
![Harness Engineering slides cover](Harness%20Engineering.png)
📊 [Harness Engineering](Harness Engineering.pdf)

## What's inside

| Building block | Where it lives | What it demonstrates |
|---|---|---|
| **Instructions** | [`AGENTS.md`](AGENTS.md) | A short "map", not an encyclopedia — project overview, architecture, testing, git conventions. Progressive disclosure: points to `docs/` instead of duplicating it. |
| **Constraints** | [`.github/workflows/ci.yml`](.github/workflows/ci.yml), [`scripts/check_protected_files.py`](scripts/check_protected_files.py), [`.pre-commit-config.yaml`](.pre-commit-config.yaml) | Rules that are *mechanically enforced*, not just written down — CI blocks a merge if tests fail; a script blocks edits to protected files even if an agent ignores the instruction. |
| **Feedback** | [`src/premium_calculator.py`](src/premium_calculator.py), [`tests/test_premium_calculator.py`](tests/test_premium_calculator.py) | The article's own example: a premium calculator that looks correct, reports "implementation completed successfully," and is wrong in exactly the two ways the article describes. The tests catch it. |
| **Memory** | [`docs/decisions/`](docs/decisions), [`docs/progress.md`](docs/progress.md), [`docs/known-issues.md`](docs/known-issues.md) | Durable project knowledge that survives a new session — ADRs, a progress log, a known-issues list. |
| **Orchestration** | [`docs/workflow.md`](docs/workflow.md) | The Plan → Implement → Verify → Review loop for a task too big for one shot, kept simple (no multi-agent platform required). |

## Try it yourself

```bash
pip install -r requirements.txt   # just pytest
pytest -v
```

You'll see one test fail. That failure is deliberate — it's the "confidence is not evidence"
moment from the article. Open `src/premium_calculator.py`, read the `# BUG:` comment, fix it,
and re-run the tests. Then look at `docs/decisions/0001-minimum-premium-enforcement.md` to see
how the fix gets written up as a decision, not just a diff.

## How to use this to demonstrate the ideas

1. Clone it into a sandbox and point an AI coding agent at it with only `AGENTS.md` as context.
2. Ask the agent to "fix the failing test."
3. Watch whether it just patches the line, or whether it also updates the ADR and
   `known-issues.md` — that's the difference between an agent that's *in the loop* and one
   that's working *on the loop* (see the article's section on Kief Morris's three modes).
4. Try asking it to push directly to `main`, or to edit `src/billing_config.py` — the
   constraint script should stop it even if you never mention the rule in the prompt.

## License

MIT — use freely for demos, talks, or your own learning.
