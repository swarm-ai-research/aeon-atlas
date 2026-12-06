# Fork Contributor Leaderboard — 2026-12-06

*70 contributors moved aaronjmars/aeon this week across 69 active forks, ~35 human upstream PRs, and 0 review comments.*

## Movement This Week

The story of the week is yusasecurity. Seven merged PRs in seven days (PRs #1421–1428) cover the complete surface area of reverse-shell attack vectors: base64-decoded code piped into a shell, netcat and socat shells, interpreter reverse shells, SARIF reporting integrated into the Security tab, persistence backdoor detection across authorized_keys/cron/shell rc files, netcat without the exec flag, and systemd service persistence. PR #1429 (ld.so.preload and LD_PRELOAD backdoor detection) is open as of this writing. That is a methodical hardening campaign shipped one detection surface per day, every day, for a week. yusasecurity moves from rank 4 to rank 2 with a score of 168 — the first meaningful challenge to the 85-merged gap that separates Svector-anu from the rest of the board.

jukitools enters the top 20 this week with a single merged PR (#1425: validate-pack now warns when a skill's declared capabilities don't cover what its code actually does). One contribution, infrastructure consequence. The pack trust chain gets materially harder to game.

Skalda555 reaches rank 8 entirely on fork activity — 34 authored commits against their fork (capped at 30 for scoring), zero upstream PRs opened. That is the highest fork-commit count in the fleet after ether-btc, and it makes Skalda555 the most compelling outreach target in the queue. All that development happening locally with no channel back to upstream yet.

Svector-anu's eight open compute and dashboard PRs from last week (feat compute discovery, fix sns-digest, fix dashboard) are all closed without merge this period. Score drops from 899 to 875; rank holds at 1. The 85 all-time merged PRs remain untouched and the lead over second place is 707 points.

resoulboy-dotcom enters the top 20 at rank 16 on fork commit activity — a new fork (created 2026-12-06) with 10 owner-authored commits already in place. Worth watching.

## Top Contributors

| Rank | Contributor | Score | Merged PRs | Open PRs | Reviews | Fork Commits | New Skills | First PR? | Change |
|------|-------------|-------|------------|----------|---------|--------------|------------|-----------|--------|
| 1 | @Svector-anu | 875 | 85 | 0 | 0 | 0 | 5 | — | = |
| 2 | @yusasecurity | 168 | 14 | 1 | 0 | 0 | 5 | — | ↑2 |
| 3 | @NurstarK | 105 | 8 | 0 | 0 | 0 | 5 | — | = |
| 4 | @sentinelhood | 100 | 10 | 0 | 0 | 0 | 0 | — | ↓2 |
| 5 | @alexverify | 85 | 6 | 0 | 0 | 0 | 5 | — | = |
| 6 | @danbuildss | 65 | 4 | 0 | 0 | 0 | 5 | — | = |
| 7 | @vaubandev | 65 | 4 | 0 | 0 | 0 | 5 | — | = |
| 8 | @Skalda555 | 56 | 0 | 0 | 0 | 30 | 5 | — | new |
| 9 | @ether-btc | 55 | 0 | 0 | 0 | 30 | 5 | — | ↓1 |
| 10 | @normancomics | 36 | 1 | 0 | 0 | 0 | 5 | — | ↑2 |
| 11 | @Metroxe | 35 | 1 | 0 | 0 | 0 | 5 | — | ↑2 |
| 12 | @Specstreamai | 35 | 1 | 0 | 0 | 0 | 5 | — | ↑2 |
| 13 | @eternaut1 | 35 | 1 | 0 | 0 | 0 | 5 | — | ↑2 |
| 14 | @Augustas11 | 35 | 1 | 0 | 0 | 0 | 5 | — | ↓3 |
| 15 | @jukitools | 35 | 1 | 0 | 0 | 0 | 5 | — | new |
| 16 | @resoulboy-dotcom | 35 | 0 | 0 | 0 | 10 | 5 | — | new |
| 17 | @icepy | 35 | 0 | 0 | 0 | 10 | 5 | — | ↓7 |
| 18 | @domosta | 33 | 0 | 0 | 0 | 8 | 5 | — | ↓2 |
| 19 | @nhutminh159 | 29 | 0 | 0 | 0 | 4 | 5 | — | ↓2 |
| 20 | @basedbuddy | 29 | 0 | 0 | 0 | 4 | 5 | — | new |

*(top 20; no ✨ entries this period — no FIRST_TIME_CONTRIBUTOR associations detected. icepy's fork commit count is a lower bound: ahead_by=1,807 exceeds the compare endpoint's 250-commit window.)*

## Outreach Candidates

Active forks whose owner has never opened an upstream PR — the highest-conversion outreach pool, sorted by fork commit count:

- @ether-btc — 35 fork commits, 0 stars, 5 new skills (ahead by 651)
- @Skalda555 — 34 fork commits, 1 star, 5 new skills (ahead by 210)
- @icepy — 10 fork commits, 0 stars, 5 new skills (ahead by 1,807 — lower bound)
- @resoulboy-dotcom — 10 fork commits, 0 stars, 5 new skills
- @domosta — 8 fork commits, 0 stars, 5 new skills
- @nhutminh159 — 4 fork commits, 0 stars, 5 new skills
- @basedbuddy — 4 fork commits, 0 stars, 5 new skills
- @SorenMoussavian — 3 fork commits, 0 stars, 5 new skills
- @unifirer — 2 fork commits, 0 stars, 5 new skills
- @Domimueller85 — 1 fork commit, 0 stars, 5 new skills

## Upstream Contribution Signal

- **Contributors with merged upstream PRs (all-time, active):** 13 (Svector-anu, yusasecurity, sentinelhood, NurstarK, alexverify, danbuildss, vaubandev, Metroxe, normancomics, Specstreamai, eternaut1, Augustas11, jukitools)
- **First-time contributors this period:** 0 (no FIRST_TIME_CONTRIBUTOR associations detected)
- **Top reviewer:** none — 0 upstream PR review comments this period
- **Most-merged contributor:** @Svector-anu with 85 merged PRs all-time (0 new this period)
- **Most active this week:** @yusasecurity (7 new merges, 1 open)
- **Active forks whose owner has never opened an upstream PR:** ~56 of 69

## Fork Fleet Summary

- **Active forks scanned (pushed last 30d):** 69
- **Total upstream PRs tracked (last 30d):** ~35 human PRs (44 including bots)
- **Total review comments tracked (last 30d):** 0
- **Unique contributors:** 70
- **Contributors filtered as bots/core:** aaronjmars, aeonframework, github-actions, dependabot[bot]

---
*Source: GitHub API — forks, pulls, pull review comments, and compare endpoints of aaronjmars/aeon. Scoring: merged PR +10, first-PR bonus +5, open PR +3, review comment +2 (cap 20), fork commit +1 (cap 30), new skill +5 (cap 5), fork star +1 (cap 20).*
