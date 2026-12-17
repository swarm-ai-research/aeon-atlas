# Skill Freshness — 2026-12-17

**Verdict:** 🔴 FRESHNESS_STALE — 5 deps flagged (4 MISSING + 1 ⚠️ WARN) across 3 enabled consumers; fingerprint changed from prior run (new WARN: operator-scorecard)

*Audited 26 enabled skills · 25 dependencies checked · 5 flagged · ~14 implicit refs skipped (never existed)*

> **Status: FRESHNESS_STALE (fingerprint changed)** — prior fingerprint `5ac877e8` (4 items, all MISSING); new fingerprint `d464bf6b` (5 items). New finding: `operator-scorecard → articles/fork-contributor-leaderboard-*.md` crossed the weekly 192h threshold today (264h / 11d). Persistent: 4× MISSING fork-cohort cluster (47d/45d, ISS-011). The Dec 14 19:00 un-stick retry did not produce a `fork-cohort` article on disk — either the retry failed or did not fire.

## Flagged dependencies

| Consumer | Dependency | Class | Age | Severity |
|----------|-----------|-------|-----|----------|
| contributor-spotlight | `articles/fork-cohort-*.md` | articles (weekly) | MISSING — no file ever written (45d since first flagged 2026-11-02) | 🔴 MISSING |
| fleet-state | `articles/fork-cohort-*.md` | articles (weekly) | MISSING — no file ever written (47d since first flagged 2026-10-31) | 🔴 MISSING |
| fleet-state | `articles/contributor-spotlight-*.md` | articles (weekly) | MISSING — no file ever written (47d since first flagged 2026-10-31) | 🔴 MISSING |
| fleet-state | `articles/fork-release-*.md` | articles (weekly) | MISSING — no file ever written (47d since first flagged 2026-10-31) | 🔴 MISSING |
| operator-scorecard | `articles/fork-contributor-leaderboard-*.md` | articles (weekly) | 264h (11d) — first crossed threshold today (2026-12-17) | ⚠️ WARN |

## What this means per consumer

> **fleet-state** — depends on 6 files; 3 flagged. Worst: `articles/fork-cohort-*.md` (MISSING — no file ever written, 47d since first flagged 2026-10-31). The producer `fork-cohort` has been stuck in `dispatched` state since 2026-10-25 (~53d). The Dec 14 19:00 un-stick retry scheduled by heartbeat 2026-12-11 produced no `articles/fork-cohort-*.md` on disk — either the retry failed or did not fire. fleet-state has been synthesizing with no cohort/release/spotlight inputs since at least Oct 31; last fleet-state article is 2026-11-30 (17d, now itself STALE as a producer). Suggested action: Check `fork-cohort` run history with `./scripts/skill-runs --skill fork-cohort --hours 1272`; ISS-011 tracks the root cause.

> **contributor-spotlight** — depends on 3 files; 1 flagged. Worst: `articles/fork-cohort-*.md` (MISSING, 45d since first flagged 2026-11-02). contributor-spotlight has a built-in fallback to `memory/topics/fork-cohort-state.json` for picks when the article is absent, so it may not appear visibly broken — but it is operating in degraded mode. No `articles/contributor-spotlight-*.md` exists on disk; this producer has not written a successful article since at least 2026-10-31. Suggested action: same as fleet-state — unblock `fork-cohort`; contributor-spotlight recovers automatically on its next Sunday run.

> **operator-scorecard** — depends on 1 tracked article dep; 1 flagged (🆕 NEW this run). `articles/fork-contributor-leaderboard-*.md` last updated 2026-12-06 (264h / 11d); threshold 192h (8d, weekly cadence). The dep crossed the WARN boundary today for the first time — severity is WARN only (264h < 384h = 2× threshold, not yet STALE). fork-contributor-leaderboard has missed its Dec 13 Sunday slot (scheduler ISS-011 blackout affected the Dec 7–14 window). Expected to clear when fork-contributor-leaderboard runs Sunday Dec 21 17:00 UTC. Suggested action: Monitor — one missed run, expected to clear on next producer cadence.

## Healthy consumers

- skill-health — 0 article deps, all fresh.
- api-health-probe — 0 article deps, all fresh.
- fork-first-run-alert — 0 article deps. *(reads `memory/topics/fork-cohort-state.json` as fallback when article absent; fallback is fresh.)*
- fleet-scorecard — 0 article deps. *(reads prefetched `/tmp/fleet-scorecard/` data, outside article path classes.)*
- heartbeat — 0 article deps, all fresh.
- skill-leaderboard — 0 upstream article deps (producer only). Last article: 2026-12-06 (11d, ⚠️ WARN as producer — no consumer impact).
- fork-contributor-leaderboard — 0 upstream article deps (producer only). Last article: 2026-12-06 (11d, ⚠️ WARN as producer — but its consumer `operator-scorecard` is flagged above).
- skill-freshness — 0 upstream article deps. *(self; prior article is a self-reference, filtered.)*

+ 15 more all-fresh consumers (no tracked article deps): ai-framework-watch, ecosystem-pulse, fork-cohort, fork-release-tracker, skill-evals, skill-update-check, follow-up-patrol, fork-skill-digest, fork-skill-gap, fleet-skill-adoption, fork-health-score, workflow-security-audit, atlas, atlas-layers, atlas-improve.

## Producer-only staleness (informational — no current consumer impact)

Several enabled producer skills have not written a new article in >1× their threshold but have no tracked consumers in the dependency graph. These indicate ISS-011 scheduler drift is broader than the flagged set:

| Producer | Last Article | Age | Verdict (producer-only) |
|----------|-------------|-----|------------------------|
| ai-framework-watch | 2026-11-30 | 17d / 408h | 🔴 STALE (>2× weekly 192h) |
| fleet-state | 2026-11-30 | 17d / 408h | 🔴 STALE |
| fork-skill-digest | 2026-11-29 | 18d / 432h | 🔴 STALE |
| fleet-skill-adoption | 2026-11-22 | 25d / 600h | 🔴 STALE |
| fork-skill-gap | 2026-11-15 | 32d / 768h | 🔴 STALE |
| skill-evals | 2026-11-08 | 39d / 936h | 🔴 STALE |
| ecosystem-pulse | 2026-10-26 | 52d / 1248h | 🔴 STALE |
| fork-health-score | 2026-10-26 | 52d / 1248h | 🔴 STALE |
| operator-scorecard | 2026-10-26 | 52d / 1248h | 🔴 STALE |
| workflow-security-audit | 2026-04-11 | >8mo | 🔴 STALE |

None of these currently have enabled consumers reading their articles, so they do not raise the fleet verdict above FRESHNESS_STALE (which is already set by the MISSING deps). They will become consumer-impacting if any downstream skill is enabled that references them.

## Prior run delta

| Item | Prior run (2026-12-13) | This run (2026-12-17) |
|------|----------------------|----------------------|
| fleet-state → fork-cohort | 🔴 MISSING | 🔴 MISSING (unchanged, 47d) |
| fleet-state → fork-release | 🔴 MISSING | 🔴 MISSING (unchanged, 47d) |
| fleet-state → contributor-spotlight | 🔴 MISSING | 🔴 MISSING (unchanged, 47d) |
| contributor-spotlight → fork-cohort | 🔴 MISSING | 🔴 MISSING (unchanged, 45d) |
| operator-scorecard → fork-contributor-leaderboard | ✅ OK (168h, Dec 6 at 7d) | ⚠️ WARN (264h, Dec 6 at 11d) — **NEW** |

Fingerprint changed: `5ac877e8fe7ea3c1dab1c72a64c6e50a83097cd9` → `d464bf6bac95d5e8de2cfd7e8344be60233cb209`. Notification re-emitted (fingerprint change).

## Source status

- `aeon.yml`: 240+ entries, 26 enabled
- Implicit references discovered: 38
- Explicit `chains: consume:` edges: 0 (no chains defined)
- Files not yet on disk (skipped — implicit references that never existed): 14
- Canonical article-pattern refs resolving to MISSING: 4
- Deps crossing threshold since prior run: 1 (operator-scorecard → fork-contributor-leaderboard, OK → WARN)

---
*Companion to `skill-health` (per-skill failure detection) and `heartbeat` (per-run pulse). This skill catches the silent-staleness gap those two cannot: a consumer reading a stale file with no API errors and a 100% pass rate. Methodology: every age and threshold is computed from on-disk mtimes — this skill measures nothing it does not also report.*
