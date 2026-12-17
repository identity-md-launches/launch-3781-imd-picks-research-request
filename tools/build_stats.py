#!/usr/bin/env python3
"""Stage-1 statistics specialist: builds specialist-stats.md from raw source snapshots.
usage: python3 -I tools/build_stats.py <raw_dir> <out.md> [<out2.md> ...]
Odds fields present in the ESPN payloads (pickcenter/odds) are deliberately never read."""
import json, csv, sys, math, re, glob, os
from datetime import datetime

RAW = sys.argv[1]
OUTS = sys.argv[2:]


def J(f):
    return json.load(open(os.path.join(RAW, f)))


FETCH = open(os.path.join(RAW, "fetched_at.txt")).read().strip()


def T(s):
    return datetime.strptime(s.replace("Z", "+0000"), "%Y-%m-%dT%H:%M%z")


EVENTS = [("nhl", 401892946), ("nhl", 401892947), ("nhl", 401892948), ("nhl", 401892949),
          ("nhl", 401892950), ("nhl", 401892951), ("nhl", 401892952), ("nhl", 401892953),
          ("nba", 401910130), ("nba", 401910131), ("nba", 401910132)]
CUT = T("2026-12-17T23:00Z")


def load_games(lg):
    g = {}
    sched = {}
    for f in glob.glob(os.path.join(RAW, "sch", lg + "_*.json")):
        d = json.load(open(f))
        for e in d.get("events", []):
            c = e["competitions"][0]
            cs = {x["homeAway"]: x for x in c["competitors"]}
            if "home" not in cs or "away" not in cs:
                continue
            h, a = cs["home"]["team"]["id"], cs["away"]["team"]["id"]
            t = T(e["date"])
            for tid in (h, a):
                sched.setdefault(tid, {})[e["id"]] = t
            if c["status"]["type"].get("completed") and t < CUT:
                try:
                    g[e["id"]] = (t, h, a, float(cs["home"]["score"]["value"]),
                                  float(cs["away"]["score"]["value"]))
                except Exception:
                    pass
    return g, sched


def ratings(g):
    """Least-squares opponent-adjusted margin rating (SRS) + home edge, then empirical-Bayes
    shrinkage. Every constant is estimated from this season's results; nothing is hand-set."""
    teams = sorted({x for v in g.values() for x in v[1:3]})
    n = len(g)
    hfa = sum(v[3] - v[4] for v in g.values()) / n
    r = {t: 0.0 for t in teams}
    cnt = {t: 0 for t in teams}
    for v in g.values():
        cnt[v[1]] += 1
        cnt[v[2]] += 1
    for _ in range(400):
        acc = {t: 0.0 for t in teams}
        for _t, h, a, hs, as_ in g.values():
            m = hs - as_ - hfa
            acc[h] += m + r[a]
            acc[a] += -m + r[h]
        r = {t: acc[t] / cnt[t] for t in teams}
        mu = sum(r.values()) / len(r)
        r = {t: x - mu for t, x in r.items()}
    res = [v[3] - v[4] - hfa - r[v[1]] + r[v[2]] for v in g.values()]
    sig2 = sum(x * x for x in res) / (n - len(teams) - 1)
    varr = sum(x * x for x in r.values()) / (len(teams) - 1)
    s2 = {t: sig2 / cnt[t] for t in teams}
    tau2 = max(1e-9, varr - sum(s2.values()) / len(teams))
    sh = {t: r[t] * tau2 / (tau2 + s2[t]) for t in teams}
    pv = {t: tau2 * s2[t] / (tau2 + s2[t]) for t in teams}
    # game totals (not opponent adjusted), same shrink method
    L = sum(v[3] + v[4] for v in g.values()) / n
    tt = {t: [] for t in teams}
    for v in g.values():
        tt[v[1]].append(v[3] + v[4])
        tt[v[2]].append(v[3] + v[4])
    dev = {t: sum(x) / len(x) - L for t, x in tt.items()}
    vt = sum((v[3] + v[4] - L) ** 2 for v in g.values()) / (n - 1)
    vard = sum(x * x for x in dev.values()) / (len(teams) - 1)
    tau2t = max(1e-9, vard - sum(vt / cnt[t] for t in teams) / len(teams))
    dsh = {t: dev[t] * tau2t / (tau2t + vt / cnt[t]) for t in teams}
    return dict(hfa=hfa, raw=r, sh=sh, pv=pv, sig=math.sqrt(sig2), cnt=cnt, L=L, dsh=dsh, n=n,
                rel={t: tau2 / (tau2 + s2[t]) for t in teams},
                relt={t: tau2t / (tau2t + vt / cnt[t]) for t in teams})


def pois(l, k):
    return math.exp(-l) * l ** k / math.factorial(k)


def nhl_probs(m, tot):
    lh = max(0.5, (tot + m) / 2)
    la = max(0.5, (tot - m) / 2)
    w = t = o55 = o65 = hm15 = ap15 = 0.0
    for i in range(16):
        for j in range(16):
            p = pois(lh, i) * pois(la, j)
            if i > j:
                w += p
            elif i == j:
                t += p
            if i - j >= 2:
                hm15 += p
            if j - i >= 2:
                ap15 += p
            ft = i + j + (1 if i == j else 0)  # a tie ends with one extra goal (OT/SO)
            if ft >= 6:
                o55 += p
            if ft >= 7:
                o65 += p
    return dict(lh=lh, la=la, tie=t, ml_h=w + t / 2, o55=o55, o65=o65, hm15=hm15, ap15=ap15)


def Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def rest(sched, tid, start):
    prev = [t for t in sched.get(tid, {}).values() if t < start]
    if not prev:
        return None, None, 0
    p = max(prev)
    hrs = (start - p).total_seconds() / 3600
    n7 = sum(1 for t in prev if (start - t).total_seconds() <= 7 * 86400)
    return p, hrs, n7


def stat(lst, name):
    for s in lst:
        if s.get("name") == name:
            return s.get("displayValue")
    return "n/a"


out = []
W = out.append
gaps = []
G = {}
S = {}
R = {}
for lg in ("nhl", "nba"):
    G[lg], S[lg] = load_games(lg)
    R[lg] = ratings(G[lg])

mpT = {}
for row in csv.DictReader(open(os.path.join(RAW, "mp_teams.csv"))):
    mpT[(row["team"].replace(".", ""), row["situation"])] = row
mpG = {}
for row in csv.DictReader(open(os.path.join(RAW, "mp_goalies.csv"))):
    if row["situation"] == "all":
        mpG[row["name"].lower()] = row
ALIAS = {"TB": "TBL", "NJ": "NJD", "LA": "LAK", "SJ": "SJS", "UTAH": "UTA"}


def mpteam(ab, sit):
    for k in (ab, ALIAS.get(ab, ab)):
        if (k, sit) in mpT:
            return mpT[(k, sit)]
    return None


def gsax(name):
    row = mpG.get(name.lower())
    if not row:
        ln = name.lower().split()[-1]
        c = [v for k, v in mpG.items() if k.split()[-1] == ln]
        row = c[0] if len(c) == 1 else None
    if not row:
        return None
    x = float(row["xGoals"]) - float(row["goals"])
    mins = float(row["icetime"]) / 60
    return x, int(row["games_played"]), (x / mins * 60 if mins else 0.0)


DF = {}
try:
    h = open(os.path.join(RAW, "df.html")).read()
    j = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', h, re.S).group(1))
    for row in j["props"]["pageProps"]["data"]:
        for sd in ("home", "away"):
            DF[row[sd + "TeamName"].replace(".", "")] = dict(name=row.get(sd + "GoalieName"),
                                            strength=row.get(sd + "NewsStrengthName"),
                                            detail=(row.get(sd + "NewsDetails") or "").strip(),
                                            when=row.get(sd + "NewsCreatedAt") or "")
except Exception as ex:
    gaps.append("Daily Faceoff starting-goalie page could not be parsed (%s); goalie status left unknown." % type(ex).__name__)

PS = {}
try:
    d = J("ps.json")
    cats = {c["name"]: c["names"] for c in d["categories"]}
    for a in d["athletes"]:
        v = {}
        for c in a["categories"]:
            for k, x in zip(cats.get(c["name"], []), c["values"]):
                v[k] = x
        for tm in a["athlete"].get("teams", []) or []:
            PS.setdefault(tm["id"], []).append((a["athlete"]["displayName"], v))
except Exception as ex:
    gaps.append("ESPN by-athlete NBA statistics could not be parsed (%s); usage/rotation minutes missing." % type(ex).__name__)


def nbateam(tid):
    d = J("sch/nbastat_%s.json" % tid)
    v = {}
    for c in d["results"]["stats"]["categories"]:
        for s in c["stats"]:
            v[s["name"]] = s["value"]
    return v


W("# Stage 1 - statistics specialist (pre-odds): IMD PICKS, 11 events on 2026-12-18 UTC\n")
W("Snapshot of all sources: **%s** (UTC). No odds were read at this stage; no verdict, value rating, EV or BET label is given here. Probabilities are model estimates, never guarantees.\n" % FETCH)
W("## Method and labels\n")
W("- **[C] confirmed** = read directly from the cited source at the snapshot time. **[E] expected** = the source itself marks it provisional (day-to-day, a goalie not marked Confirmed, an estimated return date). **[U] unknown** = not obtainable; logged as a gap. **[I] inference** = computed here from [C] data with the stated formula.")
W("- **Opponent-adjusted form [I]**: least-squares margin rating (SRS) on every completed 2026-27 regular-season game that started before 2026-12-17T23:00Z, from ESPN team schedules: `margin = home_edge + r_home - r_away`. Home edge and residual spread are estimated from the same games. OT/SO games count as a one-goal margin.")
W("- **Shrinkage [I]**: empirical Bayes toward the league baseline (0). Between-team variance tau^2 = observed variance of raw ratings minus mean sampling variance; each rating is multiplied by tau^2/(tau^2 + sigma^2/n). No hand-chosen weights or priors are used.")
for lg, unit in (("nhl", "goals"), ("nba", "points")):
    r = R[lg]
    rel = sorted(r["rel"].values())
    relt = sorted(r["relt"].values())
    W("  - %s: %d games; home edge %+.2f %s; residual SD %.2f; league mean total %.2f; shrink factor on margin ratings %.2f-%.2f, on total deviations %.2f-%.2f." % (lg.upper(), r["n"], r["hfa"], unit, r["sig"], r["L"], rel[0], rel[-1], relt[0], relt[-1]))
W("- **NHL full-win p [I]**: independent Poisson goals with lambda = (expected total +/- expected margin)/2; expected total = league mean + both teams' shrunk total deviations (totals are *not* opponent-adjusted). Full win (moneyline incl. OT/SO) = P(regulation win) + 0.5 x P(regulation tie). The 0.5 split is an **assumption**, not an estimate; independent Poisson slightly understates ties. Puck-line and totals columns use the final score including the one OT/SO goal.")
W("- **NBA full-win p [I]**: Normal(expected margin, residual SD). Pace/ORtg/DRtg are **estimates** from ESPN box totals: possessions = FGA - OREB + TOV + 0.44 x FTA (own possessions are also the DRtg denominator, since opponent box totals were not fetched). Usage = 100 x (FGA + 0.44 x FTA + TOV) x (team MIN/5) / (MIN x team(FGA + 0.44 x FTA + TOV)), season totals.")
W("- **Scenarios [I]**: the effect of one absent player or one goalie is **not** converted into probability, because that needs a weight this stage cannot source. The key unknown is named, and favorable/adverse move the expected margin by +/-1 posterior SD of the rating difference (the model's own uncertainty after shrinkage). Favorable = favorable to the home team. Read the band as a floor on real uncertainty, not as the measured effect of the named unknown.")
W("- **Rest**: hours between scheduled start times (ESPN). Back-to-back = previous game started 30 h or less earlier.")
W("- **Sources** (each fetched once between %s and 2026-12-17T23:17Z): ESPN summary `https://site.api.espn.com/apis/site/v2/sports/{hockey/nhl|basketball/nba}/summary?event=<id>`; ESPN schedules `https://site.api.espn.com/apis/site/v2/sports/<sport>/<league>/teams/<id>/schedule?season=2027&seasontype=2`; ESPN NBA team stats `https://site.api.espn.com/apis/site/v2/sports/basketball/nba/teams/<id>/statistics`; ESPN NBA player stats `https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/statistics/byathlete?season=2027&seasontype=2`; MoneyPuck `https://moneypuck.com/moneypuck/playerData/seasonSummary/2026/regular/teams.csv` and `https://moneypuck.com/moneypuck/playerData/seasonSummary/2026/regular/goalies.csv`; Daily Faceoff `https://www.dailyfaceoff.com/starting-goalies/2026-12-17`.\n" % FETCH)

PROV = ("day", "quest", "doubt", "prob", "game")
for n, (lg, eid) in enumerate(EVENTS, 1):
    d = J("%s_%d.json" % (lg, eid))
    c = d["header"]["competitions"][0]
    start = T(c["date"])
    cs = {x["homeAway"]: x for x in c["competitors"]}
    H, A = cs["home"], cs["away"]
    hn, an = H["team"]["displayName"], A["team"]["displayName"]
    hid, aid = H["team"]["id"], A["team"]["id"]
    hab, aab = H["team"]["abbreviation"], A["team"]["abbreviation"]
    url = "https://site.api.espn.com/apis/site/v2/sports/%s/summary?event=%d" % ("hockey/nhl" if lg == "nhl" else "basketball/nba", eid)
    r = R[lg]
    W("## %d. %s vs %s\n" % (n, an, hn))
    W("%s at %s (home). Start %s UTC [C]; status at snapshot %s [C]. Source: %s @ %s\n" % (an, hn, c["date"], c["status"]["type"]["name"], url, FETCH))

    def rec(X):
        return ", ".join("%s %s" % (q.get("type"), q.get("summary")) for q in X.get("record", []))

    W("**Facts [C]**\n")
    W("- Records: %s %s. %s %s." % (hab, rec(H), aab, rec(A)))
    box = {t["team"]["id"]: t.get("statistics", []) for t in d["boxscore"].get("teams", [])}
    for t in d.get("lastFiveGames", []):
        W("- Last five %s (UTC dates): %s." % (t["team"]["abbreviation"], "; ".join("%s %s %s %s %s" % (e["gameDate"][:10], e["atVs"], e["opponent"]["abbreviation"], e["gameResult"], e["score"]) for e in t["events"])))
    try:
        W("- Season series: %s." % d["seasonseries"][0]["summary"])
    except Exception:
        pass
    b2b = []
    for tid, ab in ((hid, hab), (aid, aab)):
        p, hrs, n7 = rest(S[lg], tid, start)
        if p:
            if hrs <= 30:
                b2b.append(ab)
            W("- Rest %s: previous game started %s, %.0f h before this start: %s; %d games in the prior 7 days." % (ab, p.strftime("%Y-%m-%dT%H:%MZ"), hrs, "**back-to-back**" if hrs <= 30 else "not a back-to-back", n7))
        else:
            W("- Rest %s: [U] no prior game found." % ab)
            gaps.append("Event %d: rest for %s unknown." % (n, ab))
    if lg == "nhl":
        for tid, ab in ((hid, hab), (aid, aab)):
            b = box.get(tid, [])
            W("- %s per game: GF %s, GA %s, shots for %s, shots against %s; PP %s%%, PK %s%%." % (ab, stat(b, "avgGoals"), stat(b, "avgGoalsAgainst"), stat(b, "avgShots"), stat(b, "avgShotsAgainst"), stat(b, "powerPlayPct"), stat(b, "penaltyKillPct")))
        for ab in (hab, aab):
            m5 = mpteam(ab, "5on5")
            ma = mpteam(ab, "all")
            if m5 and ma:
                W("- %s 5v5 (MoneyPuck, %s GP): xGF %.1f, xGA %.1f, xGF%% %.1f; actual goals %.0f-%.0f; all-situations xGF%% %.1f." % (ab, m5["games_played"], float(m5["xGoalsFor"]), float(m5["xGoalsAgainst"]), 100 * float(m5["xGoalsPercentage"]), float(m5["goalsFor"]), float(m5["goalsAgainst"]), 100 * float(ma["xGoalsPercentage"])))
            else:
                W("- %s 5v5 xG: [U] team not matched in the MoneyPuck file." % ab)
                gaps.append("Event %d: 5v5 xG for %s not matched in MoneyPuck." % (n, ab))
        W("\n**Goalies**\n")
        for side, nm, ab in (("homeTeam", hn, hab), ("awayTeam", an, aab)):
            df = DF.get(nm.replace(".", ""))
            if df and df["name"]:
                conf = (df["strength"] or "").lower() == "confirmed"
                note = re.sub(r"\s+", " ", df["detail"])[:170]
                listed = [a_["displayName"] for a_ in d.get("goalies", {}).get(side, {}).get("athletes", [])]
                W("- %s starter per Daily Faceoff: **%s**, status \"%s\" %s%s.%s" % (ab, df["name"], df["strength"] or "no status posted", "[C]" if conf else "[E]", (", note posted %s" % df["when"][:16] + "Z") if df["when"] else "", (" Source note: " + note) if note else ""))
                if df["name"] not in listed:
                    W("  - Conflict: ESPN's goalie list for %s (%s) does not include %s; treat the starter as unresolved [U]." % (ab, ", ".join(listed) or "empty", df["name"]))
                    gaps.append("Event %d: Daily Faceoff starter %s for %s is not in ESPN's goalie list for that team." % (n, df["name"], ab))
                if not conf:
                    gaps.append("Event %d: %s starting goalie not confirmed at snapshot (Daily Faceoff status \"%s\")." % (n, ab, df["strength"] or "no status posted"))
            else:
                W("- %s starter: [U] not listed by Daily Faceoff at snapshot." % ab)
                gaps.append("Event %d: %s starting goalie unknown." % (n, ab))
            for a in d.get("goalies", {}).get(side, {}).get("athletes", []):
                st = a.get("statistics", [])

                def ab_(k):
                    return next((s["displayValue"] for s in st if s.get("abbreviation") == k), "n/a")

                gx = gsax(a["displayName"])
                W("  - %s: GP %s, SV%% %s, GAA %s (ESPN) [C]; GSAx %s." % (a["displayName"], ab_("GP"), ab_("SV%"), ab_("GAA"), ("%+.1f over %d GP, %+.2f per 60 (MoneyPuck xGoals - goals, all situations) [C]" % gx) if gx else "[U] not matched in MoneyPuck"))
                if not gx:
                    gaps.append("Event %d: GSAx for %s not matched in MoneyPuck." % (n, a["displayName"]))
    else:
        opp = {}
        for tid in (hid, aid):
            gs = [(v[4] if v[1] == tid else v[3]) for v in G["nba"].values() if tid in v[1:3]]
            opp[tid] = sum(gs) / len(gs)
        for tid, ab in ((hid, hab), (aid, aab)):
            v = nbateam(tid)
            poss = v["avgFieldGoalsAttempted"] - v["avgOffensiveRebounds"] + v["avgTurnovers"] + 0.44 * v["avgFreeThrowsAttempted"]
            W("- %s (%d GP): %.1f points for, %.1f against per game [C]; est. pace %.1f possessions/game, est. ORtg %.1f, est. DRtg %.1f, est. net %+.1f [I]." % (ab, v["gamesPlayed"], v["avgPoints"], opp[tid], poss, 100 * v["avgPoints"] / poss, 100 * opp[tid] / poss, 100 * (v["avgPoints"] - opp[tid]) / poss))
        W("\n**Rotation minutes and usage** (season, ESPN, top 8 by minutes per game; usage is [I])\n")
        outn = {i["athlete"]["displayName"]: i.get("status") for t in d.get("injuries", []) for i in t.get("injuries", [])}
        for tid, ab in ((hid, hab), (aid, aab)):
            pl = sorted(PS.get(tid, []), key=lambda x: -x[1].get("avgMinutes", 0))[:8]
            if not pl:
                W("- %s: [U]" % ab)
                gaps.append("Event %d: rotation/usage for %s missing." % (n, ab))
                continue
            v = nbateam(tid)
            tu = v["fieldGoalsAttempted"] + 0.44 * v["freeThrowsAttempted"] + v["turnovers"]
            tmin = v["gamesPlayed"] * 240
            rowt = []
            for nm, p in pl:
                try:
                    us = "%.0f%%" % (100 * (p["fieldGoalsAttempted"] + 0.44 * p["freeThrowsAttempted"] + p["turnovers"]) * (tmin / 5) / (p["minutes"] * tu))
                except Exception:
                    us = "n/a"
                rowt.append("%s %.1f min over %d GP, %.1f pts, %.1f reb, %.1f ast, usage %s%s" % (nm, p.get("avgMinutes", 0), p.get("gamesPlayed", 0), p.get("avgPoints", 0), p.get("avgRebounds", 0), p.get("avgAssists", 0), us, " (**listed %s**)" % outn[nm] if nm in outn else ""))
            W("- %s: %s." % (ab, "; ".join(rowt)))
            absent = ["%s (%d of %d team games)" % (nm, p.get("gamesPlayed", 0), v["gamesPlayed"]) for nm, p in pl if nm in outn]
            if absent:
                W("  - Caution [I]: the %s rating below includes games played by now-listed-out rotation players: %s. Their absence is not priced into the probabilities." % (ab, ", ".join(absent)))
    W("\n**Injuries** (ESPN; listed status [C], provisional statuses and all return dates [E])\n")
    any_ = False
    unk = []
    for t in d.get("injuries", []):
        for i in t.get("injuries", []):
            any_ = True
            det = i.get("details") or {}
            stt = (i.get("status") or "")
            prov = any(k in stt.lower() for k in PROV)
            if prov:
                unk.append("%s (%s, %s)" % (i["athlete"]["displayName"], t["team"]["abbreviation"], stt))
            W("- %s, %s: %s %s, %s; listed %s; est. return %s." % (t["team"]["abbreviation"], i["athlete"]["displayName"], stt, "[E]" if prov else "[C]", det.get("type", "n/a"), i.get("date", "n/a"), det.get("returnDate", "n/a")))
    if not any_:
        W("- None listed by ESPN at snapshot.")
    m = r["hfa"] + r["sh"][hid] - r["sh"][aid]
    sd = math.sqrt(r["pv"][hid] + r["pv"][aid])
    tot = r["L"] + r["dsh"][hid] + r["dsh"][aid]
    W("\n**Opponent-adjusted form [I]** (games started before 2026-12-17T23:00Z)\n")
    for tid, ab in ((hid, hab), (aid, aab)):
        hg = [(v[3] - v[4]) for v in G[lg].values() if v[1] == tid]
        ag = [(v[4] - v[3]) for v in G[lg].values() if v[2] == tid]
        W("- %s: %d GP; raw rating %+.2f, shrunk %+.2f (posterior SD %.2f); mean margin at home %+.2f (%d GP), away %+.2f (%d GP), splits unshrunk and not opponent-adjusted." % (ab, r["cnt"][tid], r["raw"][tid], r["sh"][tid], math.sqrt(r["pv"][tid]), sum(hg) / max(1, len(hg)), len(hg), sum(ag) / max(1, len(ag)), len(ag)))
    W("- Expected margin (home minus away) %+.2f; rating-difference SD %.2f; expected total %.2f." % (m, sd, tot))
    key = []
    if lg == "nhl":
        for nm, ab in ((hn, hab), (an, aab)):
            df = DF.get(nm.replace(".", ""))
            if not df or (df["strength"] or "").lower() != "confirmed":
                key.append("%s starting goalie (%s)" % (ab, (df or {}).get("strength") or "no status posted"))
    key += ["status of " + x for x in unk]
    if b2b:
        key.append("fatigue and rotation management for %s on a back-to-back (not modelled)" % ", ".join(b2b))
    if not key:
        key = ["game-day lineup and ordinary variance (no specific unresolved item in the sources)"]
    W("\n**Scenarios [I]**. Key unknown: %s.\n" % "; ".join(key))
    sc = (("base", m, "shrunk ratings as measured"), ("favorable (home)", m + sd, "margin +1 rating SD"), ("adverse (home)", m - sd, "margin -1 rating SD"))
    if lg == "nhl":
        W("| scenario | assumption | exp. margin | lambda home / away | home full-win p | away full-win p | reg. tie | home -1.5 | away -1.5 | over 5.5 | over 6.5 |")
        W("|---|---|---|---|---|---|---|---|---|---|---|")
        for nm_, mm, ass in sc:
            p = nhl_probs(mm, tot)
            W("| %s | %s | %+.2f | %.2f / %.2f | %.3f | %.3f | %.3f | %.3f | %.3f | %.3f | %.3f |" % (nm_, ass, mm, p["lh"], p["la"], p["ml_h"], 1 - p["ml_h"], p["tie"], p["hm15"], p["ap15"], p["o55"], p["o65"]))
    else:
        W("| scenario | assumption | exp. margin | home full-win p | away full-win p | exp. total |")
        W("|---|---|---|---|---|---|")
        for nm_, mm, ass in sc:
            ph = Phi(mm / r["sig"])
            W("| %s | %s | %+.1f | %.3f | %.3f | %.1f |" % (nm_, ass, mm, ph, 1 - ph, tot))
    W("\n**Uncertainty and unanswered**: unresolved at snapshot: %s. The model ignores individual absences, goalie identity, fatigue and travel; totals are not opponent-adjusted; prices, availability and settlement rules belong to later stages.\n" % "; ".join(key))

W("## Agent\n")
W("- **Role**: Stage 1 of 3, statistics specialist (pre-odds). No verdict, no value rating, no odds read.")
W("- **Model**: Claude Fable 5.2 (`claude-fable-5-2`), one agent. No other agent or sub-agent ran for this file.")
W("- **Snapshot**: %s UTC. Report generated by `tools/build_stats.py` from that snapshot." % FETCH)
W("- **Gaps**:")
base = [
    "NBA pace and offensive/defensive ratings are box-score estimates computed here, not official NBA.com figures (stats.nba.com was not queried).",
    "Opponent adjustment covers final margins only; totals, special teams, 5v5 xG and GSAx are season aggregates and are not opponent-adjusted.",
    "Individual player or goalie impact is not converted into probability (no sourced weight); scenario bands reflect rating uncertainty only.",
    "Home/away split margins are small samples, shown unshrunk for context; only the league-wide home edge enters the probabilities.",
    "Injury lists are ESPN's; no club-official confirmation and no official NBA injury report were fetched within the time budget.",
    "Line combinations, travel distance and time zones were not researched. NBA starting lineups were not checked.",
    "Sources were fetched once, shortly before the first starts; later lineup news is not reflected.",
    "api-web.nhle.com standings responded as an official-league fallback but were not needed and are not used as evidence.",
]
for x in base + gaps:
    W("  - " + x)
txt = "\n".join(out) + "\n"
for o in OUTS:
    open(o, "w").write(txt)
print(len(txt), "bytes;", len(gaps), "event gaps")
