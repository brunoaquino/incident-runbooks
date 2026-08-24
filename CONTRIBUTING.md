# Contributing

This catalog is the on-call first page, not a comment thread.

## Add a runbook

1. Copy [`runbooks/template.md`](runbooks/template.md) to
   `runbooks/sevN-short-title.md`.
2. Keep the three required headings: **Severity**, **Comms**, **Rollback**.
   Extra sections (Symptoms, Checklist, Diagnosis, After) are expected
   on a real page.
3. Severity is `SEV1` or `SEV2` as defined in [docs/severity.md](docs/severity.md).
4. English. Short sentences. Name the reversible move.
5. Unknown times stay `[FILL IN]`. Invented MTTR is a reject.

## What review looks for

- A checklist someone can execute without the author on the call.
- Comms that say who speaks, whether the status page is public, and the
  next update time — not "we will update when we know".
- Rollback or an explicit degrade path. "Wait for the vendor" is allowed
  only if fail-closed / fail-open is already named.
- No restore procedure copied from `backup-restore-gameday`. Link it.

## Checks

```bash
make test
```

That is `scripts/check_runbook_sections.py` on `runbooks/` plus the
fixture self-test. The GitHub Action is the same command. If it fails
locally, it will fail on the PR.
