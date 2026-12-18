# Skill Freshness — 2026-12-18

**Verdict:** 🔴 FRESHNESS_STALE — 5 deps flagged (4 MISSING + 1 ⚠️ WARN) across 3 enabled consumers; fingerprint unchanged from prior run (FRESHNESS_NO_CHANGE — no notification)

*Audited 26 enabled skills · 25 dependencies checked · 5 flagged · ~14 implicit refs skipped (never existed)*

> **Status: FRESHNESS_NO_CHANGE** — fingerprint `d464bf6bac95d5e8de2cfd7e8344be60233cb209` identical to 2026-12-17 (last run 1 day ago, within 7-day dedup window). Fleet verdict remains FRESHNESS_STALE. No new flags appeared; no prior flags cleared. The 4 persistent MISSING deps (ISS-011 fork-cohort cluster) are unchanged at 46–48d. The WARN dep `operator-scorecard → fork-contributor-leaderboard-*.md` aged from 264h (11d) to 288h (12d) but remains in the WARN band (192h–384h). Next notify trigger: either a new flag appears, an existing flag clears, the WARN dep crosses 384h (STALE boundary — 2026-12-22 ~17:00 UTC), or 7 days pass since last notification (2026-12-24).

## Flagged dependencies

| Consumer | Dependency | Class | Age | Severity |
|----------|-----------|-------|-----|----------|
| contributor-spotlight | `articles/fork-cohort-*.md` | articles (weekly) | MISSING — no file ever written (46d since first flagged 2026-11-02) | 🔴 MISSING |
| fleet-state | `articles/fork-cohort-*.md` | articles (weekly) | MISSING — no file ever written (48d since first flagged 2026-10-31) | 🔴 MISSING |
| fleet-state | `articles/contributor-spotlight-*.md` | articles (weekly) | MISSING — no file ever written (48d since first flagged 2026-10-31) | 🔴 MISSING |
| fleet-state | `articles/fork-release-*.md` | articles (weekly) | MISSING — no file ever written (48d since first flagged 2026-10-31) | 🔴 MISSING |
| operator-scorecard | `articles/fork-contributor-leaderboard-*.md` | articles (weekly) | 288h (12d) — age +24h from prior run; still WARN (threshold 192h, 2× = 384h) | ⚠️ WARN |

(Sorted by severity desc, then consumer name. OK rows omitted.)

## What this means per consumer

> **fleet-state** — depends on 6 files; 3 flagged. Worst: `articles/fork-cohort-*.md` (MISSING — no file ever written, 48d since first flagged 2026-10-31). The producer `fork-cohort` has been stuck in `dispatched` state since 2026-10-25 (~54d). The Dec 14 19:00 un-stick retry produced no article on disk. fleet-state has been synthesizing with no cohort/release/spotlight inputs since at least Oct 31; last fleet-state article is 2026-11-30 (18d, itself STALE as a producer). Suggested action: Check `fork-cohort` run history with `./scripts/skill-runs --skill fork-cohort --hours 1296`; ISS-011 tracks the root cause.

> **contributor-spotlight** — depends on 3 files; 1 flagged. Worst: `articles/fork-cohort-*.md` (MISSING, 46d since first flagged 2026-11-02). contributor-spotlight has a built-in fallback to `memory/topics/fork-cohort-state.json` for picks when the article is absent, but that file also does not exist on disk — fallback unavailable. No `articles/contributor-spotlight-*.md` on disk; producer has not written a successful article since at least 2026-10-31. Suggested action: same as fleet-state — unblock `fork-cohort`; contributor-spotlight recovers automatically on its next Sunday run (2026-12-21).

> **operator-scorecard** — depends on 1 tracked article dep; 1 flagged. `articles/fork-contributor-leaderboard-*.md` last updated 2026-12-06 (288h / 12d); threshold 192h (8d, weekly cadence). Age +24h from prior run. WARN only (288h < 384h = 2× threshold, not yet STALE). First flagged 2026-12-17 (1d ago); persistence escalation not yet triggered (<7d). Crosses STALE boundary if fork-contributor-leaderboard does not run before 2026-12-22 ~17:00 UTC. Next scheduled run: Sun Dec 21 17:00 UTC (3 days). Expected to clear before STALE boundary. Suggested action: Monitor — expected to clear on next producer cadence (Dec 21).

## Healthy consumers

- skill-health — 0 article deps, all fresh.
- api-health-probe — 0 article deps, all fresh.
- fork-first-run-alert — 0 article deps. *(reads `memory/topics/fork-cohort-state.json` as fallback when article absent; fallback file not on disk — operating without cohort data.)*
- fleet-scorecard — 0 article deps. *(reads prefetched `/tmp/fleet-scorecard/` data, outside article path classes.)*
- heartbeat — 0 article deps, all fresh.
- skill-leaderboard — 0 upstream article deps (producer only). Last article: 2026-12-06 (12d, ⚠️ WARN as producer — no consumer currently flagged against it).
- fork-contributor-leaderboard — 0 upstream article deps (producer only). Last article: 2026-12-06 (12d, ⚠️ WARN as producer — consumer `operator-scorecard` flagged above).
- skill-freshness — 0 upstream article deps. *(self; prior article is a self-reference, filtered.)*

+ 15 more all-fresh consumers (no tracked article deps): ai-framework-watch, ecosystem-pulse, fork-cohort, fork-release-tracker, skill-evals, skill-update-check, follow-up-patrol, fork-skill-digest, fork-skill-gap, fleet-skill-adoption, fork-health-score, workflow-security-audit, atlas, atlas-layers, atlas-improve.

## Producer-only staleness (informational — no current consumer impact)

Several enabled producer skills have not written a new article in >1× their threshold but have no tracked consumers in the dependency graph. ISS-011 scheduler drift is broader than the flagged consumer set:

| Producer | Last Article | Age | Verdict (producer-only) |
|----------|-------------|-----|------------------------|
| ai-framework-watch | 2026-11-30 | 18d / 432h | 🔴 STALE (>2× weekly 192h) |
| fleet-state | 2026-11-30 | 18d / 432h | 🔴 STALE |
| fork-skill-digest | 2026-11-29 | 19d / 456h | 🔴 STALE |
| fleet-skill-adoption | 2026-11-22 | 26d / 624h | 🔴 STALE |
| fork-skill-gap | 2026-11-15 | 33d / 792h | 🔴 STALE |
| skill-evals | 2026-11-08 | 40d / 960h | 🔴 STALE |
| ecosystem-pulse | 2026-10-26 | 53d / 1272h | 🔴 STALE |
| fork-health-score | 2026-10-26 | 53d / 1272h | 🔴 STALE |
| operator-scorecard | 2026-10-26 | 53d / 1272h | 🔴 STALE |
| workflow-security-audit | 2026-04-11 | >8mo | 🔴 STALE |
| skill-leaderboard | 2026-12-06 | 12d / 288h | ⚠️ WARN |
| fork-contributor-leaderboard | 2026-12-06 | 12d / 288h | ⚠️ WARN (consumer operator-scorecard already flagged) |

None currently have enabled consumers reading their articles, so they do not raise the fleet verdict above FRESHNESS_STALE (already set by the MISSING deps). They will become consumer-impacting if any downstream skill is enabled that references them.

## Prior run delta

| Item | Prior run (2026-12-17) | This run (2026-12-18) |
|------|----------------------|----------------------|
| fleet-state → fork-cohort | 🔴 MISSING | 🔴 MISSING (unchanged, 48d) |
| fleet-state → fork-release | 🔴 MISSING | 🔴 MISSING (unchanged, 48d) |
| fleet-state → contributor-spotlight | 🔴 MISSING | 🔴 MISSING (unchanged, 48d) |
| contributor-spotlight → fork-cohort | 🔴 MISSING | 🔴 MISSING (unchanged, 46d) |
| operator-scorecard → fork-contributor-leaderboard | ⚠️ WARN (264h / 11d) | ⚠️ WARN (288h / 12d) — age +24h, same band |

Fingerprint unchanged: `d464bf6bac95d5e8de2cfd7e8344be60233cb209` = `d464bf6bac95d5e8de2cfd7e8344be60233cb209`. Notification suppressed (FRESHNESS_NO_CHANGE — last run 1d ago, within 7-day dedup window). Re-emit scheduled if fingerprint changes or after 7 days (2026-12-24).

## Source status

- `aeon.yml`: 240+ entries, 26 enabled
- Implicit references discovered: 38
- Explicit `chains: consume:` edges: 0 (no chains defined)
- Files not yet on disk (skipped — implicit references that never existed): 14
- Canonical article-pattern refs resolving to MISSING: 4
- Deps crossing threshold since prior run: 0 (no severity band changes today)

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: every age and threshold is computed from on-disk mtimes — this skill measures nothing it does not also report.*
