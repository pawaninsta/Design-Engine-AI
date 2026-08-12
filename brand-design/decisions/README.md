# Decisions

Why the system is the way it is. **Most "obvious improvements" were rejected here already** —
read before proposing one.

A decision earns a file when it has a rationale worth keeping: something a reasonable person
would otherwise re-litigate every few months, or a constraint whose reason is not visible from
the outcome.

Not every choice needs an ADR. Direction goes in `brand/`. Tribal knowledge goes in
`visual-lens.md`. Open questions go in `docs/UNKNOWNS.md`. This folder is for **closed questions
with reasons**.

---

## Format

```markdown
# NNNN — <title>

**Status:** accepted | superseded by NNNN | reversed
**Date:** YYYY-MM-DD
**Applies to:** <scope>

## Context
<what was true that forced a choice>

## Decision
<what we do, stated as a rule>

## Consequences
<what this costs us, and what it buys — both, honestly>

## What this rules out
<the specific alternatives now closed, so they are not re-proposed>
```

The two sections people skip are the two that matter: **Consequences** must name the cost, not
only the benefit, and **What this rules out** is what stops the same proposal returning.

## The register

| # | Decision | Status |
|---|---|---|
| [0001](0001-imagery-follows-north-star.md) | Imagery follows the North Star until reconciliation closes | accepted |
| [0002](0002-artwork-is-generated-not-hand-authored.md) | Artwork is generated, never hand-authored — rule zero | accepted |
| [0003](0003-two-illustration-systems.md) | Two illustration systems, never mixed | accepted |
| [0004](0004-partner-marks-never-recoloured.md) | Partner marks are never recoloured by us | accepted |

## Reversing one

Do not edit a decision to reflect a new choice. Write a new one and mark the old **superseded**,
with a pointer both ways.

The record of what we used to think — and why we changed — is the part that stops the cycle
repeating. A quietly edited decision looks like it was always obvious, which is exactly how the
same argument comes back.
