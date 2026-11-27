"""Settle the 🟡 research picks (paper/research_picks.csv) from FotMob full-time and half-time scores. RULEBOOK 39-40.
Usage: python3 settle_research.py  -> updates result/score, prints the record"""
import os, pandas as pd
import settle_mood as S
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, 'paper', 'research_picks.csv')
J = {'{f} win or draw': lambda f, d, h1: f >= d, '{f} score at least 1 goal': lambda f, d, h1: f >= 1, '{d} score 2 goals or fewer': lambda f, d, h1: d <= 2,
     '5 goals or fewer in the match': lambda f, d, h1: f + d <= 5, '4 goals or fewer in the match': lambda f, d, h1: f + d <= 4,
     '3 goals or fewer in the match': lambda f, d, h1: f + d <= 3, 'At least 2 goals in the match': lambda f, d, h1: f + d >= 2,
     '{f} do NOT lose by 2+ goals (handicap: {f} +1.5)': lambda f, d, h1: d - f <= 1, '{d} do NOT win by 2+ goals (handicap +1.5)': lambda f, d, h1: d - f <= 1,
     '{f} win': lambda f, d, h1: f > d, '{f} win or Under 2.5': lambda f, d, h1: f > d or f + d <= 2, '{f} score 2+ goals': lambda f, d, h1: f >= 2,
     '1st half: 2 goals or fewer (1st half Under 2.5)': lambda f, d, h1: h1 is not None and h1 <= 2,
     '2nd half: 2 goals or fewer (2nd half Under 2.5)': lambda f, d, h1: h1 is not None and (f + d - h1) <= 2}


def half(mid):
    try:
        ev = S.get(f'matchDetails?matchId={mid}')['content']['matchFacts']['events']['events']
        e = next(x for x in ev if x.get('type') == 'Half' and x.get('halfStrShort') == 'HT')
        return e['homeScore'] + e['awayScore']
    except Exception:
        return None


def main():
    d = pd.read_csv(P, dtype={'result': str, 'score': str})
    for i, r in d[d.result.isna() | (d.result == '')].iterrows():
        m = S.find_match(r.ko_utc[:10], r.home, r.away)
        if not m:
            continue
        x = S.details(m['id'])
        if not x:
            continue
        h, a, _ = x; f, dg = (h, a) if r.fav == 'home' else (a, h)
        fn = J.get(r.key)
        if fn is None:
            continue
        d.loc[i, 'result'] = 'W' if fn(f, dg, half(m['id']) if 'half' in r.key else None) else 'L'
        d.loc[i, 'score'] = f'{h}-{a}'
    d.to_csv(P, index=False)
    s = d[d.result.isin(['W', 'L'])]
    print(f"🟡 research record: {(s.result == 'W').sum()}W-{(s.result == 'L').sum()}L ({(s.result == 'W').mean():.0%}) · expected {s.p.mean():.0%}" if len(s) else 'nothing settled yet')


if __name__ == '__main__':
    main()
