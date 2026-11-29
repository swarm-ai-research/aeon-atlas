# Fork Skill Digest — 2026-11-29

**Verdict:** 60 forks disable operator-scorecard (upstream on) — fleet is voting it as noise

*Scanned 64 active forks of aaronjmars/aeon (pushed in last 30 days). 61 are configured (aeon.yml diverges from upstream defaults). Divergence scored against the configured 61.*

## Default-flip candidates

### Enable upward (upstream off → fleet enables)

No skills crossed the 50% enable-upward threshold this week.

### Disable downward (upstream on → fleet disables)

| Skill | Forks disabled | % of configured | Δ vs last week |
|-------|----------------|-----------------|----------------|
| operator-scorecard | 60 | 98% | — |
| skill-health | 52 | 85% | — |

Both patterns remain well above the 50% flip threshold. operator-scorecard has been at ≥98% for two consecutive weeks; this is a fleet consensus, not noise. Consider flipping the upstream default to `enabled: false` and renaming it an opt-in operator tool.

## Fleet consensus on alternative settings

### Model overrides

No model override pattern crossed the 40% consensus threshold this week.

### Var hotspots

No var override pattern crossed the 30% threshold this week.

### Schedule overrides

None this week.

## Watchlist (emerging — 25–49% adoption)

None this week.

## Heaviest customizers (top 5)

| Fork | Total overrides | Dominant category | Notes |
|------|-----------------|-------------------|-------|
| Domimueller85/aeon | ~80 | fork-only | 44 fork-only skills (compute-resell, deploy-uni-hook, sc-audit, etc.) + full content/DeFi stack enabled |
| SorenMoussavian/SorenOS-Aeon | ~55 | fork-only | **New this week** — 50+ fork-only skills including 8 novel ai2human-* skills (AI-to-human handoff protocols) + anatomy, canister-audit |
| enuno/noesis-aeon | ~23 | fork-only | 9 fork-only skills (executor-mcp, glim-mcp, install-skill, pack-submit, strategy-builder, aeon-doctor, aeon-update, soul-builder, idea-forge) |
| njfyanf9-a11y/aeon-njfyanf9-a11y | ~13 | meta | fork-fleet, aeon-doctor, aeon-update, shiplog, soul-builder; active fleet-control + spawn-instance |
| icepy/aeon-token | ~13 | fork-only | 9 fork-only skills (arxiv-radar, github-radar, narrative-brief, defillama-radar, etc.) |

## Fork-only skills

**New this week — SorenMoussavian/SorenOS-Aeon (not in previous run):**

| Fork | Skill | Notes |
|------|-------|-------|
| SorenMoussavian/SorenOS-Aeon | ai2human-route-task | AI→human task routing |
| SorenMoussavian/SorenOS-Aeon | ai2human-digital-qa | AI→human digital QA handoff |
| SorenMoussavian/SorenOS-Aeon | ai2human-local-verification | AI→human local verification |
| SorenMoussavian/SorenOS-Aeon | ai2human-physical-handoff | AI→human physical handoff |
| SorenMoussavian/SorenOS-Aeon | ai2human-research-compliance | AI→human research compliance |
| SorenMoussavian/SorenOS-Aeon | ai2human-social-campaign | AI→human social campaign |
| SorenMoussavian/SorenOS-Aeon | ai2human-proof-lifecycle | AI→human proof lifecycle |
| SorenMoussavian/SorenOS-Aeon | ai2human-handoff | AI→human handoff (generic) |
| SorenMoussavian/SorenOS-Aeon | anatomy | Custom anatomy skill |
| SorenMoussavian/SorenOS-Aeon | canister-audit | Canister audit skill |

The ai2human-* pack is the standout: 8 skills covering a full AI-to-human handoff protocol (routing, QA, verification, compliance, social, proof lifecycle). This is a novel pattern not seen in any other fork — surfaces a potential upstream skill pack for agentic workflows that require human verification steps.

**Carried over from previous run (all still present):**

Domimueller85/aeon (44 skills), domosta/aeon (4), hypurr-inc/aeon (1), duan521127/aeon (1), enuno/noesis-aeon (9), njfyanf9-a11y/aeon-njfyanf9-a11y (4), icepy/aeon-token (9), vaubandev/aeon (2), airdropia/aeon (1), anondevv69/bankr-space-aeon (1), 00288/aeon (1), lawbworld-tech/aeon (1), damo-nu11/aeon-minebean (1), Svector-anu/aeon (1), Kodawari10/aeon (1).

## Week-over-week

| Signal | Detail |
|--------|--------|
| NEW_FORK_ONLY | SorenMoussavian/SorenOS-Aeon — ai2human-* (8 skills), anatomy, canister-audit |
| NEW_HEAVY_CUSTOMIZER | SorenMoussavian/SorenOS-Aeon entered top-5 (new this week, ~55 overrides) |
| DEFAULT_FLIP_DISABLE | operator-scorecard: 98.3% → 98% (stable). skill-health: 93.2% → 85% (weakened but holding) |

No FADED, STRENGTHENED, or NEW_FLIP signals.

## Fleet composition

| Tier | Count | % |
|------|-------|---|
| Configured | 61 | 95% |
| Template (untouched aeon.yml) | 2 | 3% |
| Unreadable | 1 | 2% |
| **Total active** | 64 | 100% |

## Source status

- Trees fetched: 64 / 64
- aeon.yml readable: 63 / 64
- YAML parse failures: 0
- Rate-limited: 0
- Fork-only skills inspected: ~95 total across all forks; 10 genuinely new this run

## Appendix — full divergence table

Sorted by total override count desc. Skills with at least one non-zero divergence signal.

| Skill | enable_diff | var_overrides | model_overrides | schedule_overrides |
|-------|-------------|---------------|-----------------|-------------------|
| operator-scorecard | 60 | 0 | 0 | 0 |
| skill-health | 52 | 0 | 0 | 0 |
| heartbeat | ~8 | 0 | 0 | ~25 |
| atlas | 0 | 0 | 0 | ~5 |
| ai-framework-watch | 0 | 0 | 0 | ~3 |
| narrative-tracker | ~5 | 0 | 0 | ~3 |
| fork-cohort | 0 | 0 | 0 | ~3 |

*Note: low-signal skills estimated from spot-check sample; full count not available without exhaustive per-fork enumeration.*

---
*Source: GitHub API — forks of aaronjmars/aeon. Methodology: a fork is "configured" if its aeon.yml diverges from upstream defaults on enabled, model, var, or schedule for any skill. Untouched templates are excluded from divergence math. Companion to skill-leaderboard (popularity) and fork-fleet (per-fork work).*
