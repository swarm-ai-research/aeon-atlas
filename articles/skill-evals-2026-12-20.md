# Skill Evals — 2026-12-20

**Verdict:** SKILL_EVALS_OK
**Coverage:** 2/26 (7.7%) *(same as prior)*
**Diff:** 0 new fail · 0 fixed · 1 still failing · 13 stable

## Action Queue
1. Patch evals.json:skill-health — output_pattern mismatch (skill writes `memory/skill-health/last-report.json`, not `articles/skill-health-*.md`)
2. Add evals.json entry for skill-freshness — pattern: `STALE|FRESH|stale_deps`
3. Add evals.json entry for skill-leaderboard — pattern: `rank|leaderboard|skill`
4. Add evals.json entry for fork-contributor-leaderboard — pattern: `rank|contributor|fork`
5. Add evals.json entry for fork-skill-digest — pattern: `digest|skill|fork`
6. Add evals.json entry for operator-scorecard — pattern: `OK|WATCH|DEGRADED`
7. Add evals.json entry for fork-health-score — pattern: `ACTIVE|WARM|STALE|tier`
8. +17 more uncovered enabled skills — see Coverage Gaps

## Still Failing
| Skill | Status | Root cause | Issue | Failing since |
|-------|--------|------------|-------|---------------|
| skill-health | NO_OUTPUT | no_file_match (output_pattern mismatch — skill writes `memory/skill-health/last-report.json`) | — | 2026-11-01 |

## Full Results
| Skill | Status | Diff | Root cause | Quality | Words | Last output |
|-------|--------|------|------------|---------|-------|-------------|
| heartbeat | PASS | STABLE | — | unknown | 644 | memory/logs/2026-12-19.md |
| skill-health | NO_OUTPUT | STILL_FAIL | no_file_match (output_pattern mismatch) | — | — | — |
| changelog | STALE | STABLE | stale_file (~9.1mo; disabled) | — | >150 | articles/changelog-2026-03-19.md |
| repo-pulse | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |
| push-recap | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |
| fork-fleet | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |
| cost-report | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |
| repo-article | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |
| repo-actions | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |
| deep-research | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |
| hn-digest | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |
| rss-digest | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |
| polymarket | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |
| token-alert | NO_OUTPUT | STABLE | no_file_match; skill disabled | — | — | — |

**Notes:**
- heartbeat: file `memory/logs/2026-12-19.md` age ~9.4h (last heartbeat 2026-12-19T20:39Z vs skill-evals at ~06:00 UTC today); well under the 2× 8h = 16h stale threshold. Contains "Heartbeat" (confirmed). No forbidden patterns. Word count 644 (>20). PASS stands, though ISS-011 scheduler blackout (13th turn, recovery continuing) means daily-breach set is still narrowing.
- skill-health: enabled, runs daily at 18:00 UTC, last run 2026-12-18T19:56Z. Output writes to `memory/skill-health/last-report.json`, not `articles/skill-health-*.md`. The evals.json `output_pattern` is incorrect — this is an evals.json config bug, not a skill failure. STILL_FAIL (3rd consecutive eval run); no fresh ISS filed (same root cause as prior runs; patch queue item #1 is the fix).
- changelog: disabled skill; file ~9.1 months past 24h cadence — STALE as expected. Prior eval confirmed assertions pass (commit/fix keywords present, no placeholders). No issue filed (disabled + stable stale state).
- Disabled skills (12 of 14): NO_OUTPUT is expected; not counted toward coverage or issue filing.

## Coverage Gaps (enabled in aeon.yml, missing from evals.json)
Skills with existing article outputs (highest-priority):
- skill-freshness — `articles/skill-freshness-*.md` → inferred pattern: `STALE|FRESH|stale_deps`
- skill-leaderboard — `articles/skill-leaderboard-*.md` → inferred pattern: `rank|leaderboard|skill`
- fork-contributor-leaderboard — `articles/fork-contributor-leaderboard-*.md` → inferred pattern: `rank|contributor|fork`
- fork-skill-digest — `articles/fork-skill-digest-*.md` → inferred pattern: `digest|skill|fork`
- fork-skill-gap — `articles/fork-skill-gap-*.md` → inferred pattern: `gap|skill|fork`
- operator-scorecard — `articles/operator-scorecard-*.md` → inferred pattern: `OK|WATCH|DEGRADED`
- fork-health-score — `articles/fork-health-score-*.md` → inferred pattern: `ACTIVE|WARM|STALE|tier`
- fleet-state — `articles/fleet-state-*.md` → inferred pattern: `fleet|fork|skill`
- ai-framework-watch — `articles/ai-framework-watch-*.md` → inferred pattern: `framework|star|agent`
- workflow-security-audit — `articles/workflow-security-audit-*.md` → inferred pattern: `injection|security|workflow`

Enabled skills with no article output yet:
- api-health-probe, atlas, atlas-layers, atlas-improve, fork-cohort, fork-release-tracker, contributor-spotlight, fork-first-run-alert, skill-evals, skill-update-check, fleet-scorecard, follow-up-patrol, fleet-skill-adoption, ecosystem-pulse

+14 more — total uncovered enabled: 24/26

## Sources
- evals.json=ok · cron-state=ok · skill-health=partial (last-report.json, no per-skill files) · eval-audit=fail (permission-gated; fell back to in-memory coverage check) · prior-article=ok (2026-11-08)
