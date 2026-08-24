---
status: accepted
date: 2026-08-24
decision-makers:
  - Bruno Carvalho de Aquino
---

# ADR-0001: Version runbooks in git; fail CI if Severity, Comms, or Rollback is missing

## Context

On-call pages that point at a wiki page, a slide, or a Slack bookmark
rot. The page that is missing on a Saturday night is usually
**comms** (who speaks, when, whether the status page is public) or
**rollback** (the reversible move). Severity without those two is a
label.

A restore game day (`backup-restore-gameday`) proves last night's dump
loads. It does not tell the commander what to say or when to revert a
deploy. Those documents must not share a clock or a first page.

## Options

1. **Wiki / Confluence only** — searchable, easy to edit, no review gate.
   A required section can vanish between incidents.
2. **Markdown in git, review only** — history and blame. A PR can still
   ship a page titled "runbook" with no rollback.
3. **Markdown in git plus a section linter** — the same review, plus CI
   that fails on missing or empty Severity, Comms, Rollback.

## Decision

Option 3. Runbooks live under `runbooks/*.md`.
`scripts/check_runbook_sections.py` is the gate. `template.md` is skipped
so the skeleton can stay empty of real comms.

Refuse option 1 as the source of truth. A wiki export is a copy.

## Consequences

- Good, because a new SEV page cannot merge without the three headings
  that make it operable.
- Bad, because a heading with a paragraph of fluff still passes. The
  linter is structure, not judgment. Review still owns the checklist.
- We will not invent MTTR, RTO, or "typical recovery" in these files.
  Unknown times stay `[FILL IN]`.
- We will not put the restore ritual in this repository. Complements
  `backup-restore-gameday`; does not replace it.

**Measured result:** [FILL IN]
