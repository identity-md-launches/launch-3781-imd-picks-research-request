# Stage 1 - statistics specialist (pre-odds): IMD PICKS, 11 events on 2026-12-18 UTC

Snapshot of all sources: **2026-12-17T23:12:39Z** (UTC). No odds were read at this stage; no verdict, value rating, EV or BET label is given here. Probabilities are model estimates, never guarantees.

## Method and labels

- **[C] confirmed** = read directly from the cited source at the snapshot time. **[E] expected** = the source itself marks it provisional (day-to-day, a goalie not marked Confirmed, an estimated return date). **[U] unknown** = not obtainable; logged as a gap. **[I] inference** = computed here from [C] data with the stated formula.
- **Opponent-adjusted form [I]**: least-squares margin rating (SRS) on every completed 2026-27 regular-season game that started before 2026-12-17T23:00Z, from ESPN team schedules: `margin = home_edge + r_home - r_away`. Home edge and residual spread are estimated from the same games. OT/SO games count as a one-goal margin.
- **Shrinkage [I]**: empirical Bayes toward the league baseline (0). Between-team variance tau^2 = observed variance of raw ratings minus mean sampling variance; each rating is multiplied by tau^2/(tau^2 + sigma^2/n). No hand-chosen weights or priors are used.
  - NHL: 550 games; home edge +0.11 goals; residual SD 2.51; league mean total 6.35; shrink factor on margin ratings 0.64-0.69, on total deviations 0.10-0.12.
  - NBA: 396 games; home edge +1.46 points; residual SD 14.05; league mean total 225.34; shrink factor on margin ratings 0.70-0.74, on total deviations 0.55-0.60.
- **NHL full-win p [I]**: independent Poisson goals with lambda = (expected total +/- expected margin)/2; expected total = league mean + both teams' shrunk total deviations (totals are *not* opponent-adjusted). Full win (moneyline incl. OT/SO) = P(regulation win) + 0.5 x P(regulation tie). The 0.5 split is an **assumption**, not an estimate; independent Poisson slightly understates ties. Puck-line and totals columns use the final score including the one OT/SO goal.
- **NBA full-win p [I]**: Normal(expected margin, residual SD). Pace/ORtg/DRtg are **estimates** from ESPN box totals: possessions = FGA - OREB + TOV + 0.44 x FTA (own possessions are also the DRtg denominator, since opponent box totals were not fetched). Usage = 100 x (FGA + 0.44 x FTA + TOV) x (team MIN/5) / (MIN x team(FGA + 0.44 x FTA + TOV)), season totals.
- **Scenarios [I]**: the effect of one absent player or one goalie is **not** converted into probability, because that needs a weight this stage cannot source. The key unknown is named, and favorable/adverse move the expected margin by +/-1 posterior SD of the rating difference (the model's own uncertainty after shrinkage). Favorable = favorable to the home team. Read the band as a floor on real uncertainty, not as the measured effect of the named unknown.
- **Rest**: hours between scheduled start times (ESPN). Back-to-back = previous game started 30 h or less earlier.
- **Sources** (each fetched once between 2026-12-17T23:12:39Z and 2026-12-17T23:17Z): ESPN summary `https://site.api.espn.com/apis/site/v2/sports/{hockey/nhl|basketball/nba}/summary?event=<id>`; ESPN schedules `https://site.api.espn.com/apis/site/v2/sports/<sport>/<league>/teams/<id>/schedule?season=2027&seasontype=2`; ESPN NBA team stats `https://site.api.espn.com/apis/site/v2/sports/basketball/nba/teams/<id>/statistics`; ESPN NBA player stats `https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/statistics/byathlete?season=2027&seasontype=2`; MoneyPuck `https://moneypuck.com/moneypuck/playerData/seasonSummary/2026/regular/teams.csv` and `https://moneypuck.com/moneypuck/playerData/seasonSummary/2026/regular/goalies.csv`; Daily Faceoff `https://www.dailyfaceoff.com/starting-goalies/2026-12-17`.

## 1. St. Louis Blues vs Boston Bruins

St. Louis Blues at Boston Bruins (home). Start 2026-12-18T00:00Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892946 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: BOS total 19-13-1, home 12-8-0. STL total 17-14-4, road 5-8-2.
- Last five BOS (UTC dates): 2026-12-09 @ FLA L 7-3; 2026-12-11 @ TB W 5-1; 2026-12-12 vs NJ L 5-3; 2026-12-13 @ CAR L 4-1; 2026-12-16 vs FLA W 4-3 OT.
- Last five STL (UTC dates): 2026-12-09 vs COL W 5-2; 2026-12-11 @ UTA L 3-1; 2026-12-13 @ DAL L 8-4; 2026-12-14 vs TB L 7-2; 2026-12-16 vs WPG L 2-1 SO.
- Season series: STL leads series 1-0.
- Rest BOS: previous game started 2026-12-16T00:00Z, 48 h before this start: not a back-to-back; 4 games in the prior 7 days.
- Rest STL: previous game started 2026-12-16T01:00Z, 47 h before this start: not a back-to-back; 4 games in the prior 7 days.
- BOS per game: GF 3.45, GA 3.03, shots for 27.1, shots against 28.5; PP 22.9%, PK 80.0%.
- STL per game: GF 3.17, GA 3.26, shots for 26.1, shots against 30.1; PP 21.1%, PK 76.6%.
- BOS 5v5 (MoneyPuck, 33 GP): xGF 70.2, xGA 68.8, xGF% 50.0; actual goals 75-64; all-situations xGF% 48.0.
- STL 5v5 (MoneyPuck, 35 GP): xGF 76.2, xGA 78.4, xGF% 49.0; actual goals 75-76; all-situations xGF% 48.0.

**Goalies**

- BOS starter per Daily Faceoff: **Jeremy Swayman**, status "Confirmed" [C], note posted 2026-12-17T15:58Z. Source note: Swayman will start vs. St. Louis on Thursday.
  - Jeremy Swayman: GP 24, SV% .891, GAA 3.06 (ESPN) [C]; GSAx +2.5 over 24 GP, +0.10 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Michael DiPietro: GP 10, SV% .920, GAA 2.30 (ESPN) [C]; GSAx +8.0 over 10 GP, +0.83 per 60 (MoneyPuck xGoals - goals, all situations) [C].
- STL starter per Daily Faceoff: **Joel Hofer**, status "Confirmed" [C], note posted 2026-12-17T22:59Z. Source note: Hofer will start in Boston on Thursday.
  - Joel Hofer: GP 25, SV% .918, GAA 2.40 (ESPN) [C]; GSAx +14.7 over 25 GP, +0.59 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Jordan Binnington: GP 11, SV% .848, GAA 4.85 (ESPN) [C]; GSAx -15.0 over 11 GP, -1.49 per 60 (MoneyPuck xGoals - goals, all situations) [C].

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- BOS, Hampus Lindholm: Injured Reserve [C], Upper Body; listed 2026-12-17T19:34Z; est. return 2027-01-01.
- BOS, Nikita Zadorov: Injured Reserve [C], Forearm; listed 2026-12-12T22:18Z; est. return 2027-02-13.
- BOS, Elias Lindholm: Injured Reserve [C], Wrist; listed 2026-12-01T19:48Z; est. return 2027-04-01.
- STL, Robert Thomas: Day-To-Day [E], Lower Body; listed 2026-12-16T19:00Z; est. return 2026-12-17.
- STL, Tyler Tucker: Injured Reserve [C], Knee; listed 2026-12-10T17:10Z; est. return 2026-12-27.
- STL, Dillon Dube: Injured Reserve [C], Neck; listed 2026-12-07T18:05Z; est. return 2027-01-02.
- STL, Torey Krug: Injured Reserve [C], Ankle; listed 2026-10-13T01:42Z; est. return 2027-07-01.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- BOS: 33 GP; raw rating +0.50, shrunk +0.33 (posterior SD 0.35); mean margin at home +0.50 (20 GP), away +0.38 (13 GP), splits unshrunk and not opponent-adjusted.
- STL: 35 GP; raw rating +0.06, shrunk +0.04 (posterior SD 0.35); mean margin at home +0.30 (20 GP), away -0.60 (15 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) +0.40; rating-difference SD 0.50; expected total 6.39.

**Scenarios [I]**. Key unknown: status of Robert Thomas (STL, Day-To-Day).

| scenario | assumption | exp. margin | lambda home / away | home full-win p | away full-win p | reg. tie | home -1.5 | away -1.5 | over 5.5 | over 6.5 |
|---|---|---|---|---|---|---|---|---|---|---|
| base | shrunk ratings as measured | +0.40 | 3.40 / 3.00 | 0.561 | 0.439 | 0.159 | 0.326 | 0.221 | 0.615 | 0.505 |
| favorable (home) | margin +1 rating SD | +0.89 | 3.64 / 2.75 | 0.636 | 0.364 | 0.152 | 0.399 | 0.167 | 0.615 | 0.503 |
| adverse (home) | margin -1 rating SD | -0.10 | 3.15 / 3.24 | 0.485 | 0.515 | 0.161 | 0.259 | 0.284 | 0.615 | 0.506 |

**Uncertainty and unanswered**: unresolved at snapshot: status of Robert Thomas (STL, Day-To-Day). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## 2. Calgary Flames vs Tampa Bay Lightning

Calgary Flames at Tampa Bay Lightning (home). Start 2026-12-18T00:00Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892947 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: TB total 18-11-4, home 10-5-2. CGY total 14-18-3, road 7-10-2.
- Last five TB (UTC dates): 2026-12-08 vs CBJ L 3-2 SO; 2026-12-11 vs BOS L 5-1; 2026-12-12 vs PIT L 2-1 SO; 2026-12-14 @ STL W 7-2; 2026-12-16 @ PIT L 6-2.
- Last five CGY (UTC dates): 2026-12-05 vs WSH L 10-3; 2026-12-09 vs NSH W 6-5; 2026-12-11 @ NYI W 3-2; 2026-12-12 @ PHI L 4-0; 2026-12-16 @ BUF L 4-3 OT.
- Season series: Series starts 12/17.
- Rest TB: previous game started 2026-12-16T00:00Z, 48 h before this start: not a back-to-back; 4 games in the prior 7 days.
- Rest CGY: previous game started 2026-12-16T00:00Z, 48 h before this start: not a back-to-back; 3 games in the prior 7 days.
- TB per game: GF 3.15, GA 2.97, shots for 28.3, shots against 24.3; PP 18.8%, PK 78.2%.
- CGY per game: GF 2.51, GA 3.57, shots for 27.9, shots against 30.0; PP 19.5%, PK 81.3%.
- TB 5v5 (MoneyPuck, 33 GP): xGF 74.7, xGA 61.1, xGF% 55.0; actual goals 75-64; all-situations xGF% 54.0.
- CGY 5v5 (MoneyPuck, 35 GP): xGF 70.9, xGA 84.1, xGF% 46.0; actual goals 56-86; all-situations xGF% 44.0.

**Goalies**

- TB starter per Daily Faceoff: **Dennis Hildeby**, status "Confirmed" [C], note posted 2026-12-17T15:50Z. Source note: Hildeby will start vs. Calgary on Thursday.
  - Andrei Vasilevskiy: GP 25, SV% .897, GAA 2.46 (ESPN) [C]; GSAx +3.7 over 25 GP, +0.15 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Dennis Hildeby: GP 9, SV% .867, GAA 3.22 (ESPN) [C]; GSAx -4.4 over 9 GP, -0.51 per 60 (MoneyPuck xGoals - goals, all situations) [C].
- CGY starter per Daily Faceoff: **Dustin Wolf**, status "Confirmed" [C], note posted 2026-12-17T16:42Z. Source note: Wolf will start in Tampa Bay on Thursday.
  - Dustin Wolf: GP 20, SV% .878, GAA 3.46 (ESPN) [C]; GSAx -3.5 over 20 GP, -0.18 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Devin Cooley: GP 16, SV% .898, GAA 3.24 (ESPN) [C]; GSAx +1.5 over 16 GP, +0.10 per 60 (MoneyPuck xGoals - goals, all situations) [C].

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- TB, Nikita Kucherov: Day-To-Day [E], Upper Body; listed 2026-12-17T16:10Z; est. return 2026-12-17.
- TB, Andrei Vasilevskiy: Out [C], Undisclosed; listed 2026-12-17T16:00Z; est. return 2026-12-19.
- TB, Emil Lilleberg: Injured Reserve [C], Lower Body; listed 2026-12-07T15:54Z; est. return 2027-01-26.
- TB, Brandon Hagel: Injured Reserve [C], Lower Body; listed 2026-12-05T16:12Z; est. return 2026-12-20.
- TB, Pontus Holmberg: Injured Reserve [C], Lower Body; listed 2026-11-27T19:34Z; est. return 2026-12-26.
- CGY, Brennan Othmann: Injured Reserve [C], Upper Body; listed 2026-12-07T19:33Z; est. return 2026-12-26.
- CGY, Kevin Bahl: Injured Reserve [C], Achilles; listed 2026-11-08T16:17Z; est. return 2027-09-15.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- TB: 33 GP; raw rating +0.12, shrunk +0.08 (posterior SD 0.35); mean margin at home +0.18 (17 GP), away +0.00 (16 GP), splits unshrunk and not opponent-adjusted.
- CGY: 35 GP; raw rating -1.11, shrunk -0.74 (posterior SD 0.35); mean margin at home -1.00 (16 GP), away -1.11 (19 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) +0.94; rating-difference SD 0.50; expected total 6.31.

**Scenarios [I]**. Key unknown: status of Nikita Kucherov (TB, Day-To-Day).

| scenario | assumption | exp. margin | lambda home / away | home full-win p | away full-win p | reg. tie | home -1.5 | away -1.5 | over 5.5 | over 6.5 |
|---|---|---|---|---|---|---|---|---|---|---|
| base | shrunk ratings as measured | +0.94 | 3.62 / 2.69 | 0.643 | 0.357 | 0.152 | 0.405 | 0.161 | 0.603 | 0.490 |
| favorable (home) | margin +1 rating SD | +1.43 | 3.87 / 2.44 | 0.713 | 0.287 | 0.140 | 0.482 | 0.116 | 0.603 | 0.486 |
| adverse (home) | margin -1 rating SD | +0.44 | 3.38 / 2.93 | 0.568 | 0.432 | 0.160 | 0.331 | 0.215 | 0.603 | 0.492 |

**Uncertainty and unanswered**: unresolved at snapshot: status of Nikita Kucherov (TB, Day-To-Day). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## 3. Toronto Maple Leafs vs New Jersey Devils

Toronto Maple Leafs at New Jersey Devils (home). Start 2026-12-18T00:30Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892948 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: NJ total 25-9-0, home 14-4-0. TOR total 12-17-6, road 6-5-4.
- Last five NJ (UTC dates): 2026-12-05 @ PIT W 7-4; 2026-12-08 @ NYR W 9-2; 2026-12-10 vs DET W 7-1; 2026-12-12 @ BOS W 5-3; 2026-12-16 vs NYR L 3-2.
- Last five TOR (UTC dates): 2026-12-06 @ CAR L 4-3 OT; 2026-12-10 @ DAL L 3-0; 2026-12-13 vs VGK W 4-3 OT; 2026-12-14 vs ANA L 4-3; 2026-12-16 @ MIN L 3-2 OT.
- Season series: NJ leads series 1-0.
- Rest NJ: previous game started 2026-12-16T00:00Z, 48 h before this start: not a back-to-back; 2 games in the prior 7 days.
- Rest TOR: previous game started 2026-12-16T01:00Z, 48 h before this start: not a back-to-back; 3 games in the prior 7 days.
- NJ per game: GF 4.09, GA 2.85, shots for 31.8, shots against 26.0; PP 21.9%, PK 73.2%.
- TOR per game: GF 2.94, GA 3.29, shots for 26.8, shots against 29.6; PP 25.0%, PK 80.2%.
- NJ 5v5 (MoneyPuck, 34 GP): xGF 77.7, xGA 65.0, xGF% 54.0; actual goals 95-68; all-situations xGF% 56.0.
- TOR 5v5 (MoneyPuck, 35 GP): xGF 62.4, xGA 70.6, xGF% 47.0; actual goals 68-79; all-situations xGF% 46.0.

**Goalies**

- NJ starter per Daily Faceoff: **Connor Hellebuyck**, status "Likely" [E], note posted 2026-12-17T15:35Z. Source note: Hellebuyck is in the starter's crease at New Jersey's morning skate.
  - Connor Hellebuyck: GP 18, SV% .911, GAA 2.31 (ESPN) [C]; GSAx +6.1 over 18 GP, +0.35 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Jake Allen: GP 13, SV% .876, GAA 3.34 (ESPN) [C]; GSAx -10.2 over 13 GP, -0.79 per 60 (MoneyPuck xGoals - goals, all situations) [C].
- TOR starter per Daily Faceoff: **Anthony Stolarz**, status "no status posted" [E].
  - Sergei Bobrovsky: GP 18, SV% .881, GAA 3.51 (ESPN) [C]; GSAx -5.5 over 18 GP, -0.31 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Anthony Stolarz: GP 17, SV% .909, GAA 2.69 (ESPN) [C]; GSAx +3.9 over 17 GP, +0.23 per 60 (MoneyPuck xGoals - goals, all situations) [C].

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- NJ, Brett Pesce: Injured Reserve [C], Neck; listed 2026-12-11T22:30Z; est. return 2027-01-30.
- NJ, Cody Glass: Injured Reserve [C], Lower Body; listed 2026-12-11T22:28Z; est. return 2026-12-26.
- NJ, Johnathan Kovacevic: Injured Reserve [C], Ankle; listed 2026-12-04T17:06Z; est. return 2026-12-26.
- TOR, Chris Tanev: Injured Reserve [C], Lower Body; listed 2026-11-30T16:35Z; est. return 2027-01-09.
- TOR, Miles Wood: Injured Reserve [C], Undisclosed; listed 2026-10-29T00:11Z; est. return 2026-12-30.
- TOR, Marshall Rifai: Injured Reserve [C], Lower Body; listed 2026-10-23T02:22Z; est. return 2026-12-29.
- TOR, Max Domi: Injured Reserve [C], Back; listed 2026-09-30T18:51Z; est. return 2027-04-10.
- TOR, Cade Webber: Injured Reserve [C], Elbow; listed 2026-09-29T14:55Z; est. return 2026-12-26.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- NJ: 34 GP; raw rating +1.25, shrunk +0.83 (posterior SD 0.35); mean margin at home +1.50 (18 GP), away +1.06 (16 GP), splits unshrunk and not opponent-adjusted.
- TOR: 35 GP; raw rating -0.34, shrunk -0.23 (posterior SD 0.35); mean margin at home -0.85 (20 GP), away +0.20 (15 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) +1.17; rating-difference SD 0.49; expected total 6.42.

**Scenarios [I]**. Key unknown: NJ starting goalie (Likely); TOR starting goalie (no status posted).

| scenario | assumption | exp. margin | lambda home / away | home full-win p | away full-win p | reg. tie | home -1.5 | away -1.5 | over 5.5 | over 6.5 |
|---|---|---|---|---|---|---|---|---|---|---|
| base | shrunk ratings as measured | +1.17 | 3.79 / 2.62 | 0.675 | 0.325 | 0.146 | 0.441 | 0.141 | 0.619 | 0.505 |
| favorable (home) | margin +1 rating SD | +1.66 | 4.04 / 2.38 | 0.742 | 0.258 | 0.132 | 0.519 | 0.100 | 0.619 | 0.500 |
| adverse (home) | margin -1 rating SD | +0.68 | 3.55 / 2.87 | 0.603 | 0.397 | 0.156 | 0.367 | 0.190 | 0.619 | 0.508 |

**Uncertainty and unanswered**: unresolved at snapshot: NJ starting goalie (Likely); TOR starting goalie (no status posted). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## 4. Los Angeles Kings vs Pittsburgh Penguins

Los Angeles Kings at Pittsburgh Penguins (home). Start 2026-12-18T00:00Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892949 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: PIT total 14-18-2, home 8-8-1. LA total 13-16-2, road 7-6-2.
- Last five PIT (UTC dates): 2026-12-06 vs SJ W 3-2 OT; 2026-12-09 vs CHI W 5-3; 2026-12-11 @ FLA L 2-0; 2026-12-12 @ TB W 2-1 SO; 2026-12-16 vs TB W 6-2.
- Last five LA (UTC dates): 2026-12-06 vs UTA W 4-1; 2026-12-10 vs SJ W 6-3; 2026-12-12 @ SJ L 5-2; 2026-12-13 vs VAN L 3-2; 2026-12-16 @ DET L 3-0.
- Season series: PIT leads series 1-0.
- Rest PIT: previous game started 2026-12-16T00:00Z, 48 h before this start: not a back-to-back; 3 games in the prior 7 days.
- Rest LA: previous game started 2026-12-16T00:30Z, 48 h before this start: not a back-to-back; 3 games in the prior 7 days.
- PIT per game: GF 3.00, GA 3.38, shots for 27.8, shots against 27.3; PP 18.3%, PK 78.6%.
- LA per game: GF 2.87, GA 3.26, shots for 27.6, shots against 28.3; PP 23.2%, PK 71.9%.
- PIT 5v5 (MoneyPuck, 34 GP): xGF 77.3, xGA 70.4, xGF% 52.0; actual goals 68-81; all-situations xGF% 50.0.
- LA 5v5 (MoneyPuck, 31 GP): xGF 59.0, xGA 58.0, xGF% 50.0; actual goals 55-59; all-situations xGF% 50.0.

**Goalies**

- PIT starter per Daily Faceoff: **Sergei Murashov**, status "Confirmed" [C], note posted 2026-12-17T16:14Z. Source note: Murashov will start vs. Los Angeles on Thursday. a
  - Arturs Silovs: GP 20, SV% .880, GAA 3.13 (ESPN) [C]; GSAx -4.5 over 20 GP, -0.23 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Sergei Murashov: GP 14, SV% .893, GAA 3.06 (ESPN) [C]; GSAx -1.2 over 14 GP, -0.09 per 60 (MoneyPuck xGoals - goals, all situations) [C].
- LA starter per Daily Faceoff: **Darcy Kuemper**, status "Likely" [E], note posted 2026-12-17T16:58Z. Source note: Kuemper is expected to start in Pittsburgh on Thursday.
  - Darcy Kuemper: GP 20, SV% .890, GAA 3.14 (ESPN) [C]; GSAx -7.4 over 20 GP, -0.38 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Anton Forsberg: GP 12, SV% .904, GAA 2.62 (ESPN) [C]; GSAx -1.3 over 12 GP, -0.12 per 60 (MoneyPuck xGoals - goals, all situations) [C].

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- PIT, Blake Lizotte: Out [C], Undisclosed; listed 2026-12-17T16:18Z; est. return 2026-12-18.
- PIT, Owen Pickering: Out [C], Shoulder; listed 2026-12-16T18:54Z; est. return 2027-09-15.
- PIT, Egor Chinakhov: Injured Reserve [C], Lower Body; listed 2026-12-16T16:58Z; est. return 2026-12-29.
- PIT, Trevor van Riemsdyk: Injured Reserve [C], Upper Body; listed 2026-12-14T21:58Z; est. return 2026-12-22.
- PIT, Elmer Soderblom: Injured Reserve [C], Upper Body; listed 2026-12-04T16:08Z; est. return 2026-12-18.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- PIT: 34 GP; raw rating -0.37, shrunk -0.24 (posterior SD 0.35); mean margin at home -0.35 (17 GP), away -0.29 (17 GP), splits unshrunk and not opponent-adjusted.
- LA: 31 GP; raw rating -0.42, shrunk -0.27 (posterior SD 0.36); mean margin at home -0.44 (16 GP), away -0.20 (15 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) +0.13; rating-difference SD 0.50; expected total 6.35.

**Scenarios [I]**. Key unknown: LA starting goalie (Likely).

| scenario | assumption | exp. margin | lambda home / away | home full-win p | away full-win p | reg. tie | home -1.5 | away -1.5 | over 5.5 | over 6.5 |
|---|---|---|---|---|---|---|---|---|---|---|
| base | shrunk ratings as measured | +0.13 | 3.24 / 3.11 | 0.521 | 0.479 | 0.162 | 0.289 | 0.253 | 0.609 | 0.500 |
| favorable (home) | margin +1 rating SD | +0.64 | 3.50 / 2.86 | 0.598 | 0.402 | 0.157 | 0.360 | 0.193 | 0.609 | 0.499 |
| adverse (home) | margin -1 rating SD | -0.37 | 2.99 / 3.36 | 0.443 | 0.557 | 0.160 | 0.224 | 0.321 | 0.609 | 0.500 |

**Uncertainty and unanswered**: unresolved at snapshot: LA starting goalie (Likely). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## 5. Detroit Red Wings vs Washington Capitals

Detroit Red Wings at Washington Capitals (home). Start 2026-12-18T00:00Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892950 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: WSH total 18-13-0, home 9-7-0. DET total 11-17-5, road 5-7-2.
- Last five WSH (UTC dates): 2026-12-05 @ CGY W 10-3; 2026-12-08 @ VAN W 4-2; 2026-12-11 @ SEA W 6-3; 2026-12-13 @ COL W 2-0; 2026-12-16 @ DAL W 3-1.
- Last five DET (UTC dates): 2026-12-05 @ BOS L 6-3; 2026-12-10 @ NJ L 7-1; 2026-12-12 vs NYR L 5-4 OT; 2026-12-13 vs FLA L 5-4 SO; 2026-12-16 vs LA W 3-0.
- Season series: .
- Rest WSH: previous game started 2026-12-16T02:30Z, 46 h before this start: not a back-to-back; 3 games in the prior 7 days.
- Rest DET: previous game started 2026-12-16T00:30Z, 48 h before this start: not a back-to-back; 3 games in the prior 7 days.
- WSH per game: GF 3.71, GA 3.32, shots for 28.9, shots against 25.7; PP 25.6%, PK 78.6%.
- DET per game: GF 2.52, GA 3.09, shots for 28.5, shots against 25.2; PP 21.2%, PK 71.4%.
- WSH 5v5 (MoneyPuck, 31 GP): xGF 75.5, xGA 60.5, xGF% 56.0; actual goals 80-68; all-situations xGF% 51.0.
- DET 5v5 (MoneyPuck, 33 GP): xGF 67.6, xGA 69.5, xGF% 49.0; actual goals 57-69; all-situations xGF% 50.0.

**Goalies**

- WSH starter per Daily Faceoff: **Logan Thompson**, status "Likely" [E], note posted 2026-12-17T15:37Z. Source note: Thompson is expected to start vs. Detroit on Thursday.
  - Logan Thompson: GP 24, SV% .891, GAA 2.86 (ESPN) [C]; GSAx +0.4 over 24 GP, +0.02 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Charlie Lindgren: GP 8, SV% .849, GAA 3.84 (ESPN) [C]; GSAx -6.3 over 8 GP, -0.87 per 60 (MoneyPuck xGoals - goals, all situations) [C].
- DET starter per Daily Faceoff: **Michal Postava**, status "Confirmed" [C], note posted 2026-12-16T16:57Z. Source note: Postava will start in Washington on Thursday.
  - John Gibson: GP 18, SV% .861, GAA 3.40 (ESPN) [C]; GSAx -8.6 over 18 GP, -0.54 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Daniil Tarasov: GP 16, SV% .894, GAA 2.74 (ESPN) [C]; GSAx +3.1 over 16 GP, +0.22 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Michal Postava: GP 4, SV% .942, GAA 1.47 (ESPN) [C]; GSAx +3.7 over 4 GP, +1.36 per 60 (MoneyPuck xGoals - goals, all situations) [C].

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- WSH, Boone Jenner: Out [C], Upper Body; listed 2026-12-17T16:38Z; est. return 2026-12-28.
- WSH, Jakob Chychrun: Injured Reserve [C], Upper Body; listed 2026-11-30T15:11Z; est. return 2026-12-19.
- DET, Sam Montembeault: Injured Reserve [C], Lower Body; listed 2026-12-17T14:30Z; est. return 2026-12-20.
- DET, Michael Rasmussen: Out [C], Lower Body; listed 2026-12-17T13:57Z; est. return 2026-12-20.
- DET, John Gibson: Day-To-Day [E], Undisclosed; listed 2026-12-16T14:26Z; est. return 2026-12-17.
- DET, Mason Appleton: Injured Reserve [C], Undisclosed; listed 2026-12-05T03:26Z; est. return 2026-12-20.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- WSH: 31 GP; raw rating +0.57, shrunk +0.37 (posterior SD 0.36); mean margin at home +0.12 (16 GP), away +0.67 (15 GP), splits unshrunk and not opponent-adjusted.
- DET: 33 GP; raw rating -0.67, shrunk -0.44 (posterior SD 0.35); mean margin at home -0.42 (19 GP), away -0.86 (14 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) +0.92; rating-difference SD 0.51; expected total 6.36.

**Scenarios [I]**. Key unknown: WSH starting goalie (Likely); status of John Gibson (DET, Day-To-Day).

| scenario | assumption | exp. margin | lambda home / away | home full-win p | away full-win p | reg. tie | home -1.5 | away -1.5 | over 5.5 | over 6.5 |
|---|---|---|---|---|---|---|---|---|---|---|
| base | shrunk ratings as measured | +0.92 | 3.64 / 2.72 | 0.639 | 0.361 | 0.152 | 0.402 | 0.164 | 0.610 | 0.498 |
| favorable (home) | margin +1 rating SD | +1.42 | 3.89 / 2.47 | 0.711 | 0.289 | 0.139 | 0.481 | 0.118 | 0.610 | 0.494 |
| adverse (home) | margin -1 rating SD | +0.41 | 3.38 / 2.97 | 0.563 | 0.437 | 0.160 | 0.327 | 0.219 | 0.610 | 0.500 |

**Uncertainty and unanswered**: unresolved at snapshot: WSH starting goalie (Likely); status of John Gibson (DET, Day-To-Day). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## 6. Seattle Kraken vs Columbus Blue Jackets

Seattle Kraken at Columbus Blue Jackets (home). Start 2026-12-18T00:00Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892951 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: CBJ total 14-17-1, home 7-9-1. SEA total 15-13-4, road 6-6-2.
- Last five CBJ (UTC dates): 2026-12-08 @ TB W 3-2 SO; 2026-12-11 vs MIN W 7-4; 2026-12-12 vs MTL L 5-2; 2026-12-13 @ NYR L 2-1; 2026-12-16 vs CAR L 8-2.
- Last five SEA (UTC dates): 2026-12-07 vs BUF W 5-3; 2026-12-09 @ SJ L 5-4 OT; 2026-12-11 vs WSH L 6-3; 2026-12-13 vs NSH L 3-2 OT; 2026-12-16 @ NSH W 8-2.
- Season series: Series starts 12/17.
- Rest CBJ: previous game started 2026-12-16T00:00Z, 48 h before this start: not a back-to-back; 4 games in the prior 7 days.
- Rest SEA: previous game started 2026-12-16T01:00Z, 47 h before this start: not a back-to-back; 3 games in the prior 7 days.
- CBJ per game: GF 2.50, GA 3.19, shots for 26.3, shots against 28.6; PP 18.2%, PK 76.7%.
- SEA per game: GF 3.34, GA 3.56, shots for 24.2, shots against 30.4; PP 19.8%, PK 70.2%.
- CBJ 5v5 (MoneyPuck, 32 GP): xGF 65.9, xGA 73.7, xGF% 47.0; actual goals 56-70; all-situations xGF% 47.0.
- SEA 5v5 (MoneyPuck, 32 GP): xGF 58.2, xGA 73.1, xGF% 44.0; actual goals 81-73; all-situations xGF% 44.0.

**Goalies**

- CBJ starter per Daily Faceoff: **Cam Talbot**, status "Confirmed" [C], note posted 2026-12-17T16:21Z. Source note: Talbot will start on Thursday vs. Seattle.
  - Cam Talbot: GP 18, SV% .898, GAA 2.76 (ESPN) [C]; GSAx +5.5 over 18 GP, +0.32 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Jet Greaves: GP 17, SV% .890, GAA 3.27 (ESPN) [C]; GSAx -1.6 over 17 GP, -0.11 per 60 (MoneyPuck xGoals - goals, all situations) [C].
- SEA starter per Daily Faceoff: **Philipp Grubauer**, status "no status posted" [E].
  - Joey Daccord: GP 18, SV% .874, GAA 3.89 (ESPN) [C]; GSAx -5.5 over 18 GP, -0.40 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Philipp Grubauer: GP 17, SV% .899, GAA 2.94 (ESPN) [C]; GSAx +0.7 over 17 GP, +0.05 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Nikke Kokko: GP 4, SV% .887, GAA 3.76 (ESPN) [C]; GSAx -1.5 over 4 GP, -0.46 per 60 (MoneyPuck xGoals - goals, all situations) [C].

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- SEA, Mackie Samoskevich: Injured Reserve [C], Upper Body; listed 2026-12-10T17:02Z; est. return 2026-12-22.
- SEA, Berkly Catton: Injured Reserve [C], Knee; listed 2026-12-02T19:01Z; est. return 2027-05-01.
- SEA, Jared McCann: Injured Reserve [C], Lower Body; listed 2026-10-25T17:08Z; est. return 2026-12-17.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- CBJ: 32 GP; raw rating -0.39, shrunk -0.25 (posterior SD 0.36); mean margin at home -0.82 (17 GP), away -0.40 (15 GP), splits unshrunk and not opponent-adjusted.
- SEA: 32 GP; raw rating -0.25, shrunk -0.17 (posterior SD 0.36); mean margin at home -0.17 (18 GP), away -0.14 (14 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) +0.02; rating-difference SD 0.51; expected total 6.36.

**Scenarios [I]**. Key unknown: SEA starting goalie (no status posted).

| scenario | assumption | exp. margin | lambda home / away | home full-win p | away full-win p | reg. tie | home -1.5 | away -1.5 | over 5.5 | over 6.5 |
|---|---|---|---|---|---|---|---|---|---|---|
| base | shrunk ratings as measured | +0.02 | 3.19 / 3.17 | 0.504 | 0.496 | 0.162 | 0.274 | 0.268 | 0.611 | 0.501 |
| favorable (home) | margin +1 rating SD | +0.53 | 3.45 / 2.92 | 0.581 | 0.419 | 0.158 | 0.344 | 0.206 | 0.611 | 0.500 |
| adverse (home) | margin -1 rating SD | -0.48 | 2.94 / 3.42 | 0.426 | 0.574 | 0.159 | 0.211 | 0.338 | 0.611 | 0.500 |

**Uncertainty and unanswered**: unresolved at snapshot: SEA starting goalie (no status posted). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## 7. Dallas Stars vs Edmonton Oilers

Dallas Stars at Edmonton Oilers (home). Start 2026-12-18T01:00Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892952 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: EDM total 24-8-4, home 9-5-2. DAL total 20-10-2, road 8-3-2.
- Last five EDM (UTC dates): 2026-12-07 @ CHI W 4-2; 2026-12-09 @ MIN W 5-1; 2026-12-11 @ BUF W 3-1; 2026-12-13 @ OTT W 1-0 OT; 2026-12-15 @ MTL L 4-1.
- Last five DAL (UTC dates): 2026-12-04 @ SEA L 4-3; 2026-12-06 @ VAN W 5-2; 2026-12-10 vs TOR W 3-0; 2026-12-13 vs STL W 8-4; 2026-12-16 vs WSH L 3-1.
- Season series: .
- Rest EDM: previous game started 2026-12-15T00:30Z, 72 h before this start: not a back-to-back; 2 games in the prior 7 days.
- Rest DAL: previous game started 2026-12-16T02:30Z, 46 h before this start: not a back-to-back; 2 games in the prior 7 days.
- EDM per game: GF 3.56, GA 2.69, shots for 25.3, shots against 26.6; PP 29.3%, PK 78.9%.
- DAL per game: GF 3.06, GA 2.53, shots for 26.4, shots against 23.8; PP 24.4%, PK 87.4%.
- EDM 5v5 (MoneyPuck, 36 GP): xGF 59.5, xGA 65.3, xGF% 48.0; actual goals 68-60; all-situations xGF% 51.0.
- DAL 5v5 (MoneyPuck, 32 GP): xGF 62.1, xGA 60.0, xGF% 51.0; actual goals 64-59; all-situations xGF% 52.0.

**Goalies**

- EDM starter per Daily Faceoff: **Devon Levi**, status "Confirmed" [C], note posted 2026-12-17T18:12Z. Source note: Levi will start vs. Dallas on Thursday.
  - Devon Levi: GP 21, SV% .903, GAA 2.56 (ESPN) [C]; GSAx +3.7 over 21 GP, +0.17 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Tristan Jarry: GP 13, SV% .911, GAA 2.50 (ESPN) [C]; GSAx +3.4 over 13 GP, +0.26 per 60 (MoneyPuck xGoals - goals, all situations) [C].
- DAL starter per Daily Faceoff: **Casey DeSmith**, status "Confirmed" [C], note posted 2026-12-17T18:15Z. Source note: DeSmith will start in Edmonton on Thursday.
  - Jake Oettinger: GP 26, SV% .908, GAA 2.13 (ESPN) [C]; GSAx +14.7 over 26 GP, +0.58 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Casey DeSmith: GP 8, SV% .875, GAA 3.05 (ESPN) [C]; GSAx -4.3 over 8 GP, -0.62 per 60 (MoneyPuck xGoals - goals, all situations) [C].

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- EDM, Trent Frederic: Injured Reserve [C], Undisclosed; listed 2026-12-17T20:50Z; est. return 2026-12-27.
- EDM, Mattias Janmark: Injured Reserve [C], Undisclosed; listed 2026-12-17T20:47Z; est. return 2026-12-27.
- EDM, Frederik Andersen: Injured Reserve [C], Knee; listed 2026-12-16T23:07Z; est. return 2027-01-30.
- EDM, Zach Hyman: Injured Reserve [C], Impaired Vision; listed 2026-12-05T16:23Z; est. return 2027-01-02.
- EDM, Filip Hallander: Injured Reserve [C], Knee; listed 2026-11-28T22:36Z; est. return 2026-12-28.
- DAL, Tyler Myers: Out [C], Lower Body; listed 2026-12-13T04:15Z; est. return 2026-12-19.
- DAL, Radek Faksa: Injured Reserve [C], Lower Body; listed 2026-12-07T18:34Z; est. return 2027-02-08.
- DAL, Matt Duchene: Injured Reserve [C], Abdomen; listed 2026-12-07T18:34Z; est. return 2027-01-12.
- DAL, Lian Bichsel: Injured Reserve [C], Lower Body; listed 2026-12-07T18:32Z; est. return 2026-12-27.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- EDM: 36 GP; raw rating +0.71, shrunk +0.48 (posterior SD 0.34); mean margin at home +0.12 (16 GP), away +1.40 (20 GP), splits unshrunk and not opponent-adjusted.
- DAL: 32 GP; raw rating +0.46, shrunk +0.30 (posterior SD 0.36); mean margin at home +0.32 (19 GP), away +0.85 (13 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) +0.29; rating-difference SD 0.50; expected total 6.29.

**Scenarios [I]**. Key unknown: game-day lineup and ordinary variance (no specific unresolved item in the sources).

| scenario | assumption | exp. margin | lambda home / away | home full-win p | away full-win p | reg. tie | home -1.5 | away -1.5 | over 5.5 | over 6.5 |
|---|---|---|---|---|---|---|---|---|---|---|
| base | shrunk ratings as measured | +0.29 | 3.29 / 3.00 | 0.545 | 0.455 | 0.162 | 0.309 | 0.233 | 0.600 | 0.490 |
| favorable (home) | margin +1 rating SD | +0.79 | 3.54 / 2.75 | 0.621 | 0.379 | 0.155 | 0.382 | 0.176 | 0.600 | 0.488 |
| adverse (home) | margin -1 rating SD | -0.20 | 3.04 / 3.25 | 0.468 | 0.532 | 0.162 | 0.243 | 0.297 | 0.600 | 0.490 |

**Uncertainty and unanswered**: unresolved at snapshot: game-day lineup and ordinary variance (no specific unresolved item in the sources). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## 8. Carolina Hurricanes vs Utah Mammoth

Carolina Hurricanes at Utah Mammoth (home). Start 2026-12-18T02:00Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892953 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: UTA total 19-13-4, home 9-3-3. CAR total 26-4-3, road 13-2-1.
- Last five UTA (UTC dates): 2026-12-06 @ LA L 4-1; 2026-12-11 vs STL W 3-1; 2026-12-13 @ CHI W 7-1; 2026-12-15 @ COL W 3-2 OT; 2026-12-16 vs NYI L 3-2 OT.
- Last five CAR (UTC dates): 2026-12-06 vs TOR W 4-3 OT; 2026-12-09 vs NYR W 6-0; 2026-12-12 vs NYI W 3-2 OT; 2026-12-13 vs BOS W 4-1; 2026-12-16 @ CBJ W 8-2.
- Season series: Series starts 12/17.
- Rest UTA: previous game started 2026-12-16T02:00Z, 48 h before this start: not a back-to-back; 4 games in the prior 7 days.
- Rest CAR: previous game started 2026-12-16T00:00Z, 50 h before this start: not a back-to-back; 3 games in the prior 7 days.
- UTA per game: GF 3.28, GA 3.33, shots for 28.7, shots against 25.7; PP 27.2%, PK 75.4%.
- CAR per game: GF 4.18, GA 2.06, shots for 34.1, shots against 22.4; PP 25.4%, PK 84.4%.
- UTA 5v5 (MoneyPuck, 36 GP): xGF 81.0, xGA 65.8, xGF% 55.0; actual goals 70-77; all-situations xGF% 54.0.
- CAR 5v5 (MoneyPuck, 33 GP): xGF 89.3, xGA 59.0, xGF% 60.0; actual goals 95-45; all-situations xGF% 62.0.

**Goalies**

- UTA starter per Daily Faceoff: **Karel Vejmelka**, status "Likely" [E], note posted 2026-12-17T18:16Z. Source note: Vejmelka was the first goalie off the ice at Utah's morning skate on Thursday.
  - Karel Vejmelka: GP 24, SV% .883, GAA 2.94 (ESPN) [C]; GSAx -4.6 over 24 GP, -0.20 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Sebastian Cossa: GP 14, SV% .870, GAA 3.46 (ESPN) [C]; GSAx -10.3 over 14 GP, -0.81 per 60 (MoneyPuck xGoals - goals, all situations) [C].
- CAR starter per Daily Faceoff: **Brandon Bussi**, status "Likely" [E], note posted 2026-12-17T18:26Z. Source note: Bussi was the first goalie off the ice at Carolina's morning skate.
  - Pyotr Kochetkov: GP 20, SV% .913, GAA 1.75 (ESPN) [C]; GSAx +10.8 over 20 GP, +0.54 per 60 (MoneyPuck xGoals - goals, all situations) [C].
  - Brandon Bussi: GP 13, SV% .905, GAA 2.43 (ESPN) [C]; GSAx +3.2 over 13 GP, +0.24 per 60 (MoneyPuck xGoals - goals, all situations) [C].

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- UTA, Mikhail Sergachev: Injured Reserve [C], Lower Body; listed 2026-12-17T18:42Z; est. return 2026-12-17.
- UTA, Michael Carcone: Injured Reserve [C], Upper Body; listed 2026-11-25T22:58Z; est. return 2027-03-21.
- UTA, Maveric Lamoureux: Injured Reserve [C], Shoulder; listed 2026-09-28T21:02Z; est. return 2027-02-12.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- UTA: 36 GP; raw rating -0.04, shrunk -0.03 (posterior SD 0.34); mean margin at home +0.47 (15 GP), away -0.43 (21 GP), splits unshrunk and not opponent-adjusted.
- CAR: 33 GP; raw rating +1.91, shrunk +1.26 (posterior SD 0.35); mean margin at home +2.12 (17 GP), away +2.06 (16 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) -1.17; rating-difference SD 0.49; expected total 6.39.

**Scenarios [I]**. Key unknown: UTA starting goalie (Likely); CAR starting goalie (Likely).

| scenario | assumption | exp. margin | lambda home / away | home full-win p | away full-win p | reg. tie | home -1.5 | away -1.5 | over 5.5 | over 6.5 |
|---|---|---|---|---|---|---|---|---|---|---|
| base | shrunk ratings as measured | -1.17 | 2.61 / 3.78 | 0.324 | 0.676 | 0.146 | 0.140 | 0.442 | 0.614 | 0.500 |
| favorable (home) | margin +1 rating SD | -0.68 | 2.85 / 3.53 | 0.396 | 0.604 | 0.156 | 0.189 | 0.367 | 0.614 | 0.504 |
| adverse (home) | margin -1 rating SD | -1.67 | 2.36 / 4.03 | 0.257 | 0.743 | 0.132 | 0.099 | 0.519 | 0.614 | 0.496 |

**Uncertainty and unanswered**: unresolved at snapshot: UTA starting goalie (Likely); CAR starting goalie (Likely). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## 9. Portland Trail Blazers vs Indiana Pacers

Portland Trail Blazers at Indiana Pacers (home). Start 2026-12-18T00:00Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/basketball/nba/summary?event=401910130 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: IND total 11-15, home 6-6, vsconf 7-11. POR total 15-11, road 8-5, vsconf 13-9.
- Last five IND (UTC dates): 2026-12-03 @ ATL W 127-119; 2026-12-08 vs MIA W 138-110; 2026-12-11 @ WSH L 106-105; 2026-12-13 vs DET W 122-108; 2026-12-17 vs GS W 129-106.
- Last five POR (UTC dates): 2026-12-04 vs UTAH W 118-109; 2026-12-06 vs MEM L 102-88; 2026-12-11 @ DAL L 129-95; 2026-12-13 vs ATL L 121-114; 2026-12-16 vs DEN L 120-111.
- Season series: Series starts 12/17.
- Rest IND: previous game started 2026-12-17T00:00Z, 24 h before this start: **back-to-back**; 3 games in the prior 7 days.
- Rest POR: previous game started 2026-12-16T04:00Z, 44 h before this start: not a back-to-back; 3 games in the prior 7 days.
- IND (26 GP): 113.9 points for, 113.8 against per game [C]; est. pace 101.1 possessions/game, est. ORtg 112.7, est. DRtg 112.5, est. net +0.2 [I].
- POR (26 GP): 113.8 points for, 110.9 against per game [C]; est. pace 102.0 possessions/game, est. ORtg 111.6, est. DRtg 108.7, est. net +2.9 [I].

**Rotation minutes and usage** (season, ESPN, top 8 by minutes per game; usage is [I])

- IND: Andrew Nembhard 32.3 min over 22 GP, 13.3 pts, 2.4 reb, 7.3 ast, usage 20%; Pascal Siakam 31.2 min over 25 GP, 22.1 pts, 5.5 reb, 3.5 ast, usage 28%; Aaron Nesmith 28.5 min over 23 GP, 12.1 pts, 3.6 reb, 2.4 ast, usage 19%; Kelly Oubre Jr. 26.2 min over 24 GP, 13.6 pts, 3.6 reb, 1.1 ast, usage 19%; Ivica Zubac 25.7 min over 21 GP, 11.6 pts, 10.2 reb, 2.0 ast, usage 19%; Quenton Jackson 21.0 min over 21 GP, 9.1 pts, 3.2 reb, 2.6 ast, usage 18% (**listed Out**); Obi Toppin 20.3 min over 23 GP, 11.2 pts, 4.0 reb, 1.5 ast, usage 21%; Jarace Walker 16.7 min over 21 GP, 5.4 pts, 4.3 reb, 1.7 ast, usage 18%.
  - Caution [I]: the IND rating below includes games played by now-listed-out rotation players: Quenton Jackson (21 of 26 team games). Their absence is not priced into the probabilities.
- POR: Deni Avdija 32.8 min over 24 GP, 24.1 pts, 7.1 reb, 6.2 ast, usage 30%; Toumani Camara 31.4 min over 26 GP, 12.8 pts, 4.3 reb, 1.6 ast, usage 17%; Damian Lillard 29.9 min over 18 GP, 20.9 pts, 3.2 reb, 4.2 ast, usage 28% (**listed Out**); Jrue Holiday 28.0 min over 22 GP, 13.8 pts, 3.8 reb, 4.5 ast, usage 21% (**listed Out**); Donovan Clingan 27.4 min over 26 GP, 11.3 pts, 11.1 reb, 2.2 ast, usage 16%; Sidy Cissoko 25.7 min over 26 GP, 7.9 pts, 3.9 reb, 1.9 ast, usage 13%; Scoot Henderson 25.1 min over 26 GP, 11.8 pts, 2.7 reb, 2.0 ast, usage 22%; Robert Williams III 16.5 min over 20 GP, 5.3 pts, 6.4 reb, 0.9 ast, usage 13%.
  - Caution [I]: the POR rating below includes games played by now-listed-out rotation players: Damian Lillard (18 of 26 team games), Jrue Holiday (22 of 26 team games). Their absence is not priced into the probabilities.

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- IND, Johnny Furphy: Out [C], Knee; listed 2026-12-17T18:23Z; est. return 2026-12-20.
- IND, Tyrese Haliburton: Out [C], Leg; listed 2026-12-17T18:20Z; est. return 2026-12-20.
- IND, Quenton Jackson: Out [C], Foot; listed 2026-12-04T18:42Z; est. return 2027-03-02.
- IND, Ben Sheppard: Out [C], Knee; listed 2026-10-28T21:41Z; est. return 2027-01-02.
- POR, Jrue Holiday: Out [C], Shoulder; listed 2026-12-17T22:30Z; est. return 2026-12-19.
- POR, Yang Hansen: Out [C], Ankle; listed 2026-12-16T22:03Z; est. return 2026-12-19.
- POR, Damian Lillard: Out [C], Calf; listed 2026-12-15T20:08Z; est. return 2027-01-02.
- POR, Vit Krejci: Out [C], Ankle; listed 2026-11-11T19:56Z; est. return 2027-01-12.
- POR, Shaedon Sharpe: Out [C], Knee; listed 2026-08-24T20:23Z; est. return 2027-03-02.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- IND: 26 GP; raw rating -0.41, shrunk -0.29 (posterior SD 2.33); mean margin at home +0.08 (13 GP), away +0.23 (13 GP), splits unshrunk and not opponent-adjusted.
- POR: 26 GP; raw rating +4.01, shrunk +2.87 (posterior SD 2.33); mean margin at home +2.15 (13 GP), away +3.69 (13 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) -1.70; rating-difference SD 3.30; expected total 226.36.

**Scenarios [I]**. Key unknown: fatigue and rotation management for IND on a back-to-back (not modelled).

| scenario | assumption | exp. margin | home full-win p | away full-win p | exp. total |
|---|---|---|---|---|---|
| base | shrunk ratings as measured | -1.7 | 0.452 | 0.548 | 226.4 |
| favorable (home) | margin +1 rating SD | +1.6 | 0.545 | 0.455 | 226.4 |
| adverse (home) | margin -1 rating SD | -5.0 | 0.361 | 0.639 | 226.4 |

**Uncertainty and unanswered**: unresolved at snapshot: fatigue and rotation management for IND on a back-to-back (not modelled). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## 10. Dallas Mavericks vs Philadelphia 76ers

Dallas Mavericks at Philadelphia 76ers (home). Start 2026-12-18T00:00Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/basketball/nba/summary?event=401910131 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: PHI total 18-9, home 10-5, vsconf 16-7. DAL total 15-10, road 6-5, vsconf 9-6.
- Last five PHI (UTC dates): 2026-12-03 vs DEN W 119-103; 2026-12-05 @ ATL L 107-98; 2026-12-11 vs DET L 110-93; 2026-12-13 vs ORL L 118-100; 2026-12-15 @ ORL L 133-101.
- Last five DAL (UTC dates): 2026-12-03 vs ORL L 104-96; 2026-12-05 vs SA L 129-122; 2026-12-11 vs POR W 129-95; 2026-12-15 vs MIL W 119-104; 2026-12-17 @ BKN W 124-118.
- Season series: Series starts 12/17.
- Rest PHI: previous game started 2026-12-15T00:00Z, 72 h before this start: not a back-to-back; 3 games in the prior 7 days.
- Rest DAL: previous game started 2026-12-17T00:30Z, 24 h before this start: **back-to-back**; 3 games in the prior 7 days.
- PHI (27 GP): 111.3 points for, 112.3 against per game [C]; est. pace 99.5 possessions/game, est. ORtg 111.8, est. DRtg 112.9, est. net -1.0 [I].
- DAL (25 GP): 113.4 points for, 111.9 against per game [C]; est. pace 100.1 possessions/game, est. ORtg 113.3, est. DRtg 111.8, est. net +1.5 [I].

**Rotation minutes and usage** (season, ESPN, top 8 by minutes per game; usage is [I])

- PHI: Tyrese Maxey 35.1 min over 26 GP, 24.3 pts, 3.3 reb, 5.3 ast, usage 28%; VJ Edgecombe 34.1 min over 26 GP, 13.3 pts, 5.7 reb, 4.6 ast, usage 18%; LeBron James 32.6 min over 21 GP, 17.5 pts, 6.4 reb, 6.4 ast, usage 23%; Joel Embiid 31.9 min over 20 GP, 19.6 pts, 9.1 reb, 4.5 ast, usage 29%; Kentavious Caldwell-Pope 24.3 min over 27 GP, 6.3 pts, 2.5 reb, 1.5 ast, usage 10%; Anfernee Simons 22.2 min over 27 GP, 9.7 pts, 1.6 reb, 1.1 ast, usage 18%; Jabari Walker 14.5 min over 23 GP, 5.7 pts, 4.3 reb, 0.8 ast, usage 17% (**listed Out**); Adem Bona 14.3 min over 19 GP, 2.9 pts, 4.5 reb, 0.7 ast, usage 11%.
  - Caution [I]: the PHI rating below includes games played by now-listed-out rotation players: Jabari Walker (23 of 27 team games). Their absence is not priced into the probabilities.
- DAL: Cooper Flagg 34.9 min over 24 GP, 26.0 pts, 6.6 reb, 7.5 ast, usage 31%; Kyrie Irving 30.8 min over 20 GP, 19.4 pts, 3.6 reb, 5.0 ast, usage 27% (**listed Out**); P.J. Washington 30.5 min over 22 GP, 14.0 pts, 6.7 reb, 1.2 ast, usage 19% (**listed Out**); Zaccharie Risacher 23.9 min over 25 GP, 8.9 pts, 4.4 reb, 1.1 ast, usage 16%; Daniel Gafford 23.9 min over 25 GP, 10.2 pts, 6.1 reb, 2.1 ast, usage 15%; Naji Marshall 22.9 min over 22 GP, 10.3 pts, 2.4 reb, 3.0 ast, usage 21%; Caleb Martin 22.7 min over 18 GP, 6.7 pts, 3.4 reb, 2.7 ast, usage 11%; Morez Johnson Jr. 18.5 min over 24 GP, 6.6 pts, 4.9 reb, 1.5 ast, usage 18%.
  - Caution [I]: the DAL rating below includes games played by now-listed-out rotation players: Kyrie Irving (20 of 25 team games), P.J. Washington (22 of 25 team games). Their absence is not priced into the probabilities.

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- PHI, Jabari Walker: Out [C], Illness; listed 2026-12-17T22:20Z; est. return 2026-12-21.
- PHI, Jaylen Brown: Out [C], Hamstring; listed 2026-12-16T22:16Z; est. return 2026-12-17.
- PHI, Dean Wade: Out [C], Hamstring; listed 2026-12-16T22:14Z; est. return 2026-12-17.
- PHI, Ariel Hukporti: Out [C], Achilles; listed 2026-10-06T19:17Z; est. return 2027-10-01.
- DAL, Tobi Lawal: Out [C], Ankle; listed 2026-12-17T22:37Z; est. return 2026-12-19.
- DAL, Sergio de Larrea: Out [C], Knee; listed 2026-12-17T22:33Z; est. return 2026-12-19.
- DAL, Jett Howard: Out [C], Knee; listed 2026-12-17T18:22Z; est. return 2026-12-19.
- DAL, Kyrie Irving: Out [C], Knee; listed 2026-12-17T18:14Z; est. return 2026-12-19.
- DAL, P.J. Washington: Out [C], Finger; listed 2026-12-16T23:07Z; est. return 2026-12-26.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- PHI: 27 GP; raw rating -1.29, shrunk -0.94 (posterior SD 2.30); mean margin at home +0.40 (15 GP), away -2.83 (12 GP), splits unshrunk and not opponent-adjusted.
- DAL: 25 GP; raw rating +2.50, shrunk +1.77 (posterior SD 2.37); mean margin at home +6.57 (14 GP), away -4.91 (11 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) -1.24; rating-difference SD 3.30; expected total 224.27.

**Scenarios [I]**. Key unknown: fatigue and rotation management for DAL on a back-to-back (not modelled).

| scenario | assumption | exp. margin | home full-win p | away full-win p | exp. total |
|---|---|---|---|---|---|
| base | shrunk ratings as measured | -1.2 | 0.465 | 0.535 | 224.3 |
| favorable (home) | margin +1 rating SD | +2.1 | 0.558 | 0.442 | 224.3 |
| adverse (home) | margin -1 rating SD | -4.5 | 0.373 | 0.627 | 224.3 |

**Uncertainty and unanswered**: unresolved at snapshot: fatigue and rotation management for DAL on a back-to-back (not modelled). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## 11. Atlanta Hawks vs Denver Nuggets

Atlanta Hawks at Denver Nuggets (home). Start 2026-12-18T02:00Z UTC [C]; status at snapshot STATUS_SCHEDULED [C]. Source: https://site.api.espn.com/apis/site/v2/sports/basketball/nba/summary?event=401910132 @ 2026-12-17T23:12:39Z

**Facts [C]**

- Records: DEN total 14-10, home 5-4, vsconf 10-7. ATL total 15-10, road 9-5, vsconf 13-5.
- Last five DEN (UTC dates): 2026-12-03 @ PHI L 119-103; 2026-12-07 vs SAC W 115-102; 2026-12-11 @ GS L 142-117; 2026-12-13 @ UTAH W 137-123; 2026-12-16 @ POR W 120-111.
- Last five ATL (UTC dates): 2026-12-03 vs IND L 127-119; 2026-12-05 vs PHI W 107-98; 2026-12-09 vs BOS L 111-97; 2026-12-13 @ POR W 121-114; 2026-12-15 @ PHX L 124-106.
- Season series: Series starts 12/17.
- Rest DEN: previous game started 2026-12-16T04:00Z, 46 h before this start: not a back-to-back; 3 games in the prior 7 days.
- Rest ATL: previous game started 2026-12-15T02:00Z, 72 h before this start: not a back-to-back; 2 games in the prior 7 days.
- DEN (24 GP): 115.5 points for, 115.9 against per game [C]; est. pace 100.7 possessions/game, est. ORtg 114.7, est. DRtg 115.1, est. net -0.4 [I].
- ATL (25 GP): 114.1 points for, 112.2 against per game [C]; est. pace 103.8 possessions/game, est. ORtg 110.0, est. DRtg 108.1, est. net +1.9 [I].

**Rotation minutes and usage** (season, ESPN, top 8 by minutes per game; usage is [I])

- DEN: Nikola Jokic 36.2 min over 24 GP, 24.1 pts, 10.4 reb, 8.8 ast, usage 28%; Jamal Murray 36.1 min over 23 GP, 25.6 pts, 4.3 reb, 5.1 ast, usage 26%; Christian Braun 33.0 min over 23 GP, 13.2 pts, 4.5 reb, 2.6 ast, usage 16%; Aaron Gordon 28.2 min over 23 GP, 10.0 pts, 4.9 reb, 2.4 ast, usage 16%; Cameron Johnson 28.1 min over 21 GP, 12.2 pts, 3.3 reb, 2.5 ast, usage 19%; DeMar DeRozan 21.9 min over 22 GP, 10.4 pts, 2.1 reb, 2.2 ast, usage 21%; Trevon Brazile 17.5 min over 24 GP, 5.9 pts, 4.4 reb, 0.3 ast, usage 12%; Marvin Bagley III 12.5 min over 24 GP, 6.1 pts, 3.5 reb, 0.5 ast, usage 19%.
- ATL: Jalen Johnson 33.0 min over 21 GP, 19.7 pts, 8.9 reb, 6.2 ast, usage 26% (**listed Out**); Dyson Daniels 32.3 min over 25 GP, 9.4 pts, 8.2 reb, 5.7 ast, usage 13%; Nickeil Alexander-Walker 31.7 min over 25 GP, 20.3 pts, 3.3 reb, 2.8 ast, usage 26%; Onyeka Okongwu 30.8 min over 25 GP, 14.3 pts, 7.9 reb, 2.6 ast, usage 18%; Aaron Wiggins 26.2 min over 25 GP, 14.2 pts, 3.4 reb, 2.2 ast, usage 22%; Luguentz Dort 24.6 min over 23 GP, 9.6 pts, 3.0 reb, 1.3 ast, usage 17%; Kingston Flemings 24.5 min over 21 GP, 7.9 pts, 2.9 reb, 5.0 ast, usage 16%; Corey Kispert 14.8 min over 18 GP, 9.1 pts, 2.8 reb, 1.0 ast, usage 21%.
  - Caution [I]: the ATL rating below includes games played by now-listed-out rotation players: Jalen Johnson (21 of 25 team games). Their absence is not priced into the probabilities.

**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])

- DEN, Rui Hachimura: Out [C], Not Injury Related; listed 2026-12-17T19:18Z; est. return 2026-12-19.
- DEN, Derrick Jones Jr.: Out [C], Not Injury Related; listed 2026-12-17T19:16Z; est. return 2026-12-19.
- DEN, Kris Dunn: Out [C], Not Injury Related; listed 2026-12-17T19:13Z; est. return 2026-12-19.
- DEN, Spencer Jones: Out [C], Thumb; listed 2026-12-17T00:06Z; est. return 2026-12-23.
- ATL, Mouhamed Gueye: Out [C], Foot; listed 2026-12-16T15:46Z; est. return 2027-01-07.
- ATL, CJ McCollum: Out [C], Calf; listed 2026-12-15T18:49Z; est. return 2026-12-26.
- ATL, Jalen Johnson: Out [C], Ankle; listed 2026-12-14T23:24Z; est. return 2026-12-26.
- ATL, Asa Newell: Out [C], Toe; listed 2026-11-17T21:16Z; est. return 2027-03-17.
- ATL, Henri Veesaar: Out [C], Knee; listed 2026-09-21T19:50Z; est. return 2027-07-01.

**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)

- DEN: 24 GP; raw rating +0.08, shrunk +0.06 (posterior SD 2.40); mean margin at home -0.89 (9 GP), away -0.13 (15 GP), splits unshrunk and not opponent-adjusted.
- ATL: 25 GP; raw rating +1.95, shrunk +1.38 (posterior SD 2.37); mean margin at home -0.45 (11 GP), away +3.86 (14 GP), splits unshrunk and not opponent-adjusted.
- Expected margin (home minus away) +0.14; rating-difference SD 3.37; expected total 229.24.

**Scenarios [I]**. Key unknown: game-day lineup and ordinary variance (no specific unresolved item in the sources).

| scenario | assumption | exp. margin | home full-win p | away full-win p | exp. total |
|---|---|---|---|---|---|
| base | shrunk ratings as measured | +0.1 | 0.504 | 0.496 | 229.2 |
| favorable (home) | margin +1 rating SD | +3.5 | 0.599 | 0.401 | 229.2 |
| adverse (home) | margin -1 rating SD | -3.2 | 0.409 | 0.591 | 229.2 |

**Uncertainty and unanswered**: unresolved at snapshot: game-day lineup and ordinary variance (no specific unresolved item in the sources). The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.

## Agent

- **Role**: Stage 1 of 3, statistics specialist (pre-odds). No verdict, no value rating, no odds read.
- **Model**: Claude Fable 5.2 (`claude-fable-5-2`), one agent. No other agent or sub-agent ran for this file.
- **Snapshot**: 2026-12-17T23:12:39Z UTC. Report generated by `tools/build_stats.py` from that snapshot.
- **Gaps**:
  - NBA pace and offensive/defensive ratings are box-score estimates computed here, not official NBA.com figures (stats.nba.com was not queried).
  - Opponent adjustment covers final margins only; totals, special teams, 5v5 xG and GSAx are season aggregates and are not opponent-adjusted.
  - Individual player or goalie impact is not converted into probability (no sourced weight); scenario bands reflect rating uncertainty only.
  - Home/away split margins are small samples, shown unshrunk for context; only the league-wide home edge enters the probabilities.
  - Injury lists are ESPN's; no club-official confirmation and no official NBA injury report were fetched within the time budget.
  - Line combinations, travel distance and time zones were not researched. NBA starting lineups were not checked.
  - Sources were fetched once, shortly before the first starts; later lineup news is not reflected.
  - api-web.nhle.com standings responded as an official-league fallback but were not needed and are not used as evidence.
  - Event 3: NJ starting goalie not confirmed at snapshot (Daily Faceoff status "Likely").
  - Event 3: TOR starting goalie not confirmed at snapshot (Daily Faceoff status "no status posted").
  - Event 4: LA starting goalie not confirmed at snapshot (Daily Faceoff status "Likely").
  - Event 5: WSH starting goalie not confirmed at snapshot (Daily Faceoff status "Likely").
  - Event 6: SEA starting goalie not confirmed at snapshot (Daily Faceoff status "no status posted").
  - Event 8: UTA starting goalie not confirmed at snapshot (Daily Faceoff status "Likely").
  - Event 8: CAR starting goalie not confirmed at snapshot (Daily Faceoff status "Likely").
