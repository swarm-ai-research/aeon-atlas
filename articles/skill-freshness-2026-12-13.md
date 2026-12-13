# Skill Freshness — 2026-12-13

**Verdict:** 🔴 FRESHNESS_STALE — 4 canonical article dependencies MISSING across 2 enabled consumers; same flagged set since 2026-10-31 (7-day re-emit, periodic reminder)

*Audited 26 enabled skills · 25 dependencies checked · 4 flagged · ~14 implicit refs skipped (never existed)*

> **Status: FRESHNESS_STALE (7-day re-emit)** — fingerprint identical to prior run (2026-12-06, 7 days ago). Dedup window expired; re-emitting as periodic reminder. Underlying issue unresolved: `fork-cohort` has not completed a successful run in ~43 days (stuck since 2026-10-25, confirmed by ISS-011 / heartbeat 2026-12-11).

## Flagged dependencies

| Consumer | Dependency | Class | Age | Severity |
|----------|-----------|-------|-----|----------|
| fleet-state | `articles/fork-cohort-*.md` | articles (weekly) | MISSING — no file ever written (43d since first flagged) | 🔴 MISSING |
| fleet-state | `articles/fork-release-*.md` | articles (weekly) | MISSING — no file ever written (43d since first flagged) | 🔴 MISSING |
| fleet-state | `articles/contributor-spotlight-*.md` | articles (weekly) | MISSING — no file ever written (43d since first flagged) | 🔴 MISSING |
| contributor-spotlight | `articles/fork-cohort-*.md` | articles (weekly) | MISSING — no file ever written (41d since first flagged) | 🔴 MISSING |

## What this means per consumer

> **fleet-state** — depends on 6 files; 3 flagged. Worst: `articles/fork-cohort-*.md` (producer `fork-cohort` STUCK in `dispatched` state since 2026-10-25, ~43 days). `articles/fork-release-*.md` and `articles/contributor-spotlight-*.md` are downstream of fork-cohort and have likewise never produced output on disk. fleet-state runs Monday mornings (last article: 2026-11-30, 13d old) but reads three producers that have never written articles — so its synthesis digest is permanently operating in degraded mode. First flagged: 2026-10-31 (43 days). Suggested action: Check `fork-cohort` run history with `./scripts/skill-runs --skill fork-cohort --hours 1176`; ISS-011 tracks the root cause. Next un-stick retry scheduled Sun 2026-12-14 19:00 UTC (per heartbeat 2026-12-11).

> **contributor-spotlight** — depends on 3 files; 1 flagged. Worst: `articles/fork-cohort-*.md` last updated NEVER (threshold 192h, class articles/weekly). Producer `fork-cohort` has not completed a successful run since at least 2026-10-25. contributor-spotlight has a built-in fallback to `memory/topics/fork-cohort-state.json` for picks when the article is absent, so it may not be visibly broken — but it is operating in degraded mode (last article: no articles/contributor-spotlight-*.md on disk). First flagged: 2026-11-02 (41 days). Suggested action: same — unblock `fork-cohort`; contributor-spotlight recovers automatically on next Sunday run.

## Healthy consumers

- operator-scorecard — 1 dep (`articles/fork-contributor-leaderboard-*.md`), all fresh. Last: 2026-12-06 (7d, threshold 192h). ✅
- fork-first-run-alert — 0 tracked article deps, all fresh. *(reads `memory/topics/fork-cohort-state.json` as fallback; falls back to live `gh api` when missing.)*
- fleet-scorecard — 0 tracked article deps, all fresh. *(reads prefetched `/tmp/fleet-scorecard/` data, outside article path classes.)*
- skill-health — 0 tracked article deps, all fresh.
- api-health-probe — 0 tracked article deps, all fresh.
- heartbeat — 0 tracked article deps, all fresh.
- skill-leaderboard — 0 upstream article deps (producer only). Last article: 2026-12-06 (7d, OK).
- fork-contributor-leaderboard — 0 upstream article deps (producer only). Last article: 2026-12-06 (7d, OK).

+ 18 more all-fresh consumers (fork-skill-digest, fleet-skill-adoption, fork-skill-gap, ai-framework-watch, ecosystem-pulse, skill-evals, fork-health-score, workflow-security-audit, atlas, atlas-layers, atlas-improve, skill-update-check, follow-up-patrol, fork-cohort, fork-release-tracker, fleet-state as producer, skill-freshness, fork-health-score).

## Prior run delta

| Item | Prior run (2026-12-06) | This run (2026-12-13) |
|------|----------------------|----------------------|
| fleet-state → fork-cohort | 🔴 MISSING | 🔴 MISSING (unchanged, 43d) |
| fleet-state → fork-release | 🔴 MISSING | 🔴 MISSING (unchanged, 43d) |
| fleet-state → contributor-spotlight | 🔴 MISSING | 🔴 MISSING (unchanged, 43d) |
| contributor-spotlight → fork-cohort | 🔴 MISSING | 🔴 MISSING (unchanged, 41d) |

Fingerprint unchanged (5ac877e8fe7ea3c1dab1c72a64c6e50a83097cd9). 7-day dedup window expired (last run 2026-12-06 → now 7 days) → notification re-emitted as periodic reminder.

**Note — context from ISS-011:** Heartbeat 2026-12-11 confirmed a major scheduler blackout (12-08 → 12-11, 10 slots dropped), with skill-freshness itself dark since 2026-12-06 (~5.2d gap at Dec 11). fork-cohort stuck ~46.7d. Next un-stick window: 2026-12-14 19:00 UTC. All 4 MISSING flags are traceable to this single root cause.

**Note — producer-only staleness (no current consumer impact):** Several enabled producer skills have not written a new article in >7 days but have no known consumers in the dependency graph: `ai-framework-watch` (last: 2026-11-30, 13d — ⚠️ WARN, missed Dec 7 slot), `fork-skill-digest` (last: 2026-11-29, 14d — ⚠️ WARN), `fleet-state` as producer (last: 2026-11-30, 13d — ⚠️ WARN), `fleet-skill-adoption` (last: 2026-11-22, 21d — 🔴 STALE), `fork-skill-gap` (last: 2026-11-15, 28d — 🔴 STALE), `skill-evals` (last: 2026-11-08, 35d — 🔴 STALE), `ecosystem-pulse` (last: 2026-10-26, 48d — 🔴 STALE), `fork-health-score` (last: 2026-10-26, 48d — 🔴 STALE), `operator-scorecard` as producer (last: 2026-10-26, 48d — 🔴 STALE), `workflow-security-audit` (last: 2026-04-11, >8mo — 🔴 STALE). These indicate the ISS-011 scheduler blackout has caused broad article drift across the weekly schedule.

## Source status

- `aeon.yml`: 240+ entries, 26 enabled
- Implicit references discovered: 38
- Explicit `chains: consume:` edges: 0 (no chains defined)
- Files not yet on disk (skipped — implicit references that never existed): 14
- Canonical article-pattern refs resolving to MISSING: 4

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: every age and threshold is computed from on-disk mtimes — this skill measures nothing it does not also report.*
