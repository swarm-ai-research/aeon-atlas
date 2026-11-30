# AI Framework Watch — 2026-11-30

**Verdict:** RELEASE WEEK: 4 frameworks shipped — langgraph, crewai, mastra, pydantic-ai

**Tracked:** 9 of 9 frameworks  ·  **Unreachable:** 0  ·  **Anchor:** aaronjmars/aeon

> **Notable:** microsoft/autogen is now **archived** — this was not the case on 2026-11-09 (last run). The repo
> was flagged `archived: true` in the GitHub API as of this run. AutoGen shipped no new releases since
> python-v0.7.5 in September 2025; with 61.9k stars it remains a significant reference point but active
> development has ended.

> **Baseline note:** Last run was 2026-11-09 (21 days ago). Both 7d Δ and 30d Δ columns share the same
> baseline (11-09 state). Deltas reflect cumulative gains over 21 days, not 7. Week-on-week comparison will
> normalize once the weekly cadence resumes.

---

## Ranked table

(Sorted by `star_delta_7d` desc; anchor pinned top; autogen kept for one appearance then dropped from future runs)

| Framework | Stars | 7d Δ† | 30d Δ† | Releases (7d) | Breaking? | Headline |
|-----------|-------|--------|--------|---------------|-----------|----------|
| aaronjmars/aeon | 801 | +12 | +12 | 0 | — | No new release (last: v0.1.0, Jul 2026) |
| langchain-ai/langgraph | 45,608 | +929 | +929 | 1 | — | cli==0.4.44: incremental CLI update |
| crewAIInc/crewAI | 61,379 | +703 | +703 | 1 | — | 1.15.45: patch release |
| mastra-ai/mastra | 29,912 | +487 | +487 | 1 | — | @mastra/core@1.86.0: weekly cadence |
| pydantic/pydantic-ai | 21,461 | +362 | +362 | 4 | — | v2.74–v2.77: daily release cadence |
| stanfordnlp/dspy | 39,312 | +332 | +332 | 0 | — | 3.5.0 on 2026-11-10 (just outside 7d window) |
| huggingface/smolagents | 30,593 | +322 | +322 | 0 | — | No release since May 2026 |
| run-llama/llama_index | 53,080 | +227 | +227 | 0 | — | v0.14.26 on 2026-11-13 (outside 7d window) |
| microsoft/autogen | 61,966 | +211 | +211 | 0 | [ARCHIVED] | Repo archived Nov 2026 — no active development |

† Both deltas share the same 2026-11-09 baseline (21-day interval). The 30d column will diverge once the
state accumulates a true 30-day sample.

---

## Releases (7-day window: 2026-11-23 to 2026-11-30)

### langchain-ai/langgraph
- **cli==0.4.44** (2026-11-25) — Incremental CLI update; changelog notes changes since cli==0.4.43.

### crewAIInc/crewAI
- **1.15.45** (2026-11-24) — Patch release in crewAI's high-frequency cadence (8 releases in last 21d). No
  breaking markers.

### mastra-ai/mastra
- **@mastra/core@1.86.0** (2026-11-25) — "November 25, 2026" highlights release. Mastra has shipped weekly
  since at least @mastra/core@1.81.0 (Nov 2).

### pydantic/pydantic-ai
- **v2.77.0** (2026-11-27) — Fourth release in four days. No breaking markers in release notes.
- **v2.76.0** (2026-11-26) — Third of the week.
- **v2.75.0** (2026-11-25) — Second of the week.
- **v2.74.0** (2026-11-24) — Kicked off the daily cadence.

---

## Momentum picks

No momentum picks this run. Due to the 21-day baseline gap (last run 2026-11-09), the 7d and 30d deltas
share the same starting point, making the ≥3× weekly-average test degenerate — it would fire for all major
frameworks and produce false signals. Resuming weekly cadence will restore this signal from the next run.

**What stands out anyway (absolute gains, 21d):** langgraph leads at +929, crewai at +703, mastra at +487.
pydantic-ai's daily release cadence (4 releases in 7 days, v2.74–v2.77) is the most active ship rate in the
cohort this week. dspy's 3.5.0 "A Lighter, Faster Foundation" release on 2026-11-10 was just outside the
7-day window but signals a rewrite or major internal overhaul worth tracking.

---

## Anchor position

aeon (aaronjmars/aeon) sits at the bottom of the star-delta table this run: +12 stars over 21 days (from 789
to 801), no new releases since v0.1.0 in July 2026. The fork fleet has expanded to 318 forks — which signals
operator interest in the platform even if the upstream star count is growing slowly relative to framework
peers. aeon's value is as a runtime for the frameworks in this table, not a competitor to them, so the gap in
raw star counts reflects different distribution channels. The 11-29 fork-contributor-leaderboard showed 64
active forks with @Svector-anu at the top — the downstream activity is real even if the upstream headline
number is modest.

---

## autogen archival

microsoft/autogen is now marked `archived: true` in the GitHub API. Last GitHub push was 2026-11-12; last
release was python-v0.7.5 in September 2025 (over a year ago). The repo has 61.9k stars and 9.4k forks —
it will remain a reference in the ecosystem and many operators still run it, but Microsoft has signalled
active development is complete. AutoGen's successor is likely AutoGen 0.4+ / AG2 (the community fork) — if
tracking that becomes relevant, the watchlist slug would need an explicit edit.

autogen is flagged as `archived: true` in the updated state; it will not appear in the ranked table in future
runs.

---

## Source status

`gh_api: ok · reachable: 9/9 · releases_lookup: 9/9 · breaking_signals_fired: 0`
