# Skill Freshness — 2026-12-06

**Verdict:** 🔴 FRESHNESS_STALE — 4 canonical article dependencies MISSING across 2 enabled consumers; no change since 2026-12-02 (fingerprint unchanged, 4-day gap)

*Audited 26 enabled skills · 25 dependencies checked · 4 flagged · ~14 implicit refs skipped (never existed)*

> **Status: FRESHNESS_NO_CHANGE** — fingerprint identical to 2026-12-02 run (4 days ago, within 7-day dedup window). Article written; notification suppressed. Next re-emit if still unresolved: 2026-12-09.

## Flagged dependencies

| Consumer | Dependency | Class | Age | Severity |
|----------|-----------|-------|-----|----------|
| fleet-state | `articles/fork-cohort-*.md` | articles (weekly) | MISSING — no file ever written | 🔴 MISSING |
| fleet-state | `articles/fork-release-*.md` | articles (weekly) | MISSING — no file ever written | 🔴 MISSING |
| fleet-state | `articles/contributor-spotlight-*.md` | articles (weekly) | MISSING — no file ever written | 🔴 MISSING |
| contributor-spotlight | `articles/fork-cohort-*.md` | articles (weekly) | MISSING — no file ever written | 🔴 MISSING |

## What this means per consumer

> **fleet-state** — depends on 6 files; 3 flagged. Worst: `articles/fork-cohort-*.md` (producer `fork-cohort` last run: stuck in `dispatched` state since 2026-10-25, confirmed by skill-health 2026-11-29). `articles/fork-release-*.md` and `articles/contributor-spotlight-*.md` are downstream of fork-cohort and have likewise never produced output on disk. fleet-state has been running Monday mornings but reading three producers that have never written articles. First flagged: 2026-10-31 (36 days). Suggested action: check `fork-cohort` run history with `./scripts/skill-runs --skill fork-cohort --hours 1008`; unblock fork-cohort and the remaining two consumers recover automatically.

> **contributor-spotlight** — depends on 3 files; 1 flagged. Worst: `articles/fork-cohort-*.md` last updated NEVER (threshold 192h, class articles/weekly). Producer `fork-cohort` has not completed a successful run since at least 2026-10-25. contributor-spotlight has a built-in fallback to `memory/topics/fork-cohort-state.json` for picks when the article is absent, so it may not be visibly broken — but it's operating in degraded mode. First flagged: 2026-11-02 (34 days). Suggested action: Check `fork-cohort` run history with `./scripts/skill-runs --skill fork-cohort --hours 1008`.

## Healthy consumers

- operator-scorecard — 1 dep (`articles/fork-contributor-leaderboard-*.md`), all fresh. Last: 2026-11-29 (7d, threshold 192h). ✅
- fork-first-run-alert — 0 tracked article deps, all fresh. *(reads `memory/topics/fork-cohort-state.json` as fallback; falls back to live `gh api` when missing.)*
- fleet-scorecard — 0 tracked article deps, all fresh. *(reads prefetched `/tmp/fleet-scorecard/` data, outside article path classes.)*
- skill-health — 0 tracked article deps, all fresh.
- api-health-probe — 0 tracked article deps, all fresh.
- heartbeat — 0 tracked article deps, all fresh.
- skill-leaderboard — 0 upstream article deps (producer only). Last article: 2026-11-29 (7d, OK).
- fork-contributor-leaderboard — 0 upstream article deps (producer only). Last article: 2026-11-29 (7d, OK).

+ 18 more all-fresh consumers (fork-skill-digest, fleet-skill-adoption, fork-skill-gap, ai-framework-watch, ecosystem-pulse, skill-evals, fork-health-score, workflow-security-audit, atlas, atlas-layers, atlas-improve, skill-update-check, follow-up-patrol, fork-cohort, fork-release-tracker, fork-skill-gap, fleet-state as producer, skill-freshness).

## Prior run delta

| Item | Prior run (2026-12-02) | This run (2026-12-06) |
|------|----------------------|----------------------|
| fleet-state → fork-cohort | 🔴 MISSING | 🔴 MISSING (unchanged, 36d) |
| fleet-state → fork-release | 🔴 MISSING | 🔴 MISSING (unchanged, 36d) |
| fleet-state → contributor-spotlight | 🔴 MISSING | 🔴 MISSING (unchanged, 36d) |
| contributor-spotlight → fork-cohort | 🔴 MISSING | 🔴 MISSING (unchanged, 34d) |

Fingerprint unchanged → notification suppressed (FRESHNESS_NO_CHANGE). Gap since last run: 4 days (expected daily cadence; Dec 3–5 runs absent — possible workflow dispatch issue or repo-level skip on those dates).

**Note — producer-only staleness (no consumer impact):** Several enabled producer skills have not written a new article in >7 days but have no known consumers in the current dependency graph: `fleet-skill-adoption` (last: 2026-11-22, 14d, weekly threshold 8d — WARN), `fork-skill-gap` (last: 2026-11-15, 21d — STALE), `skill-evals` (last: 2026-11-08, 28d — STALE), `ecosystem-pulse` (last: 2026-10-26, 41d — STALE), `fork-health-score` (last: 2026-10-26, 41d — STALE), `operator-scorecard` (last: 2026-10-26, 41d — STALE), `workflow-security-audit` (last: 2026-04-11, >7mo — STALE). These do not create a staleness gap for any downstream consumer today, but indicate those skills may have missed scheduled runs.

## Source status

- `aeon.yml`: 240+ entries, 26 enabled
- Implicit references discovered: 38
- Explicit `chains: consume:` edges: 0 (no chains defined)
- Files not yet on disk (skipped — implicit references that never existed): 14
- Canonical article-pattern refs resolving to MISSING: 4

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: every age and threshold is computed from on-disk mtimes — this skill measures nothing it does not also report.*
