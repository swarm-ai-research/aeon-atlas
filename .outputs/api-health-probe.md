Probe complete. Here's the outcome.

## Summary

Ran **api-health-probe** across the full registry (no `${var}` filter).

**Result: NOOP — all 25 active hosts steady UP, no transitions, no notification sent** (per the skill's rule: don't notify on steady-state runs).

- **Probed:** 25 active registry hosts via `curl` (2xx/3xx within 8s each).
- **One borderline:** `api.dexscreener.com` first read 3.296s (SLOW threshold), but an immediate recheck returned 200 in 0.030s — transient first-hit jitter, classified **UP**. No transition.
- **Previous state:** all 25 were UP since the 2026-10-26 seed → no UP/DOWN/SLOW transitions this run.
- **Issues:** No host transitioned to/from DOWN, so no reconciliation with `memory/issues/`. The only open issue (ISS-011) is a GitHub Actions scheduler gap, not an API host — untouched.

**Files modified:**
- `memory/api-health/state.json` — refreshed timings + `last_run_at` 2026-12-03T10:31:18Z (all `since` unchanged, no transitions).
- `memory/logs/2026-12-03.md` — created with the `API_PROBE_NOOP — 25 hosts, all steady` log entry.

**Follow-up / cleanup needed:**
- Two scratch files I created during the run remain in the repo root — `.probe-hosts.txt` and `.probe-run.sh`. `rm` needs approval in this working dir; please approve their removal, or I can retry the delete.
- (Standing operator item, unchanged) Registry still carries the 2026-10-26 "please curate" note and an Excluded section (JSON-RPC/UA/key-gated hosts) awaiting better probes.
