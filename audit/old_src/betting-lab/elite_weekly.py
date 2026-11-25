"""Research (Bayo, 13 Nov 2026): 10 elite clubs v small teams, Over 2.5 every week, accumulated and compounded from NGN 10,000.
A) Bayo's famous list (Barcelona, Bayern, Real Madrid, Man City, PSG + 5 more big names) - chosen with hindsight.
B) Walk-forward: each season the 10 clubs with the highest Over 2.5 rate v small teams in the 3 previous seasons.
Average bookmaker odds (like SportyBet). SportyBet bonus: 3 legs 2%, 12 legs 8.9% verified; between = straight-line estimate.
Paper research only. Usage: python3 elite_weekly.py"""
import numpy as np, pandas as pd
T = pd.read_pickle('/tmp/team_long.pkl')
T = T[(T.cls == 'v small') & T.p_over.notna() & (T.season >= 2012)].copy()
T['over'] = (T.gf + T.ga) > 2.5
T['oo'] = np.where(T.over, T.r_over + 1, np.nan)
FAMOUS = ['Barcelona', 'Bayern Munich', 'Real Madrid', 'Man City', 'Paris SG', 'Liverpool', 'Inter', 'Ajax', 'PSV Eindhoven', 'Dortmund']

def bonus(n):
    return 0.0 if n < 3 else 0.02 + (0.089 - 0.02) * (n - 3) / 9

def pick_walkforward():
    out = []
    for S in range(2015, int(T.season.max()) + 1):
        past = T[(T.season < S) & (T.season >= S - 3)]
        rate = past.groupby('team').over.agg(['mean', 'size'])
        top = rate[rate['size'] >= 30].sort_values('mean', ascending=False).head(10).index
        out.append(T[(T.season == S) & T.team.isin(top)])
    return pd.concat(out)

def run(L, name):
    L = L[L.season >= 2015].sort_values('date').copy()
    L['wk'] = L.date.dt.to_period('W')
    # odds for every leg (win or lose): recover from r_over
    print(f'\n=== {name} ===')
    print(f'legs {len(L):,} | Over 2.5 landed {L.over.mean():.1%} v priced {L.p_over.mean():.1%} | single ROI {L.r_over.mean():+.2%}'
          f' | 2015-20 {L.r_over[L.season < 2020].mean():+.2%} | 2020-26 {L.r_over[L.season >= 2020].mean():+.2%}')
    for pct_s, pct_a in ((0.02, 0.02), (0.05, 0.05), (0.10, 0.10)):
        bank_s = bank_a = 10000.0; hits = weeks = 0; legs_n = []
        for wk, g in L.groupby('wk'):
            n = len(g); legs_n.append(n)
            # singles: each leg pct_s of bank
            stake = min(bank_s * pct_s, bank_s / n)
            bank_s += float((stake * g.r_over).sum())
            # one weekly accumulator of all legs that week
            odds = float(np.prod(g.r_over[g.over] + 1)) if g.over.all() else 0
            st = bank_a * pct_a
            if g.over.all():
                bank_a += st * (odds * (1 + bonus(n)) - 1); hits += 1
            else:
                bank_a -= st
            weeks += 1
        print(f'  stake {pct_s:.0%}: singles NGN 10,000 -> {bank_s:,.0f} | weekly acca NGN 10,000 -> {bank_a:,.0f} (acca landed {hits}/{weeks} weeks, avg {np.mean(legs_n):.1f} legs)')
    per = L.groupby('team').agg(legs=('over', 'size'), landed=('over', 'mean'), priced=('p_over', 'mean'), roi=('r_over', 'mean'))
    return per

per = run(T[T.team.isin(FAMOUS)], "A) Bayo's 10 famous clubs (hindsight list)")
print(per.sort_values('roi', ascending=False).round(3).to_string())
run(pick_walkforward(), 'B) Walk-forward: top-10 Over 2.5 clubs from the 3 previous seasons')
