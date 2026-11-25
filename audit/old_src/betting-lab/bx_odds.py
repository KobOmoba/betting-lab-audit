"""Free upcoming odds from BetExplorer for leagues the odds API doesn't cover (Thailand, UAE, Africa...). Paper research only.
fixtures(country, league, hours) -> [(match_id, home, away, ko_utc_str)] ; odds(match_id) -> (avg_1, avg_x, avg_2, n_books) or None"""
import json, re, time, urllib.request
from zoneinfo import ZoneInfo
from datetime import datetime, timedelta, timezone
BASE = 'https://www.betexplorer.com'
CET = ZoneInfo('Europe/Prague')
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'


def _get(path, ajax=False):
    h = {'User-Agent': UA, 'Accept-Language': 'en'}
    if ajax:
        h.update({'X-Requested-With': 'XMLHttpRequest', 'Referer': BASE + '/'})
    try:
        with urllib.request.urlopen(urllib.request.Request(BASE + path, headers=h), timeout=40) as r:
            out = r.read().decode('utf-8', 'ignore')
        time.sleep(2)
        return out
    except Exception:
        return ''


def fixtures(country, league, hours=36):
    page = _get(f'/football/{country}/{league}/fixtures/')
    now = datetime.now(timezone.utc); out = []
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>', page, re.S):
        m = re.search(rf'href="/football/{country}/{league}/[^"/]+/([A-Za-z0-9]{{8}})/"[^>]*><span>(.*?)</span>\s*-\s*<span>(.*?)</span>', tr, re.S)
        d = re.search(r'table-main__datetime">\s*(?:(Today|Tomorrow)|(\d{2})\.(\d{2})\.(\d{4})?)\s*(\d{2}):(\d{2})', tr)
        if not (m and d):
            continue
        rel, dd, mm, yy, HH, MM = d.groups()
        local_now = datetime.now(CET)
        if rel:
            day = local_now.date() + timedelta(days=1 if rel == 'Tomorrow' else 0)
            ko = datetime(day.year, day.month, day.day, int(HH), int(MM), tzinfo=CET)
        else:
            yy = int(yy) if yy else local_now.year
            ko = datetime(yy, int(mm), int(dd), int(HH), int(MM), tzinfo=CET)
            if ko < now - timedelta(days=180):
                ko = ko.replace(year=yy + 1)
        ko = ko.astimezone(timezone.utc)      # BetExplorer shows Central European time
        if now + timedelta(minutes=30) <= ko <= now + timedelta(hours=hours):
            out.append((m.group(1), re.sub('<[^>]+>', '', m.group(2)).strip(), re.sub('<[^>]+>', '', m.group(3)).strip(), ko.strftime('%Y-%m-%d %H:%M')))
    return out


def odds(match_id):
    t = _get(f'/match-odds/{match_id}/1/1x2/bestOdds/', ajax=True)
    try:
        h = json.loads(t)['odds']
    except Exception:
        return None
    rows = [re.findall(r'data-odd="([\d.]+)"', r)[:3] for r in re.findall(r'<tr[^>]*>(.*?)</tr>', h, re.S)]
    rows = [[float(v) for v in r] for r in rows if len(r) == 3]
    if not rows:
        return None
    avg = [round(sum(r[i] for r in rows) / len(rows), 2) for i in range(3)]
    return avg[0], avg[1], avg[2], len(rows)


def lines(match_id, market):
    """Average odds per line for 'ah' (home handicap) or 'ou' (total goals): {line: (side1, side2, n_books)}."""
    t = _get(f'/match-odds/{match_id}/1/{market}/bestOdds/', ajax=True)
    try:
        h = json.loads(t)['odds']
    except Exception:
        return {}
    out = {}
    for line, tb in re.findall(r'data-handicap="(-?[\d.]+)"(.*?)</table>', h, re.S):
        rows = [re.findall(r'data-odd="([\d.]+)"', r)[:2] for r in re.findall(r'<tr[^>]*>(.*?)</tr>', tb, re.S)]
        rows = [[float(v) for v in r] for r in rows if len(r) == 2]
        if rows:
            out[float(line)] = (round(sum(r[0] for r in rows) / len(rows), 2), round(sum(r[1] for r in rows) / len(rows), 2), len(rows))
    return out
