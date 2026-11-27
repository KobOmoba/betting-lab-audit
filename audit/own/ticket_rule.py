"""Rule 41 (Bayo, 21 Nov 2026): every ticket's combined fair odds must be 3.00 or more.
Legs are shared out so every ticket reaches 3.00 and the tickets have similar odds (one short ticket only if all legs together are under 3.00)."""
MIN_ODDS = 3.0


def tickets(fairs):
    """fairs: fair prices in kick-off order -> (ticket number per leg, combined fair odds per ticket).
    Makes as many tickets of 3.00+ as the legs allow and keeps their odds even: biggest price first, each leg into the ticket
    with the lowest total so far (legs need not be next to each other in time). (26 Nov dry run: 17 legs = 10.32 in kick-off
    order split 3.50 + 2.95, so all 17 were merged into one ticket; balanced, they make two tickets of about 3.2.)"""
    import math
    if not fairs:
        return [], []
    n = max(1, int(math.log(math.prod(fairs)) / math.log(MIN_ODDS) + 1e-9)) if math.prod(fairs) >= MIN_ODDS else 1
    while True:
        tot, groups = [1.0] * n, [[] for _ in range(n)]
        for i in sorted(range(len(fairs)), key=lambda i: -fairs[i]):
            k = min(range(n), key=lambda t: tot[t]); groups[k].append(i); tot[k] *= fairs[i]
        if n == 1 or min(tot) >= MIN_ODDS:
            break
        n -= 1
    groups = [sorted(g) for g in sorted(groups, key=min)]   # ticket 1 = the one with the earliest kick-off; legs in kick-off order
    num, odds = [0] * len(fairs), []
    for t, g in enumerate(groups, 1):
        p = 1.0
        for i in g:
            num[i] = t; p *= fairs[i]
        odds.append(p)
    return num, odds
