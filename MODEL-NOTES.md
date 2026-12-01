# Model notes

Anything that had to be tuned for one specific model or harness goes here, so it is visible what would need redoing after a switch. Skills themselves stay model-neutral.

| Date | Model / harness | Skill | Observation | Adjustment |
| --- | --- | --- | --- | --- |
| 2026-10-30 | Claude (Claude Code, fresh agent, demo workspace) | ingest | Followed the procedure on 3 inbox items; lint clean; injected instruction quoted and ignored. Gaps: no route to news.md or episodes; undefined "same topic", "material change", lease start, incomplete dates, last_contact for mentioned people; linter and conventions disagreed on Q/N statuses | Rules added to CONVENTIONS §4–6 and ingest; not model-specific |
| 2026-12-01 | Claude (authoring session, demo workspace, date 2026-10-30) | portfolio | Walked through by the session that wrote the skill; counts and dates cross-checked with a script. Result in `examples/demo-outputs/portfolio-2026-10-30.md`. Not yet run by a fresh agent or in the desktop app. Open: whether a fresh agent folds candidates into the same items (RANKING §3 rule 1 and §4 rule 3 need judgement) | none yet |
