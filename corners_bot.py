"""CORNERS bot: corner hit-rates per team (last 30 games) from the HC/AC columns, picks for
today/tomorrow, settles old paper picks, writes reports/YYYY-MM-DD-corners.md. Paper money only.
Usage: python3 corners_bot.py [--no-download] [--send]"""
import os, sys
import pandas as pd
import common as C

MATCH_LINES = [7.5, 8.5, 9.5, 10.5]
TEAM_LINES = [3.5, 4.5, 5.5]
N_GAMES, MIN_GAMES, TOP = 30, 10, 10


def team_table(d):
    d = d.assign(MC=d.HC + d.AC)
    h = d.rename(columns={'HomeTeam': 'Team', 'HC': 'CW', 'AC': 'CA'}).assign(home=True)
    a = d.rename(columns={'AwayTeam': 'Team', 'AC': 'CW', 'HC': 'CA'}).assign(home=False)
    r = pd.concat([h, a])[['Div', 'Team', 'Date', 'CW', 'CA', 'MC', 'home']].sort_values('Date')
    r = r.groupby('Team').tail(N_GAMES)
    rows = []
    for t, g in r.groupby('Team'):
        if len(g) < MIN_GAMES: continue
        x = dict(Team=t, Div=g.Div.mode().iloc[-1], n=len(g), won=g.CW.mean(), conc=g.CA.mean(), match=g.MC.mean(),
                 won_h=g[g.home].CW.mean(), won_a=g[~g.home].CW.mean())
        for L in MATCH_LINES: x[f'm{L}'] = (g.MC > L).mean()
        for L in TEAM_LINES:
            x[f't{L}'] = (g.CW > L).mean(); x[f'c{L}'] = (g.CA > L).mean()
        x['st95'] = C.streak(g.MC > 9.5)
        rows.append(x)
    return pd.DataFrame(rows).set_index('Team')


def main():
    if '--no-download' not in sys.argv: C.download()
    allres = C.load_results()
    no_corners = sorted(set(allres.Div) - set(allres.dropna(subset=['HC', 'AC']).Div))
    d = allres.dropna(subset=['HC', 'AC'])
    d = d[d.Div.isin(set(d[d.Date >= pd.Timestamp('2026-07-01')].Div))]  # leagues still publishing corners
    s = team_table(d)
    s.round(3).sort_values('m9.5', ascending=False).to_csv(os.path.join(C.HERE, 'team_ratings_corners.csv'))

    # --- settle ---
    led = C.fill_odds(C.load_ledger('corners'), {**C.manual_odds(), **C.sportybet_odds()})

    def outcome(r):
        m = d[(d.HomeTeam == r.home) & (d.AwayTeam == r.away) & ((d.Date - pd.Timestamp(r.date)).abs() <= pd.Timedelta(days=2))]
        if m.empty: return None
        m = m.iloc[-1]
        v = m.HC + m.AC if r.side == 'match' else (m.HC if r.side == 'home' else m.AC)
        return bool(v > float(r.line))
    led = C.settle(led, outcome)

    # --- picks ---
    fx = C.load_fixtures()
    cand = []
    for _, f in fx.iterrows():
        h, a = f.HomeTeam, f.AwayTeam
        if h not in s.index or a not in s.index: continue
        base = dict(date=str(f.Date.date()), div=f['Div'], home=h, away=a, stake=C.STAKE, odds='', odds_source='', ref_odds='')
        for L in MATCH_LINES:
            cand.append({**base, 'match': f'{h} v {a}', 'market': f'Match corners Over {L}', 'line': L, 'side': 'match',
                         'hit_rate': round((s.at[h, f'm{L}'] + s.at[a, f'm{L}']) / 2, 3)})
        for L in TEAM_LINES:  # team's own corners won, blended with what the opponent concedes
            for side, t, o in (('home', h, a), ('away', a, h)):
                cand.append({**base, 'match': f'{h} v {a} ({t})', 'market': f'Team corners Over {L}', 'line': L,
                             'side': side, 'hit_rate': round((s.at[t, f't{L}'] + s.at[o, f'c{L}']) / 2, 3)})
    cand = pd.DataFrame(cand)
    picks = pd.DataFrame()
    if len(cand):
        picks = cand.sort_values('hit_rate', ascending=False).groupby('market').head(TOP)
        led = C.add_picks('corners', led, picks)
    led.to_csv(C.ledger_path('corners'), index=False)

    # --- report ---
    L = [f'# 🚩 Corners report {C.TODAY}', '', '_Paper money only. Hit-rate = share of last 30 games over the line._', '']
    L += ['## 💰 Paper P&L (all time)', ''] + C.pnl_lines(led) + ['']
    L += [f'## 🎯 Picks for {C.TODAY} + tomorrow', '']
    if picks.empty:
        L += ['No fixtures with corner data for today/tomorrow.', '']
    for mk, g in picks.groupby('market', sort=False) if len(picks) else []:
        L += [f'**{mk}**', '', '| Match | Hit% | Honesty |', '|---|---|---|']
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
    L += ['## 🏆 Top corner teams', '', '**Most corners won per game**', '', '| Team | League | Won/g | Home | Away | T O4.5 |', '|---|---|---|---|---|---|']
    for t, r in s.sort_values('won', ascending=False).head(10).iterrows():
        L.append(f'| {t} | {r.Div} | {r.won:.1f} | {r.won_h:.1f} | {r.won_a:.1f} | {r["t4.5"]:.0%} |')
    L += ['', '**Highest-corner matches (Over 9.5)**', '', '| Team | League | Match c/g | O8.5 | O9.5 | O10.5 | Streak |', '|---|---|---|---|---|---|---|']
    for t, r in s.sort_values(['m9.5', 'match'], ascending=False).head(10).iterrows():
        L.append(f'| {t} | {r.Div} | {r.match:.1f} | {r["m8.5"]:.0%} | {r["m9.5"]:.0%} | {r["m10.5"]:.0%} | {int(r.st95):+d} |')
    L += ['', '## 📊 League averages', '', '| League | Match c/g | O8.5 | O9.5 | Top team (won/g) |', '|---|---|---|---|---|']
    lg = s.groupby('Div').agg(mc=('match', 'mean'), o85=('m8.5', 'mean'), o95=('m9.5', 'mean'))
    for dv, r in lg.sort_values('mc', ascending=False).iterrows():
        top = s[s.Div == dv].sort_values('won', ascending=False).iloc[0]
        L.append(f'| {dv} | {r.mc:.1f} | {r.o85:.0%} | {r.o95:.0%} | {top.name} {top.won:.1f} |')
    L += ['', '## ❌ No corner data', '', ', '.join(no_corners) + '.',
          "Also not covered: women's leagues, Champions League, Africa, Asia (no free corner source found).", '',
          f'_Full table: `team_ratings_corners.csv` — {len(s)} teams. Streak = run of matches over 9.5 (+) or under (-)._', '']
    path = f'reports/{C.TODAY}-corners.md'
    os.makedirs(os.path.join(C.HERE, 'reports'), exist_ok=True)
    open(os.path.join(C.HERE, path), 'w').write('\n'.join(L))

    v = C.pnl_summary(led)['Singles']
    top = picks[picks.market.isin(['Match corners Over 8.5', 'Team corners Over 4.5'])].head(3) if len(picks) else picks
    top = pd.concat([top, picks[picks.market == 'Team corners Over 4.5'].head(2)]).drop_duplicates() if len(picks) else top
    msg = [f'🚩 CORNERS {C.TODAY}', f"Singles P&L: ₦{v['pnl']:+,} ({v['w']}W-{v['l']}L, {v['open']} open, {v['unk']} wins odds unknown)"]
    msg += [f'• {r.match} {r.market.replace("corners ", "")} {r.hit_rate:.0%}' for _, r in top.iterrows()]
    msg.append(f'Report: betting-lab/{path}')
    open(os.path.join(C.HERE, 'reports', 'latest_corners_tg.txt'), 'w').write('\n'.join(msg))
    print('\n'.join(msg))
    if '--send' in sys.argv: print(C.telegram('\n'.join(msg)))


if __name__ == '__main__':
    main()
