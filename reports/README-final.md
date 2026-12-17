# IMD PICKS · Final review (stage 3 of 3)

**Question.** For 11 fixtures starting 2026-12-18 UTC (8 NHL, 3 NBA), which single forecast per game holds up best when the [Stage 1 model](specialist-stats.md) is set against bookmaker prices, what is the runner-up, and does anything qualify as a bet?

**Answer.** Nothing qualifies. All 11 events are FORECAST ONLY.

**Deliverables.** `artifacts/report.md` and `artifacts/report.json` (delivered separately, not committed), built by `tools/build_final.py <espn_raw_dir> <fetchedAt> <createdAt>` from the two specialist files and one ESPN summary snapshot per event.

**Limits.**
- Prices are DraftKings lines as shown in ESPN's summary feed at 2026-12-17T23:22:35Z. They were not confirmed on DraftKings, and FanDuel was not re-checked.
- Settlement and overtime rules are those cited by Stage 2; the rule pages were not re-fetched.
- Reviewer probability is the midpoint of the model and the margin-free price. That weighting is a judgment, not an estimate.
- Starting goalies and line-ups were not re-checked after Stage 1. Team totals and player markets were not researched.
- The raw ESPN snapshot lived in scratch space, so the script cannot be re-run offline.
- Checked by the author only (JSON parse, probability sums, EV arithmetic, markdown/JSON match). No independent review ran.
