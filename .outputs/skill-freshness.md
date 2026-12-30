*Skill Freshness — 2026-12-30*
🔴 FRESHNESS_STALE — 3 of 25 deps flagged across 2 of 26 enabled consumers

Worst:
- fleet-state ← articles/fork-release-*.md (∞ — no file, class articles/weekly, sev MISSING) [first seen 2026-10-31]
- fleet-state ← articles/contributor-spotlight-*.md (∞ — no file, class articles/weekly, sev MISSING) [first seen 2026-10-31]
- operator-scorecard ← articles/fork-contributor-leaderboard-*.md (240h old, class articles/weekly, sev WARN) [new this run]

✅ Cleared since last run: fleet-state + contributor-spotlight:fork-cohort-*.md (fork-cohort ran 2026-12-27).

Action: Check fork-release-tracker run history — ./scripts/skill-runs --skill fork-release-tracker --hours 168
Full: articles/skill-freshness-2026-12-30.md
