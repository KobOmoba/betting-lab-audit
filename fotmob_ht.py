"""Half-time + full-time scores from FotMob (free) for Gulf, Arab and North African leagues (Bayo, 19 Nov 2026:
'under 2.5 in each half' gap). Resumable. Polite: 1 s between requests. Paper research only.
Usage: python3 fotmob_ht.py -> data_ht/ht_scores.csv (league, season, date, home, away, ht_h, ht_a, ft_h, ft_a, match_id)"""
import csv, os, sys, time
import settle_mood as S
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'data_ht'); PATH = os.path.join(OUT, 'ht_scores.csv')
LEAGUES = {535: 'Qatar', 538: 'UAE', 536: 'Saudi', 519: 'Egypt', 524: 'Iraq', 523: 'Iran', 516: 'Algeria', 530: 'Morocco', 529: 'Kuwait'}
SEASONS = ['2026/2027', '2025/2026', '2024/2025']
COLS = ['league', 'season', 'date', 'home', 'away', 'ht_h', 'ht_a', 'ft_h', 'ft_a', 'match_id']


def main():
    os.makedirs(OUT, exist_ok=True)
    done = set()
    if os.path.exists(PATH):
        done = {r['match_id'] for r in csv.DictReader(open(PATH))}
    new = not os.path.exists(PATH)
    with open(PATH, 'a', newline='') as f:
        w = csv.DictWriter(f, COLS, lineterminator='\n')
        if new:
            w.writeheader()
        for lid, name in LEAGUES.items():
            for season in SEASONS:
                try:
                    ms = S.get(f'leagues?id={lid}&season={season.replace("/", "%2F")}')['fixtures']['allMatches']
                except Exception as e:
                    print(name, season, 'no fixtures', type(e).__name__, flush=True); continue
                n = 0
                for m in ms:
                    st = m.get('status') or {}
                    if not st.get('finished') or st.get('cancelled') or m['id'] in done:
                        continue
                    time.sleep(1)
                    try:
                        d = S.get(f"matchDetails?matchId={m['id']}")
                        S._cache.clear()
                        evs = d['content']['matchFacts']['events']['events']
                        ht = next(e for e in evs if e.get('type') == 'Half' and e.get('halfStrShort') == 'HT')
                        ft = [int(x) for x in st['scoreStr'].replace(' ', '').split('-')]
                    except Exception:
                        continue
                    w.writerow(dict(league=name, season=season, date=st.get('utcTime', '')[:10], home=m['home']['name'], away=m['away']['name'],
                                    ht_h=ht['homeScore'], ht_a=ht['awayScore'], ft_h=ft[0], ft_a=ft[1], match_id=m['id']))
                    n += 1
                    if n % 25 == 0:
                        f.flush()
                f.flush(); print(name, season, n, 'matches', flush=True)


if __name__ == '__main__':
    main()
