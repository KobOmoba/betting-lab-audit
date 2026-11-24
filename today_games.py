"""All of today's football games with average odds, from BetExplorer's 'next matches' page (free).
Usage: python3 today_games.py [hours=24] -> data/today_games.csv (league, ko_utc, home, away, odd_1, odd_x, odd_2, url)"""
import csv, html as H, os, re, sys, time
from datetime import datetime, timezone
import bx_odds as X
HERE = os.path.dirname(os.path.abspath(__file__))

def games(hours=24):
    page = X._get('/football/next/'); now = time.time(); out = []
    league = ''
    for tok in re.finditer(r'class="leaguesName[^"]*" title="([^"]+)"|data-ts="(\d+)"[^>]*>(.*?)(?=data-ts="|title="[^"]+" onclick="linkHandler|$)', page, re.S):
        if tok.group(1):
            league = H.unescape(tok.group(1)); continue
        ts, body = int(tok.group(2)), tok.group(3)
        if not (now - 3 * 3600 <= ts <= now + hours * 3600):
            continue
        link = re.search(r'href="(/football/[^"]+/[A-Za-z0-9]{8}/)"', body)
        teams = re.findall(r'table-main__truncate ">([^<]+)</p>', body)
        odds = re.findall(r'data-odd="([\d.]+)"', body)[:3]
        if len(teams) >= 2:
            lg = '/'.join(link.group(1).split('/')[2:4]) if link else league
            out.append(dict(league=lg, ko_utc=datetime.fromtimestamp(ts, timezone.utc).strftime('%Y-%m-%d %H:%M'),
                            home=H.unescape(teams[0].strip()), away=H.unescape(teams[1].strip()),
                            odd_1=odds[0] if len(odds) == 3 else '', odd_x=odds[1] if len(odds) == 3 else '',
                            odd_2=odds[2] if len(odds) == 3 else '', url=link.group(1) if link else ''))
    return out

if __name__ == '__main__':
    g = games(int(sys.argv[1]) if len(sys.argv) > 1 else 24)
    with open(os.path.join(HERE, 'data', 'today_games.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, list(g[0]) if g else ['league'], lineterminator='\n'); w.writeheader(); w.writerows(g)
    print(len(g), 'games,', sum(1 for x in g if x['odd_1']), 'with odds,', len({x['league'] for x in g}), 'competitions')
