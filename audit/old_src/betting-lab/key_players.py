"""Rule 43 (Bayo, 21 Nov 2026): if a team cannot score 2+ because key players are missing, it is not picked for the week.
Key players = the team's #1 scorer and #1 assist maker this season (FotMob, 2+ goals/assists).
Missing = on FotMob's injured/suspended list, or left out of a confirmed starting XI.
A team found missing a key player is banned until 7 days later (paper/key_out.csv)."""
import csv, os, time
from datetime import date, timedelta
import settle_mood as S

HERE = os.path.dirname(os.path.abspath(__file__))
BAN = os.path.join(HERE, 'paper', 'key_out.csv')
DROP = os.path.join(HERE, 'paper', 'key_dropped.csv')
_cache = {}
ON = True    # Bayo said go 21 Nov: rule 43 active


def key_of(team_id):
    if team_id not in _cache:
        out = []
        try:
            tp = S.get(f'teams?id={team_id}')['overview']['topPlayers']
            for k in ('byGoals', 'byAssists'):
                ps = tp.get(k, {}).get('players') or []
                if ps and (ps[0].get('value') or 0) >= 2:
                    out.append((ps[0]['id'], ps[0]['name'], 'top scorer' if k == 'byGoals' else 'top creator'))
        except Exception:
            pass
        _cache[team_id] = out; time.sleep(0.3)
    return _cache[team_id]


def missing(day, home, away):
    """-> {home_name: [(player, role, why)], away_name: [...]} or None if FotMob has no match."""
    m = S.find_match(day, home, away)
    if not m:
        return None
    mid = m['id'] if isinstance(m, dict) else m
    lu = (S.get(f'matchDetails?matchId={mid}').get('content') or {}).get('lineup') or {}
    res = {}
    for side, name in (('homeTeam', home), ('awayTeam', away)):
        t = lu.get(side) or {}
        un = {p.get('id'): (p.get('unavailability') or {}).get('type', 'out') for p in (t.get('unavailable') or [])}
        xi = {p.get('id') for p in (t.get('starters') or [])}
        confirmed = lu.get('lineupType') in ('standard', 'simple') and len(xi) == 11
        miss = []
        for pid, pn, role in key_of(t.get('id')) if t.get('id') else []:
            if pid in un:
                miss.append((pn, role, un[pid]))
            elif confirmed and pid not in xi:
                miss.append((pn, role, 'not in starting XI'))
        res[name] = miss
    return res


def banned(day):
    if not os.path.exists(BAN):
        return {}
    return {r['team']: r for r in csv.DictReader(open(BAN)) if r['until'] >= day}


def ban(day, team, miss):
    new = not os.path.exists(BAN)
    with open(BAN, 'a', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        if new:
            w.writerow(['date', 'team', 'players', 'until'])
        w.writerow([day, team, '; '.join(f'{p} ({r}, {why})' for p, r, why in miss),
                    (date.fromisoformat(day) + timedelta(days=7)).isoformat()])


def log_drop(day, match, pick, reason):
    """Dropped picks are kept so we can prove later whether dropping them was right."""
    new = not os.path.exists(DROP)
    have = set() if new else {(r['date'], r['match']) for r in csv.DictReader(open(DROP))}
    if (day, match) in have:
        return
    with open(DROP, 'a', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        if new:
            w.writerow(['date', 'match', 'pick', 'reason', 'result', 'score'])
        w.writerow([day, match, pick, reason, '', ''])


def screen(day, rows):
    """rows need home, away, match, pick and 'rely' (teams the pick depends on). Returns the rows that pass."""
    if not ON:
        return rows
    bans, keep = banned(day), []
    for z in rows:
        why = [f"{t} banned this week ({bans[t]['players']})" for t in z['rely'] if t in bans]
        if not why:
            try:
                ms = missing(day, z['home'], z['away']) or {}
            except Exception:
                ms = {}
            for t in z['rely']:
                if ms.get(t):
                    ban(day, t, ms[t]); bans = banned(day)
                    why.append(f"{t} without " + ', '.join(f'{p} ({r})' for p, r, _ in ms[t]))
            time.sleep(0.3)
        if why:
            log_drop(day, z['match'], z['pick'], '; '.join(why)); print('KEY-PLAYER DROP:', z['match'], '|', '; '.join(why))
        else:
            keep.append(z)
    return keep
