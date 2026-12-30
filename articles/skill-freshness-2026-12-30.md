# Skill Freshness — 2026-12-30

**Verdict:** 🔴 FRESHNESS_STALE — 3 of 25 deps flagged across 2 of 26 enabled consumers

*Audited 26 enabled skills · 25 dependencies checked · 3 flagged*

## Flagged dependencies

| Consumer | Dependency | Class | Age | Severity |
|----------|-----------|-------|-----|----------|
| fleet-state | `articles/fork-release-*.md` | articles/weekly | ∞ — no file on disk | 🚨 MISSING |
| fleet-state | `articles/contributor-spotlight-*.md` | articles/weekly | ∞ — no file on disk | 🚨 MISSING |
| operator-scorecard | `articles/fork-contributor-leaderboard-*.md` | articles/weekly | 240h (10d) | ⚠️ WARN |

*(Sorted by severity desc, then consumer name. OK rows omitted.)*

## What this means per consumer

> **fleet-state** — depends on 3 article files; 2 flagged. Worst: `articles/fork-release-*.md` and `articles/contributor-spotlight-*.md` — both MISSING; producers `fork-release-tracker` and `contributor-spotlight` have never written an article to disk. First flagged 2026-10-31 (60+ days persistent). Suggested action: Check `fork-release-tracker` run history with `./scripts/skill-runs --skill fork-release-tracker --hours 168`.

> **operator-scorecard** — depends on 1 enabled article source; 1 flagged. Worst: `articles/fork-contributor-leaderboard-*.md` last updated 240h ago (threshold 192h, class articles/weekly; 2× = 384h). Producer `fork-contributor-leaderboard` last ran 2026-12-20. First flagged this run. Suggested action: Monitor — one missed Sunday run, expected to clear on next producer cadence (Sunday 2026-01-04).

## Healthy consumers

- atlas — 0 external article deps, all fresh.
- atlas-layers — 0 external article deps, all fresh.
- contributor-spotlight — 1 dep (`articles/fork-cohort-*.md`), all fresh. [fork-cohort-2026-12-27.md, 72h old — ✅ CLEARED this run]
- fleet-skill-adoption — 0 external article deps, all fresh.
- fork-cohort — 0 external article deps, all fresh.
- fork-contributor-leaderboard — self-reference excluded; no cross-skill article deps.
- fork-first-run-alert — relies on `memory/topics/fork-cohort-state.json` (state class, within threshold), all fresh.
- skill-evals — self-reference excluded; no cross-skill article deps.
+ 18 more all-fresh consumers.

## Fingerprint delta since last run (2026-12-27)

**Cleared (now OK):**
- `fleet-state:articles/fork-cohort-*.md` — MISSING → ✅ OK (fork-cohort ran 2026-12-27 19:00 UTC, article now 72h old)
- `contributor-spotlight:articles/fork-cohort-*.md` — MISSING → ✅ OK (same)

**New this run:**
- `operator-scorecard:articles/fork-contributor-leaderboard-*.md` — NEW ⚠️ WARN (crossed 192h threshold; was 168h on 2026-12-27)

## Source status

- `aeon.yml`: ~220 entries, 26 enabled
- Implicit references discovered: ~15 (from SKILL.md grep across enabled consumers)
- Explicit `chains: consume:` edges: 0 (all chains commented out)
- Files not yet on disk skipped (implicit refs from disabled-skill producers): ~many

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: every age and threshold is computed from article filename dates — this skill measures nothing it does not also report.*
