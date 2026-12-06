# Skill Leaderboard — 2026-12-06

**Verdict:** create-skill jumped from rank 20 to rank 11 this week

*Scanned 67 active forks of aaronjmars/aeon (pushed in last 30 days). 28 are configured (aeon.yml diverges from upstream defaults). Leaderboard scored against the configured 28.*

## Top Skills (configured fleet)

| Rank | Skill | Forks | % Configured | var | model | sched | Δ vs last week |
|------|-------|-------|--------------|-----|-------|-------|----------------|
| 1 | aeon-update ★ | 6 | 21.4% | 0 | 0 | 0 | ↑1 |
| 2 | auto-merge | 5 | 17.9% | 1 | 0 | 0 | ↑1 |
| 3 | narrative-tracker | 5 | 17.9% | 0 | 0 | 0 | ↓2 |
| 4 | token-pick | 5 | 17.9% | 0 | 0 | 0 | ↓1 |
| 5 | github-monitor | 4 | 14.3% | 2 | 0 | 0 | ↓2 |
| 6 | auto-workflow | 4 | 14.3% | 1 | 0 | 0 | ↓3 |
| 7 | skill-health | 4 | 14.3% | 0 | 0 | 0 | ↓4 |
| 8 | defi-overview | 4 | 14.3% | 0 | 0 | 0 | ↓5 |
| 9 | autoresearch | 3 | 10.7% | 2 | 0 | 0 | — |
| 10 | investigation-report ★ | 3 | 10.7% | 2 | 0 | 0 | — |
| 11 | create-skill | 3 | 10.7% | 1 | 0 | 0 | ↑9 |
| 12 | monitor-polymarket | 3 | 10.7% | 0 | 1 | 0 | ↓2 |
| 13 | aeon-doctor ★ | 3 | 10.7% | 0 | 0 | 0 | ↓3 |
| 14 | distribute-tokens | 3 | 10.7% | 0 | 0 | 0 | ↓4 |
| 15 | github-trending | 3 | 10.7% | 0 | 0 | 0 | ↑5 |

(★ = fork-only skill not present in upstream)

## What the fleet is telling us

### Promote
None this week — highest adoption is 21.4% (aeon-update), which is below the 25% threshold. If aeon-update gains one more fork it crosses into Promote territory.

### Match
**deploy-uni-hook** — 2 forks (aminjame7, Domimueller85) independently override model to `claude-opus-5-5`. This is a fork-only skill, so upstream can't adopt the override directly — but it signals operators find this task heavier than the default model handles well.

### Sunset (review for removal or better docs)
Skills in upstream with zero configured-fork adoption and no var usage:

1. **compute-pulse** — Saturday AI compute market; no fork has enabled it
2. **rwa-pulse** — Monday RWA tokenization tracker; zero adoption
3. **builder-map** — Tuesday builder tracking; zero adoption
4. **deal-flow** — Weekly funding round tracker; zero adoption
5. **engagement-act** — Daily engagement copy generator; zero adoption

These may benefit from better SKILL.md discoverability or consolidation into existing digests.

### Fleet-only skills
Skills built by forks that are not in upstream:

| Skill | Forks | Builders |
|-------|-------|---------|
| aeon-update | 6 | omerf3450-lab, Bastiansure, njfyanf9-a11y, icepy, Svector-anu, enuno |
| investigation-report | 3 | domosta, icepy, Domimueller85 |
| aeon-doctor | 3 | omerf3450-lab, njfyanf9-a11y, enuno |
| soul-builder | 2 | njfyanf9-a11y, enuno |
| strategy-builder | 2 | omerf3450-lab, enuno |
| miroshark-matchday | 2 | aminjame7, Domimueller85 |
| deploy-uni-hook | 2 | aminjame7, Domimueller85 |
| flovia | 2 | aminjame7, domosta |
| arc-studio | 2 | aminjame7, Domimueller85 |
| onchain-monitor | 2 | domosta, Domimueller85 |

Additional single-fork originals: shiplog, mention-radar, bounty-hunter, hyperliquid-market-monitor, mine-bean, lawb-pool-monitor, base-x-scanner, base-numbers, arxiv-radar, github-radar, narrative-brief, defillama-radar, revenue-alert, price-alert, compute-resell, prd-issues, glim-mcp, executor-mcp, install-skill, pack-submit, and others from the aminjame7 stack (sns-digest, base-mcp, taskmarket-delegate, hunter-22, send-email, competitor-monitor, cortx-reliability, higgsfield).

## Week-over-week

Previous run: 2026-11-29 (N_CONFIGURED=25, N_ACTIVE=64)

**Rising (≥3 ranks):**
- **create-skill**: rank 20 → rank 11 (↑9) — gained 1 fork (now 3)
- **github-trending**: rank 20 → rank 15 (↑5) — gained 1 fork (now 3)

**Falling (≥3 ranks):**
- **narrative-convergence**: rank 3 → ~rank 20+ (↓17) — lost 2 forks (4f → 2f)
- **memory-flush**: rank 3 → rank ~16 (↓13) — lost 1 fork (4f → 3f)
- **skill-health**: rank 3 → rank 7 (↓4) — same fork count, more competition
- **defi-overview**: rank 3 → rank 8 (↓5) — same fork count, more competition
- **auto-workflow**: rank 3 → rank 6 (↓3) — same fork count, more competition

**New entries:**
- miroshark-matchday (2f), deploy-uni-hook (2f), arc-studio (2f) — from aminjame7/Domimueller85 collaboration lineage
- Boodszw tier: token-alert (1f), defi-monitor (1f), monitor-kalshi (1f), token-report (1f), market-context-refresh (1f), cost-report (1f)

**Dropouts (went to 0 forks):**
- **pm-manipulation** — was 2 forks, now 0

## Fleet composition

| Tier | Count | % |
|------|-------|---|
| Configured | 28 | 41.8% |
| Template (untouched aeon.yml) | 38 | 56.7% |
| Unreadable (no tree / no yml / rate-limited) | 1 | 1.5% |
| **Total active forks** | **67** | **100%** |

Conversion rate improved slightly from 39.1% (25/64) last week to 41.8% (28/67) this week.

## Source status

- Trees fetched: 67 / 67
- aeon.yml readable: 66 / 67
- Rate-limited: 0
- Fork-only skill files inspected: 39 (across all configured forks)

---
*Source: GitHub API — forks of aaronjmars/aeon. Methodology: a fork counts as "configured" if its `aeon.yml` differs from upstream defaults on `enabled`, `model`, `var`, or `schedule` for any skill. Untouched templates are excluded from leaderboard math.*
