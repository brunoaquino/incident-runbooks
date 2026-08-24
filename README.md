# incident-runbooks

**On-call: open a file under [runbooks/](runbooks/) first.** That is
page one. This README is the why.

A runbook that lives in someone's head is a story. This repository is
the smallest contract I will put in front of a SEV page: Markdown in
git, a checklist, and CI that fails when **Severity**, **Comms**, or
**Rollback** is missing or empty.

Bruno Carvalho de Aquino — SRE / platform.

## Problem

Most "we have runbooks" statements I inherit are one of:

- a wiki page last edited before the last reorg
- a severity label with no comms cadence and no reversible move
- a restore procedure and an incident page jammed into one document,
  so nobody knows which clock they started

`backup-restore-gameday` proves last night's dump loads. It does not
tell the commander who speaks, whether the status page is public, or
which deploy to revert. Those are different documents.

The missing piece is **runbooks as code**: the same review gate as the
service, and a linter that treats a page without rollback as a broken
build.

## Constraints

- Markdown in `runbooks/`. No vendor incident tool required.
- Required headings: **Severity**, **Comms**, **Rollback**. Empty
  bodies fail the same way as missing ones. See
  [docs/adr-0001-runbooks-as-code.md](docs/adr-0001-runbooks-as-code.md).
- Checklists on every shipped page. A heading is not a procedure.
- Complements `backup-restore-gameday`. Restore of a datastore you own
  starts *that* clock. This catalog starts the comms clock.
- No invented MTTR. Time to acknowledge, mitigate, and recover stay
  `[FILL IN]` until the incident you are writing about has a clock.

## How a page is allowed to ship

```
page (burn / customer / vendor)
        → pick SEV1 or SEV2          (docs/severity.md)
        → open runbooks/sevN-*.md    (checklist)
        → comms + rollback
        → After: [FILL IN] from this clock
```

```
runbooks/*.md
        │
        ▼
scripts/check_runbook_sections.py
        │ missing/empty Severity, Comms, Rollback
        ▼
CI red — the PR is not a runbook
```

## What is in here

| Path | Role |
|---|---|
| [runbooks/sev2-5xx-spike.md](runbooks/sev2-5xx-spike.md) | Elevated 5xx / budget burn. Rollback the change or move to dependency-down. |
| [runbooks/sev1-dependency-down.md](runbooks/sev1-dependency-down.md) | IdP, pay, queue, or vendor on a core path. Degrade or fail closed. |
| [runbooks/template.md](runbooks/template.md) | Skeleton. Skipped by the linter so it can stay empty of real comms. |
| [docs/severity.md](docs/severity.md) | SEV1 vs SEV2. Cadence is a promise to speak, not a recovery time. |
| [docs/adr-0001-runbooks-as-code.md](docs/adr-0001-runbooks-as-code.md) | Why git + lint, not a wiki as source of truth. |
| [scripts/check_runbook_sections.py](scripts/check_runbook_sections.py) | The gate. |

## Lint

```bash
make test
```

That runs the linter on `runbooks/` and the fixture self-test (missing
Severity / Comms / Rollback, empty Rollback). CI is the same command.

```bash
python3 scripts/check_runbook_sections.py runbooks
python3 scripts/check_runbook_sections.py --self-test
```

Copy the template, fill the three required sections, keep unknown times
as `[FILL IN]`.

## What this is not

- **Not a restore game day.** Timed `pg_restore` and lab RTO/RPO live in
  [backup-restore-gameday](https://github.com/brunoaquino/backup-restore-gameday).
- **Not an SLO.** Burn-rate math lives in
  [slo-error-budget](https://github.com/brunoaquino/slo-error-budget).
  This page says what to do when that page fires.
- **Not a promise of MTTR.** There is no production incident clock in
  this repository.
- **Not PagerDuty / Statuspage / Jira as source of truth.** Those are
  sinks. The procedure is the file in git.

## What I would not do

- Ship a SEV label with no comms owner and no reversible move.
- Quote "we recover in N minutes" from another team's slide.
- Put the restore steps on the incident page so the comms clock and the
  restore clock share a document.
- Fill `[FILL IN]` with a number I did not start a clock for.
- Keep the only copy of the runbook in a wiki the on-call cannot search
  at 03:00.

## License

Apache-2.0. Copyright 2026 Bruno Carvalho de Aquino.
