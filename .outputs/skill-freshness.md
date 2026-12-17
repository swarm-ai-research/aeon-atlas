*Skill Freshness — 2026-12-17*
🔴 FRESHNESS_STALE — 5 of 25 deps flagged (4 MISSING + 1 ⚠️ WARN) across 3 of 26 enabled consumers

Worst:
- fleet-state ← `articles/fork-cohort-*.md` (MISSING, 47d — fork-cohort stuck ~53d, ISS-011)
- contributor-spotlight ← `articles/fork-cohort-*.md` (MISSING, 45d — same root cause)
- operator-scorecard ← `articles/fork-contributor-leaderboard-*.md` (264h / 11d, ⚠️ WARN — 🆕 NEW this run; Dec 14 Sunday slot missed)

Action: fork-cohort stuck ~53d (Dec-14 retry produced no article — check ISS-011). operator-scorecard WARN clears when fork-contributor-leaderboard runs Sunday Dec 21 17:00 UTC.
Full: articles/skill-freshness-2026-12-17.md
