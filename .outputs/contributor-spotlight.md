## Summary

**Status: `SPOTLIGHT_NO_COHORT_DATA`** — skill exited cleanly without notifying.

**What happened:**
- Checked `articles/fork-cohort-*.md` — no files exist (the `fork-cohort` skill has never run or never written its article output).
- Checked `memory/topics/fork-cohort-state.json` — file does not exist.
- Per SKILL.md step 2: both sources missing → log `SPOTLIGHT_NO_COHORT_DATA` and exit. The skill cannot fabricate cohort assignments.

**Files modified:**
- `memory/logs/2026-12-20.md` — appended `Contributor Spotlight` log block with `SPOTLIGHT_NO_COHORT_DATA` status.

**Follow-up needed:**
- The `fork-cohort` skill (scheduled Sunday 19:00 UTC) must run successfully and write its article/state before `contributor-spotlight` can produce a recognition post. Once that data exists, the next run of this skill will auto-pick the top POWER fork and produce the full article.
