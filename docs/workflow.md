# Orchestration: Plan → Implement → Verify → Review

From the article: *"We don't necessarily need a sophisticated multi-agent
platform to apply the idea. We can begin with separate AI sessions."*

For anything bigger than a one-line fix in this repo, use four short, separate
passes instead of one long one. They can be four prompts in one chat, four
separate sessions, or four different people — what matters is the separation,
not the tooling.

## 1. Plan

Read `AGENTS.md`, `docs/known-issues.md`, and the relevant ADRs. Write down:
- what will change and why
- what test(s) prove it's done
- what, if anything, should be protected or enforced mechanically (not just
  documented) as a result

Don't write implementation code in this pass.

## 2. Implement

Make the change. Add or update tests alongside it — not after, and not as an
afterthought once something "looks done."

## 3. Verify

Run `pytest -v`. A change isn't complete because the implementer says so; it's
complete because the tests that encode the requirement actually pass. If a
test was weakened or deleted to make it pass, that's a sign the "verify" step
needs to be redone by someone who didn't write the implementation.

## 4. Review

A fresh pass — ideally a different session or person — checks the diff
against the original requirement in the Plan step, not against the
implementation's own explanation of itself. Update:
- the relevant ADR in `docs/decisions/`
- `docs/known-issues.md` (move resolved items down)
- `docs/progress.md` (one dated entry)

## When to skip this

A one-line typo fix doesn't need four passes. Match the ceremony to the risk:
if the worst case of getting it wrong is a formatting nit, a plain commit is
fine. If the worst case is a wrong premium going out to customers, use all
four steps.
