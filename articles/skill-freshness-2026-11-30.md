# Skill Freshness — 2026-11-30

**Verdict:** 🔴 FRESHNESS_STALE — 4 canonical article dependencies MISSING across 2 enabled consumers; 1 prior flag cleared (operator-scorecard resolved)

*Audited 26 enabled skills · 25 dependencies checked · 4 flagged · ~14 implicit refs skipped (never existed)*

## Flagged dependencies

| Consumer | Dependency | Class | Age | Severity |
|----------|-----------|-------|-----|----------|
| fleet-state | `articles/fork-cohort-*.md` | articles (weekly) | MISSING — no file ever written | 🔴 MISSING |
| fleet-state | `articles/fork-release-*.md` | articles (weekly) | MISSING — no file ever written | 🔴 MISSING |
| fleet-state | `articles/contributor-spotlight-*.md` | articles (weekly) | MISSING — no file ever written | 🔴 MISSING |
| contributor-spotlight | `articles/fork-cohort-*.md` | articles (weekly) | MISSING — no file ever written | 🔴 MISSING |

## What this means per consumer

> **fleet-state** — depends on 6 files; 3 flagged. Worst: `articles/fork-cohort-*.md` (producer `fork-cohort` last run: stuck in `dispatched` state since 2026-10-25, confirmed by skill-health 2026-11-29). `articles/fork-release-*.md` and `articles/contributor-spotlight-*.md` are downstream of fork-cohort and have likewise never produced output. fleet-state has been degraded silently since at least 2026-11-02 — it runs Monday but reads three producers that have never written to disk. First seen: 2026-10-31. Suggested action: check `fork-cohort` run history with `./scripts/skill-runs --skill fork-cohort --hours 840`; unblock fork-cohort and the remaining two consumers recover automatically.

> **contributor-spotlight** — depends on 3 files; 1 flagged. Worst: `articles/fork-cohort-*.md` last updated NEVER (threshold 192h, class articles/weekly). Producer `fork-cohort` has not completed a run since at least 2026-10-25. Without a fork-cohort roster, contributor-spotlight cannot pick a spotlight fork and exits early each Sunday. First seen: 2026-11-02. Suggested action: Check `fork-cohort` run history with `./scripts/skill-runs --skill fork-cohort --hours 840`.

## Healthy consumers

- operator-scorecard — 1 dep (`articles/fork-contributor-leaderboard-*.md`), all fresh. ⚠️ **Flag cleared this run** — `fork-contributor-leaderboard-2026-11-29.md` written yesterday (1d old, threshold 192h). Was flagged since 2026-11-17 (13 days).
- fork-first-run-alert — 0 tracked article deps, all fresh. *(reads `memory/topics/fork-cohort-state.json` as fallback; falls back to live `gh api` when missing.)*
- fleet-scorecard — 0 tracked article deps, all fresh. *(reads prefetched `/tmp/fleet-scorecard/` data, outside article path classes.)*
- skill-health — 0 tracked article deps, all fresh.
- api-health-probe — 0 tracked article deps, all fresh.
- heartbeat — 0 tracked article deps, all fresh.
- skill-leaderboard — 0 upstream article deps (producer only). Last article: 2026-11-29 (1d, OK).
- fork-contributor-leaderboard — 0 upstream article deps (producer only). Last article: 2026-11-29 (1d, OK).

+ 18 more all-fresh consumers (fork-skill-digest, fleet-skill-adoption, fork-skill-gap, ai-framework-watch, ecosystem-pulse, skill-evals, fork-health-score, workflow-security-audit, atlas, atlas-layers, atlas-improve, skill-update-check, follow-up-patrol, fork-cohort, fork-release-tracker, fork-skill-gap, fleet-state as producer, skill-freshness).

## Source status

- `aeon.yml`: 240+ entries, 26 enabled
- Implicit references discovered: 38
- Explicit `chains: consume:` edges: 0 (no chains defined)
- Files not yet on disk (skipped — implicit references that never existed): 14
- Canonical article-pattern refs resolving to MISSING: 4

## Prior run delta

| Item | Prior run (2026-11-20) | This run (2026-11-30) |
|------|----------------------|----------------------|
| operator-scorecard → fork-contributor-leaderboard | ⚠️ WARN (13d old) | ✅ CLEARED (ran 2026-11-29) |
| fleet-state → fork-cohort | 🔴 MISSING | 🔴 MISSING (unchanged) |
| fleet-state → fork-release | 🔴 MISSING | 🔴 MISSING (unchanged) |
| fleet-state → contributor-spotlight | 🔴 MISSING | 🔴 MISSING (unchanged) |
| contributor-spotlight → fork-cohort | 🔴 MISSING | 🔴 MISSING (unchanged) |

Fingerprint changed (operator-scorecard dep cleared) → notification re-emitted.
Gap since last run: 10 days (last article: 2026-11-20). Expected daily cadence — skill may have encountered dispatch issues.

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: every age and threshold is computed from on-disk mtimes — this skill measures nothing it does not also report.*
