---
id: sev2-5xx-spike
severity: SEV2
owner: platform-oncall
related:
  - slo-error-budget
---

# SEV2 — 5xx spike

Use this page when the error-budget burn page (or a raw 5xx page you have
not retired yet) says the service is spending availability faster than
agreed. This is not a restore drill. If the database is gone, stop and
open `backup-restore-gameday`.

## Severity

**SEV2** when a slice of traffic is failing and a core customer path still
works for most users.

Escalate to **SEV1** when:

- the majority of requests on a core path return 5xx, or
- checkout / login / the public site is unusable, or
- you cannot name a remaining healthy path.

Downgrade when 5xx is back to the pre-incident baseline *and* the burn
rate short window has cleared. A single green deploy does not close the
incident.

## Symptoms

- Multi-window burn page from `slo-error-budget` (1h/5m or 6h/30m).
- `http_requests_total{code=~"5.."}` rising on the service you own.
- Synthetics or customers reporting errors on one path, not "the internet
  is down".
- Recent deploy, flag flip, or dependency timeout in the same window.

A CPU graph that is red is an explanation. It is not this page.

## Checklist

- [ ] Declare SEV2 in the on-call channel. Name commander and scribe.
- [ ] Open the war room. One person talks to stakeholders.
- [ ] Write blast radius: service, path, region, approximate share of traffic.
- [ ] Check the last deploy and the last flag change. Times only, no story yet.
- [ ] Confirm it is *this* service: 5xx at the edge vs 5xx from a dependency.
- [ ] If the dependency is down, switch to [sev1-dependency-down.md](sev1-dependency-down.md).
- [ ] Decide in the channel: rollback, flag off, or keep diagnosing for one more check.
- [ ] Execute the decision. Do not wait for a postmortem-grade root cause.
- [ ] Confirm the short burn window or the 5xx ratio is falling.
- [ ] Update comms. Stay until the next check is green.

## Diagnosis

Look in this order. Stop when the action is obvious.

1. **Change.** Last deploy SHA, last OpenFeature / flag change, last config
   push. If it landed in the same window as the spike, rollback is the
   default. "It cannot be that" is not a diagnosis.
2. **This service vs downstream.** Compare 5xx generated here with 5xx or
   timeouts from the client of the dependency. A local bug and a dead
   dependency look the same at the edge.
3. **Saturation.** One replica, one AZ, one pod stuck in crash loop.
   Saturation pages belong on a different alert; they still explain a
   burn.
4. **Bad canary / sticky client.** A small % of traffic can still spend
   budget if it is the checkout path.

PromQL you already have if `slo-error-budget` is loaded:

```
sum(rate(http_requests_total{service="<name>",code=~"5.."}[5m]))
/
sum(rate(http_requests_total{service="<name>"}[5m]))
```

Empty series stay empty. Do not `or vector(0)` to make a panel pretty
during an incident.

## Comms

- **Commander:** the primary on-call for the service. Hand off in writing.
- **Channel:** `#inc-<service>-<date>` (or the team's incident channel).
- **Status page:** only if customers can see the errors. Internal-only
  incidents do not get a public "investigating".
- **Cadence:** post the next update time (`next update at HH:MM`). That is
  a comms contract, not a recovery metric.
- **Do not** say "we usually recover in N minutes". There is no MTTR in
  this repository. After the incident, write the clock you started in
  **After**.

Stakeholders get: severity, what is broken, what you are doing, when you
will speak again. They do not get a guessed root cause.

## Rollback

Default: **revert the last deploy** or **turn the last flag off**.

1. Identify the last known-good revision (previous successful rollout,
   not "the one we like").
2. Roll back through the same path you use to ship (GitOps / Actions /
   flag provider). Do not SSH a hotfix unless the runbook for that
   service already names it.
3. Watch the 5xx ratio and the short burn window. If they do not fall,
   the change was not the cause — say so in the channel and go back to
   diagnosis.
4. If rollback is worse (schema migrate already applied, irreversible
   data change), stop. Name the degrade path (read-only, shed load, fail
   that feature) instead of "rolling forward" without a written exception.

A rollback that needs a second, unreviewed migrate is a new change. Treat
it as one.

## After

- Incident ticket: [FILL IN]
- Time to acknowledge: [FILL IN]
- Time to mitigate: [FILL IN]
- Time to recover (MTTR): [FILL IN]

Those fields stay `[FILL IN]` until this incident's clock is written down.
Copying a number from a slide or from another team is a reject.
