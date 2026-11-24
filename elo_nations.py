"""Current Elo rating for every men's national team (World Football Elo style; same formula as nations.py).
Free data: data_intl/Intl_men.csv. Paper research only. ratings() -> {nation: elo}; norm(name) for matching."""
import os, re, unicodedata
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
ALIAS = {'czechrepublic': 'czechia', 'curacao': 'curacao', 'usa': 'unitedstates', 'southkorea': 'southkorea', 'korearepublic': 'southkorea',
         'bosniaherzegovina': 'bosniaandherzegovina', 'drcongo': 'drcongo', 'congodr': 'drcongo', 'ivorycoast': 'ivorycoast', 'cotedivoire': 'ivorycoast',
         'capeverde': 'capeverde', 'caboverde': 'capeverde', 'turkiye': 'turkey', 'chinapr': 'china', 'iranir': 'iran', 'northmacedonia': 'northmacedonia'}

def norm(s):
    s = re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', str(s)).encode('ascii', 'ignore').decode().lower())
    return ALIAS.get(s, s)

def ratings():
    d = pd.read_csv(os.path.join(HERE, 'data_intl', 'Intl_men.csv')).dropna(subset=['home_score', 'away_score']).sort_values('date')
    neutral = d.neutral.astype(str).str.upper().eq('TRUE').values
    K = lambda t: 20 if t == 'Friendly' else 60 if t == 'FIFA World Cup' else 50 if any(x in t for x in ('Euro', 'Copa Am', 'African Cup of Nations', 'Asian Cup', 'Gold Cup')) and 'qualification' not in t else 40
    elo = {}
    for (h, a, hs, as_, t), nt in zip(d[['home_team', 'away_team', 'home_score', 'away_score', 'tournament']].itertuples(index=False), neutral):
        ra, rb = elo.get(h, 1500.0), elo.get(a, 1500.0)
        we = 1 / (10 ** (-(ra - rb + (0 if nt else 100)) / 400) + 1)
        w = 1.0 if hs > as_ else 0.5 if hs == as_ else 0.0
        gd = abs(hs - as_); g = 1 if gd <= 1 else 1.5 if gd == 2 else (11 + gd) / 8
        ch = K(t) * g * (w - we); elo[h] = ra + ch; elo[a] = rb - ch
    return {norm(k): v for k, v in elo.items()}
