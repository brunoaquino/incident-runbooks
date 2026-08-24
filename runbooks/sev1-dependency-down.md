---
id: sev1-dependency-down
severity: SEV1
owner: platform-oncall
related:
  - backup-restore-gameday
  - slo-error-budget
---

# SEV1 — dependency down

Use this page when a dependency you do not recover from inside this
service is gone: IdP, payment, primary database, queue, or a vendor API
on the core path. Paging and comms live here. **Restore of a database you
own is a different ritual** — open
[backup-restore-gameday](https://github.com/brunoaquino/backup-restore-gameday)
and run that runbook. Do not mix the clocks.

## Severity

**SEV1** when a core customer path cannot complete because the dependency
is down and you have no healthy degrade mode in front of it.

Stay **SEV2** only if a non-core feature is dark and checkout / login /
the public site still work.

Escalate further (exec / vendor bridge) when:

- you cannot name an owner for the dependency, or
- data may be lost, or
- you are about to restore or fail over storage.

Downgrade when the core path works again *without* a lie (cached success
that will bounce is not mitigation).

## Symptoms

- Timeouts, 502/503, or circuit-open from one named client.
- Dependency health check failed; yours may still be "up".
- Error budget burning because *this* service is returning 5xx while the
  process is fine.
- Vendor status page or their on-call already has an incident. That does
  not close yours.

If the symptom is "Postgres has no tables" after a drop or a lost volume,
you are in the restore game day, not on this page.

## Checklist

- [ ] Declare SEV1. Name commander, scribe, and comms lead.
- [ ] Open the war room. Mute drive-by diagnosis.
- [ ] Name the dependency and the path it breaks (login, pay, read, write).
- [ ] Confirm blast radius: one tenant, one region, all traffic.
- [ ] Decide fail-closed vs degrade: what does a user see *now*?
- [ ] Page the dependency owner or the vendor bridge. Do not wait for a
      "maybe it is us" loop.
- [ ] If the dependency is *your* database and the data is gone, hand the
      restore to `backup-restore-gameday`. This channel stays on comms.
- [ ] Enable the written degrade mode (cached reads, queue writes, feature
      off). Do not invent one on the call.
- [ ] Update the status page. Customers can see a payment or login outage.
- [ ] Stay on the call until the core path completes a real request, not
      only a health check.

## Diagnosis

1. **Is it them?** Call the dependency from a jump host or a debug pod
   using the same credentials and timeout the app uses. A browser to their
   marketing status page is not that check.
2. **Is it us?** Credentials expired, wrong region, security group, DNS
   inside *your* cluster. A "dependency down" page that is actually an
   expired secret is still this incident until proven otherwise — then
   write the follow-up in **After**.
3. **What fail mode is already coded?** Fail-closed (deny) vs fail-open
   (serve stale). If the code has neither, you are in comms and waiting,
   not in a clever hotfix.
4. **Data risk.** If writes may have been accepted and not persisted, say
   that in comms. Do not restore until the restore runbook is open and
   someone owns the clock.

## Comms

- **Commander:** primary on-call. Comms lead is a second person if you
  have one; otherwise the commander writes the updates.
- **Channel:** `#inc-<service>-<date>`. Vendor / IdP / payment partner on
  a bridge when they own the broken hop.
- **Status page:** public for login, pay, or site-down. Internal for a
  batch worker nobody sees.
- **Cadence:** `next update at HH:MM`. SEV1 does not get "we will update
  when we know". Pick a time.
- **Exec:** what is down, who is affected, what we will not do (no
  unreviewed restore onto the damaged primary).
- **Do not** quote MTTR, vendor "typical restore", or a slide number.
  After the incident, fill **After** from the clock you started.

## Rollback

There is often nothing to roll back in *this* repo. The reversible moves
are:

1. **Degrade mode that is already in the product** — flag off the feature
   that needs the dependency; serve read-only; queue writes to the DLQ
   you already operate.
2. **Fail closed** — stop accepting money or logins rather than accepting
   them into a hole. Write that decision in the channel.
3. **Traffic shift** — if a second region or a replica is a practiced
   failover, use that procedure. An unpracticed failover is a new
   incident.
4. **Restore** — only if you own the data store and
   `backup-restore-gameday` (or the production twin of that ritual) is
   the page in someone's hand. Restoring onto the damaged primary to
   "save time" needs a written exception.

Rolling back *your* last deploy is correct only when diagnosis showed
the deploy broke the client (timeout too low, wrong endpoint). If you
are not sure, do not bounce the app in a loop.

## After

- Incident ticket: [FILL IN]
- Time to acknowledge: [FILL IN]
- Time to mitigate (degrade or failover): [FILL IN]
- Time to recover (MTTR): [FILL IN]
- Restore clock, if used: lives on the game-day report, not invented here

Unknown numbers stay `[FILL IN]`. A vendor's brochure RTO is not yours.
