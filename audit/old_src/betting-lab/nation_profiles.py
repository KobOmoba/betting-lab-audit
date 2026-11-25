"""National-team profiles for international breaks (Bayo, 7 Nov 2026). Paper money only.
Usage: python3 nation_profiles.py -> writes NATION_PROFILES.md
Data: data_intl/Intl_men.csv and Intl_women.csv (martj42 results; unplayed fixtures have empty scores).
- Competition type: goals, favourite (better recent form) win %, friendly vs competitive.
- Per nation (last 15 games since 2024): scored %, GF/GA, W-D-L, friendlies vs competitive.
- Dominant nations (scored >=90%, GF >=2.0, lost <=10%) and the coming fixtures that involve them."""
import os
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))


def prof(x):
    rows = []
    for t in set(x.home_team) | set(x.away_team):
        g = x[(x.home_team == t) | (x.away_team == t)].sort_values('date').tail(15)
        if len(g) < 8:
            continue
        gf = [r.home_score if r.home_team == t else r.away_score for r in g.itertuples()]
        ga = [r.away_score if r.home_team == t else r.home_score for r in g.itertuples()]
        w = sum(f > a for f, a in zip(gf, ga)); l = sum(f < a for f, a in zip(gf, ga)); n = len(g)
        fr = g.tournament.eq('Friendly')
        rows.append(dict(team=t, n=n, scored=sum(f > 0 for f in gf) / n, gf=sum(gf) / n, ga=sum(ga) / n, w=w, d=n - w - l, l=l,
                         ppg=(3 * w + n - w - l) / n, friendly_share=fr.mean()))
    return pd.DataFrame(rows).set_index('team')


def section(path, label):
    d = pd.read_csv(path, parse_dates=['date'])
    played = d.dropna(subset=['home_score', 'away_score'])
    recent = played[played.date >= '2024-01-01']
    p = prof(recent)
    tot = recent.home_score + recent.away_score
    out = [f'## {label}', '', f'Games since 2024: {len(recent)} · goals/game {tot.mean():.2f} · O1.5 {(tot > 1.5).mean():.0%} · O2.5 {(tot > 2.5).mean():.0%}', '',
           '| Competition (since 2024, ≥30 games) | Games | Goals/g | O2.5 % | Better-form side wins % | Draw % |', '|---|---|---|---|---|---|']
    for comp, g in recent.groupby('tournament'):
        if len(g) < 30:
            continue
        t = g.home_score + g.away_score
        fav = []
        for r in g.itertuples():
            if r.home_team in p.index and r.away_team in p.index:
                hp, ap = p.at[r.home_team, 'ppg'], p.at[r.away_team, 'ppg']
                if abs(hp - ap) >= 0.7:
                    favh = hp > ap
                    fav.append((r.home_score > r.away_score) if favh else (r.away_score > r.home_score))
        out.append(f"| {comp} | {len(g)} | {t.mean():.2f} | {(t > 2.5).mean():.0%} | {(sum(fav) / len(fav)) if fav else float('nan'):.0%} | {(g.home_score == g.away_score).mean():.0%} |")
    dom = p[(p.scored >= .9) & (p.gf >= 2.0) & (p.l / p.n <= .1)].sort_values('gf', ascending=False)
    out += ['', '**Dominant nations** (last 15 games: scored ≥90%, ≥2.0 goals per game, lost ≤10%):', '',
            '| Nation | Games | Scored % | GF/g | GA/g | W-D-L | Friendlies in sample |', '|---|---|---|---|---|---|---|']
    out += [f'| {t} | {int(r.n)} | {r.scored:.0%} | {r.gf:.2f} | {r.ga:.2f} | {int(r.w)}-{int(r.d)}-{int(r.l)} | {r.friendly_share:.0%} |' for t, r in dom.iterrows()]
    up = d[d.home_score.isna() & (d.date >= pd.Timestamp.today().normalize()) & (d.date <= pd.Timestamp.today().normalize() + pd.Timedelta(days=21))]
    out += ['', f'**Coming fixtures with a dominant nation** (next 21 days, from the data file; {len(up)} fixtures listed in total):', '']
    hits = [r for r in up.itertuples() if r.home_team in dom.index or r.away_team in dom.index]
    for r in sorted(hits, key=lambda r: r.date):
        def tag(t):
            if t in p.index:
                q = p.loc[t]; return f"{t} ({q.gf:.1f} GF, {q.ga:.1f} GA, {q.w}-{q.d}-{q.l})"
            return f'{t} (n/a)'
        out.append(f"- {r.date.date()} {tag(r.home_team)} v {tag(r.away_team)} · {r.tournament}{' · neutral' if str(r.neutral).upper() == 'TRUE' else ''}")
    if not hits:
        out.append('- none in the data file yet (check FotMob/web for the window fixtures)')
    return out + ['']


def main():
    L = ['# NATION_PROFILES.md: international-break analysis (Bayo, 7 Nov 2026)', '',
         'Built by `nation_profiles.py` from data_intl/. Re-run before every international window.',
         '- "Better-form side" = the team whose points per game over its last 15 games is ≥0.7 higher.',
         '- Club effect: after the break, check who was called up (long trips, especially South America and Africa) before backing club 🟢 picks. Treat the first weekend back like a rotation weekend.', '']
    L += section(os.path.join(HERE, 'data_intl', 'Intl_men.csv'), 'Men')
    L += section(os.path.join(HERE, 'data_intl', 'Intl_women.csv'), 'Women')
    open(os.path.join(HERE, 'NATION_PROFILES.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
