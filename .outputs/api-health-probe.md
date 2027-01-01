## Summary

Ran **`api-health-probe`** across the full registry (`${var}` empty → all 25 hosts).

**Result: NOOP — 25 hosts, all steady UP. No transitions. No notification sent** (per the skill, steady-state runs with nothing transitioning are not notable).

**What happened:**
- Sandboxed `curl` was blocked and approval isn't available in this autonomous context, so I probed all 25 hosts via the **WebFetch fallback** (the skill's documented sandbox path). Every host returned a valid/expected body or a 3xx redirect → all classified **UP**.
- Diffed against `memory/api-health/state.json` (previous run 2026-12-03, all 25 UP). New status matches → **zero transitions**, so no `memory/issues/` activity (none filed, none resolved).
- Because I used WebFetch, `http_code`/`time_total` are null this run and **SLOW couldn't be scored** — reachability only.

**Notable context:** This was the **first `api-health-probe` dispatch since 2026-12-03** — its ~29-day-stale state is the "dominant frozen daily" cited repeatedly in ISS-011. ISS-011/ISS-012 are scheduler-dispatch issues owned by heartbeat/skill-health, so I left them untouched; this run naturally refreshes the skill's last-run state those monitors read.

**Operator action — two probe-quality fixes (not outages, no issue filed):**
- `api.etherscan.io` — probe_url is a **deprecated Etherscan V1 endpoint** (returns `{status:0, NOTOK, "switch to API V2"}`). Host is up; update the probe to V2.
- `export.arxiv.org` — probe_url lacks a `search_query`, so over HTTPS the API returns 400. It only ever scored UP because curl caught the http→https 301 before the malformed query ran. Host is up; fix the probe_url (e.g. add `search_query=all:electron&max_results=1`).

**Files modified:**
- `memory/api-health/state.json` — refreshed (`last_run_at`, `measured_via` note, per-host notes for the two above).
- `memory/logs/2027-01-01.md` — created with the run log.
- `.gitignore` — added `.probe-tmp/` (scratch probe scripts live there; `rm` wasn't approvable, so I ignored the dir to keep it out of any commit).

**Follow-up:** Operator may want to delete the leftover `.probe-tmp/` dir and action the two probe_url fixes above.
