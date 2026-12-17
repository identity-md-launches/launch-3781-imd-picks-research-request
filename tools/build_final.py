#!/usr/bin/env python3
"""Stage 3 final reviewer. Usage: build_final.py <espn_raw_dir> <fetchedAtISO> <createdAtISO>
Reads reports/specialist-stats.md, reports/specialist-markets.md and one ESPN summary snapshot per event
(raw_dir/n<id>.json, b<id>.json); writes artifacts/report.md and artifacts/report.json. Stdlib only."""
import json, math, re, sys, os
RAW, FETCH, CREATED = sys.argv[1], sys.argv[2], sys.argv[3]
MODEL = "claude-fable-5-2"
EV = [  # n, league, espn id, stage-2 primary, stage-2 runner-up, key evidence, limitation
 (1,'A','401892946','STL +1.5','BOS ML',"BOS is 12-8-0 at home, STL 5-8-2 on the road, and both starters were confirmed (Swayman, Hofer).","Robert Thomas (STL) was still day-to-day on ESPN at 23:22Z and the model ignores goalie identity."),
 (2,'A','401892947','TB ML','CGY +1.5',"TB holds 55% of 5v5 expected goals against CGY's 46%, and CGY scores 2.51 per game.","TB starts backup Hildeby with Vasilevskiy out and Kucherov day-to-day; the model prices neither."),
 (3,'A','401892948','NJ ML','TOR +1.5',"NJ is 25-9-0 (14-4-0 home) with 54% of 5v5 expected goals against TOR's 47%.","Neither starting goalie was confirmed at the Stage 1 snapshot."),
 (4,'A','401892949','LA +1.5','PIT ML',"The adjusted gap is 0.13 goals between a 14-18-2 PIT and a 13-16-2 LA, so one-goal results dominate.","LA's starter (Kuemper) was only 'Likely' and LA kills 71.9% of penalties."),
 (5,'A','401892950','WSH ML','DET +1.5',"WSH is 18-13-0 and scores 3.71 per game against DET's 2.52; adjusted margin +0.92.","WSH's starter was only 'Likely' and DET starts Postava with Gibson day-to-day."),
 (6,'A','401892951','SEA +1.5','SEA ML',"The season model rates this a pick'em (+0.02) while DraftKings prices CBJ near -192.","SEA's starter was unknown; a gap this wide usually means the model is missing information."),
 (7,'A','401892952','DAL +1.5','Over 5.5',"EDM (24-8-4) and DAL (20-10-2) are closely rated (+0.29) and both starters were confirmed (Levi, DeSmith).","Totals are not opponent-adjusted and goalie identity is not modelled."),
 (8,'A','401892953','CAR ML','UTA +1.5',"CAR is 26-4-3 (13-2-1 road) with an adjusted 1.17-goal edge.","Both starters were only 'Likely' and UTA is 9-3-3 at home."),
 (9,'B','401910130','POR ML','Under 227.5',"POR's adjusted rating is +2.87 against IND's -0.29, and IND is on a back-to-back without Haliburton.","POR is without Lillard and Holiday; the model ignores absences and fatigue."),
 (10,'B','401910131','DAL +7.5','Over 223.5',"DraftKings has PHI -7.5 with DAL on a back-to-back and Irving and Washington listed out.","The season model still counts both absent DAL regulars, so its DAL lean is stale."),
 (11,'B','401910132','ATL +5.5','Under 234.5',"The model has a pick'em (+0.14 DEN) and 229.2 points; DraftKings has DEN -4.5 and 234.5.","ATL is without Jalen Johnson and McCollum, DEN lists three rotation players out, and the NBA totals model is exploratory."),
]
SPORT = {'A':('hockey','hockey/nhl','NHL','n'),'B':('basketball','basketball/nba','NBA','b')}
RULES = {'A':"https://sportsbook.draftkings.com/es/help/sport-rules/hockey",'B':"https://sportsbook.draftkings.com/help/sport-rules/basketball?intendedSiteExp=US-TX-SA"}
OT = {'A':"Full game including overtime and shootout; a shootout winner is credited one goal (moneyline, puck line, total). Per the DraftKings hockey rules cited by Stage 2, not re-fetched here.",
      'B':"Full game including overtime (winner, spread, total). Per the DraftKings basketball rules cited by Stage 2, not re-fetched here."}
phi = lambda x: 0.5*(1+math.erf(x/math.sqrt(2)))
dec = lambda a: round(1+a/100,4) if a>0 else round(1+100/abs(a),4)
us = lambda a: ('+' if a>0 else '')+str(int(a))
stats = open('reports/specialist-stats.md').read(); mk = open('reports/specialist-markets.md').read()
def section(txt,n):
    m = re.search(r'^## %d\. .*?(?=^## )'%n, txt, re.S|re.M); return m.group(0)
def scen(n):
    rows=[]
    for l in section(stats,n).splitlines():
        if re.match(r'\| (base|favorable|adverse)',l): rows.append([c.strip() for c in l.strip('|').split('|')])
    return rows
def b_rows(n):
    out={}
    for l in section(mk,n).splitlines():
        m=re.match(r'\| B DK \| (\w[\w ]*) \| (.+?) \| [\d.]+% \| ([+-]\d+) / .*? \| (.+?) \| [\d.]+% \| ([+-]\d+) /',l)
        if m: out[m.group(1)]=(m.group(2),int(m.group(3)),m.group(4),int(m.group(5)))
    return out
reports=[]; md=[]; ranking=[]; disag_all=[]
for n,lg,eid,s2p,s2r,evid,limit in EV:
    sport,path,league,pre = SPORT[lg]
    url = "https://site.api.espn.com/apis/site/v2/sports/%s/summary?event=%s"%(path,eid)
    d = json.load(open(os.path.join(RAW,pre+eid+'.json'))); comp = d['header']['competitions'][0]
    status = comp['status']['type']['name']; start = comp['date']
    T = {t['homeAway']:t for t in comp['competitors']}
    H,A = T['home']['team']['abbreviation'], T['away']['team']['abbreviation']
    Hn,An = T['home']['team']['displayName'], T['away']['team']['displayName']
    pc = d['pickcenter'][0]; assert pc['provider']['name']=='DraftKings'
    hs = float(pc['spread']); L = float(pc['overUnder'])
    assert hs%1==0.5 and L%1==0.5
    px = {'mlH':pc['homeTeamOdds']['moneyLine'],'mlA':pc['awayTeamOdds']['moneyLine'],'spH':pc['homeTeamOdds']['spreadOdds'],
          'spA':pc['awayTeamOdds']['spreadOdds'],'ov':pc['overOdds'],'un':pc['underOdds']}
    sc = scen(n); assert len(sc)==3
    def model(row):
        if lg=='A':
            hp=float(row[4]); h15=float(row[7]); a15=float(row[8]); o={5.5:float(row[9]),6.5:float(row[10])}[L]
            sp = h15 if hs<0 else 1-a15
        else:
            m=float(row[2]); hp=float(row[3]); tot=float(sc[0][5]); sp=phi((m+hs)/14.05); o=1-phi((L-tot)/18.57)
        return {'ml':hp,'sp':sp,'tot':o}
    ms=[model(r) for r in sc]
    fmt=lambda v: ('%+.1f'%v)
    spec = [('ml','moneyline','Winner (moneyline)',None,None,'mlH','mlA',H+' ML',A+' ML'),
            ('sp','handicap','Puck line' if lg=='A' else 'Point spread',abs(hs),'goals' if lg=='A' else 'points','spH','spA',H+' '+fmt(hs),A+' '+fmt(-hs)),
            ('tot','total','Total goals' if lg=='A' else 'Total points',L,'goals' if lg=='A' else 'points','ov','un','Over %s'%L,'Under %s'%L)]
    markets=[]; cands=[]
    for key,kind,label,line,unit,k1,k2,l1,l2 in spec:
        d1,d2=dec(px[k1]),dec(px[k2]); mkt=(1/d1)/((1/d1)+(1/d2))
        vals=[m[key] for m in ms]+[mkt]; base=ms[0][key]
        p1=round((base+mkt)/2,4); lo1,hi1=round(min(vals),4),round(max(vals),4)
        gap=abs(base-mkt)
        conf='LOW' if gap>0.08 else 'MODERATE'
        outs=[]
        for i,(lab,p,lo,hi,dd,a,b_,m_) in enumerate([(l1,p1,lo1,hi1,d1,px[k1],base,mkt),(l2,round(1-p1,4),round(1-hi1,4),round(1-lo1,4),d2,px[k2],1-base,1-mkt)]):
            oid='%s-%d'%(key,i+1)
            why="%s: season model %.3f, DraftKings margin-free %.3f (quoted %s); reviewer midpoint %.3f, worst scenario %.3f."%(lab,b_,m_,us(a),p,lo)
            o={'id':oid,'label':lab,'p':p,'interval':[lo,hi],'why':why,
               'price':{'decimal':dd,'book':'DraftKings (as syndicated in ESPN pickcenter)','observedAt':FETCH,'url':url},
               'breakEven':round(1/dd,4),'ev':round(p*dd-1,4)}
            outs.append(o); cands.append({'mid':key,'kind':kind,'mlabel':label,'line':line,'unit':unit,'o':o,'lb':lo,'cev':round(lo*dd-1,4),'conf':conf,'gap':gap,'model':b_,'mkt':m_,'us':a})
        ml=max(outs,key=lambda o:o['p'])['id']; posev=[o for o in outs if o['ev']>0]
        markets.append({'id':key,'kind':kind,'label':label,'line':line,'unit':unit,'period':'full game incl. OT'+('/SO' if lg=='A' else ''),
          'settlement':'win/lose; half-point line, no push' if line else 'win/lose; outright winner incl. OT'+('/SO' if lg=='A' else ''),
          'outcomes':outs,'mostLikely':ml,'bestValue':None,'confidence':conf,
          'evidenceQuality':'weak: season-aggregate model without injury/goalie adjustment; price syndicated, not confirmed on the book' if conf=='LOW' else 'moderate: model and same-book price agree within 8 points; price syndicated, not confirmed on the book',
          'verdict':'probability-only',
          'supporting':[evid,"Model base %.3f vs margin-free %.3f for %s."%(base,mkt,l1)],
          'opposing':[limit]+(["Reviewer-p EV is positive for %s only because the model disagrees with the market; conservative EV is negative."%', '.join(o['label'] for o in posev)] if posev else []),
          'risks':[limit,"Quote is ESPN's syndicated DraftKings line with no per-quote timestamp; executable price not observed."]})
    cands.sort(key=lambda c:(-c['lb'],c['gap']))
    P=cands[0]; R=[c for c in cands if c['mid']!=P['mid']][0]
    margin=P['lb']-R['lb']; fragile=margin<0.02
    pconf='LOW' if (fragile or P['conf']=='LOW') else 'MODERATE'
    for m in markets:
        if m['id']==P['mid'] and fragile: m['confidence']='LOW'
    b=b_rows(n); dis=[]
    if P['o']['label']!=s2p: dis.append("Stage 2 primary was %s; reviewer ranks %s first on worst-scenario probability."%(s2p,P['o']['label']))
    else: dis.append("Primary matches Stage 2 (%s)."%s2p)
    if R['o']['label']!=s2r: dis.append("Stage 2 runner-up was %s; reviewer runner-up is %s."%(s2r,R['o']['label']))
    w=b.get('Winner')
    if w:
        bm={w[0].split()[0]:w[1],w[2].split()[0]:w[3]}
        if bm.get(H)!=px['mlH'] or bm.get(A)!=px['mlA']:
            dis.append("Stage 2's 22:42Z DK moneyline %s %s / %s %s differs from the 23:22Z ESPN DK quote %s / %s."%(A,us(bm.get(A,0)),H,us(bm.get(H,0)),us(px['mlA']),us(px['mlH'])))
    h=b.get('Spread') or b.get('Puck line')
    if h and not any(x.endswith(fmt(hs)) or x.endswith(fmt(-hs)) for x in (h[0],h[2])):
        dis.append("Stage 2's 22:42Z DK handicap row (%s / %s) is at a different line than the 23:22Z ESPN DK quote (%s %s)."%(h[0],h[2],H,fmt(hs)))
    dis.append("Stage 2 used the Stage 1 model probability unblended; reviewer p is the midpoint of model and margin-free DraftKings probability, so p and EV differ.")
    disag_all.append((n,dis))
    flip="%s overtakes if %s loses %.1f points of worst-scenario probability (%.3f vs %.3f). Live trigger: %s"%(R['o']['label'],P['o']['label'],margin*100,P['lb'],R['lb'],limit)
    against="Against %s: its worst scenario is %.3f, and DraftKings' margin-free probability is %.3f against a model %.3f. At %s the break-even is %.3f, so conservative EV is %+.1f%%. %s"%(P['o']['label'],P['lb'],P['mkt'],P['model'],us(P['us']),P['o']['breakEven'],P['cev']*100,limit)
    inj=[]
    for t in d.get('injuries',[]):
        for i in t.get('injuries',[]):
            if i.get('status')=='Day-To-Day': inj.append("%s %s day-to-day (ESPN, updated %s)"%(t['team']['abbreviation'],i['athlete']['displayName'],i.get('date')))
    decisive="ESPN status %s at %s%s."%(status,FETCH,('; '+'; '.join(inj)) if inj else '; no day-to-day players listed')
    extra=('team totals','player goals/assists/points/shots') if lg=='A' else ('player points','player rebounds/assists')
    board="https://sportsbook.draftkings.com/leagues/%s"%path
    cov=[{'market':m['label']+(' %s'%m['line'] if m['line'] else ''),'status':'analysed','reason':'complete two-sided DraftKings pair read from ESPN pickcenter and a model probability','url':url} for m in markets]
    cov+=[{'market':x,'status':'unavailable','reason':'no price observed and no model in either specialist file','url':board} for x in extra]
    if lg=='A': cov.append({'market':'both teams to score','status':'excluded','reason':'excluded by the brief','url':board})
    pwhy="Highest worst-scenario full-win probability of the six priced outcomes (%.3f; best other market %.3f). %s"%(P['lb'],R['lb'],evid)
    mt=re.search(r'expected total ([\d.]+)',section(stats,n)).group(1)
    if P['mid']=='tot': pwhy+=" Stage 1 expects %s %s against a line of %s; this is close to a coin flip."%(mt,P['unit'],L)
    same=R['o']['label'].split()[0]==P['o']['label'].split()[0]
    rwhy="Best worst-scenario probability in a different market (%.3f). %s"%(R['lb'],"It backs the same side as the primary, so the two are strongly correlated." if same else "It is a separate forecast, though the same game state drives both.")
    risk='HIGH' if pconf=='LOW' else 'MODERATE'
    rep={'schema':'imd-picks.report/5','reportId':'imd-picks-20261218-%02d-%s'%(n,eid),'modelVersion':MODEL,'createdAt':CREATED,
      'event':{'id':'%s:espn:%s'%(sport,eid),'sport':sport,'name':'%s at %s'%(An,Hn),'start':start,
               'participants':[{'id':'%s:espn:team:%s'%(sport,T['away']['team']['id']),'name':An},{'id':'%s:espn:team:%s'%(sport,T['home']['team']['id']),'name':Hn}]},
      'markets':markets,'coverage':cov,
      'primary':{'marketId':P['mid'],'outcomeId':P['o']['id'],'tier':'forecast-only','why':pwhy},
      'alternatives':[{'rank':2,'marketId':R['mid'],'outcomeId':R['o']['id'],'tier':'forecast-only','why':rwhy}],
      'eventVerdict':'FORECAST ONLY','overallRisk':risk,
      'sources':[{'url':url,'fetchedAt':FETCH,'kind':'event status, injuries and syndicated DraftKings odds (Stage 3 fetch)'},
                 {'url':url,'fetchedAt':'2026-12-17T23:12:39Z','kind':'event facts behind the Stage 1 model (time as recorded by Stage 1)'}],
      'agents':[{'role':'stage 1 statistics specialist','model':'claude-fable-5-2','participated':True,'summary':'Built opponent-adjusted ratings and scenario probabilities from ESPN, MoneyPuck and Daily Faceoff at 23:12:39Z; read no odds.'},
                {'role':'stage 2 markets specialist','model':'OpenAI Codex (GPT-6), as self-reported in its file','participated':True,'summary':'Paired DraftKings and FanDuel quotes from two public feeds, computed hypothetical EV and kept every game FORECAST ONLY.'},
                {'role':'stage 3 final intelligence reviewer','model':MODEL,'participated':True,'summary':'Re-read ESPN at %s, removed the margin from same-book DraftKings pairs, ranked outcomes by worst-scenario probability and rated value; no bet qualified.'%FETCH}],
      'timing':'pre-event','disclaimer':'Forecast, not advice. Probabilities are estimates; no outcome or profit is guaranteed. Prices may have moved or be unavailable in your jurisdiction.'}
    reports.append(rep); ranking.append((P['lb'],n,An,Hn,P,pconf,risk))
    pct=lambda x:'%.1f'%(x*100)
    so='/SO' if lg=='A' else ''
    md.append("## %d. %s at %s\n\n[ESPN %s](%s) · %s · %s\n"%(n,An,Hn,eid,url,start,league))
    md.append("**Primary prediction**: BEST PICK #1: %s, %s, line %s, full game incl. OT%s. %s %s\n"%(P['mlabel'],P['o']['label'],P['line'] if P['line'] else 'none',so,evid,limit))
    md.append("**Alternative**: #2 %s (%s, line %s, full game incl. OT%s), p %.3f [%.3f, %.3f]. %s Flip: %s\n"%(R['o']['label'],R['mlabel'],R['line'] if R['line'] else 'none',so,R['o']['p'],R['o']['interval'][0],R['o']['interval'][1],rwhy,flip))
    md.append("**Tier**: FORECAST ONLY (EV %+.1f%% at reviewer p, %+.1f%% at the worst scenario; price not confirmed on the book).\n"%(P['o']['ev']*100,P['cev']*100))
    md.append("**Probability**: %.3f, interval [%.3f, %.3f]. Inference: midpoint of model %.3f and margin-free DraftKings %.3f.\n"%(P['o']['p'],P['o']['interval'][0],P['o']['interval'][1],P['model'],P['mkt']))
    md.append("**Confidence**: %s%s.\n"%(pconf,' (lowered: #1 and #2 are within 2 points on the ranking measure)' if fragile and P['conf']!='LOW' else ''))
    md.append("**Risks**: %s Loss probability at reviewer p is %.3f. Overall risk %s.\n"%(limit,1-P['o']['p'],risk))
    md.append("**Why**: %s\n"%pwhy)
    md.append("**Counter-evidence**: %s\n"%against)
    md.append("**Disagreements**: "+' '.join(dis)+"\n")
    md.append("**Decisive fact check**: %s %s\n"%(decisive,"Starting goalies were not re-checked after Stage 1." if lg=='A' else "Starting line-ups were not checked."))
    md.append("**OT rules**: %s [Rules](%s)\n"%(OT[lg],RULES[lg]))
    md.append("**Markets checked**: "+'; '.join("%s: %s, %s, %s"%(c['market'],c['status'],c['reason'],c['url']) for c in cov)+"\n")
    md.append("| Market | Selection | Period | Line | Unit | Settlement | Settle split | Swarm % | Book | Decimal | Observed UTC | Source | Confidence | Evidence | Verdict | Why |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for m in markets:
        for o in m['outcomes']:
            md.append("| %s | %s | Full game incl. OT%s | %s | %s | win/lose | none (no push) | %s | DraftKings via ESPN | %.4f | %s | [ESPN](%s) | %s | model + syndicated quote | FORECAST ONLY | break-even %s%%, EV %+.1f%% at reviewer p, worst-scenario p %s%% |"%(
              m['label'],o['label'],so,m['line'] if m['line'] else '-',m['unit'] or '-',pct(o['p']),o['price']['decimal'],FETCH,url,m['confidence'],pct(o['breakEven']),o['ev']*100,pct(o['interval'][0])))
    md.append("\n**Sources**: [ESPN summary, fetched %s](%s); [Stage 1 statistics](../reports/specialist-stats.md) (snapshot 2026-12-17T23:12:39Z); [Stage 2 markets](../reports/specialist-markets.md) (quotes from 22:42Z and earlier, not re-fetched); [DraftKings rules](%s) (cited by Stage 2, not re-fetched).\n"%(FETCH,url,RULES[lg]))
    md.append("**Verdict**: FORECAST ONLY\n")
ranking.sort(key=lambda r:-r[0])
head=["# IMD PICKS · Final review · 11 events starting 2026-12-18 UTC\n",
"Stage 3 of 3, final reviewer (%s). Created %s. **Every event is FORECAST ONLY; no bet qualified.**\n"%(MODEL,CREATED),
"## How to read this\n",
"- **Fact**: records, injuries, goalie status and scenario tables come from the [Stage 1 file](../reports/specialist-stats.md) (snapshot 2026-12-17T23:12:39Z). Prices are the DraftKings moneyline, handicap and total shown in ESPN's summary feed, fetched once at %s. The feed carries no per-quote timestamp, so the fetch time is the observation time.\n- **Inference**: reviewer probability is the midpoint of the Stage 1 base model and the margin-free DraftKings probability (each two-way pair normalised to 1). The interval spans the three Stage 1 scenarios and the market figure. NBA spread and total probabilities reuse Stage 2's Normal approximations (SD 14.05 and 18.57).\n- **Ranking rule**: the primary is the outcome with the highest worst-scenario full-win probability among the six priced outcomes; ties go to the smaller model/market gap. The alternative is the best outcome in a different market.\n- **Value rule**: EV = p × decimal − 1. A bet needs positive EV at the worst-scenario probability and a price confirmed on the book. The worst scenario is never above the margin-free price, so conservative EV is negative for every outcome, and no price was confirmed on DraftKings itself.\n- **Unanswered**: executable prices and availability in the reader's jurisdiction were not observed; FanDuel was not re-checked; goalies and line-ups were not re-checked after 23:12Z; team totals and player markets were not researched.\n- All calculated lines are half-point, so no push or half-settlement applies.\n"%FETCH]
tail=["## Summary\n","Ranked by worst-scenario probability of the primary, strongest first:\n"]
for i,(lb,n,An,Hn,P,pc_,risk) in enumerate(ranking,1):
    tail.append("%d. Event %d, %s at %s: %s, p %.3f, worst scenario %.3f, confidence %s, risk %s, FORECAST ONLY."%(i,n,An,Hn,P['o']['label'],P['o']['p'],lb,pc_,risk))
tail.append("\n**Overall risk**: HIGH. The model behind every probability ignores goalie identity, absences and fatigue, and no price was confirmed on the book.\n")
tail.append("**Warnings**: Events 6, 10 and 11 show the widest model/market gaps; Stage 2's large hypothetical EVs there come from a stale model, not from value. A positive EV at reviewer p on any row is not a value rating. Most games started within 40 minutes of the price read, so quotes may already have moved. Nothing here guarantees an outcome or a profit.\n")
tail.append("## Parlay\n\nNone offered. No leg has positive conservative EV, so combining legs only compounds the margin. Legs from different games are close to independent, but a moneyline and a handicap in the same game are strongly correlated. Uncertainty is high for every leg, and quotes taken from different books cannot be combined into one executable ticket.\n")
os.makedirs('artifacts',exist_ok=True)
open('artifacts/report.md','w').write('\n'.join(head+md+tail))
json.dump({'schema':'imd-picks.report/5','briefVersion':'imd-picks-brief/8.4.0','reports':reports},open('artifacts/report.json','w'),indent=1)
print('ok',len(reports))
