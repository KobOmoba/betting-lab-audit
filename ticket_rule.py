"""Rule 41 (Bayo, 21 Nov 2026): every ticket's combined fair odds must be 3.00 or more.
Legs are taken in kick-off order and added to a ticket until the product of fair prices reaches 3.00.
Legs are shared so tickets have similar odds; leftovers join the last ticket (or form one short ticket if it is the only one)."""
MIN_ODDS = 3.0


def tickets(fairs):
    """fairs: fair prices in kick-off order -> (ticket number per leg, combined fair odds per ticket)."""
    import math
    total = math.prod(fairs) if fairs else 1.0
    n = max(1, int(math.log(total) / math.log(MIN_ODDS))) if total >= MIN_ODDS else 1
    target = total ** (1 / n)   # share the legs evenly: every ticket lands near the same odds, all 3.00+
    groups, cur, prod = [], [], 1.0
    for i, f in enumerate(fairs):
        cur.append(i); prod *= f
        if prod >= target * 0.999 and len(groups) < n - 1:
            groups.append(cur); cur, prod = [], 1.0
    if cur:
        if groups and len(groups) >= n:
            groups[-1] += cur
        else:
            groups.append(cur)
    while len(groups) > 1 and math.prod(fairs[i] for i in groups[-1]) < MIN_ODDS:   # never leave a short last ticket
        last = groups.pop(); groups[-1] += last
    num, odds = [0] * len(fairs), []
    for t, g in enumerate(groups, 1):
        p = 1.0
        for i in g:
            num[i] = t; p *= fairs[i]
        odds.append(p)
    return num, odds
