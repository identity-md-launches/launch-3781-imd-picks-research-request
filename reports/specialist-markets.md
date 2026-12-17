# IMD PICKS · Stage 2 of 3 · Markets for 18 December 2026 UTC

**FORECAST ONLY across all 11 games.** Two public price snapshots support comparison. Current executable price for every outcome is **not observed**. The largest moneyline gap at B is Dallas at Philadelphia, where the season model still includes two absent Dallas regulars. A large calculated return there is especially sensitive to stale inputs.

### How to read the evidence

- Each numbered heading matches [the statistics handoff](specialist-stats.md). The ESPN link identifies the fixture. Starts use the supplied schedule, even where a price feed lists puck drop a few minutes later. Records, injuries and goalie status below come from the corresponding Stage 1 section at 23:12:39 UTC on Dec 17. Status can change.
- **Observed** means displayed on the cited page. All price times are Dec 17 UTC, converted from Eastern time (+5 h). A is Mammoth Picks’ single timestamp for both books. B is the DraftKings row at FreeOdds at 22:42 UTC. Each row pairs sides within one source, time, book, full game and line. DK = DraftKings, FD = FanDuel. B lacks paired total prices. Isolated best-price mentions are excluded. Forecast lines use A except for the Indiana game’s runner-up at B. Its opening comparison describes the FreeOdds board, which can differ from its DK row. Opening moneylines and exact opening times were not observed. Differences across feeds may reflect update lag.
- **Inference** uses the Stage 1 base case. A primary and runner-up are separate scenarios, sometimes overlapping or competing. Rank reflects directional support and sensitivity to assumptions. Confidence measures evidence quality for each forecast. MODERATE indicates support from both the model and team results, LOW indicates a fragile edge or important missing inputs. Loss risk under the model is 1 − p. Confidence and risk do not rate value.
- In the tables each side shows **American price / raw implied % / hypothetical EV %**. Convert positive American a to decimal d = 1 + a/100 and negative a to d = 1 + 100/abs(a). Implied = 1/d before removing margin. EV = p × d − 1 per unit at the historical quote, using the same model at both checkpoints. These are retrospective calculations, with no claim that the model was available at quote time. No value rating or staking recommendation.
- **Settlement assumed for completed games.** [DK hockey](https://sportsbook.draftkings.com/es/help/sport-rules/hockey) and [FD Ontario §22](https://policies.fanduel.com/SB/ON/2026-09-30T12-06-15.html) include OT and credit one goal to a shootout winner for these standard NHL markets. [DK basketball](https://sportsbook.draftkings.com/help/sport-rules/basketball?intendedSiteExp=US-TX-SA) and FD §7 include OT on standard NBA full games. Moneyline requires the outright win, handicap requires a positive adjusted margin, and totals use combined final scoring. No regulation-only or three-way prices used. All calculated lines are two-way winners or half points. Whole totals in movement notes have no EV because push probabilities were not estimated.
- **Model limits.** NHL probabilities use the handoff’s Poisson results including a 50/50 tie split, with +1.5 the complement of opponent −1.5. NBA spreads use Φ((home margin + home handicap)/14.05) for the home side. NBA totals are exploratory, using a Normal distribution around each Stage 1 total with sample SD 18.57 from 24 distinct games in the six teams’ last-five lists, deduplicated by date and score. This small pooled sample estimates raw variation and may overstate residual dispersion. No injury, fatigue or goalie adjustments. Percentages rounded for display.

## 1. St. Louis Blues vs Boston Bruins

[ESPN 401892946](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892946) · 2026-12-18T00:00Z · [Stage 1 evidence](specialist-stats.md#1-st-louis-blues-vs-boston-bruins)

**Primary** · STL +1.5 · p 67.4% · MODERATE

**Runner-up** · BOS ML · p 56.1% · LOW

Boston’s 12–8 home record supports the home lean, but a projected 0.40-goal gap favors the Blues with the cushion. ESPN listed Robert Thomas day-to-day.

[A · 06:39 UTC](https://picksmammoth.com/games/nhl/2026-12-17-st-louis-blues-vs-boston-bruins/) · [B · 22:42 UTC](https://freeodds.com/nhl/2026-12-17/st-louis-at-boston/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | STL ML | 43.9% | +110 / 47.6 / -7.8 | BOS ML | 56.1% | -130 / 56.5 / -0.7 |
| A DK | Puck line | STL +1.5 | 67.4% | -225 / 69.2 / -2.6 | BOS -1.5 | 32.6% | +185 / 35.1 / -7.1 |
| A DK | Total | Over 6.5 | 50.5% | -105 / 51.2 / -1.4 | Under 6.5 | 49.5% | -115 / 53.5 / -7.5 |
| A FD | Winner | STL ML | 43.9% | +108 / 48.1 / -8.7 | BOS ML | 56.1% | -128 / 56.1 / -0.1 |
| A FD | Puck line | STL +1.5 | 67.4% | -235 / 70.1 / -3.9 | BOS -1.5 | 32.6% | +186 / 35.0 / -6.8 |
| A FD | Total | Over 6.5 | 50.5% | -102 / 50.5 / +0.0 | Under 6.5 | 49.5% | -120 / 54.5 / -9.2 |
| B DK | Winner | STL ML | 43.9% | +130 / 43.5 / +1.0 | BOS ML | 56.1% | -155 / 60.8 / -7.7 |
| B DK | Puck line | STL +1.5 | 67.4% | -198 / 66.4 / +1.4 | BOS -1.5 | 32.6% | +164 / 37.9 / -13.9 |

**B DK total** · 6.5 · paired prices not observed. **Board open → 22:42 UTC** · Bruins -1.5 (+185) → Bruins -1.5 (+164) · Total 6.5 → 6.5

## 2. Calgary Flames vs Tampa Bay Lightning

[ESPN 401892947](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892947) · 2026-12-18T00:00Z · [Stage 1 evidence](specialist-stats.md#2-calgary-flames-vs-tampa-bay-lightning)

**Primary** · TB ML · p 64.3% · MODERATE

**Runner-up** · CGY +1.5 · p 59.5% · LOW

Tampa allows 24.3 shots per game and Calgary scores just 2.51 goals, supporting Tampa in a projected one-goal game. Nikita Kucherov’s uncertain status could narrow the gap.

[A · 17:09 UTC](https://picksmammoth.com/games/nhl/2026-12-17-calgary-flames-vs-tampa-bay-lightning/) · [B · 22:42 UTC](https://freeodds.com/nhl/2026-12-17/calgary-at-tampa-bay/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | CGY ML | 35.7% | +195 / 33.9 / +5.3 | TB ML | 64.3% | -238 / 70.4 / -8.7 |
| A DK | Puck line | CGY +1.5 | 59.5% | -125 / 55.6 / +7.1 | TB -1.5 | 40.5% | +105 / 48.8 / -17.0 |
| A DK | Total | Over 6.5 | 49.0% | -110 / 52.4 / -6.5 | Under 6.5 | 51.0% | -110 / 52.4 / -2.6 |
| A FD | Winner | CGY ML | 35.7% | +198 / 33.6 / +6.4 | TB ML | 64.3% | -245 / 71.0 / -9.5 |
| A FD | Puck line | CGY +1.5 | 59.5% | -122 / 55.0 / +8.3 | TB -1.5 | 40.5% | +100 / 50.0 / -19.0 |
| A FD | Total | Over 6.5 | 49.0% | -110 / 52.4 / -6.5 | Under 6.5 | 51.0% | -110 / 52.4 / -2.6 |
| B DK | Winner | CGY ML | 35.7% | +195 / 33.9 / +5.3 | TB ML | 64.3% | -238 / 70.4 / -8.7 |
| B DK | Puck line | CGY +1.5 | 59.5% | -125 / 55.6 / +7.1 | TB -1.5 | 40.5% | +105 / 48.8 / -17.0 |

**B DK total** · 6.5 · paired prices not observed. **Board open → 22:42 UTC** · Lightning -1.5 (+115) → Lightning -1.5 (+105) · Total 6.5 → 6.5

## 3. Toronto Maple Leafs vs New Jersey Devils

[ESPN 401892948](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892948) · 2026-12-18T00:30Z · [Stage 1 evidence](specialist-stats.md#3-toronto-maple-leafs-vs-new-jersey-devils)

**Primary** · NJ ML · p 67.5% · MODERATE

**Runner-up** · TOR +1.5 · p 55.9% · LOW

New Jersey is 14–4 at home, though its projected lead of 1.17 leaves room for a Toronto cover. Neither starting goalie was confirmed.

[A · 06:39 UTC](https://picksmammoth.com/games/nhl/2026-12-17-toronto-maple-leafs-vs-new-jersey-devils/) · [B · 22:42 UTC](https://freeodds.com/nhl/2026-12-17/toronto-at-new-jersey/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | TOR ML | 32.5% | +190 / 34.5 / -5.8 | NJ ML | 67.5% | -230 / 69.7 / -3.2 |
| A DK | Puck line | TOR +1.5 | 55.9% | -135 / 57.4 / -2.7 | NJ -1.5 | 44.1% | +114 / 46.7 / -5.6 |
| A DK | Total | Over 6.5 | 50.5% | -102 / 50.5 / +0.0 | Under 6.5 | 49.5% | -118 / 54.1 / -8.6 |
| A FD | Winner | TOR ML | 32.5% | +188 / 34.7 / -6.4 | NJ ML | 67.5% | -230 / 69.7 / -3.2 |
| A FD | Puck line | TOR +1.5 | 55.9% | -130 / 56.5 / -1.1 | NJ -1.5 | 44.1% | +106 / 48.5 / -9.2 |
| A FD | Total | Over 6.5 | 50.5% | +104 / 49.0 / +3.0 | Under 6.5 | 49.5% | -128 / 56.1 / -11.8 |
| B DK | Winner | TOR ML | 32.5% | +170 / 37.0 / -12.2 | NJ ML | 67.5% | -205 / 67.2 / +0.4 |
| B DK | Puck line | TOR +1.5 | 55.9% | -142 / 58.7 / -4.7 | NJ -1.5 | 44.1% | +120 / 45.5 / -3.0 |

**B DK total** · 6.5 · paired prices not observed. **Board open → 22:42 UTC** · Devils -1.5 (+100) → Devils -1.5 (+120) · Total 6 → 6.5

## 4. Los Angeles Kings vs Pittsburgh Penguins

[ESPN 401892949](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892949) · 2026-12-18T00:00Z · [Stage 1 evidence](specialist-stats.md#4-los-angeles-kings-vs-pittsburgh-penguins)

**Primary** · LA +1.5 · p 71.1% · MODERATE

**Runner-up** · PIT ML · p 52.1% · LOW

Pittsburgh’s projected edge is only 0.13 goals, so a one-goal home win fits both forecasts. The Kings’ 71.9% penalty kill and provisional goalie raise blowout risk.

[A · 20:39 UTC](https://picksmammoth.com/games/nhl/2026-12-17-los-angeles-kings-vs-pittsburgh-penguins/) · [B · 22:42 UTC](https://freeodds.com/nhl/2026-12-17/los-angeles-at-pittsburgh/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | LA ML | 47.9% | +102 / 49.5 / -3.2 | PIT ML | 52.1% | -122 / 55.0 / -5.2 |
| A DK | Puck line | LA +1.5 | 71.1% | -245 / 71.0 / +0.1 | PIT -1.5 | 28.9% | +200 / 33.3 / -13.3 |
| A DK | Total | Over 6.5 | 50.0% | +100 / 50.0 / +0.0 | Under 6.5 | 50.0% | -120 / 54.5 / -8.3 |
| A FD | Winner | LA ML | 47.9% | -102 / 50.5 / -5.1 | PIT ML | 52.1% | -118 / 54.1 / -3.7 |
| A FD | Puck line | LA +1.5 | 71.1% | -250 / 71.4 / -0.5 | PIT -1.5 | 28.9% | +198 / 33.6 / -13.9 |
| A FD | Total | Over 6.5 | 50.0% | +100 / 50.0 / +0.0 | Under 6.5 | 50.0% | -122 / 55.0 / -9.0 |
| B DK | Winner | LA ML | 47.9% | +102 / 49.5 / -3.2 | PIT ML | 52.1% | -122 / 55.0 / -5.2 |
| B DK | Puck line | LA +1.5 | 71.1% | -245 / 71.0 / +0.1 | PIT -1.5 | 28.9% | +200 / 33.3 / -13.3 |

**B DK total** · 6.5 · paired prices not observed. **Board open → 22:42 UTC** · Penguins -1.5 (+235) → Penguins -1.5 (+200) · Total 6 → 6.5

## 5. Detroit Red Wings vs Washington Capitals

[ESPN 401892950](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892950) · 2026-12-18T00:00Z · [Stage 1 evidence](specialist-stats.md#5-detroit-red-wings-vs-washington-capitals)

**Primary** · WSH ML · p 63.9% · MODERATE

**Runner-up** · DET +1.5 · p 59.8% · LOW

Washington scores 3.71 goals per game against Detroit’s 2.52, but the adjusted gap is under a goal. Washington’s starter was provisional and Detroit listed John Gibson day-to-day.

[A · 04:39 UTC](https://picksmammoth.com/games/nhl/2026-12-17-detroit-red-wings-vs-washington-capitals/) · [B · 22:42 UTC](https://freeodds.com/nhl/2026-12-17/detroit-at-washington/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | DET ML | 36.1% | +164 / 37.9 / -4.7 | WSH ML | 63.9% | -198 / 66.4 / -3.8 |
| A DK | Puck line | DET +1.5 | 59.8% | -162 / 61.8 / -3.3 | WSH -1.5 | 40.2% | +136 / 42.4 / -5.1 |
| A DK | Total | Over 6.5 | 49.8% | -102 / 50.5 / -1.4 | Under 6.5 | 50.2% | -118 / 54.1 / -7.3 |
| A FD | Winner | DET ML | 36.1% | +158 / 38.8 / -6.9 | WSH ML | 63.9% | -192 / 65.8 / -2.8 |
| A FD | Puck line | DET +1.5 | 59.8% | -152 / 60.3 / -0.9 | WSH -1.5 | 40.2% | +124 / 44.6 / -10.0 |
| A FD | Total | Over 6.5 | 49.8% | +110 / 47.6 / +4.6 | Under 6.5 | 50.2% | -134 / 57.3 / -12.3 |
| B DK | Winner | DET ML | 36.1% | +145 / 40.8 / -11.6 | WSH ML | 63.9% | -175 / 63.6 / +0.4 |
| B DK | Puck line | DET +1.5 | 59.8% | -166 / 62.4 / -4.2 | WSH -1.5 | 40.2% | +140 / 41.7 / -3.5 |

**B DK total** · 6.5 · paired prices not observed. **Board open → 22:42 UTC** · Capitals -1.5 (+135) → Capitals -1.5 (+140) · Total 6.5 → 6.5

## 6. Seattle Kraken vs Columbus Blue Jackets

[ESPN 401892951](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892951) · 2026-12-18T00:00Z · [Stage 1 evidence](specialist-stats.md#6-seattle-kraken-vs-columbus-blue-jackets)

**Primary** · SEA +1.5 · p 72.6% · LOW

**Runner-up** · SEA ML · p 49.6% · LOW

Seattle scores 3.34 goals per game to Columbus’s 2.50, and the adjusted margin is nearly zero. Seattle allows 30.4 shots per game and its starter was unknown.

[A · 17:39 UTC](https://picksmammoth.com/games/nhl/2026-12-17-seattle-kraken-vs-columbus-blue-jackets/) · [B · 22:42 UTC](https://freeodds.com/nhl/2026-12-17/seattle-at-columbus/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | SEA ML | 49.6% | +160 / 38.5 / +29.0 | CBJ ML | 50.4% | -192 / 65.8 / -23.3 |
| A DK | Puck line | SEA +1.5 | 72.6% | -155 / 60.8 / +19.4 | CBJ -1.5 | 27.4% | +130 / 43.5 / -37.0 |
| A DK | Total | Over 6.5 | 50.1% | -102 / 50.5 / -0.8 | Under 6.5 | 49.9% | -118 / 54.1 / -7.8 |
| A FD | Winner | SEA ML | 49.6% | +164 / 37.9 / +30.9 | CBJ ML | 50.4% | -200 / 66.7 / -24.4 |
| A FD | Puck line | SEA +1.5 | 72.6% | -148 / 59.7 / +21.7 | CBJ -1.5 | 27.4% | +120 / 45.5 / -39.7 |
| A FD | Total | Over 6.5 | 50.1% | -105 / 51.2 / -2.2 | Under 6.5 | 49.9% | -115 / 53.5 / -6.7 |
| B DK | Winner | SEA ML | 49.6% | +160 / 38.5 / +29.0 | CBJ ML | 50.4% | -192 / 65.8 / -23.3 |
| B DK | Puck line | SEA +1.5 | 72.6% | -155 / 60.8 / +19.4 | CBJ -1.5 | 27.4% | +130 / 43.5 / -37.0 |

**B DK total** · 6.5 · paired prices not observed. **Board open → 22:42 UTC** · Blue Jackets -1.5 (+135) → Blue Jackets -1.5 (+130) · Total 6 → 6.5

## 7. Dallas Stars vs Edmonton Oilers

[ESPN 401892952](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892952) · 2026-12-18T01:00Z · [Stage 1 evidence](specialist-stats.md#7-dallas-stars-vs-edmonton-oilers)

**Primary** · DAL +1.5 · p 69.1% · MODERATE

**Runner-up** · Over 5.5 · p 60.0% · LOW

Dallas allows just 23.8 shots per game, while Edmonton’s 3.56 goals per game help lift the projected total to 6.29. Dallas’s 87.4% penalty kill could blunt Edmonton’s power play and the over.

[A · 18:39 UTC](https://picksmammoth.com/games/nhl/2026-12-17-dallas-stars-vs-edmonton-oilers/) · [B · 22:42 UTC](https://freeodds.com/nhl/2026-12-17/dallas-at-edmonton/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | DAL ML | 45.5% | -105 / 51.2 / -11.2 | EDM ML | 54.5% | -115 / 53.5 / +1.9 |
| A DK | Puck line | DAL +1.5 | 69.1% | -278 / 73.5 / -6.0 | EDM -1.5 | 30.9% | +225 / 30.8 / +0.4 |
| A DK | Total | Over 5.5 | 60.0% | -118 / 54.1 / +10.8 | Under 5.5 | 40.0% | -102 / 50.5 / -20.8 |
| A FD | Winner | DAL ML | 45.5% | -104 / 51.0 / -10.7 | EDM ML | 54.5% | -115 / 53.5 / +1.9 |
| A FD | Puck line | DAL +1.5 | 69.1% | -265 / 72.6 / -4.8 | EDM -1.5 | 30.9% | +210 / 32.3 / -4.2 |
| A FD | Total | Over 5.5 | 60.0% | -115 / 53.5 / +12.2 | Under 5.5 | 40.0% | -105 / 51.2 / -21.9 |
| B DK | Winner | DAL ML | 45.5% | -102 / 50.5 / -9.9 | EDM ML | 54.5% | -118 / 54.1 / +0.7 |
| B DK | Puck line | DAL +1.5 | 69.1% | -265 / 72.6 / -4.8 | EDM -1.5 | 30.9% | +215 / 31.7 / -2.7 |

**B DK total** · 5.5 · paired prices not observed. **Board open → 22:42 UTC** · Oilers -1.5 (+225) → Oilers -1.5 (+215) · Total 5.5 → 5.5

## 8. Carolina Hurricanes vs Utah Mammoth

[ESPN 401892953](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892953) · 2026-12-18T02:00Z · [Stage 1 evidence](specialist-stats.md#8-carolina-hurricanes-vs-utah-mammoth)

**Primary** · CAR ML · p 67.6% · MODERATE

**Runner-up** · UTA +1.5 · p 55.8% · LOW

Carolina is 13–2–1 away, but Utah’s 9–3–3 home record and the 1.17-goal projection support a close finish. Both starting goalies were provisional.

[A · 18:39 UTC](https://picksmammoth.com/games/nhl/2026-12-17-carolina-hurricanes-vs-utah-mammoth/) · [B · 22:42 UTC](https://freeodds.com/nhl/2026-12-17/carolina-at-utah/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | CAR ML | 67.6% | -198 / 66.4 / +1.7 | UTA ML | 32.4% | +164 / 37.9 / -14.5 |
| A DK | Puck line | CAR -1.5 | 44.2% | +120 / 45.5 / -2.8 | UTA +1.5 | 55.8% | -142 / 58.7 / -4.9 |
| A DK | Total | Over 6.5 | 50.0% | -108 / 51.9 / -3.7 | Under 6.5 | 50.0% | -112 / 52.8 / -5.4 |
| A FD | Winner | CAR ML | 67.6% | -200 / 66.7 / +1.4 | UTA ML | 32.4% | +164 / 37.9 / -14.5 |
| A FD | Puck line | CAR -1.5 | 44.2% | +122 / 45.0 / -1.9 | UTA +1.5 | 55.8% | -150 / 60.0 / -7.0 |
| A FD | Total | Over 6.5 | 50.0% | -110 / 52.4 / -4.5 | Under 6.5 | 50.0% | -110 / 52.4 / -4.5 |
| B DK | Winner | CAR ML | 67.6% | -192 / 65.8 / +2.8 | UTA ML | 32.4% | +160 / 38.5 / -15.8 |
| B DK | Puck line | CAR -1.5 | 44.2% | +130 / 43.5 / +1.7 | UTA +1.5 | 55.8% | -155 / 60.8 / -8.2 |

**B DK total** · 6.5 · paired prices not observed. **Board open → 22:42 UTC** · Hurricanes -1.5 (+125) → Hurricanes -1.5 (+130) · Total 6.5 → 6.5

## 9. Portland Trail Blazers vs Indiana Pacers

[ESPN 401910130](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/summary?event=401910130) · 2026-12-18T00:00Z · [Stage 1 evidence](specialist-stats.md#9-portland-trail-blazers-vs-indiana-pacers)

**Primary** · POR ML · p 54.8% · LOW

**Runner-up** · Under 227.5 · p 52.4% · LOW

Portland leads by 2.7 in estimated net rating and the model projects 226.36 points against the later 227.5. Lillard and Holiday were listed out while Indiana faced a back-to-back.

[A · 07:08 UTC](https://picksmammoth.com/games/nba/2026-12-17-portland-trail-blazers-vs-indiana-pacers/) · [B · 22:42 UTC](https://freeodds.com/nba/2026-12-17/portland-at-indiana/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | POR ML | 54.8% | -129 / 56.3 / -2.7 | IND ML | 45.2% | +109 / 47.8 / -5.5 |
| A DK | Spread | POR -1.5 | 50.6% | -116 / 53.7 / -5.8 | IND +1.5 | 49.4% | -104 / 51.0 / -3.0 |
| A DK | Total | Over 226.5 | 49.7% | -105 / 51.2 / -3.0 | Under 226.5 | 50.3% | -115 / 53.5 / -6.0 |
| A FD | Winner | POR ML | 54.8% | -136 / 57.6 / -4.9 | IND ML | 45.2% | +116 / 46.3 / -2.4 |
| A FD | Spread | POR -1.5 | 50.6% | -118 / 54.1 / -6.6 | IND +1.5 | 49.4% | -104 / 51.0 / -3.0 |
| A FD | Total | Over 226.5 | 49.7% | -106 / 51.5 / -3.4 | Under 226.5 | 50.3% | -114 / 53.3 / -5.6 |
| B DK | Winner | POR ML | 54.8% | -124 / 55.4 / -1.0 | IND ML | 45.2% | +105 / 48.8 / -7.3 |
| B DK | Spread | POR -1.5 | 50.6% | -114 / 53.3 / -5.1 | IND +1.5 | 49.4% | -106 / 51.5 / -3.9 |

**B DK total** · 227.5 · paired prices not observed. **Board open → 22:42 UTC** · Trail Blazers -1.5 (-105) → Trail Blazers -1.5 (-114) · Total 225.5 → 227.5

## 10. Dallas Mavericks vs Philadelphia 76ers

[ESPN 401910131](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/summary?event=401910131) · 2026-12-18T00:00Z · [Stage 1 evidence](specialist-stats.md#10-dallas-mavericks-vs-philadelphia-76ers)

**Primary** · DAL +7.5 · p 73.3% · LOW

**Runner-up** · Over 223.5 · p 51.7% · LOW

Dallas has a positive estimated net rating and the projected 224.27 points barely clear 223.5. Dallas played the previous night and the model still includes Irving and Washington, both listed out.

[A · 05:09 UTC](https://picksmammoth.com/games/nba/2026-12-17-dallas-mavericks-vs-philadelphia-76ers/) · [B · 22:42 UTC](https://freeodds.com/nba/2026-12-17/dallas-at-philadelphia/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | DAL ML | 53.5% | +229 / 30.4 / +76.0 | PHI ML | 46.5% | -280 / 73.7 / -36.9 |
| A DK | Spread | DAL +7.5 | 73.3% | -110 / 52.4 / +39.9 | PHI -7.5 | 26.7% | -110 / 52.4 / -49.0 |
| A DK | Total | Over 223.5 | 51.7% | -110 / 52.4 / -1.4 | Under 223.5 | 48.3% | -110 / 52.4 / -7.7 |
| A FD | Winner | DAL ML | 53.5% | +235 / 29.9 / +79.2 | PHI ML | 46.5% | -290 / 74.4 / -37.5 |
| A FD | Spread | DAL +7.5 | 73.3% | -106 / 51.5 / +42.5 | PHI -7.5 | 26.7% | -114 / 53.3 / -49.9 |
| A FD | Total | Over 223.5 | 51.7% | -110 / 52.4 / -1.4 | Under 223.5 | 48.3% | -110 / 52.4 / -7.7 |
| B DK | Winner | DAL ML | 53.5% | +266 / 27.3 / +95.8 | PHI ML | 46.5% | -331 / 76.8 / -39.5 |
| B DK | Spread | DAL +7.5 | 73.3% | -104 / 51.0 / +43.8 | PHI -7.5 | 26.7% | -116 / 53.7 / -50.3 |

**B DK total** · 223.5 · paired prices not observed. **Board open → 22:42 UTC** · 76ers -5.5 (-115) → 76ers -8.5 (-110) · Total 224.5 → 224

## 11. Atlanta Hawks vs Denver Nuggets

[ESPN 401910132](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/summary?event=401910132) · 2026-12-18T02:00Z · [Stage 1 evidence](specialist-stats.md#11-atlanta-hawks-vs-denver-nuggets)

**Primary** · ATL +5.5 · p 64.9% · LOW

**Runner-up** · Under 234.5 · p 61.1% · LOW

Atlanta’s 9–5 road record supports the cushion and the projected 229.24 points sit below the early total. Jalen Johnson was listed out after playing 21 of Atlanta’s 25 games.

[A · 05:09 UTC](https://picksmammoth.com/games/nba/2026-12-17-atlanta-hawks-vs-denver-nuggets/) · [B · 22:42 UTC](https://freeodds.com/nba/2026-12-17/atlanta-at-denver/) · Full game

| Check | Market | Side 1 | p | US / implied / EV | Side 2 | p | US / implied / EV |
|---|---|---|---:|---:|---|---:|---:|
| A DK | Winner | ATL ML | 49.6% | +165 / 37.7 / +31.4 | DEN ML | 50.4% | -198 / 66.4 / -24.1 |
| A DK | Spread | ATL +5.5 | 64.9% | -114 / 53.3 / +21.8 | DEN -5.5 | 35.1% | -106 / 51.5 / -31.7 |
| A DK | Total | Over 234.5 | 38.9% | -110 / 52.4 / -25.8 | Under 234.5 | 61.1% | -110 / 52.4 / +16.7 |
| A FD | Winner | ATL ML | 49.6% | +158 / 38.8 / +28.0 | DEN ML | 50.4% | -188 / 65.3 / -22.8 |
| A FD | Spread | ATL +5.5 | 64.9% | -104 / 51.0 / +27.2 | DEN -5.5 | 35.1% | -118 / 54.1 / -35.1 |
| A FD | Total | Over 234.5 | 38.9% | -110 / 52.4 / -25.8 | Under 234.5 | 61.1% | -110 / 52.4 / +16.7 |
| B DK | Winner | ATL ML | 49.6% | +200 / 33.3 / +48.8 | DEN ML | 50.4% | -242 / 70.8 / -28.8 |
| B DK | Spread | ATL +7.5 | 70.0% | -114 / 53.3 / +31.4 | DEN -7.5 | 30.0% | -106 / 51.5 / -41.7 |

**B DK total** · 232.5 · paired prices not observed. **Board open → 22:42 UTC** · Nuggets -5.5 (-105) → Nuggets -4.5 (-107) · Total 232.5 → 234.5

## Agent

- **Role and model** · Stage 2 markets specialist, OpenAI Codex (GPT-6). One assistant performed the checks and calculations. The Stage 1 report was supplied. No subagents or independent reviewer ran here.
- **Checkpoints** · Research began Dec 17 at 23:18 UTC. Matched scheduled events to Stage 1, collected paired prices, compared later rows and reviewed settlement. The [DK NHL](https://dknetwork.draftkings.com/2026/12/17/nhl-public-betting-trends-thursday-december-17/) and [NBA](https://dknetwork.draftkings.com/2026/12/17/nba-public-betting-trends-thursday-december-17/) editorial tables also covered all games but lacked precise quote times. They were excluded from calculations.
- **Availability gaps** · The public [DK NHL](https://sportsbook.draftkings.com/leagues/hockey/nhl) and [NBA](https://sportsbook.draftkings.com/leagues/basketball/nba) pages did not provide usable live pairs in the retrieved text. The [FD NHL](https://sportsbook.fanduel.com/navigation/nhl) and [NBA](https://sportsbook.fanduel.com/navigation/nba) boards were inaccessible through the research tool. A fresh ESPN check for event 1 returned access denied. No login or location workaround. A failed FanDuel Research article lookup received at most one follow-up via indexed result. No continuous polling.
- **Unanswered** · Do the same prices and period labels remain available in the intended jurisdiction? The public rules are examples from specific regions. Local exceptions, acceptance, limits, game interruptions and late roster changes remain unresolved. In particular, B shows Philadelphia −7.5 and Denver −7.5 at DK versus board lines of −8.5 and −4.5 respectively. Verify those independently before relying on any movement. Only the final reviewer rates value. Neither outcomes nor profits are assured.
