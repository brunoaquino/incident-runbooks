# Severity

Severity is a comms contract. It is not a measured recovery time.

| SEV | Use when | Who is on the call |
|---|---|---|
| **SEV1** | A core customer path is down or unusable (login, pay, the public site). | Commander, scribe, comms. Dependency owner or vendor if they own the hop. |
| **SEV2** | A slice is failing and a core path still works for most users. | Primary on-call. Escalate the moment you cannot name a healthy core path. |

There is no SEV0 in this catalog. If you need a higher label, you are
already in SEV1 plus exec comms.

## What severity is not

- **Not MTTR.** Time to acknowledge, mitigate, and recover are written
  *after* the incident, in the runbook **After** section, from the clock
  you started. Until then they stay `[FILL IN]`.
- **Not a burn-rate number.** `slo-error-budget` tells you the budget is
  on fire. This catalog tells you how to page and roll back. A 14.4× burn
  can be SEV2 or SEV1 depending on the path.
- **Not the restore ritual.** Losing a database you own is
  [backup-restore-gameday](https://github.com/brunoaquino/backup-restore-gameday).
  That page starts a restore clock. This page starts a comms clock. Keep
  them apart.

## Cadence (policy, not a metric)

- SEV1: name the next update time on every message. Do not wait until
  you "know".
- SEV2: same rule if customers can see it; otherwise update the channel
  when the action changes.

A cadence of "every fifteen minutes" is a promise to speak. It is not a
claim that you recover in fifteen minutes.
