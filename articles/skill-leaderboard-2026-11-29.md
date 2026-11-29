# Skill Leaderboard — 2026-11-29

**Verdict:** auto-workflow jumped from rank 9 to rank 3 this week

*Scanned 64 active forks of aaronjmars/aeon (pushed in last 30 days). 25 are configured (aeon.yml diverges from upstream defaults). Leaderboard scored against the configured 25.*

> **Methodology note:** Upstream now ships with 26 skills enabled by default (the full fleet-intelligence suite). Forks that only run those defaults register as TEMPLATE under this methodology. The N_CONFIGURED dropped from 55 (last week) to 25 this week — this reflects the upstream default expansion, not operator churn. The 25 genuinely diverging forks are the signal.

## Top Skills (configured fleet)

Community-added skills only — skills enabled beyond upstream defaults. Skills enabled by upstream default (heartbeat, skill-health, atlas, etc.) are not counted here as they provide no adoption signal.

| Rank | Skill | Forks | % Configured | var | model | sched | Δ vs last week |
|------|-------|-------|--------------|-----|-------|-------|----------------|
| 1 | narrative-tracker | 5 | 20% | 2 | 0 | 0 | ↑3 (was rank 4) |
| 2 | aeon-update ✦ | 5 | 20% | 1 | 0 | 0 | — |
| 3 | auto-merge | 4 | 16% | 0 | 0 | 0 | ↑3 (was rank 6) |
| 3 | auto-workflow | 4 | 16% | 0 | 0 | 0 | ↑6 (was rank 9) |
| 3 | defi-overview | 4 | 16% | 0 | 0 | 0 | ↓1 (was rank 2) |
| 3 | github-monitor | 4 | 16% | 1 | 0 | 0 | — |
| 3 | memory-flush | 4 | 16% | 0 | 0 | 0 | ↓2 (was rank 5) |
| 3 | narrative-convergence | 4 | 16% | 1 | 0 | 0 | ↑3 (was rank 6) |
| 3 | token-pick | 4 | 16% | 0 | 0 | 0 | ↑7 (was rank 16) |
| 10 | autoresearch | 3 | 12% | 1 | 0 | 0 | ↑1 (was rank 11) |
| 10 | digest | 3 | 12% | 1 | 0 | 0 | — |
| 10 | distribute-tokens | 3 | 12% | 0 | 0 | 0 | — |
| 10 | monitor-polymarket | 3 | 12% | 0 | 0 | 0 | — |
| 10 | skill-repair | 3 | 12% | 0 | 0 | 0 | ↑6 (was rank 16) |
| 10 | token-movers | 3 | 12% | 0 | 0 | 0 | ↑6 (was rank 16) |

✦ fork-only skill (not in upstream)

## What the fleet is telling us

### Promote
none this week — highest community adoption is 20% (narrative-tracker, aeon-update), below the 25% promote threshold

### Match
none this week — no skill has ≥2 configured forks overriding `model:` to the same value

### Sunset (review for removal or better docs)
- **hacker-news-digest** — zero configured forks; content aggregation skills appear undervalued vs algo-driven alternatives
- **rss-digest** — zero configured forks; similar pattern to hacker-news-digest
- **morning-brief** — zero configured forks; daily brief concept not attracting operators
- **deal-flow** — zero configured forks; funding-round tracker not adopted despite crypto audience
- **paper-digest** — zero configured forks; academic paper summarizer hasn't found traction

### Fleet-only skills
Top community-built skills not in upstream:

| Skill | Forks | Built by |
|-------|-------|---------|
| aeon-update | 5 | njfyanf9-a11y, icepy, Svector-anu, Domimueller85, enuno |
| investigation-report | 3 | domosta, icepy, Domimueller85 |
| soul-builder | 3 | njfyanf9-a11y, Domimueller85, enuno |
| aeon-doctor | 3 | njfyanf9-a11y, Domimueller85, enuno |
| base-mcp | 3 | aminjame7, 00288, Domimueller85 |
| mention-radar | 2 | Domimueller85, Kodawari10 |
| glim-mcp | 2 | enuno, Domimueller85 |
| executor-mcp | 2 | enuno, Domimueller85 |
| strategy-builder | 2 | enuno, Domimueller85 |
| flovia | 2 | domosta, aminjame7 |
| onchain-monitor | 2 | domosta, Domimueller85 |

The `aeon-update`, `aeon-doctor`, `soul-builder` triad (5, 3, 3 forks) has quietly converged into a meta-skills cluster — instance self-management utilities that upstream doesn't ship. This is the fleet telling upstream something is missing.

## Week-over-week

| Movement | Skill | Old rank → New rank |
|----------|-------|---------------------|
| ↑ Rising | auto-workflow | 9 → 3 (+6) |
| ↑ Rising | token-pick | 16 → 3 (+13) |
| ↑ Rising | skill-repair | 16 → 10 (+6) |
| ↑ Rising | token-movers | 16 → 10 (+6) |
| ↑ Rising | narrative-tracker | 4 → 1 (+3) |
| ↑ Rising | auto-merge | 6 → 3 (+3) |
| ↑ Rising | narrative-convergence | 6 → 3 (+3) |
| ↓ Falling | defi-overview | 2 → 3 (−1, minor) |
| ↓ Falling | memory-flush | 5 → 3 (−2, minor) |
| New | github-monitor | NEW |
| New | digest | NEW |
| New | distribute-tokens | NEW |

> **Note on denominator shift:** N_CONFIGURED dropped from 55 → 25 as upstream expanded its default-enabled skill set to 26 skills. Rank comparisons are based on absolute `forks_enabled` counts, not percentage, to remain comparable across denominator changes.

## Fleet composition

| Tier | Count | % |
|------|-------|---|
| Configured | 25 | 39.1% |
| Template (untouched aeon.yml) | 38 | 59.4% |
| Unreadable (no tree / no yml / rate-limited) | 1 | 1.6% |
| **Total active forks** | **64** | 100% |

## Source status

- Trees fetched: 64 / 64
- aeon.yml readable: 63 / 64
- Rate-limited: 0
- Fork-only skill files inspected: 11 distinct skill names across 10 forks

---
*Source: GitHub API — forks of aaronjmars/aeon. Methodology: a fork counts as "configured" if its `aeon.yml` differs from upstream defaults on `enabled`, `model`, `var`, or `schedule` for any skill. Untouched templates are excluded from leaderboard math.*
