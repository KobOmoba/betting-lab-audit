"""GOALS bot: rate every team on its last 30 games, pick today's/tomorrow's Over 0.5/1.5/2.5,
settle old paper picks and write reports/YYYY-MM-DD-goals.md. Paper money only.
Usage: python3 goals_bot.py [--no-download] [--send]"""
import os, sys
import pandas as pd
import common as C

LINES = [0.5, 1.5, 2.5]   # 4.5 removed 24 Nov: added 22 Nov by mistake, it made the bot pick "Over 4.5" (30-35% hit rate)
N_GAMES, MIN_GAMES, TOP = 30, 15, 10


def team_table(d):
    d = d.assign(T=d.FTHG + d.FTAG)
    h = d.rename(columns={'HomeTeam': 'Team', 'FTHG': 'G', 'FTAG': 'GA'}).assign(home=True)
    a = d.rename(columns={'AwayTeam': 'Team', 'FTAG': 'G', 'FTHG': 'GA'}).assign(home=False)
    r = pd.concat([h, a])[['Div', 'Team', 'Date', 'G', 'GA', 'T', 'home']].sort_values('Date')
    r = r.groupby('Team').tail(N_GAMES)
    rows = []
    for t, g in r.groupby('Team'):
        if len(g) < MIN_GAMES: continue
        x = dict(Team=t, Div=g.Div.mode().iloc[-1], n=len(g), gpg=g['T'].mean(), scored=(g.G > 0).mean(), two=(g.G > 1).mean(), win=(g.G > g.GA).mean(), loss=(g.G < g.GA).mean(),
                 gpg_h=g[g.home]['T'].mean(), gpg_a=g[~g.home]['T'].mean(),
                 o25_h=(g[g.home]['T'] > 2.5).mean(), o25_a=(g[~g.home]['T'] > 2.5).mean())
        for L in LINES: x[f'o{L}'] = (g['T'] > L).mean()
        x['st15'] = C.streak(g['T'] > 1.5); x['st25'] = C.streak(g['T'] > 2.5)
        rows.append(x)
    return pd.DataFrame(rows).set_index('Team')


def migrate_legacy(led):
    p = os.path.join(C.HERE, 'paper', 'picks_2026-11-01.csv')
    if len(led) or not os.path.exists(p): return led
    o = pd.read_csv(p)
    hs = o.match.str.split(' v ', expand=True)
    aid = '2026-11-01-slip1'
    legs = pd.DataFrame(dict(date=o.date.astype(str), div=o['div'], match=o.match, home=hs[0], away=hs[1],
                             market='Over 1.5', line=1.5, side='match', hit_rate=o.p_o15, stake=1000,
                             odds=o.sporty_o15, odds_source='sportybet', ref_odds='', result='', pnl='', acca_id=aid))
    acca = pd.DataFrame([dict(date='2026-11-01', div='ACCA', match=f'ACCA {len(o)} legs', market='Over 1.5',
                              stake=1000, odds='', acca_id=aid, hit_rate=round(o.p_o15.prod(), 3))])
    return pd.concat([legs, acca], ignore_index=True).reindex(columns=C.COLS)


def main():
    if '--no-download' not in sys.argv: C.download(intl=True)
    d = C.load_results(intl=True)
    s = team_table(d)
    s.round(3).sort_values('o1.5', ascending=False).to_csv(os.path.join(C.HERE, 'team_ratings_goals.csv'))

    # --- settle ---
    led = migrate_legacy(C.load_ledger('goals'))
    led = C.fill_odds(led, {**C.manual_odds(), **C.sportybet_odds()})
    res = d.assign(T=d.FTHG + d.FTAG)

    def outcome(r):
        pd_ = pd.Timestamp(r.date)
        m = res[(res.HomeTeam == r.home) & (res.AwayTeam == r.away) & ((res.Date - pd_).abs() <= pd.Timedelta(days=2))]
        return None if m.empty else bool(m['T'].iloc[-1] > float(r.line))
    led = C.settle(led, outcome)

    # --- picks ---
    fx = C.load_fixtures(intl=True)
    cand = []
    for _, f in fx.iterrows():
        h, a = f.HomeTeam, f.AwayTeam
        if h not in s.index or a not in s.index: continue
        for L in LINES:
            ref = f.get('Avg>2.5') if L == 2.5 else None
            cand.append(dict(date=str(f.Date.date()), div=f['Div'], match=f'{h} v {a}', home=h, away=a,
                             market=f'Over {L}', line=L, side='match', stake=C.STAKE, odds='', odds_source='',
                             hit_rate=round((s.at[h, f'o{L}'] + s.at[a, f'o{L}']) / 2, 3),
                             ref_odds=ref if pd.notna(ref) else '', gpg=(s.gpg[h] + s.gpg[a]) / 2))
    cand = pd.DataFrame(cand)
    picks = pd.DataFrame()
    if len(cand):
        picks = (cand.sort_values(['hit_rate', 'gpg'], ascending=False).groupby('market').head(TOP)
                 .drop(columns='gpg'))
        led = C.add_picks('goals', led, picks)
    led = C.fill_odds(led, {**C.manual_odds(), **C.sportybet_odds()})
    led.to_csv(C.ledger_path('goals'), index=False)

    # --- report ---
    L = [f'# ⚽ Goals report {C.TODAY}', '', '_Paper money only. Hit-rate = share of last 30 games that went over the line._', '']
    L += ['## 💰 Paper P&L (all time)', ''] + C.pnl_lines(led) + ['']
    L += [f'## 🎯 Picks for {C.TODAY} + tomorrow', '']
    if picks.empty:
        L += ['No fixtures found for today/tomorrow in the data.', '']
    for mk, g in picks.groupby('market') if len(picks) else []:
        L += [f'**{mk}** (₦1,000 each + 1 acca)', '', '| Match | Hit% | Honesty |', '|---|---|---|']
        for _, r in g.iterrows():
            r2 = led[(led.date == r.date) & (led.match == r.match) & (led.market == mk)].iloc[0]
            L.append(f'| {r.match} | {r.hit_rate:.0%} | {C.honesty(r2)} |')
        L.append('')
    sl = led[(led['div'] != 'ACCA') & led.result.astype(str).isin(['W', 'L'])].tail(12)
    if len(sl):
        L += ['## ✅ Recently settled', '', '| Date | Match | Mkt | Res | P&L |', '|---|---|---|---|---|']
        for _, r in sl.iterrows():
            L.append(f"| {r.date[5:]} | {r.match} | {r.market} | {r.result} | {r.pnl if str(r.pnl) not in ('', 'nan') else 'odds?'} |")
        L.append('')
    L += ['## 🏆 Most consistent teams', '']
    for col, nm in (('o1.5', 'Over 1.5'), ('o2.5', 'Over 2.5')):
        L += [f'**{nm}**', '', '| Team | League | Hit% | Goals/g | Streak |', '|---|---|---|---|---|']
        for t, r in s.sort_values([col, 'gpg'], ascending=False).head(10).iterrows():
            L.append(f"| {t} | {r.Div} | {r[col]:.0%} | {r.gpg:.1f} | {int(r['st' + col[1] + col[3]]):+d} |")
        L.append('')
    L += ['## 📊 League averages', '', '| League | Goals/g | O1.5 | O2.5 | Top team (O2.5) |', '|---|---|---|---|---|']
    lg = s.groupby('Div').agg(gpg=('gpg', 'mean'), o15=('o1.5', 'mean'), o25=('o2.5', 'mean'))
    for dv, r in lg.sort_values('o25', ascending=False).iterrows():
        top = s[s.Div == dv].sort_values('o2.5', ascending=False).iloc[0]
        L.append(f'| {dv} | {r.gpg:.2f} | {r.o15:.0%} | {r.o25:.0%} | {top.name} {top["o2.5"]:.0%} |')
    L += ['', f'_Full team table (O0.5/1.5/2.5, scored %, home/away, streaks): `team_ratings_goals.csv` — {len(s)} teams._',
          '_Streak: +n = last n games over the line, -n = last n under._', '']
    os.makedirs(os.path.join(C.HERE, 'reports'), exist_ok=True)
    path = f'reports/{C.TODAY}-goals.md'
    open(os.path.join(C.HERE, path), 'w').write('\n'.join(L))

    v = C.pnl_summary(led)['Singles']
    top = picks[picks.market != 'Over 0.5'].head(6) if len(picks) else picks
    msg = [f'⚽ GOALS {C.TODAY}', f"Singles P&L: ₦{v['pnl']:+,} ({v['w']}W-{v['l']}L, {v['open']} open, {v['unk']} wins odds unknown)"]
    msg += [f'• {r.match} {r.market} {r.hit_rate:.0%}' for _, r in top.iterrows()]
    msg.append(f'Report: betting-lab/{path}')
    open(os.path.join(C.HERE, 'reports', 'latest_goals_tg.txt'), 'w').write('\n'.join(msg))
    print('\n'.join(msg))
    if '--send' in sys.argv: print(C.telegram('\n'.join(msg)))


if __name__ == '__main__':
    main()
