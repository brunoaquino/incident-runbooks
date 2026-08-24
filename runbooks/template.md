---
# Copy to sevN-short-title.md. Severity is a claim, not decoration.
id: sevN-short-title
severity: SEV2
owner: [FILL IN]
related:
  - slo-error-budget
  - backup-restore-gameday
---

# SEVN — {short title that names the failure}

## Severity

{SEV1 or SEV2, and the one sentence that makes the other wrong.}

Escalate when {customer-facing outage / core path down / blast radius grows}.
Downgrade when {the path works and you are only cleaning up}.

## Symptoms

- {What the pager said}
- {What a customer or synthetic check sees}

## Checklist

- [ ] Declare the incident in the on-call channel. Name severity and commander.
- [ ] Open the war room. One voice on comms.
- [ ] Confirm blast radius (who, which path, which region).
- [ ] Decide: mitigate now or keep diagnosing. Write the decision in the channel.
- [ ] {domain-specific check}
- [ ] {domain-specific check}
- [ ] Execute rollback or degrade mode. Do not wait for a perfect root cause.
- [ ] Update status page if customers can see it.
- [ ] After mitigation: stay on the call until the next check is green.

## Diagnosis

{Where to look first. Link the dashboard or PromQL. Empty series stay empty.}

## Comms

- **Commander:** [FILL IN]
- **Channel:** [FILL IN]
- **Status page:** customer-facing if they can see it; internal-only if they cannot.
- **Cadence:** next update time, not a measured MTTR. Write "next update at HH:MM".
- **Do not** quote time-to-recover until the incident is over and the clock you started is written down.

## Rollback

{The reversible action. Last known-good deploy, flag off, fail closed, traffic shift.}

If rollback is the wrong move, say so here and name the degrade path instead.

## After

- Incident ticket: [FILL IN]
- Time to acknowledge: [FILL IN]
- Time to mitigate: [FILL IN]
- Time to recover (MTTR): [FILL IN]

Do not invent those numbers. They come from this incident's clock.
