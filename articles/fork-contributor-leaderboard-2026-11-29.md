# Fork Contributor Leaderboard — 2026-11-29

*64 contributors moved aaronjmars/aeon this week across 64 active forks, 33 upstream PRs, and 0 review comments.*

## Movement This Week

danbuildss arrives at #6 this week without warning. Two merged PRs in a single week — the Orric Pack listing (API-contract checks for the community registry) and a three-part installer fix that closes gaps in the allowlist, skill icons, and skills.lock handling — push them from outside the top 20 to a tie with vaubandev. The installer fix is the more consequential work: it unblocks pack publishers who've been seeing inconsistent install behavior and hardens the trust chain for community skill distribution. Coming in at 65 points on a first appearance in the top 20 is unusual; doing it on what amounts to infrastructure plumbing is rarer still.

yusasecurity finishes a seven-merge security run. This week's landing — skill-scan now catches credential-file uploads, env dumps, and /dev/tcp socket abuse (PR #1400) — is the capstone on a methodical hardening campaign that started in early November with YUSA Pack registration and escalated through hidden Unicode detection, case-insensitive injection matching, full-folder install scanning, and now credential exfiltration surface coverage. Seven merged PRs, 95 points, up ten from last week. That is the most substantive single-contributor security work in the upstream this period.

Svector-anu opened five compute PRs this week — read-only Prime Intellect adapter, cross-provider aggregated discovery, and three follow-ups — without a single merge. The compute workstream is the most active unmerged thread in the repo right now. Score nudges from 879 to 899 on the +3-per-open-PR counting alone, pushing their all-time lead to 774 points over sentinelhood.

Five fresh faces entered the top 20: danbuildss (#6), Augustas11 (#11), Specstreamai (#14), eternaut1 (#15), and wtfsayo (#20). All arrived via active PRs: Augustas11 submitted the Dextr gateway integration (open, billing-per-token), Specstreamai merged the SpecStream Pack listing, eternaut1 merged Ironflow keyless Hyperliquid market data, and wtfsayo opened the Hyperliquid CLI Pack. The five displaced richard7463 and anondevv69 (both forks went quiet) plus unifirer, TReinaCOM, and FggDarkOnee420 (bumped down by the new entries despite unchanged scores).

## Top Contributors

| Rank | Contributor | Score | Merged PRs | Open PRs | Reviews | Fork Commits | New Skills | First PR? | Change |
|------|-------------|-------|------------|----------|---------|--------------|------------|-----------|--------|
| 1 | @Svector-anu | 899 | 85 | 8 | 0 | 0 | 5 | — | = |
| 2 | @sentinelhood | 125 | 10 | 0 | 0 | 0 | 5 | — | = |
| 3 | @NurstarK | 108 | 8 | 1 | 0 | 0 | 5 | — | = |
| 4 | @yusasecurity | 95 | 7 | 0 | 0 | 0 | 5 | — | = |
| 5 | @alexverify | 85 | 6 | 0 | 0 | 0 | 5 | — | = |
| 6 | @danbuildss | 65 | 4 | 0 | 0 | 0 | 5 | — | new |
| 7 | @vaubandev | 65 | 4 | 0 | 0 | 0 | 5 | — | ↓1 |
| 8 | @ether-btc | 58 | 0 | 1 | 0 | 30 | 5 | — | ↓1 |
| 9 | @duan521127 | 41 | 0 | 0 | 0 | 16 | 5 | — | = |
| 10 | @icepy | 39 | 0 | 1 | 0 | 11 | 5 | — | = |
| 11 | @Augustas11 | 38 | 1 | 1 | 0 | 0 | 5 | — | new |
| 12 | @normancomics | 36 | 1 | 0 | 0 | 0 | 5 | — | ↓1 |
| 13 | @Metroxe | 35 | 1 | 0 | 0 | 0 | 5 | — | = |
| 14 | @Specstreamai | 35 | 1 | 0 | 0 | 0 | 5 | — | new |
| 15 | @eternaut1 | 35 | 1 | 0 | 0 | 0 | 5 | — | new |
| 16 | @domosta | 33 | 0 | 0 | 0 | 8 | 5 | — | ↓2 |
| 17 | @nhutminh159 | 29 | 0 | 0 | 0 | 4 | 5 | — | ↓2 |
| 18 | @Domimueller85 | 29 | 0 | 1 | 0 | 1 | 5 | — | ↑1 |
| 19 | @SorenMoussavian | 28 | 0 | 0 | 0 | 3 | 5 | — | ↓3 |
| 20 | @wtfsayo | 28 | 0 | 1 | 0 | 0 | 5 | — | new |

*(top 20; no ✨ entries this period — no FIRST_TIME_CONTRIBUTOR associations detected. icepy's fork commit count is a lower bound: ahead_by=1,637 exceeds the compare endpoint's 250-commit window.)*

## Outreach Candidates

Active forks whose owner has never opened an upstream PR — the highest-conversion outreach pool, sorted by fork commit count:

- @duan521127 — 16 fork commits, 0 stars, 5 new skills
- @domosta — 8 fork commits, 0 stars, 5 new skills
- @nhutminh159 — 4 fork commits, 0 stars, 5 new skills
- @SorenMoussavian — 3 fork commits, 0 stars, 5 new skills (ai2human series, local verification tooling)
- @unifirer — 2 fork commits, 0 stars, 5 new skills
- @TReinaCOM — 2 fork commits, 0 stars, 5 new skills
- @swarm-ai-research — 0 fork commits, 2 stars, 5 new skills (ahead by 1,416 commits — high-divergence fork)
- @FggDarkOnee420 — 0 fork commits, 1 star, 5 new skills
- @Skalda555 — 0 fork commits, 1 star, 5 new skills
- @rauhaton — 0 fork commits, 0 stars, 5 new skills (108 commits ahead)

## Upstream Contribution Signal

- **Contributors with merged upstream PRs:** 12 (Svector-anu, sentinelhood, NurstarK, yusasecurity, alexverify, danbuildss, vaubandev, normancomics, Metroxe, Specstreamai, eternaut1, Augustas11)
- **First-time contributors this period:** 0 (no FIRST_TIME_CONTRIBUTOR associations detected)
- **Top reviewer:** none — 0 upstream PR review comments this period
- **Most-merged contributor:** @Svector-anu with 85 merged PRs all-time (0 new merges this period)
- **Most active this week:** @yusasecurity (1 new merge), @danbuildss (2 new merges), @NurstarK (1 new merge on 2026-11-19)
- **Active forks whose owner has never opened an upstream PR:** ~48 of 64

## Fork Fleet Summary

- **Active forks scanned (pushed last 30d):** 64
- **Total upstream PRs tracked (last 30d):** 33
- **Total review comments tracked (last 30d):** 0
- **Unique contributors:** 64
- **Contributors filtered as bots/core:** aaronjmars, aeonframework, Copilot[bot], github-actions

---
*Source: GitHub API — forks, pulls, pull review comments, and compare endpoints of aaronjmars/aeon. Scoring: merged PR +10, first-PR bonus +5, open PR +3, review comment +2 (cap 20), fork commit +1 (cap 30), new skill +5 (cap 5), fork star +1 (cap 20).*
