## Summary

Executed `skills/api-health-probe/SKILL.md` against the curated registry (25 active hosts).

**Result: NOOP — all 25 hosts steady UP, no state transitions, no notification sent** (per the skill's rule: only transitions and first-ever-DOWN are notable).

**Probe findings:**
- 24/25 hosts returned 2xx/3xx within the 3s threshold (slowest: `api.openalex.org` at 1.57s — still UP, under the SLOW bar).
- `hn.algolia.com` curl timed out (exit 28, 0 bytes — a connection failure, not a real HTTP error). Per the sandbox-fallback rule, I retried via WebFetch, which returned a valid JSON `hits` array → classified **UP**. No transition.

**Reconciliation:** Nothing transitioned to DOWN, so no issues filed. The one open issue (ISS-011) is a scheduler-dispatch problem, not an API-host outage — left untouched.

**Files modified:**
- `memory/api-health/state.json` — refreshed `last_run_at` to `2026-12-01T11:01:25Z` and updated per-host `http_code`/`time_total`; all `status` remain UP, `since` timestamps unchanged (no transitions).
- `memory/logs/2026-12-01.md` — created with the `API_PROBE_NOOP — 25 hosts, all steady UP` entry.

**Follow-up:** None required. (Standing operator item, unchanged: the registry's "Excluded" hosts — `eth.llamarpc.com`, `mainnet.base.org`, `www.reddit.com`, `api.semanticscholar.org` — still need better probe URLs/headers to be re-enabled, and the seed list remains open for operator curation.)
