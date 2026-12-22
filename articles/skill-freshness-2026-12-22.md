# Skill Freshness — 2026-12-22

**Verdict:** 🔴 FRESHNESS_STALE — 4 missing producer articles across 2 consumers; 1 stale dep cleared since last run

*Audited 26 enabled skills · 25 dependencies checked · 4 flagged*

## Flagged dependencies

| Consumer | Dependency | Class | Age | Severity |
|----------|-----------|-------|-----|----------|
| `fleet-state` | `articles/fork-cohort-*.md` | articles/weekly | NEVER (0 files on disk) | 🔴 MISSING |
| `fleet-state` | `articles/fork-release-*.md` | articles/weekly | NEVER (0 files on disk) | 🔴 MISSING |
| `fleet-state` | `articles/contributor-spotlight-*.md` | articles/weekly | NEVER (0 files on disk) | 🔴 MISSING |
| `contributor-spotlight` | `articles/fork-cohort-*.md` | articles/weekly | NEVER (0 files on disk) | 🔴 MISSING |

## What this means per consumer

> **fleet-state** — depends on 3 article files; all 3 flagged MISSING. The producers `fork-cohort`, `fork-release-tracker`, and `contributor-spotlight` are enabled on weekly schedules but have never written a single article to `articles/`. fleet-state falls back to reading `memory/topics/fork-cohort-state.json`, which also does not exist on disk — this skill is operating on a blank slate for cohort and release data, and week-over-week deltas will render as `—` indefinitely. First flagged: 2026-10-31 (52 days ago). Suggested action: Check `fork-cohort` run history with `./scripts/skill-runs --skill fork-cohort --hours 168`; repeat for `fork-release-tracker` and `contributor-spotlight`.

> **contributor-spotlight** — depends on 1 file; 1 flagged MISSING. `articles/fork-cohort-*.md` has never been written by its producer `fork-cohort`. The skill's fallback path reads `memory/topics/fork-cohort-state.json`, which is also absent — leaving contributor-spotlight with no cohort roster to draw from when picking a POWER fork to spotlight. Resulting spotlight posts may be fabricated or absent. First flagged: 2026-11-02 (50 days ago). Suggested action: Check `fork-cohort` run history with `./scripts/skill-runs --skill fork-cohort --hours 168`.

## Cleared since last run

| Consumer | Dependency | Previous Severity | Now |
|----------|-----------|-------------------|-----|
| `operator-scorecard` | `articles/fork-contributor-leaderboard-*.md` | ⚠️ STALE | ✅ OK (last run 2026-12-20, 48h old, threshold 192h) |

## Healthy consumers

- `operator-scorecard` — 1 dep, all fresh (fork-contributor-leaderboard-2026-12-20.md, 48h, threshold 192h ✅)
- `skill-health` — 0 inter-skill deps, all fresh.
- `api-health-probe` — 0 inter-skill deps, all fresh.
- `heartbeat` — 0 inter-skill deps, all fresh.
- `fork-cohort` — 0 inter-skill deps, all fresh.
- `fork-release-tracker` — 0 inter-skill deps, all fresh.
- `fork-contributor-leaderboard` — 0 inter-skill deps, all fresh.
- `skill-evals` — 0 inter-skill deps, all fresh.

+ 16 more all-fresh consumers (fork-skill-digest, fork-skill-gap, fleet-skill-adoption, fork-health-score, skill-leaderboard, skill-update-check, skill-freshness, ai-framework-watch, ecosystem-pulse, atlas, atlas-layers, atlas-improve, follow-up-patrol, workflow-security-audit, fork-first-run-alert, fleet-scorecard).

## Source status

- `aeon.yml`: 240+ entries, 26 enabled
- Implicit references discovered: 25
- Explicit `chains: consume:` edges: 0 (all chains commented out)
- Files not yet on disk (skipped — implicit references that never existed, disabled producers): ~18

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: every age and threshold is computed from on-disk mtimes — this skill measures nothing it does not also report.*
