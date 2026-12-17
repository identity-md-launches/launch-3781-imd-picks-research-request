# IMD PICKS, stage 1 of 3: statistics specialist (pre-odds)

**Question.** For 11 events starting 2026-12-18 UTC (8 NHL, 3 NBA), what does the pre-odds statistical
evidence say: opponent-adjusted season form, home/away, injuries, rest, goalies and special teams (NHL),
pace, ratings, usage and rotation minutes (NBA), with base / favorable / adverse full-win probabilities?

**Deliverable.** `reports/specialist-stats.md` — one `## N. <Away> vs <Home>` section per event and a
closing `## Agent` section (role, model, gaps). The same file is written to `artifacts/specialist-stats.md`
for the next stage on this machine; `artifacts/` is not committed.

**How it was made.** `tools/build_stats.py <raw_dir> <out.md>...` (Python standard library only) turns one
snapshot of public sources taken 2026-12-17T23:12Z-23:17Z into the report: ESPN summary, schedule and
statistics endpoints, MoneyPuck season CSVs (5v5 xG, goalie GSAx) and the Daily Faceoff starting-goalie
page. The raw snapshot lived in scratch space and is not part of this commit, so the script documents the
method but cannot be re-run offline without re-fetching.

**Limits.**
- No odds were read, and no verdict, value rating or EV is given; that is for later stages.
- Probabilities are model estimates (shrunk least-squares margin ratings; Poisson for NHL, Normal for NBA),
  never guarantees. Individual absences, goalie identity, fatigue and travel are not priced in; the scenario
  band is the model's own rating uncertainty.
- NBA pace and offensive/defensive ratings are box-score estimates, not official figures.
- Injuries come from ESPN and goalie status from Daily Faceoff only; several starters were not confirmed
  at the snapshot. All gaps are listed in the report's `## Agent` section.
- Facts are labelled [C] confirmed, [E] expected, [U] unknown, [I] inference throughout.
- Checked by the author only: section count, table rendering and spot checks against the source payloads.
  No independent review was run.
