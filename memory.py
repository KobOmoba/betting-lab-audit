"""Level 5 (AI Engineer): simple retrieval (RAG) over our own memory files. Paper money only.
Usage: python3 memory.py "Celtic v Kilmarnock Scotland"   -> the most relevant memory lines
Agents call retrieve(query) instead of reading every file: lessons, Bayo's teachings, coaches,
league/nation profiles, dominant teams and cup results are split into lines and scored by keyword overlap
(team, league and country names weigh most). No external service, no embeddings."""
import math, os, re, sys, unicodedata
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ['LESSONS.md', 'BAYO_SCHOOL.md', 'COACHES.md', 'LEAGUE_PROFILES.md', 'NATION_PROFILES.md', 'DOMINANT_TEAMS.md', 'CUP_RESULTS.md', 'MODEL_BACKTEST.md', 'ACCA_STUDY.md', 'PRO_REVIEW.md', 'FOOTBALL_AND_BETTING.md', 'CLOSE_GAMES.md', 'COMPOUNDING.md', 'EVERYWHERE.md', 'TEAM_MENTALITY.md', 'WINNING_POWER.md', 'VALIDATORS.md', 'CONSISTENT_CLUBS.md', 'NATIONS_CONSISTENT.md', 'WOMEN_YOUTH.md', 'ALT_MARKETS.md']
STOP = set('the a an of and or to in on for v vs with is are was be by at as it this that from fc cf sc ac afc w'.split())
_chunks = None


def toks(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return [t for t in re.split(r'[^a-z0-9]+', s) if len(t) > 1 and t not in STOP]


def chunks():
    global _chunks
    if _chunks is None:
        _chunks = []
        for f in FILES:
            p = os.path.join(HERE, f)
            if not os.path.exists(p):
                continue
            for line in open(p, encoding='utf-8').read().splitlines():
                line = line.strip()
                if len(line) > 25 and not line.startswith(('|---', '#')):
                    _chunks.append((f, line, Counter(toks(line))))
        n = len(_chunks); df = Counter()
        for _, _, c in _chunks:
            df.update(set(c))
        _chunks = [(f, l, c, {t: math.log(n / (1 + df[t])) for t in c}) for f, l, c in _chunks]
    return _chunks


def retrieve(query, k=5):
    q = set(toks(query))
    scored = []
    for f, line, c, idf in chunks():
        s = sum(idf.get(t, 0) for t in q if t in c)
        if s > 0:
            scored.append((s / (1 + 0.002 * len(line)), f, line))
    scored.sort(reverse=True)
    return [f'[{f}] {line[:260]}' for _, f, line in scored[:k]]


if __name__ == '__main__':
    for r in retrieve(' '.join(sys.argv[1:]) or 'Bayern Germany'):
        print('-', r)
